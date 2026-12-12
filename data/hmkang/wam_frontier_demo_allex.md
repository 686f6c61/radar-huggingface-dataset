# hmkang/wam_frontier_demo_allex

## Resumen

`hmkang/wam_frontier_demo_allex` es un repositorio de checkpoints cifrados publicado en Hugging Face por el usuario hmkang. No se trata de un modelo de lenguaje al uso, sino de un conjunto de pesos para políticas robóticas de tipo VLA (vision-language-action), orientadas a manipulación con el brazo y efector final sobre el conjunto de datos «allex» (versiones v1 a v6). El repositorio agrupa varias ramas experimentales: una variante propia con historial visual V2V y pérdida de representación iBOT (MIM), una variante sin historial (I2V + MIM), una línea base I2V sin pérdida de representación, y un comparador externo basado en Wan2.2-5B con ActionDiT denominado FastWAM.

La relevancia del repositorio es fundamentalmente metodológica: documenta de forma explícita la cohorte «rows32» (32 filas de modelo, 100 000 pasos, 4 GPU), la genealogía de cada carpeta, los ficheros YAML de entrenamiento y el contrato de normalización y geometría que cada checkpoint incorpora. Además, marca con claridad dos eras de normalización separadas por la corrección de dos errores el 2026-09-19, lo que permite distinguir checkpoints pre-fix y post-fix sin ambigüedad.

El contenido está cifrado con AES-256-CBC y no es utilizable sin la clave correspondiente, que no se distribuye en el repositorio. El tamaño del repositorio (aproximadamente 1110 GB) y la ausencia de pipeline, licencia e idiomas declarados refuerzan que se trata de un artefacto de investigación interno más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA basada en DiT (difusión/flow) sobre backbone Wan2.2; variantes con historial V2V (hist5s3) o I2V (1 frame de condición); comparador FastWAM = Wan2.2-5B + ActionDiT |
| Parametros totales | no disponible (el comparador FastWAM parte de Wan2.2-5B; el resto no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana temporal de 24 pasos (h24) o 48 pasos (h48) según carpeta, con stride 3 o 6 |
| Tipos de cuantizacion | no disponible; pesos cifrados en AES-256-CBC, sin variantes GGUF/INT8 publicadas |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto multilingüe) |
| Licencia | no disponible |
| Formato de pesos | ficheros `.enc` cifrados (AES-256-CBC, PBKDF2, 200 000 iteraciones, salt), uno por fichero original; los originales incluyen `config.json`, `processor_config.json` y pesos tipo safetensors tras descifrado |

## Arquitectura y entrenamiento

La familia de modelos sigue un esquema de política visuomotora con backbone de difusión tipo DiT, heredado de Wan2.2, y una cabeza de acciones (ActionDiT en el caso de FastWAM). Las variantes propias se distinguen por la entrada visual: `allex_mimonly_eefrel_h24_rows32_100k_4gpu` usa historial V2V con 5 frames pasados y ventana 13/37 (hist5s3), mientras que `allex_i2vmimonly_eefrel_h24_rows32_100k_4gpu` usa una única imagen de condición (1/25). Ambas incorporan una pérdida de representación iBOT MIM-only entre capas L18 y L18, con dos vistas y peso γ = 0,01, y desactivan la pérdida de coseno local. La línea base `allex_baseline_i2v_h24_rows32_100k_4gpu` usa I2V sin pérdida de representación (γ = 0).

El entrenamiento se realizó sobre el dataset allex v1..v6 (480 episodios), con clip fdf3, 13 entradas y 37 salidas, ventana h24, acciones relativas del efector final en representación XYZ_ROT6D y estadísticas compartidas dentro de la cohorte. Los checkpoints post-fix activan `use_percentiles=True` y `use_relative_action=True`. La cohorte se entrenó con 32 filas de modelo, 100 000 pasos y 4 GPU. Existe además una variante intermedia, `allex_i2vmim_localcos_eefrel_h24_rows32_100k_4gpu`, que acumula dos deltas respecto al modelo propio (I2V + MIM + coseno local L3→L18) y se conserva solo como registro histórico; su YAML está marcado como superseded y rechaza el lanzamiento. Las carpetas pre-cohorte (64 filas, `bmethod_armrel_h48_stride6_v1v6`, `joint_h48_stride6_v1v6`, `joint_h24_stride3_v1v6`, y sus equivalentes con solo allex v1) se entrenaron antes de las correcciones de normalización.

## Capacidades

