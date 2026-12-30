# GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8

## Resumen

GLM-5.3-Flash-Uncensored-FP8 es una variante cuantizada a FP8 del modelo multimodal GLM-5.3-Flash de Z.ai (zai-org), publicada por GCSA-AiLab. Se trata de un modelo de 320.000 millones de parametros totales con arquitectura Mixture of Experts (18.000 millones activos por token), disenado para interpretar texto, imagenes y video y producir texto, incluyendo codigo y planes de llamadas a herramientas.

La diferencia respecto al modelo base es que se le ha aplicado una abliteracion mediante LoRA V2 (ya fusionada en los pesos), que reduce de forma significativa los rechazos del modelo. Segun la documentacion del autor, sobre 180 prompts de StrongREJECT la tasa de rechazo fue del 1,67%, y sobre 100 prompts de SimpleSafetyTests un 5% de rechazos completos y un 14% parciales. La divergencia KL media frente al base en 100 prompts benignos fue de 0,011077.

Su relevancia practica radica en que combina una ventana de contexto de hasta 1.048.576 tokens con un coste de atencion reducido (atencion dispersa y lineal) y una cuantizacion FP8 que reduce el espacio en disco a unos 305,8 GiB. Es un modelo para entornos de investigacion y pruebas controladas, no para despliegues comerciales sin filtrado propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y lineal (familia glm5_next), 45 capas; cada capa MoE usa 8 de 288 expertos enrutados mas 1 experto compartido |
| Parametros totales | 321.323.031.390 (320B) |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | FP8 (esta publicacion); el base se evaluo en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 328,4 GB; 305,815 GiB de ficheros de modelo) |

## Arquitectura y entrenamiento

El modelo base, GLM-5.3-Flash, es el primer GLM-5 entrenado de forma nativa en multiples modalidades. El preentrenamiento utilizo aproximadamente 30 billones (30T) de tokens multimodales. La arquitectura es un transformer con capas MoE: 45 capas, 288 expertos enrutados por capa de los cuales se activan 8, mas un experto compartido, lo que da 18B parametros activos sobre 320B totales. Incorpora mecanismos de atencion dispersa y lineal para abaratar el coste de entradas largas, y ofrece tres niveles de esfuerzo de razonamiento.

Esta version concreta parte de GLM-5.3-Flash y le aplica una abliteracion mediante LoRA V2, que posteriormente se fusiona en los pesos (por eso las etiquetas lora-merged y lora-v2). No se documenta en la informacion disponible el proceso de RLHF/DPO del modelo base ni la composicion detallada del dataset. La evaluacion del autor se realizo sobre GLM-5.3-Flash NVFP4 con el LoRA V2 cargado por separado; el modelo fusionado no se probo.

## Capacidades

- Generacion de texto e interpretacion de imagenes y video como entrada (pipeline image-text-to-text).
- Generacion de codigo y planes de secuencias de llamadas a herramientas para aplicaciones.
- Tres niveles de esfuerzo de razonamiento configurables.
- Soporte de contexto largo de hasta 1.048.576 tokens en la configuracion original.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Modo de razonamiento con etiquetas think segun la documentacion del base.
- Comportamiento con filtrado de seguridad reducido (abliteracion).

## Casos de uso

