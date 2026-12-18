# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit es una cuantizacion en 8 bits (group_size=64, 32,79 GB) del modelo hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored, publicada por el usuario hletrd y destinada a su ejecucion con la libreria mlx-lm de Apple en hardware Apple Silicon. El modelo subyacente es una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo Kanana 2 30B-A3B Instruct, de arquitectura MoE basada en deepseek_v3, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura del identificador. Soporta coreano e ingles como idiomas declarados.

La relevancia de esta ficha radica en que ofrece una cuantizacion lista para usar en Mac con un compromiso medido de fidelidad respecto al BF16 abliterado original: la model card reporta una divergencia KL media de 0,008649 sobre WikiText-2, Chat y Held-out, con una tasa de acierto de 7/7 en la evaluacion de respuestas. Es un artefacto de nicho (61 descargas, 0 likes) orientado a desarrolladores que quieren inferencia local en Apple Silicon de un modelo MoE grande con contexto y capacidades conversacionales, asumiendo las implicaciones legales y eticas de una variante uncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en deepseek_v3 (transformer con mezcla de expertos) |
| Parametros totales | 30B (segun nomenclatura del ID; no verificado) |
| Parametros activos | 3B (segun nomenclatura del ID; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group_size=64); la model card menciona tambien builds 6-bit y 4-bit del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-license-agreement (licencia "other") |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm |
| Tamano del repo | 32,8 GB |
| Modelo base | hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Kanana 2 30B-A3B Instruct, etiquetada como deepseek_v3 y moe en los metadatos de Hugging Face. Se trata, por tanto, de un transformer con mezcla de expertos en el que solo una fraccion de los parametros se activa por token (la nomenclatura 30B-A3B sugiere 30.000 millones totales y 3.000 millones activos). La variante "abliterated" o "uncensored" implica que el autor del modelo base aplico tecnicas de ablacion de direcciones de rechazo para reducir la tendencia del modelo a negarse a responder peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion se realizo con MLX en 8 bits con group_size=64, generando un artefacto de 32,79 GB. La model card reporta evaluaciones de fidelidad frente al BF16 abliterado en tres conjuntos (WikiText-2 80x512, Chat 33x512 y Held-out 39x512), con divergencia KL y tasa de coincidencia top-1, lo que permite comparar directamente la perdida de calidad frente a builds de 6 y 4 bits del mismo autor. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones (variante instruct del modelo Kanana 2).
- Capacidad de mantener conversaciones multi-turno (pipeline text-generation, tag conversational).
- Comportamiento "uncensored": el modelo ha sido abliterated para reducir rechazos, lo que amplia el rango de respuestas pero elimina salvaguardas.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito (thinking mode).
- No se documenta capacidad de generacion de codigo ni matematicas mas alla de lo implicito en un modelo instruct generalista.

## Casos de uso

- Inferencia local en Apple Silicon: el artefacto esta empaquetado en formato MLX 8-bit para mlx-lm, por lo que se ejecuta directamente en Macs con chip Apple (M1/M2/M3/M4) sin necesidad de GPU NVIDIA, usando el comando `mlx_lm.generate`.
- Prototipado de asistentes conversacionales en coreano: el modelo declara soporte de coreano e ingles, lo que lo hace adecuado para pruebas de chat en esos idiomas antes de pasar a un despliegue en servidor.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, puede usarse en estudios comparativos sobre el efecto de la ablacion de rechazos en la calidad y la seguridad de las respuestas, comparando con el modelo Kanana 2 original.
- Evaluacion de cuantizacion: la model card incluye metricas KL frente a BF16 en tres conjuntos, por lo que sirve como caso de estudio para medir el impacto de la cuantizacion 8-bit en un MoE de 30B.
- Generacion de texto creativo sin filtros: para usuarios que necesitan respuestas sin rechazos en tareas de escritura o roleplay, con la advertencia legal correspondiente.
- Benchmarking de rendimiento en MLX: util para medir throughput y latencia de un MoE de 30B cuantizado en 8 bits sobre memoria unificada de Apple Silicon.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al BF16 abliterado (no benchmarks de capacidad como MMLU o HumanEval):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 32,79 GB | 0,009611 (95,43%) | 0,006358 (96,56%) | 0,009979 (96,44%) | 0,008649 | 7/7 |
| MLX 6-bit | 25,69 GB | 0,011428 (95,07%) | 0,007866 (96,09%) | 0,013247 (95,83%) | 0,010847 | 7/7 |
| MLX 4-bit | 18,59 GB | 0,040426 (91,43%) | 0,029090 (93,19%) | 0,062307 (91,88%) | 0,043941 | 7/7 |

Medido en mlx-lm 0.32.2. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el artefacto pesa 32,79 GB, por lo que requiere al menos 33 GB de memoria unificada disponible para cargar los pesos, mas margen para la cache KV y el contexto.
- GPU recomendadas: hardware Apple Silicon con al menos 36 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M2/M3/M4 Max o Ultra). No es ejecutable en GPUs NVIDIA con el runtime MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA consumer con menos de 33 GB de VRAM; en Apple Silicon, solo en configuraciones de 36 GB o superiores.
- Opciones de despliegue: mlx-lm (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit | 30B (3B activos, segun ID) | no disponible | kanana-license-agreement | MLX, safetensors | Cuantizacion 8-bit para Apple Silicon |
| hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored (base) | 30B (3B activos, segun ID) | no disponible | kanana-license-agreement | Safetensors BF16 | Modelo base abliterated sin cuantizar |
| Kanana 2 30B-A3B Instruct (original) | 30B (3B activos, segun ID) | no disponible | kanana-license-agreement | no disponible en esta busqueda | Version alineada sin ablacion |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Variante "uncensored"/"abliterated": se han eliminado los mecanismos de rechazo, lo que implica riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Licencia kanana-license-agreement: es una licencia "other" con terminos propios; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- El recuento de parametros (30B/3B) proviene del identificador y no esta verificado; no debe inferirse VRAM a partir de el.
- Repositorio con muy poca traccion (61 descargas, 0 likes) y sin validacion de la comunidad.
- Dependencia exclusiva de MLX: no es portable a otros runtimes sin reconversion.
- El modelo base es una modificacion no oficial de Kanana 2; no hay garantia de que el autor original respalde la variante abliterated.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/NOTICE
