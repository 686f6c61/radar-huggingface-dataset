# geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq es un artefacto de despliegue derivado de un modelo base de robótica de NVIDIA (GR00T N1.7, 3.000 millones de parámetros) especializado en una tarea concreta de manipulación: presionar el botón de un asiento (seat button press) en el entorno denominado brils-gcr5. El modelo base ha sido ajustado por el usuario geonmin-kim y posteriormente compilado en formato MXQ para el acelerador NPU Mobilint MLA100 (plataforma ARIES, target `aries-rb`), usando el compilador qbcompiler 1.4.1 sobre una RTX 3090.

El repositorio no contiene pesos genéricos para inferencia en GPU, sino un conjunto de cuatro bloques compilados para NPU (vision, language, encode y denoise_step) junto con un bundle de calibración y verificación. Su relevancia es práctica: documenta un flujo completo de compilación y verificación de un modelo de visión-lenguaje-acción (VLA) de 3B en hardware no NVIDIA, con métricas concretas de fidelidad (coseno de acción mínimo de 0,979 frente a la política original en bf16) y de latencia (919,8 ms de media para `get_action` con batch 1 en un solo núcleo del MLA100).

La información disponible procede íntegramente de la model card del autor; no se han publicado datos sobre el entrenamiento del modelo base ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) de tipo GR00T: bloques separados de visión, lenguaje, encoder y paso de denoising (difusión de acciones) |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en las pruebas de verificación se citan entradas de 194 y 195 tokens) |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint), compilado con qbcompiler 1.4.1; se mencionan informes de error de cuantización y ficheros JSON de bits/opciones en el repo |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiqueta `other`, con enlace al acuerdo de NVIDIA en la model card) |
| Formato de pesos | MXQ (4 ficheros: vision, language, encode, denoise_step) más un bundle tar con artefactos de calibración y logs |

Detalles de los bloques compilados:

| Bloque | Fichero | Tamano | SHA-256 (prefijo) | Rotacion |
|---|---|---|---|---|
| vision | GR00T-N1.7-3B-..._vision.mxq | 418 MB | 82afec8db2d1 | - |
| language | GR00T-N1.7-3B-..._language.mxq | 820 MB | d4808eb5f34c | si |
| encode | GR00T-N1.7-3B-..._encode.mxq | 205 MB | da0af4f482b6 | - |
| denoise_step | GR00T-N1.7-3B-..._denoise_step.mxq | 1.222 MB | 7fb537959213 | - |

Tamaño total del repositorio: 22,2 GB.

## Arquitectura y entrenamiento

La arquitectura del modelo base no se describe en detalle en la información proporcionada, pero la estructura de artefactos compilados confirma que se trata de un modelo de robótica de estilo GR00T N1.7 que descompone la inferencia en cuatro bloques: un codificador visual que procesa dos cámaras (top y wrist, según el desglose de latencia), un bloque de lenguaje con rotación de pesos, un bloque encode y un bloque `denoise_step` que ejecuta cuatro pasos de difusión para producir el chunk de acciones de tamaño 16×6.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base ni del ajuste fine-tuning, ni sobre si se utilizaron técnicas de RLHF/DPO. Lo que sí se documenta es la fase de compilación: con una RTX 3090 (24 GiB) se compilaron los cuatro bloques con picos de VRAM de 10.395 MiB (encode), 10.717 MiB (language), 18.843 MiB (denoise_step) y 23.825 MiB (vision), con tiempos de compilación de 3m45s, 16m20s, 54m17s y 20m08s respectivamente. La verificación en hardware MLA100 (driver Aries 1.14, qbruntime v1.3.2, un solo núcleo) dio todos los bloques marcados como `verified: true`, con cosenos mínimos de 0,98994 (vision), 0,99996 (language), 0,99952 (encode) y 0,99976 (denoise_step).

## Capacidades

- Inferencia de política robótica: genera chunks de acción de 16×6 a partir de observaciones de cámara y estado, mediante un bucle de denoising de 4 pasos.
- Procesamiento multimodal con dos flujos de cámara (top y wrist).
- Gestión de instrucciones en lenguaje para condicionar la acción (bloque de lenguaje).
- Ejecución sobre NPU Mobilint MLA100 con runtime qbruntime y driver Aries.
- Tarea especializada: pulsación de botón de asiento en el entorno brils-gcr5 (fine-tuning de usuario sobre GR00T N1.7-3B).
- Utilidades de verificación: scripts de verificación por bloque, comparación de acciones CPU frente a NPU y medición de latencia.
- Tool calling, agentes, razonamiento multi-paso, capacidades multilingües y modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de despliegue en NPU para robótica: el paquete permite reproducir una comparación cuantitativa (coseno por bloque y coseno de acción) de la política compilada en MLA100 frente a la política original en CPU bf16, con umbral documentado de coseno >= 0,9.
- Pulsación de botones en entornos de simulación o banco de pruebas: el modelo está ajustado específicamente a la tarea "seat button press" del entorno brils-gcr5; permite validar si la política ejecuta la acción completa antes de llevarla a un robot físico.
- Integración en un pipeline de compilación de modelos VLA para hardware no NVIDIA: el repositorio sirve como referencia de solución (compilación GPU con qbcompiler 1.4.1, rotación de pesos del bloque de lenguaje, generación de manifiestos verificados).
- Control de brazos robóticos a frecuencia moderada: con 919,8 ms por `get_action` (p50 de 919,0 ms, p90 de 920,8 ms en batch 1), es utilizable en tareas de manipulación que no requieran control reactivo por debajo de 1 Hz.
- Prototipado de agentes manipulativos en laboratorio: la descomposición de latencias (visión 301,9 ms, lenguaje 199,6 ms, encode 48,9 ms, denoise 259,8 ms, CPU host 109,5 ms) permite identificar el cuello de botella al escalar la frecuencia de control.
- Reproducción de resultados y auditoría de cuantización: los informes de error de cuantización, ficheros de bits/opciones y logs de calibración permiten auditar cuánto degrada la cuantización MXQ respecto al modelo en bf16.
- Pruebas de conformidad de manifiestos: el repositorio advierte que el manifiesto dentro del tar no es el verificado; permite practicar el flujo de sustitución del manifiesto o ejecución de `part2_verify_brils.sh` antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de fidelidad y latencia en la plataforma MLA100.

