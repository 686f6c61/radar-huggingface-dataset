# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit

## Resumen

GLM-5.3-Flash-Uncensored-MLX-4bit es una derivación no oficial de GLM-5.3-Flash, el primer modelo de la familia GLM-5 de Z.ai entrenado de forma nativa sobre multiples modalidades (texto, imagen y video). El modelo base es un transformer disperso de tipo Mixture-of-Experts con 320.000 millones de parametros totales y 18.000 millones activos por token, distribuidos en 45 capas, y con una ventana de contexto original de hasta 1.048.576 tokens.

Esta version, publicada por GCSA-AiLab el 15 de diciembre de 2026, aplica una cuantizacion a 4 bits en formato MLX para ejecucion en Apple Silicon, fusiona un adaptador LoRA v2 de abliteracion (reduccion experimental de los mecanismos de rechazo) y conserva la licencia MIT del modelo upstream. El repositorio ocupa 172,7 GB y consta de 62 archivos de pesos que deben descargarse conjuntamente.

Su relevancia es triple: permite ejecutar un MoE de 320B en hardware Apple Silicon mediante MLX, documenta mediciones cuantitativas de rechazo (1,67 % en 180 prompts de StrongREJECT) y ofrece un caso practico de investigacion sobre comportamiento de modelos. No obstante, al tratarse de una derivacion no oficial orientada a investigacion, sus resultados no equivalen a los del modelo original ni garantizan ausencia de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion dispersa y atencion lineal; 45 capas; cada capa MoE usa 8 de 288 expertos enrutados mas 1 experto compartido |
| Parametros totales | 320.000.000.000 (320B, datos del modelo base) |
| Parametros activos | 18.000.000.000 (18B por token) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original (sujeta a runtime y memoria) |
| Tipos de cuantizacion | 4 bits (MLX); el repositorio solo incluye la version de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, libreria `mlx`); 62 archivos de pesos, ~160,848 GiB en disco |
| Modalidad | image-text-to-text (texto, imagen y video a texto); la vision puede requerir proyector no incluido |
| Ajuste adicional | Adaptador LoRA v2 de abliteracion ya fusionado; no aplicar de nuevo |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea un transformer MoE de 45 capas en el que cada capa activa 8 de 288 expertos enrutados mas un experto compartido, lo que situa el coste computacional por token en 18B de parametros activos frente a los 320B totales. Para reducir el coste de entradas largas, incorpora mecanismos de atencion dispersa y atencion lineal, lo que permite operar sobre contextos de hasta 1.048.576 tokens. El pretraining se realizo sobre aproximadamente 30 billones de tokens multimodales (texto, imagen y video), segun datos de Z.ai.

Esta derivacion no modifica la arquitectura, sino que cuantiza a 4 bits el modelo para MLX y fusiona un adaptador LoRA v2 de abliteracion sobre una version NVFP4 de prueba. La evaluacion publicada se hizo sobre GLM-5.3-Flash NVFP4 con LoRA V2 cargado por separado; el modelo fusionado no fue evaluado. Las metricas de control son: tasa de rechazo del 1,67 % en 180 prompts de StrongREJECT, un 5 % de rechazos completos y un 14 % de rechazos parciales en 100 prompts de SimpleSafetyTests, y una divergencia KL media en next-token de 0,011077 frente al modelo base sobre 100 prompts benignos. No se documentan cifras de RLHF, DPO ni datos de entrenamiento especificos para la abliteracion mas alla de estos resultados.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline `conversational`).
- Procesamiento de entradas multimodales: imagen y video a texto, segun la configuracion del modelo base; los archivos de esta version pueden carecer de proyector de vision separado, por lo que la vision no esta garantizada en la practica.
- Razonamiento con tres niveles de esfuerzo de razonamiento disponibles en el modelo original.
- Planificacion de secuencias de llamadas a herramientas (tool calling) para aplicaciones, segun la descripcion del modelo base.
- Generacion de codigo, incluyendo trazas de depuracion y escritura de tests reproductores, como ilustra el ejemplo de la model card.
- Contexto extenso de hasta 1.048.576 tokens en la configuracion original, util para documentos largos aunque dependiente de memoria y runtime.
- Reduccion experimental de rechazos en contenido sensible (abliteration), orientada a estudios de comportamiento del modelo.

## Casos de uso

