# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF es una cuantización comunitaria en formato GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Harsha001. Está específicamente optimizada para ejecutarse en hardware AMD Strix Halo con 128 GB de memoria unificada, mediante los kernels y presets del proyecto ROCmFPX. El modelo conserva la arquitectura MoE del original, mantiene visión y aplica una poda de expertos (se conservan los 312 expertos más útiles de 384 por capa) junto con cuantización de muy bajo bit (1-2 bits en expertos) y una variante "uncensored" obtenida mediante abliteration.

Con 646.558.342.704 parámetros totales según los metadatos del Hub y un repositorio de 446,2 GB, el interés de esta ficha reside en que demuestra que es posible servir un modelo frontera MoE en una única máquina AMD de consumo profesional (Minisforum MS-S1 MAX) a 28-30 tokens por segundo, con picos de 45,8 tok/s en edición de ficheros gracias a decodificación especulativa por n-gramas. Es relevante ahora porque las cuantizaciones sub-2-bit con poda de expertos están acercando los modelos de escala de cientos de miles de millones de parámetros al hardware local sin GPU de datacenter.

No se dispone de información sobre el idioma de entrenamiento del modelo base ni sobre la composición de su dataset en la información proporcionada; los datos de rendimiento publicados se limitan a mediciones de velocidad y a dos comprobaciones de calidad (HumanEval y perplejidad) realizadas por colaboradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidades de visión (detalles de capas y atención no disponibles) |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; las pruebas publicadas incluyen conversaciones de 59.000 tokens y presupuestos de razonamiento de 16.000 tokens |
| Tipos de cuantizacion | GGUF de bajo bit: `ROCMIQ_STRIX_FAST` (Q4, expertos a 1-2 bits) e `IQ1_S_ROCMIQ-E312` (Q5); imatrix |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere ROCmFPX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE de la familia DeepSeek V4.1 con capacidad multimodal de visión. Sobre el modelo base, el autor aplica tres transformaciones: poda de expertos que reduce de 384 a 312 los expertos por capa (con la etiqueta `expert-pruning`), cuantización de muy bajo bit con `imatrix` donde los expertos se comprimen a 1-2 bits mientas otras capas (router en F16, capas Q4_K) mantienen mayor precisión, y abliteration para eliminar la mayor parte de los rechazos. También indica que el vector de visión está incluido.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Las innovaciones técnicas destacables de esta publicación son de inferencia: los kernels ROCmFPX para Strix Halo y una decodificación especulativa por n-gramas (`--spec-type ngram-adapt`) que predice el siguiente token a partir del texto ya presente en la conversación sin necesidad de un modelo drafter. Existen dos publicaciones arXiv referenciadas en los tags (`arxiv:2604.18556` y `arxiv:2605.00649`) cuyo contenido no está disponible en esta ficha.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento extenso (etiquetas think), controlable mediante `reasoning_effort` y `reasoning_budget_tokens`.
- Generación y edición de código; las pruebas citadas incluyen tareas HumanEval y edición de ficheros dentro de conversaciones largas.
- Capacidad de visión incluida en la cuantización.
- Comportamiento mayoritariamente sin rechazos (abliteration), orientado a casos de uso sin filtros de seguridad conversacionales.
- Soporte de decodificación especulativa por n-gramas integrada en ROCmFPX (`LLAMA_GRAPH_SLOTS=1` y `--spec-type ngram-adapt`).
- Capacidades multilingües: no disponible.
- Tool calling y soporte de agentes: no disponible en la documentación proporcionada, aunque el tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo chat completions.

## Casos de uso

- Generación de código y edición de ficheros en local: con el parche de decodificación especulativa por n-gramas alcanza 45,8 tok/s en edición de fichero y 30,3 tok/s en 60 tareas de programación en una misma conversación, lo que lo hace viable como asistente de edición interactivo sobre una única máquina Strix Halo.
- Asistente de razonamiento de larga duración: con presupuesto de pensamiento de 16.000 tokens y `max_tokens` de 40.000 puede resolver tareas complejas en off-line en una máquina de 128 GB, sin coste de API.
- Desarrollo de páginas HTML y prototipos animados en una pasada: la model card documenta un prompt único que genera una página HTML animada completa; útil para prototipado rápido sin depender de cloud.
- Inferencia privada de un modelo de escala frontera en entornos con requisitos de soberanía de datos (sanitario, legal, defensa) sobre hardware AMD Strix Halo, sin enviar peticiones a terceros.
- Evaluación de técnicas de baja cuantización: investigadores que quieran reproducir los presets `ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX` y medir el impacto de la poda de expertos en perplejidad y HumanEval.
- Aplicaciones multimodales ligeras con la componente de visión incluida en el modelo, por ejemplo análisis de capturas o diagramas en un flujo local.
- Trabajos creativos y de escritura sin restricciones de contenido, dado que la abliteration reduce los rechazos; es adecuado para entornos ciber o creativos donde los filtros por defecto resultan limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. Los datos de rendimiento publicados son mediciones de velocidad y controles de calidad realizados por el colaborador blueandhack en un Minisforum MS-S1 MAX con 128 GB (Linux, Vulkan RADV, sin drafter):

