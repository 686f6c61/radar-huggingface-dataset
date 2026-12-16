# heabsy/Hy4-flash-Uncensored

## Resumen

Hy4-flash-Uncensored es una variante "abliterated" (sin censura) del modelo Hy4-flash de Tencent, publicada por el usuario heabsy en Hugging Face. Se trata de un modelo de tipo Mixture of Experts (MoE) con arquitectura `hy_v4_flash`, orientado a generacion de texto y a tareas de imagen-texto-a-texto, con soporte declarado de razonamiento, tool calling y contexto largo. El modelo base es `tencent/Hy4-flash`, del que hereda la arquitectura y los pesos, y sobre el que se ha aplicado un proceso de abliteration para eliminar las capas de rechazo.

Con 220.251.201.958 parametros totales en metadatos del Hub y un tamano de repositorio de 440,5 GB, es un modelo de gran escala que requiere infraestructura de inferencia dedicada. Su relevancia actual radica en que ofrece una alternativa sin restricciones de contenido sobre un modelo MoE multilingue (ingles y chino) con capacidades de razonamiento y tool calling, si bien su licencia personalizada, su acceso restringido y la ausencia de benchmarks publicados limitan su evaluacion objetiva.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos del Hub; los datos no proporcionados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hy_v4_flash` (MoE, segun tags del Hub) |
| Parametros totales | 220.251.201.958 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tag indica "long-context", sin cifra) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | heabsy-model-license (licencia personalizada, tag `license:other`) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | tencent/Hy4-flash |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 440,5 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `hy_v4_flash`, correspondiente a la familia Hy4-flash de Tencent, y los tags del Hub la clasifican como MoE (Mixture of Experts). El modelo es multimodal en el sentido de que su pipeline es `image-text-to-text`, lo que implica soporte de entrada de imagen junto con texto. No se dispone de informacion sobre el numero de expertos, la dimension de las capas, el mecanismo de atencion ni la longitud de contexto efectiva.

En cuanto al entrenamiento, el modelo es un fine-tune del base `tencent/Hy4-flash` (tags `base_model:finetune:tencent/Hy4-flash`). La unica modificacion declarada es el proceso de abliteration, que consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos contenidos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineacion posteriores. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue declarado.
- Razonamiento (tag `reasoning`), presumiblemente con modo de pensamiento, aunque la model card no detalla el mecanismo.
- Tool calling / function calling (tag `tool-calling`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que permite tareas de vision-lenguaje.
- Contexto largo (tag `long-context`), sin cifra concreta publicada.
- Comportamiento "uncensored" / "abliterated": el modelo no aplica las capas de rechazo del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque el soporte de tool calling y razonamiento las hace plausibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino gracias a su soporte multilingue y a la ventana de contexto largo declarada, aunque la ausencia de cifra de contexto impide dimensionar el limite real.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines que invocan funciones externas (ejecucion de tests, consultas a APIs) dentro de flujos de CI/CD.
- Analisis de imagenes con descripcion textual: al ser un modelo `image-text-to-text`, puede usarse para extraer informacion de capturas, diagramas o documentos escaneados y devolver texto estructurado.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el efecto de eliminar las capas de rechazo en el comportamiento del modelo, comparando respuestas frente al base `tencent/Hy4-flash`.
- Asistentes de razonamiento con acceso a herramientas: el tag `reasoning` junto con `tool-calling` permite construir agentes que planifican y ejecutan llamadas a funciones en tareas de varios pasos.
- Generacion de contenido sin restricciones editoriales: para casos donde el filtrado del modelo base resulta demasiado conservador (ficcion, guiones, contenido creativo), el modelo ofrece respuestas sin rechazo, con la advertencia de que esto tambien elimina salvaguardas de seguridad.
- Procesamiento de documentacion tecnica bilingue: la combinacion de contexto largo y soporte en/zh lo hace adecuado para resumir o extraer informacion de manuales y contratos en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 220.251.201.958 parametros totales y pesos en safetensors (repositorio de 440,5 GB), la inferencia en precision completa (bf16) requiere del orden de 440 GB de VRAM, lo que exige multiples GPU. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo, se necesitarian nodos multi-GPU (por ejemplo, varias A100 80 GB o H100 80 GB) para inferencia en bf16; no cabe en una GPU consumer individual.
- Cabe en consumer GPU: no, salvo mediante cuantizaciones agresivas no publicadas en el repositorio.
- Opciones de despliegue: la libreria declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored (heabsy) | 220,25 B (MoE) | no disponible (tag long-context) | heabsy-model-license | gated | Fine-tune abliterated de tencent/Hy4-flash |
| tencent/Hy4-flash (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Modelo base del que deriva esta variante |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo, lo que implica ausencia de salvaguardas frente a contenido danino, ilegal o sensible; no es apto para despliegues orientados al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo; el proceso de abliteration puede degradar la coherencia en tareas de razonamiento.
- Limitaciones de idioma: solo se declaran ingles y chino (mas "multilingual" generico); el rendimiento en castellano no esta documentado.
- Restricciones de licencia: la licencia `heabsy-model-license` es personalizada; no se detallan en la informacion disponible los terminos de uso comercial, por lo que debe revisarse antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una dependencia para la distribucion y el uso.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide validar el rendimiento frente al modelo base.
- Modelo de gran tamano (220 B parametros, 440,5 GB de repositorio): el coste de inferencia y almacenamiento es elevado y no hay cuantizaciones oficiales documentadas.
- No se documenta la longitud de contexto efectiva ni el numero de parametros activos, datos criticos para planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Hy4-flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