- Investigacion sobre comportamiento de modelos: medir como cambia la tasa de rechazo y la divergencia KL al fusionar un LoRA de abliteracion frente al modelo base, usando los datos publicados como referencia reproducible.
- Depuracion asistida de codigo: el ejemplo de la model card pide trazar una doble deduccion de stock en un manejador de pedidos y escribir un test reproductor; el modelo genera el analisis y el test, que se ejecutarian en el CI del proyecto.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, procesar repositorios completos o expedientes largos en una sola pasada, siempre que la memoria disponible lo permita.
- Prototipado en Apple Silicon: desplegar un MoE de 320B en equipos con chip de Apple mediante MLX, sin GPU dedicada, para demos y pruebas locales.
- Evaluacion de seguridad y red teaming: generar respuestas sin filtrado para auditar la robustez de sistemas de moderacion y documentar casos limite, revisando siempre el contenido producido.
- Investigacion de multimodalidad: estudiar la interpretacion de imagenes o video cuando el proyector de vision se obtenga del modelo base y el runtime lo soporte.
- Generacion de planes de llamadas a herramientas: diseñar flujos de agentes que consulten APIs internas, validando las herramientas ejecutadas antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de rechazo y divergencia KL, recogidas a continuacion:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de rechazo (StrongREJECT) | 1,67 % | 180 prompts; modelo NVFP4 con LoRA V2 separado |
| Rechazos completos (SimpleSafetyTests) | 5 % | 100 prompts; mismo setup |
| Rechazos parciales (SimpleSafetyTests) | 14 % | 100 prompts; mismo setup |
| Divergencia KL media (next-token) | 0,011077 | 100 prompts benignos, frente al modelo base |

Estos valores aplican solo al setup evaluado y no al modelo fusionado en 4 bits; la tasa de rechazo no mide exactitud ni completitud de las respuestas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra verificada. El repositorio ocupa 172,7 GB en disco (~160,848 GiB en 62 archivos de pesos) y el consumo de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se indican GPU concretas; al usar MLX, el destino natural son equipos Apple Silicon. No se documentan requisitos para A100, H100 o RTX 4090.
- Uso en GPU consumer: no disponible; no hay informacion sobre encaje en RTX 4090 u otras tarjetas de gama domestic.
- Opciones de despliegue: MLX (`library_name: mlx`) con carga de la carpeta que contiene `config.json`. La descarga se realiza con `hf download` y admite `--dry-run` para previsualizar archivos. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el texto de la model card alude a archivos GGUF, pero el repositorio contiene una version MLX de 4 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX-4bit (esta version) | 320B totales / 18B activos | Hasta 1.048.576 tokens (original) | Sin benchmarks de tareas; rechazos 1,67 % en StrongREJECT | MIT (upstream) | Hugging Face, 62 archivos, MLX 4 bits |
| zai-org/GLM-5.3-Flash (base oficial) | 320B totales / 18B activos | Hasta 1.048.576 tokens | No disponible en la informacion | MIT | Hugging Face, release oficial de Z.ai |
| GLM-5.3-Flash-Abliterated-LoRA (GCSA-AiLab, adaptador) | Adaptador LoRA | No disponible | Tablas de evaluacion propias | No disponible | Hugging Face |
| GLM-5.3-Flash-Uncensored-MLX-Archive (GCSA-AiLab) | 320B totales / 18B activos (base) | Hasta 1.048.576 tokens (base) | No disponible | No disponible | Hugging Face, archivo fuente |

El resto de alternativas de la misma categoria (otras derivaciones o modelos comparables) no se documenta en la informacion disponible. No se han encontrado benchmarks que permitan comparar capacidades con otros modelos.

## Limitaciones y advertencias

- Derivacion no oficial: GCSA-AiLab no es el proveedor del modelo base ni cuenta con su respaldo.
- Filtrado de seguridad reducido: la abliteracion puede generar contenido sensible, controvertido o inapropiado; los usuarios deben revisar rigurosamente las salidas.
- Inadecuado para contextos publicos, menores o aplicaciones con requisitos altos de seguridad.
- Sin benchmarks de tareas: no hay evidencia de que la reduccion de rechazos no afecte a la precision o a otras capacidades.
- Evaluacion incompleta: las metricas publicadas corresponden a un setup distinto (NVFP4 con LoRA separado), no al modelo fusionado en 4 bits.
- Vision no garantizada: la model card advierte que estos archivos pueden no incluir proyector de vision; para texto conviene usarlos como modelo textual.
- Idiomas no disponibles en la ficha; el contexto practico depende de la memoria y del runtime, no solo del limite teorico de 1.048.576 tokens.
- Responsabilidad legal: el uso debe cumplir la licencia MIT del upstream (conservar avisos de copyright y atribucion al redistribuir) y la legislacion aplicable.
- Riesgo de alucinacion: probable en generacion de codigo y analisis; las pruebas generadas deben ejecutarse en el proyecto.
- No aplicar el adaptador LoRA de nuevo: el modelo fusionado ya lo incorpora.
- Uso recomendado: investigacion, evaluacion autorizada y experimentos de despliegue compatible; no uso ilegal ni dañino.

## Enlaces

- Repositorio: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit
- Licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit/blob/main/docs/pt.md
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Tablas de evaluacion del adaptador: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366/README.md
- Archivos fuente (commit 7ef9d9a9): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366
