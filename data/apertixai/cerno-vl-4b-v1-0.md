# apertixai/cerno-vl-4b-v1.0

## Resumen
Cerno-VL-4B-v1.0 es un modelo vision-lenguaje de tipo "System One" desarrollado por apertixai, disenado especificamente para emitir decisiones tipadas (probabilidades por opcion) en lugar de generar texto. Se trata de un fine-tune de Qwen3.5-4B al que se le ha anadido una cabeza de decision, de modo que recibe imagenes y texto y devuelve, en un unico forward pass, una distribucion de probabilidad sobre un conjunto cerrado de opciones (de 2 a 255) para cada pregunta planteada.

El modelo resuelve un problema concreto: la evaluacion estandarizada y determinista de tareas visuales mediante preguntas de opcion multiple con criterios explicitos, sin la variabilidad y el coste de la generacion autoregresiva. Cada pregunta se responde con una sola pasada, lo que reduce la latencia (164 ms de mediana por peticion en una H200) y elimina el riesgo de respuestas mal formadas. Es relevante porque propone un paradigma alternativo al de los asistentes generativos: el modelo como clasificador de decisiones auditables.

Con 4.539 millones de parametros en bf16, licencia Apache 2.0 y soporte nativo de hasta cuatro imagenes por peticion a resolucion nativa de hasta 1,6 MP, se posiciona como una pieza de infraestructura para pipelines de evaluacion y moderacion, no como un chatbot. Su indice publico en la suite de vision del Decision Index es 73,39.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B) con cabeza de decision tipada |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B y anade una cabeza de decision sobre la representacion del modelo base. La salida no es texto generado, sino un vector de probabilidades por cada opcion de cada pregunta tipada. Cada pregunta consume un unico forward pass, lo que lo convierte en un modelo de "System One": respuesta directa, sin cadena de razonamiento ni decodificacion autoregresiva. El motor de inferencia debe aplicar los ajustes declarados en `decider_config.json`; las pilas de serving genericas y la generacion de texto producen respuestas incorrectas con estos pesos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo acepta hasta cuatro imagenes por peticion a resolucion nativa de hasta 1,6 MP (1.638.400 pixeles), reescalando las mayores manteniendo la relacion de aspecto. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Decision visual de opcion multiple: devuelve una probabilidad por opcion para preguntas con criterios explicitos y entre 2 y 255 alternativas.
- Preguntas si/no como caso particular de eleccion de dos opciones.
- Entrada multimodal: imagenes (hasta cuatro por peticion) mas un estado de texto opcional; una peticion puede no incluir imagenes.
- Sin generacion de texto: la salida es exclusivamente probabilistica, lo que facilita la auditoria y el registro de decisiones.
- Respuesta en un unico forward pass por pregunta, con latencia baja y determinista.
- Tareas cubiertas segun la suite de evaluacion: comprension visual general (CV-Bench), razonamiento visual (BLINK), mundo real (RealWorldQA), graficos cientificos (CharXiv), infografias (InfographicVQA), agentes web (Mind2Web), alineacion imagen-texto (Winoground), extraccion de informacion de documentos (KIE), moderacion de memes (Hateful Memes), razonamiento (R-Bench-M) y MMMU-Pro vision.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generativos.

## Casos de uso
- Moderacion de contenido visual: clasificar memes e imagenes como hateful o no hateful mediante preguntas de dos opciones, aprovechando el 93,8% de precision en KIE y el 72,1% en Hateful Memes de la suite publica; la salida probabilistica permite fijar umbrales auditables.
- Extraccion de informacion de documentos: responder preguntas de opcion multiple sobre campos de recibos y formularios (CORD, FUNSD) con una sola pasada por campo, integrable en pipelines de digitalizacion con validacion por umbral de confianza.
- Evaluacion automatizada de modelos visuales: usar el propio modelo como juez de opcion multiple en suites de benchmark, gracias a su formato de salida determinista y a la latencia de 164 ms por peticion en H200.
- Automatizacion de agentes web: decidir la siguiente accion entre un conjunto cerrado de opciones sobre capturas de pantalla (Mind2Web, 92,5% de precision), encajando en bucles de agente donde la accion se elige por probabilidad maxima.
- Analisis de infografias y graficos: responder preguntas de lectura de datos sobre infografias (InfographicVQA, 95,9%) y graficos cientificos (CharXiv, 78,9%) para tareas de verificacion de hechos visuales.
- Clasificacion de pares imagen-texto: validar si una descripcion corresponde a una imagen (Winoground, 90,0%) en sistemas de control de calidad de catalogos o de generacion de subtitulos.
- Filtrado y triaje en pipelines de datos: descartar o etiquetar imagenes segun criterios multiples antes de pasarlas a modelos generativos mas costosos, reduciendo el coste total del pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor en la suite publica de vision del Decision Index (11 benchmarks, 12.210 peticiones, una pasada por peticion):

