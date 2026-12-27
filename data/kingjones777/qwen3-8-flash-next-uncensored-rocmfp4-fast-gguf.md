# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF es una cuantizacion GGUF de 4 bits (ROCmFP4, 4,27 bits por peso de media) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario kingjones777. El objetivo no es ofrecer un modelo nuevo, sino un artefacto ejecutable en hardware AMD: concreta­mente en el Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, donde el modelo completo cabe en una única maquina consumer con 94,4 GB de pesos.

El modelo tiene 176.943.899.520 parametros totales segun los metadatos del Hub y una arquitectura `qwen4exp` (termino usado por el autor del runtime), con capas recurrentes, mezcla de expertos, cabezales de prediccion multi-token y soporte multimodal via un `mmproj` BF16 de 0,91 GB. Requiere un fork especifico de llama.cpp (ROCmFPX de kingjones30) que introduce los tipos de tensor ROCmFP4 y la arquitectura `qwen4exp`: el llama.cpp oficial no carga estos ficheros.

Su relevancia es practica: demuestra inferencia de un modelo de ~177 mil millones de parametros en un chip AMD con memoria unificada, con cifras medidas de 2.171 tok/s de procesamiento de prompt (8.192 tokens) y 86,5 tok/s de generacion en condiciones concretas (Super Roc 0.22.8 y Lemonade 0.26.6), y publica limites claros sobre versiones de ROCm y compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con mezcla de expertos, capas recurrentes y cabezal de prediccion multi-token), multimodal con proyector `mmproj` |
| Parametros totales | 176.943.899.520 (~177 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargado en la medicion publicada) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso, una escala por cada 32 pesos) para expertos, embeddings, atencion, capas recurrentes y feed-forward; Q6_K para el cabezal de salida; FP32 para routers y capas recurrentes; BF16 para el `mmproj` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (shards `Q4_0-ROCmFP4-FAST-00001-of-00003.gguf` y siguientes), mas `mmproj-...-BF16.gguf` |

Precision declarada en la model card: 4,27 bits por peso de media, 94,41 GB totales. Desglose: 93,63 GB en ROCmFP4, 0,52 GB en Q6_K y 0,26 GB en FP32. Tamano del repositorio en el Hub: 95,3 GB.

## Arquitectura y entrenamiento

La arquitectura identificada en los metadatos del runtime es `qwen4exp`. La model card enumera los componentes que la cuantizacion distingue: expertos (lo que confirma mezcla de expertos), embeddings de entrada, atencion, capas recurrentes, capas feed-forward y expertos compartidos. Tambien menciona un cabezal de prediccion multi-token (MTP) que puede usarse como drafter con `--spec-type draft-mtp`, una tecnica de decodificacion especulativa que acelera la generacion reutilizando predicciones del propio modelo. La coexistencia de atencion y capas recurrentes apunta a un diseno hibrido, pero la model card no detalla la proporcion ni el mecanismo exacto de atencion.

No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre fases de ajuste como RLHF o DPO. El modelo deriva de `Qwen/Qwen3.8-Flash-Next` y de `orcarouter/Qwen3.8-Flash-Next-Uncensored`, y esta publicacion solo aplica cuantizacion (relacion `quantized`). La etiqueta "uncensored" indica un ajuste previo para eliminar rechazos, pero no se documenta el metodo de ese ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Modo de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (la model card menciona etiquetas think, y el comando de ejemplo usa `--think off`).
- Capacidades de vision: el repositorio incluye un proyector `mmproj` en BF16 de 0,91 GB y la tabla de mediciones registra "Vision: pass".
- Soporte de tool calling: la medicion publicada reporta 7/8 aciertos tanto en modo `required` como en modo `auto`.
- Agentes y razonamiento multi-paso: no documentado explicitamente, aunque la presencia de tool calling y MTP habilita flujos iterativos.
- Decodificacion especulativa mediante el cabezal MTP del propio modelo (`--spec-type draft-mtp`), que requiere un parche concreto del fork.
- Capacidades multilingues: no disponibles (no se enumeran idiomas).
- Sistema de cache de prompt: la medicion muestra 6.961 tokens servidos de cache sobre un prompt de 6.986 tokens en el segundo turno.