- Generación de trayectorias de acción para control robótico de brazo y efector final a partir de observaciones visuales.
- Política multi-paso con ventana temporal de 24 o 48 pasos y stride 3 o 6, según configuración.
- Modo con historial visual (V2V, 5 frames pasados) y modo de imagen única de condición (I2V).
- Representación de acciones relativas del efector final en formato XYZ_ROT6D.
- Aprendizaje de representación visual mediante iBOT MIM entre capas L18 y L18 con dos vistas.
- Inferencia en bucle abierto sobre episodios LeRobot para evaluar MSE y MAE.
- Servido como servidor de política ZMQ para robot real (RRC) con pesos EMA.
- Evaluación de comparadores externos (GR00T N1.7, AGRA, DreamZero, FastWAM) mediante la misma interfaz de despliegue.
- No se declaran capacidades de texto, tool calling, agentes conversacionales, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en políticas VLA para manipulación: el repositorio permite reproducir la cohorte rows32 completa (propia, sin historial, línea base y FastWAM) con las mismas estadísticas y contrato de normalización, lo que facilita comparaciones controladas entre variantes.
- Evaluación en bucle abierto sobre datasets LeRobot: el script `infer.sh` calcula MSE y MAE por episodio y puede guardar arrays NPZ, útil para validar checkpoints antes de desplegarlos en robot.
- Despliegue en robot real mediante servidor ZMQ: `serve.sh` lanza el servidor de política para RRC con pesos EMA y una compuerta de contrato que rechaza checkpoints cuyo `config.json`, `processor_config.json` o `experiment_name` no coinciden con el registro.
- Auditoría de normalización y geometría: la inspección de `processor_config.json` tras descifrado permite clasificar cada checkpoint como pre-fix o post-fix y evitar mezclar eras en un mismo experimento.
- Estudio de pérdidas de representación auxiliares: la comparación entre MIM-only, MIM con coseno local y sin pérdida de representación (γ = 0) permite aislar el efecto de cada término sobre el error de acción.
- Reproducción de comparadores externos: el mismo `serve.sh` despacha a FastWAM con su propio entorno, lo que permite evaluar el comparador bajo la misma interfaz ZMQ y el mismo protocolo de episodios.
- Integración en pipelines de entrenamiento distribuido: los YAML de `run_scripts/train/wam_dit4dit/k8s/` documentan la configuración de 4 GPU y 32 filas, reutilizable como plantilla para nuevas cohortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de evaluación (MSE y MAE en bucle abierto) y scripts para calcularlas, pero no incluye valores numéricos comparativos entre las carpetas de la cohorte.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El comparador FastWAM parte de Wan2.2-5B, lo que sugiere un consumo elevado, pero no se declara la huella del resto de variantes.
- GPU recomendadas: no disponible. El entrenamiento de la cohorte se realizó con 4 GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política ZMQ propio (`serve.sh`) para robot real y ejecución en bucle abierto (`infer.sh`) sobre datasets LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa aproximadamente 1110 GB, por lo que se requiere espacio en disco considerable incluso antes de descifrar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Pérdida de representación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `allex_mimonly_eefrel_h24_rows32_100k_4gpu` (propio) | no disponible | h24, hist5s3 (5 frames) | iBOT MIM-only, γ 0,01 | no disponible | cifrado en este repo |
| `allex_i2vmimonly_eefrel_h24_rows32_100k_4gpu` (propio sin historial) | no disponible | h24, I2V (1 frame) | iBOT MIM-only, γ 0,01 | no disponible | cifrado en este repo |
| `allex_baseline_i2v_h24_rows32_100k_4gpu` (línea base) | no disponible | h24, I2V | ninguna (γ 0) | no disponible | cifrado en este repo |
| FastWAM (comparador externo) | Wan2.2-5B + ActionDiT | h24, misma placa de datos | no aplica | no disponible | cifrado en este repo |
| GR00T N1.7 (comparador externo) | no disponible | no disponible | no disponible | no disponible | otro repo: `hmkang/frontier_demo_gr00t_n17_allex_v1v6_enc` |
| AGRA / DreamZero | no disponible | no disponible | no disponible | no disponible | ramas no publicadas |

## Limitaciones y advertencias

- Los checkpoints están cifrados con AES-256-CBC y no son utilizables sin la clave, que no se distribuye en el repositorio.
- La licencia no está declarada, por lo que no puede asumirse uso comercial permitido.
- No se declaran idiomas ni capacidades de texto; el modelo no es un LLM y no debe evaluarse como tal.
- Conviven dos eras de normalización (pre-fix y post-fix del 2026-09-19); mezclar checkpoints de eras distintas invalida comparaciones y el propio repositorio advierte de ello.
- La carpeta `allex_i2vmim_localcos_eefrel_h24_rows32_100k_4gpu` acumula dos deltas respecto al modelo propio y su YAML está marcado como superseded; no debe usarse como «propio sin historial».
- La carpeta `bmethod_armrel_h48_stride6_v1v6` pertenece a la era pre-fix y usa acciones relativas de brazos, lo que la hace no directamente comparable con la cohorte post-fix.
- No hay datos de sesgos, alucinación ni robustez fuera de distribución; al tratarse de una política robótica, el riesgo principal es el fallo de control en entornos no representados en allex.
- El tamaño del repositorio (aproximadamente 1110 GB) y la ausencia de cuantizaciones publicadas limitan su uso fuera de infraestructura de investigación.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no puede verificarse la superioridad de ninguna variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hmkang/wam_frontier_demo_allex
- Rama con código, entrenamiento, publicación, descarga, servido e inferencia en proceso: https://github.com/ismty0805/Isaac-GR00T-AlinVLA/tree/hyeonmo/allex-frontier
- Comparador GR00T N1.7 (otro repo): https://huggingface.co/hmkang/frontier_demo_gr00t_n17_allex_v1v6_enc
- Rama GR00T: https://github.com/ismty0805/Isaac-GR00T-AlinVLA/tree/hyeonmo/frontier-gr00t
- Rama DreamZero: https://github.com/ismty0805/Isaac-GR00T-AlinVLA/tree/hyeonmo/dreamzero-frontier
- Rama AGRA: https://github.com/ismty0805/Isaac-GR00T-AlinVLA/tree/hyeonmo/agra-frontier