| Benchmark | Peso | Peticiones | Precision | Azar | Skill |
|---|---:|---:|---:|---:|---:|
| CV-Bench | 1 | 2.038 | 86,9% | 39,4% | 78,4 |
| BLINK | 1 | 961 | 79,7% | 35,4% | 68,6 |
| RealWorldQA | 1 | 589 | 79,6% | 38,8% | 66,7 |
| CharXiv | 1 | 532 | 78,9% | 25,0% | 71,9 |
| InfographicVQA | 1 | 244 | 95,9% | 25,0% | 94,5 |
| Mind2Web | 1 | 973 | 92,5% | 25,0% | 90,0 |
| Winoground | 1 | 800 | 90,0% | 50,0% | 80,0 |
| KIE (CORD+FUNSD) | 1 | 2.465 | 93,8% | 39,3% | 89,8 |
| Moderation (Hateful Memes) | 1 | 1.213 | 72,1% | 50,0% | 44,3 |
| R-Bench-M | 0,5 | 665 | 55,8% | 16,7% | 46,9 |
| MMMU-Pro vision | 0,25 | 1.730 | 40,2% | 12,8% | 31,4 |

Indice publico de vision: 73,39 (ejecucion completa; imagen mas grande enviada de 1.638.400 pixeles). El indice es la media ponderada de los skills, con R-Bench-M a peso 0,5 y MMMU-Pro vision a 0,25. El autor indica que la puntuacion Full de los tableros (mitad indice publico, mitad tests privados) esta pendiente.

## Requisitos de hardware
- VRAM estimada: en bf16, los 4.539 millones de parametros ocupan aproximadamente 9 GB solo en pesos; con activaciones y cache de imagenes se recomienda al menos 16-24 GB para inferencia comoda.
- GPU recomendadas: H200 (referencia de latencia del autor, 164 ms de mediana por peticion en serie), A100 40/80 GB y H100 para despliegues de produccion.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) en bf16, aunque no se documenta rendimiento en estas.
- Despliegue: requiere el motor de inferencia propio del repositorio `cerno-inference` (rama vl-v1.0) con `decider_config.json`; no es compatible con pilas de serving genericas ni con generacion de texto. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 164 ms de mediana por peticion en una H200 con una peticion a la vez; no se publica throughput agregado ni datos de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Indice publico | Licencia |
|---|---|---|---|---|---|
| Cerno-VL-4B-v1.0 | 4,54 B | imagenes + texto | probabilidades | 73,39 (vision) | Apache 2.0 |
| Cerno-VL-2B-v1.0 | no disponible | imagenes + texto | probabilidades | 66,05 (vision) | no disponible |
| Cerno 4B v1.2 | no disponible | texto | probabilidades | 65,05 (texto 0.3) | no disponible |
| Cerno 31B v1 | no disponible | texto | probabilidades | 71,45 (texto 0.3) | no disponible |

No se dispone de datos publicados de modelos de otros desarrolladores comparables en el mismo paradigma de decision tipada; la comparativa se limita a la propia familia Cerno.

## Limitaciones y advertencias
- No es un modelo generativo: no produce texto, por lo que no sirve para tareas de descripcion libre, dialogo o sintesis.
- Requiere el motor de inferencia especifico; usarlo con pilas genericas o con generacion de texto produce respuestas incorrectas.
- Las preguntas deben ser de opcion multiple con criterios explicitos y entre 2 y 255 opciones; no admite preguntas abiertas.
- Limite de cuatro imagenes por peticion y resolucion nativa de hasta 1,6 MP; las imagenes mayores se reescalan.
- El rendimiento en moderacion (Hateful Memes, 72,1%) y en MMMU-Pro vision (40,2%) es bajo en terminos absolutos, con skills de 44,3 y 31,4 respectivamente.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al no generar texto, el riesgo de alucinacion se traslada a la calibracion de las probabilidades.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; la puntuacion Full de los tableros esta pendiente.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento.
- Sin descargas ni likes en el momento de la consulta; ecosistema y validacion externa practicamente inexistentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Cerno-VL-2B-v1.0: https://huggingface.co/apertixai/cerno-vl-2b-v1.0
- Cerno 31B v1: https://huggingface.co/apertixai/cerno-31b-v1
- Codigo de inferencia: https://github.com/apertixsk/cerno-inference/tree/vl-v1.0
- Dataset Decision Index runs: https://huggingface.co/datasets/apertixai/cerno-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