## Casos de uso

- Inferencia local de un modelo de ~177 mil millones de parametros en un Ryzen AI Max+ 395 de 128 GiB: el peso cuantizado en ROCmFP4 ocupa 94,4 GB y cabe en memoria unificada, lo que permite ejecutar en un solo equipo lo que normalmente exige un servidor con varias GPU.
- Servidor de chat conversacional con contexto largo: con 131.072 tokens de ventana y cache de prompt efectiva (6.961 de 6.986 tokens reutilizados en el turno 2), es adecuado para asistencia tecnica con documentos extensos cargados una vez y consultas sucesivas.
- Documentacion asistida con vision: el proyector BF16 permite pasar imagenes (capturas, diagramas, tablas escaneadas) al modelo junto al texto; util para extraer informacion de figuras en informes tecnicos.
- Automatizacion con tool calling: los 7/8 aciertos en modo required y auto permiten usar el modelo como nodo decisional en agentes que invocan funciones locales, aunque con una tasa de fallo de 1/8 que obliga a validacion en produccion.
- Replicacion y comparacion de cuantizaciones: el repositorio sirve como referencia reproducible para medir ROCmFP4 frente a otras recetas (la card contrasta con un build anterior que daba 33,76 tok/s de generacion frente a los 86,5 tok/s del servicio Super Roc).
- Investigacion sobre modelos sin censura: el modelo base lleva el sufijo Uncensored y la etiqueta `research`, lo que encaja en estudios sobre robustez, red teaming y evaluacion de riesgos en modelos abiertos.
- Evaluacion comparativa de runtimes en AMD: las cifras publicadas (ROCm 7.13 frente a ROCm 10.2, con ~8 % de diferencia en procesamiento de prompt: 1.909 frente a 2.062 tok/s) sirven para medir el impacto de la version de ROCm sobre el rendimiento real.

## Benchmarks y rendimiento

No hay benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Las unicas metricas publicadas son de rendimiento de inferencia y de capacidad funcional en Ryzen AI Max+ 395 (128 GB):

| Metrica | Valor | Contexto |
|---|---|---|
| Prompt processing (8.192 tokens) | 2.171 tok/s | Super Roc 0.22.8, build STRIX_LEAN, ROCm 7.13 |
| Prompt processing (2.048 tokens) | 2.063 tok/s | Super Roc 0.22.8 |
| Prompt processing en Lemonade (prompts de 14.400 a 22.200 tokens) | 1.909 tok/s | Lemonade, build con ROCm 10.2, 2026-12-20 |
| Generacion | 86,5 tok/s | Lemonade 0.26.6, mediana de tres primeras peticiones sin cache |
| Generacion (Super Roc 0.20.2) | 33,76 tok/s | Medida anterior, 2026-11-24 |
| Generacion de codigo (Super Roc 0.20.2) | 32,9 tok/s | Media de dos prompts de codigo |
| Tool calls (required / auto) | 7/8 / 7/8 | Super Roc 0.20.2 |
| Tiempo de carga | 18 s | Super Roc 0.20.2 |
| Vision | pass | Super Roc 0.20.2 |

Advertencia de contexto: estas cifras no son comparables entre si porque corresponden a dos motores distintos (Super Roc y Lemonade), dos versiones del motor y dos compilaciones. La diferencia de generacion entre 33,76 tok/s y 86,5 tok/s esta registrada como tal, sin explicar el porque en la model card.

## Requisitos de hardware