Verificación por bloque (entradas reales de calibración frente a salidas de referencia de la Parte 1, umbral coseno >= 0,9):

| Bloque | Verificado | Coseno minimo | Formas de entrada probadas |
|---|---|---|---|
| vision | si | 0,98994 | 1 |
| language | si | 0,99996 | 2 (194 y 195 tokens) |
| encode | si | 0,99952 | 2 |
| denoise_step | si | 0,99976 | 2 |

Comparación de acciones (10 observaciones de calibración, misma semilla, política CPU bf16 frente a NPU; chunk 16×6):

| Bloques en NPU | Coseno minimo | Coseno mediano |
|---|---|---|
| los cuatro | 0,97904 | 0,99954 |
| solo vision | 0,97468 | 0,99976 |
| solo language | 0,99970 | 0,99997 |
| solo encode | 0,99993 | 0,99998 |
| solo denoise_step | 0,99961 | 0,99971 |

La peor muestra (coseno 0,979, los cuatro bloques) tiene una diferencia absoluta media de 0,031 rad y máxima de 0,096 rad, atribuida principalmente al bloque de visión. Las otras 9 muestras están en coseno >= 0,992.

Latencia (`get_action`, batch 1, 30 ejecuciones tras 3 de calentamiento):

| Elemento | ms |
|---|---|
| `get_action` media / p50 / p90 | 919,8 / 919,0 / 920,8 |
| vision (2 llamadas: top, wrist) | 301,9 |
| language | 199,6 |
| encode | 48,9 |
| denoise_step (4 pasos) | 259,8 |
| CPU host (resto) | 109,5 |

## Requisitos de hardware

- Inferencia: requiere un acelerador Mobilint MLA100 (plataforma ARIES, driver Aries 1.14, qbruntime v1.3.2). Los resultados reportados son con un solo núcleo.
- Host de pruebas: Intel i7-9700F (8 hilos) con PyTorch en CPU para el resto del pipeline.
- Compilación (no inferencia): los cuatro bloques se compilaron en una RTX 3090 con pico máximo de VRAM de 23.825 MiB (bloque vision), cerca del límite de 24 GiB de la tarjeta.
- No es un paquete de pesos GGUF o safetensors: no hay ruta documentada de despliegue en consumer GPU para inferencia.
- Opciones de despliegue: runtime Mobility `qbruntime` sobre MLA100, más los scripts del repositorio `xpu-vla-for-mla100` (`check_npu.sh`, `setup_env.sh npu`, `part2_unpack.sh`, `setup_brils_model.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh`, `part2_latency.sh`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en NPU: 919,8 ms de media por llamada `get_action` en batch 1. No se proporciona throughput para batches mayores.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. La única referencia explícita es el modelo base del que deriva este paquete:

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 | 3B | no disponible | no disponible (base para compilación) | no disponible | NVIDIA Open Model License |
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq | 3B | no disponible | MXQ (4 bloques) | Mobilint MLA100 | NVIDIA Open Model License |

No hay datos de rendimiento del modelo base en la información disponible para establecer una comparación cuantitativa más allá de los cosenos de fidelidad ya indicados.

## Limitaciones y advertencias

- Uso muy restringido: es un artefacto compilado para un entorno y una tarea concretos (brils-gcr5, pulsación de botón de asiento) y un hardware específico (MLA100 ARIES); no sustituye al modelo base para otras tareas.
- El manifiesto dentro de `gr00t_part1_artifacts_brils_gcr5.tar` es el de la Parte 1 (no verificado). Tras descomprimir hay que copiar los manifest de `mxq_brils_gcr5/` por encima o ejecutar `part2_verify_brils.sh`.
- Los scripts de la guía original están parametrizados para el embodiment LIBERO; hay que usar los scripts `*_brils.sh`, que añaden `--embodiment-tag` y `--prefix`.
- `source scripts/brils_env.sh` debe ejecutarse en cada nueva shell antes de los pasos.
- Fidelidad no perfecta: el peor caso de acción alcanza un coseno de 0,979 con diferencias de hasta 0,096 rad, de modo que el control físico directo sin margen de seguridad no está recomendado.
- El repositorio pesa 22,2 GB, muy por encima de los 2,58 GB de los cuatro MXQ descomprimidos (2.664,9 MB), debido al bundle de calibración y logs.
- Riesgo de alucinación en el bloque de lenguaje y sesgos del modelo base: no documentados en la información disponible.
- Licencia NVIDIA Open Model License (etiqueta `other`): las condiciones de uso comercial, redistribución y avisos legales deben revisarse en el acuerdo oficial; la model card no las detalla.
- El autor no documenta soporte de idiomas; todo el despliegue de la tarea está orientado a instrucciones y observaciones del entorno concreto.
- Comunidad muy pequeña: 18 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5-mla100-mxq
- Modelo base: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Referencia al repositorio de despliegue mencionado en la model card: `nota-github/xpu-vla-for-mla100` (Part 1 y Part 2; no se proporciona URL directa en la información disponible)