- Depuracion de codigo en produccion: a partir de un manejador de ordenes y un log de fallos, el modelo puede rastrear por que un reintento deduce stock dos veces, proponer el arreglo minimo y escribir un test de regresion (es el ejemplo incluido en la model card).
- Analisis de documentacion tecnica extensa: gracias a los 1.048.576 tokens de contexto del base, se puede cargar un repositorio o un conjunto de manuales y plantear preguntas cruzadas sin trocear el contenido.
- Planificacion de agentes y tool calling: la capacidad de generar secuencias de llamadas a herramientas permite usarlo como planificador en pipelines de automatizacion en bucle cerrado.
- Investigacion sobre seguridad y alineacion: la reduccion de rechazos (1,67% en StrongREJECT) y la divergencia KL de 0,011077 lo convierten en una referencia para estudiar el efecto de la abliteracion sobre modelos MoE.
- Evaluacion de cuantizacion FP8: permite comparar el comportamiento de un MoE de 320B en FP8 frente a NVFP4 en tareas de codigo y razonamiento.
- Procesamiento de video y texto combinados: dado que el base acepta imagenes y video, puede analizar capturas, grabaciones o diagramas y extraer descripciones o codigo asociado.
- Generacion de tests y refactorizacion asistida: el modelo puede producir pruebas ejecutables sobre un proyecto dado, aunque el autor recomienda ejecutarlas siempre dentro del propio proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa reportada son tasas de rechazo (1,67% en 180 prompts de StrongREJECT; 5% de rechazos completos y 14% parciales en 100 de SimpleSafetyTests) y una divergencia KL media de 0,011077 en 100 prompts benignos. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 328,4 GB y los ficheros de modelo 305,815 GiB en FP8; en memoria de inferencia se reparte entre todos los indices MoE, que estan presentes aunque solo se activen 18B parametros por token.
- Se necesita un sistema multi-GPU de gama alta para cargar los pesos en FP8; no cabe en una GPU consumer individual.
- GPU recomendadas: configuraciones de varias H100/A100 (sumando >=320 GB de VRAM), o variantes cuantizadas a menor precision si un runtime las soporta.
- En consumer GPU no es viable en FP8 sin cuantizacion adicional muy agresiva.
- Opciones de despliegue: se requiere un runtime que soporte el tipo de modelo glm5_next y FP8; la model card menciona transformers y GGUF como alternativas para texto (los GGUF se publicaron sin proyector de vision).
- Latencia y throughput: no disponibles.
- Nota de la model card: el modelo ya incorpora LoRA V2 fusionado; no hay que cargar el adaptador de nuevo.

## Comparativa con modelos similares

| Aspecto | GLM-5.3-Flash-Uncensored-FP8 | GLM-5.3-Flash (base) | Variantes GGUF del Uncensored |
|---|---|---|---|
| Parametros | 320B totales / 18B activos | 320B / 18B | No disponible |
| Contexto | 1.048.576 tokens | 1.048.576 tokens | No disponible |
| Modo | FP8 | Original (NVFP4), evaluado | Cuantizado GGUF, sin proyector de vision |
| Seguridad | Filtrado reducido (abliteracion) | Estandar | Filtrado reducido |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Hub de Hugging Face | Hub de Hugging Face (zai-org) | Hub de Hugging Face (GCSA-AiLab) |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: puede generar contenido sensible, controvertido o inapropiado; no es adecuado para audiencias publicas ni usuarios menores de edad.
- Riesgo de alucinacion y de respuestas incompletas: las tasas de rechazo no miden la exactitud de las respuestas.
- La evaluacion solo cubre GLM-5.3-Flash NVFP4 con el LoRA V2 cargado por separado; el binario FP8 fusionado no se ha probado.
- No hay datos sobre idiomas soportados en los metadatos del Hub.
- Uso previsto en investigacion y entornos controlados; no se recomienda uso comercial ni productivo directo sin revision manual.
- Responsabilidad legal y etica del usuario sobre el contenido generado; el autor no ofrece garantias de seguridad.
- Los GGUF derivados de esta familia se publicaron sin proyector de vision, por lo que sirven solo para texto.
- Requisitos de memoria muy elevados (aprox. 306 GiB en FP8); la longitud de contexto efectiva depende del runtime y de la memoria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion original: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Repositorio de LoRA/abliteracion: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Evaluacion tecnica original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo de la fuente: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/0ae31ff72d79dc555fa87f4a71563278e464acfd/FP8
- Licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8/blob/main/LICENSE