- VRAM/memoria estimada: 94,4 GB de pesos en ROCmFP4, mas 0,91 GB del `mmproj` BF16 y la memoria del estado KV para 131.072 tokens (no cuantificada en la informacion disponible). El repositorio ocupa 95,3 GB.
- Hardware de referencia: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada. Es el chip para el que esta compilado y optimizado.
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) con el build "AMD Preview 1". No hay velocidades publicadas para esos chips.
- GPU con menos memoria que el modelo: algunas capas pueden residir en memoria de sistema, con perdida de velocidad.
- GPUs NVIDIA (A100, H100, RTX 4090): no disponibles. Los tipos de tensor ROCmFP4 son propios de AMD y el llama.cpp oficial no carga estos ficheros.
- Compilacion obligatoria: fork `kingjones30/ROCmFPX` (rama `main`), con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, y aplicando los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (si se quiere `--spec-type draft-mtp`).
- Version de ROCm: usar una compilacion con ROCm 7.13; con ROCm 10.2 el procesamiento de prompt cae alrededor de un 8 %.
- Opciones de despliegue: `superroc serve` (motor propio para Strix Halo), Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`, o `llama-server` del fork anterior. No funciona con llama.cpp upstream, Ollama, vLLM ni TGI tal cual.
- Latencia y throughput: los valores de la tabla de la seccion anterior, medidos con una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF (esta ficha) | 176.943.899.520 | 131.072 tokens | ROCmFP4 + Q6_K + FP32, GGUF | qwen-community-1.0 | Ryzen AI Max+ 395 / gfx1151, preview en RDNA 3 y 4 |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (base sin cuantizar) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones GGUF de la misma familia (p. ej. recetas distintas de la serie FAST) | ~177 mil millones | 131.072 tokens | GGUF con tipos estandar | qwen-community-1.0 | llama.cpp estandar |

Para una comparacion con alternativas de igual tamano en la comunidad abierta (por ejemplo, otros modelos MoE de tres cifras de miles de millones) no hay datos de benchmarks en la informacion disponible que permitan establecer la comparacion.

## Limitaciones y advertencias

- Dependencia critica de runtime: sin el fork `kingjones30/ROCmFPX` (tipos ROCmFP4 mas arquitectura `qwen4exp`) el modelo no carga. Es un riesgo de mantenimiento importante: el fork es de un tercero y la compatibilidad con futuras versiones de llama.cpp no esta garantizada.
- Hardware muy restringido: la cuantizacion ROCmFP4 esta disenada para GPUs AMD. No hay soporte en NVIDIA ni en llama.cpp upstream, y las velocidades solo estan medidas en gfx1151.
- Rendimiento dependiente de la version de ROCm: con ROCm 10.2 se pierde cerca de un 8 % en procesamiento de prompt. El propio autor recomienda fijar ROCm 7.13.
- Inconsistencia en las cifras publicadas: 33,76 tok/s (Super Roc 0.20.2) frente a 86,5 tok/s (Lemonade 0.26.6) de generacion sin que la card explique la diferencia de entorno; hay que tratar estas cifras con cautela.
- Modelo "Uncensored": el ajuste previo del modelo base esta orientado a eliminar rechazos, lo que aumenta el riesgo de generar contenido danino, legalmente problematico o sesgado sin filtros. Requiere moderacion adicional si se expone a usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, tasas de alucinacion ni calibracion; el modelo integra un modo de razonamiento (etiquetas think) que puede consumir contexto y latencia si no se controla con `enable_thinking`.
- Tool calling imperfecto: 7 de 8 llamadas correctas en las mediciones; un 12,5 % de fallos exige validacion y reintentos en produccion.
- Idiomas no declarados: no hay lista de idiomas soportados, por lo que la cobertura multilingue es un riesgo a validar antes de usarlo en entornos no angloparlantes.
- Licencia: `qwen-community-1.0` es una licencia "other" de la comunidad de Qwen; sus condiciones de uso comercial no se detallan en la informacion disponible y deben revisarse en el texto oficial antes de cualquier despliegue productivo.
- Sin parametros activos publicados: al no conocerse los parametros activos del MoE, no se pueden calcular costes de inferencia ni requisitos minimos con precision.
- Etiqueta de investigacion: los repositorios con `uncensored` y `research` no suelen estar pensados para uso productivo sin supervision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Modelo base cuantizado: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp requerido: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build de preview para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