| Metrica | Valor |
|---|---|
| Velocidad general (ROCMIQ_STRIX_FAST, prosa) | 28,1 tok/s medido; 28-30 tok/s esperados |
| Velocidad general con dos optimizaciones de shaders en main | 28,6 tok/s en código, 28,7 tok/s en prosa |
| Edición de fichero sin parche | 27,1 tok/s |
| Edición de fichero con parche de especulación por n-gramas | 45,8 tok/s |
| Edición en conversación de 59.000 tokens con parche | 34,8 tok/s |
| 60 tareas de programación en un mismo chat con parche | 30,3 tok/s |
| HumanEval con parche / sin parche | 58/60 / 57/60 |
| Perplejidad con parche / sin parche | 3,056 / 3,055 |
| Velocidad de compilación Q5 (20 dic, kernels antiguos) | 22,9 tok/s |
| Velocidad en respuestas muy largas (>40.000 tokens) | ~25 tok/s de media |

## Requisitos de hardware

- VRAM/unified memory: 93,5 GiB para `ROCMIQ_STRIX_FAST` y 94,9 GiB para `IQ1_S_ROCMIQ-E312`, sin contar la caché de contexto. Entran netamente en una máquina Strix Halo de 128 GB de memoria unificada.
- GPU recomendada: explícitamente diseñado y probado en AMD Strix Halo (Minisforum MS-S1 MAX, 128 GB). Se mencionan resultados en un portátil Strix Halo con ROCmFPX y en Windows o Linux con Vulkan o ROCm.
- No cabe en GPU de consumo convencional (RTX 4090 24 GB, etc.) dado que el propio build ocupa más de 90 GiB.
- Opciones de despliegue: el backend ROCmFPX (basado en llama.cpp), builds desde `main` con `cmake`; el modesto soporte de Vulkan RADV está validado. No hay datos sobre vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 28-30 tok/s en prosa y código; hasta 45,8 tok/s en edición de fichero con decodificación especulativa por n-gramas. El rendimiento depende del driver GPU, kernels, sistema operativo, modo de energía y longitud del prompt.

## Comparativa con modelos similares

No disponible en la información proporcionada para comparar con modelos externos. La comparación interna entre builds es la siguiente:

| Build | Velocidad en Strix Halo | Memoria GPU | Tamano de descarga | Uso recomendado |
|---|---|---|---|---|
| `ROCMIQ_STRIX_FAST` (Q4) | ~28-30 tok/s | 93,5 GiB | 211 GB | velocidad |
| `IQ1_S_ROCMIQ-E312` (Q5) | 22,9 tok/s (medido en kernels antiguos) | 94,9 GiB | 212,2 GB | mayor fidelidad al modelo completo |

| Hito | Fecha | Velocidad |
|---|---|---|
| Primera release | 15 dic 2026 | 18,4 tok/s |
| Q5 | 20 dic 2026 | 22,9 tok/s |
| Strix Fast | 22 dic 2026 | 28,1 tok/s |

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo con modo de pensamiento largo, sin límite puede consumir entre 80.000 y 189.000 tokens de razonamiento (1 a 2 h 21 min). Se recomienda fijar `reasoning_budget_tokens` a 16.000 y `max_tokens` a 40.000.
- La poda a 312 de 384 expertos y la cuantización a 1-2 bits degradan la calidad respecto al modelo base; el autor lo describe como "un poco más cerca del modelo completo" para el build Q5, lo que implica que ninguno es idéntico al original.
- La abliteration elimina la mayoría de rechazos: puede producir contenido dañino o no alineado y no debería exponerse como servicio público sin filtros adicionales.
- Licencia MIT en el repositorio de cuantización; deben comprobarse las condiciones del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) antes de uso comercial, ya que la información disponible no las detalla.
- Idiomas soportados: no disponibles; no se garantiza calidad multilingüe más allá de lo que el modelo base ofrezca.
- Hardware limitado a Strix Halo u otras configuraciones de ~128 GB unificados; no cabe en GPUs de consumo.
- Requiere recompilar ROCmFPX desde `main` (23 de diciembre o posterior) para obtener los kernels y pesos actuales; builds anteriores no tienen soporte.
- Windows y ROCm no han sido medidos con este fichero: el rendimiento ahí es desconocido.
- Puntuaciones HumanEval (58/60) y perplejidad (3,056) provienen de una verificación del colaborador, no de una evaluación oficial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Commit citado de ROCmFPX: https://github.com/HV3002/ROCmFPX/commit/dc91524c2
- Recetas de cuantización: https://github.com/HV3002/ROCmFPX/tree/main/tools/strix-bed/RECIPES.md
- Discusión con mediciones de blueandhack: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Datos de ejecuciones y parche de velocidad: https://huggingface.co/datasets/blueandhack/strix-fast-pelican-runs/tree/main/speed-patch
- Papers referenciados (contenido no disponible): arXiv 2604.18556 y arXiv 2605.00649
