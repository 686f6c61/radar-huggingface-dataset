# Doffe/DawDun-4B-v1.2

## Resumen

DawDun-4B-v1.2 es un modelo de decisión multimodal desarrollado por el autor Doffe, construido sobre una arquitectura Qwen3.5 y publicado bajo licencia Apache-2.0. A diferencia de un modelo generativo convencional, no produce texto de razonamiento ni respuestas redactadas: incorpora una cabeza de clasificación lineal independiente de 255 clases que devuelve, en un único forward pass, una respuesta tipada y una probabilidad para cada candidato proporcionado por el usuario.

El modelo resuelve el problema de la extracción de decisiones estructuradas a partir de contexto textual e imágenes, evitando la generación autoregresiva y sus riesgos asociados (alucinación de formato, latencia variable, coste de decodificación). Soporta tres tipos de pregunta: `choice` (2 a 255 candidatos), `noul` (probabilidad de que una afirmación sea verdadera) y `score` (2 a 10 niveles ordenados).

Con 4.539.265.536 parámetros totales en BF16 y un repositorio de 9,1 GB, el modelo se posiciona en la gama de 4B con capacidades multimodales. Su relevancia actual radica en el enfoque de "decisiones tipadas" como alternativa a los pipelines de prompting estructurado, con ventanas de contexto de hasta 65.536 tokens en texto y 10.000 tokens expandidos cuando se incluyen imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5, con capas de atencion completa bidireccional y capas recurrentes con compuerta (causales); cabeza de clasificacion lineal de 255 clases |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en texto; 10.000 tokens expandidos con imagenes; maximo 4 imagenes por peticion, cada una de hasta 1.638.400 pixeles |
| Tipos de cuantizacion | no disponible (evaluado en BF16; el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16): `model.safetensors` (723 tensores) y `readout.safetensors` (clasificador de forma `[255, 2560]`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone multimodal Qwen3.5 en BF16 con 723 tensores, al que se añade una cabeza de clasificacion lineal independiente de 255 clases. La arquitectura combina capas de atencion completa que operan de forma bidireccional con capas recurrentes con compuerta que permanecen causales, un esquema hibrido que permite procesar el contexto completo de la peticion sin depender de un cache KV (el autor indica explicitamente que no se usa cache KV). El clasificador lee un unico token terminal de entrada, `<|fim_suffix|>`, situado tras un prefijo de asistente vacio con etiquetas think, y emite directamente la distribucion sobre las 255 clases.

Cada pregunta de una peticion se renderiza de forma independiente y se agrupa en la dimension de batch, con temperatura fija de 1.0 para todas las tareas y sin truncamiento ni filtrado de opciones. El procesamiento de imagenes aplica conversion a RGB y una rejilla de parches con interpolacion bicubica. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor solo menciona que se usaron subconjuntos publicos de benchmarks para monitorizacion de desarrollo y seleccion del modelo.

## Capacidades

- Decision tipada sobre candidatos: devuelve respuesta y probabilidad para cada opcion en un solo forward pass, sin generar texto de razonamiento.
- Preguntas de tipo `choice` con entre 2 y 255 candidatos.
- Preguntas de tipo `noul`: probabilidad de que una afirmacion sea verdadera.
- Preguntas de tipo `score` con entre 2 y 10 niveles ordenados.
- Entrada multimodal: texto e imagenes combinados, con marcadores `<image>` intercalados en el estado y hasta 4 imagenes por peticion.
- Contexto textual largo de hasta 65.536 tokens.
- Procesamiento por lotes: multiples preguntas renderizadas de forma independiente y agrupadas en batch.
- Adaptador opcional Decision Index (`engine:D3Engine`) previa instalacion del kit de evaluacion oficial.
- No soporta generacion de texto libre ni razonamiento explicito: la salida es exclusivamente la decision tipada y sus probabilidades.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo recibe el texto del ticket como `state` y un conjunto de categorias como candidatos `choice`, devolviendo la categoria asignada con su probabilidad para priorizar revision humana en casos de baja confianza.
- Moderacion de contenido con niveles ordenados: mediante preguntas `score` de 2 a 10 niveles se puede graduar la severidad de un texto o imagen y actuar con umbrales configurables en lugar de depender de un juicio binario.
- Verificacion de hechos acotada: con preguntas `noul` el modelo estima la probabilidad de que una afirmacion concreta sea verdadera dado un contexto, util para pipelines de control de calidad documental.
- Analisis de imagenes con decision estructurada: inspeccion de capturas, fotografias de producto o documentos escaneados para decidir entre opciones predefinidas (por ejemplo, tipo de defecto o categoria visual) con hasta 4 imagenes por peticion.
- Enrutamiento de consultas en un sistema RAG: dado el contexto recuperado y la consulta, decidir entre rutas de procesamiento predefinidas (busqueda adicional, respuesta directa, escalado a humano) con probabilidad asociada.
- Extraccion de atributos en formularios: dado un texto libre y un conjunto de valores posibles por campo, obtener la asignacion mas probable por campo en una sola pasada, sin necesidad de parsear salidas generadas.
- Evaluacion automatizada de respuestas: uso de `score` para puntuar la calidad de una respuesta generada frente a una rubrica ordenada, aprovechando el contexto largo para incluir la rubrica completa.

## Benchmarks y rendimiento

El autor publica resultados agregados del Decision Index 0.4.1 (suite publica, edicion 0.3), no desglosados por benchmark individual:

| Panel | Cobertura | Indice |
|---|---|---:|
| Texto publico | 37 benchmarks contabilizados | 71,71 |
| Vision publica completa | 12.210 peticiones / 11 benchmarks | 78,379681 |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que las puntuaciones privadas completas y las mediciones de latencia del mantenedor las determina el equipo del leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.539.265.536 parametros en BF16 los pesos ocupan aproximadamente 9,1 GB, a los que hay que sumar activaciones y memoria del procesador multimodal.
- GPU validadas por el autor: NVIDIA H800 con Python 3.12, PyTorch 2.6.0+cu124, Transformers 5.13.1, flash-linear-attention 0.3.2 y causal-conv1d 1.5.0.post8.
- El autor advierte que otras GPU no han sido medidas para esta release; requiere una build de PyTorch/CUDA compatible y, si se compila desde fuente, un toolkit CUDA con `nvcc` coincidente.
- Cabe en GPU de consumo con suficiente VRAM para BF16 (por encima de 9,1 GB de pesos mas overhead), aunque no hay mediciones publicadas para RTX 4090 u otras consumer.
- Opciones de despliegue: el autor solo documenta el cargador propio `inference.py` con `load_model`; los cargadores genericos de generacion de texto no reconstruyen este layout de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El presupuesto de tokens por batch de texto es de 8.192, con un fallback de memoria evaluado; entradas muy largas pueden ser mas lentas. No se publican cifras de latencia ni throughput.
- Existe un perfil de lanzamiento cualificado para H800/Triton 3.2, opcional; otras combinaciones usan el backend instalado y no fueron medidas.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de decision tipada con cabeza de clasificacion de 255 clases. Como referencia de categoria (modelos multimodales de ~4B sobre Qwen), la comparacion no puede establecerse con datos verificados:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DawDun-4B-v1.2 | 4.539.265.536 | 65.536 tokens (texto) | Decision tipada, sin generacion | Apache-2.0 |
| Alternativas multimodales ~4B | no disponible | no disponible | Generacion autoregresiva | no disponible |

No disponible: no se dispone de datos verificados de alternativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera respuestas redactadas o razonamiento explicito queda fuera de su alcance.
- Los cargadores genericos de Transformers no reconstruyen el layout de pesos; es obligatorio usar el cargador incluido.
- El autor no documenta sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar riesgos de sesgo o cobertura linguistica.
- Riesgo de calibracion: las probabilidades emitidas por la cabeza de clasificacion no han sido validadas de forma independiente; el autor solo reporta equivalencia de runtime en 40 peticiones de GPU, no una evaluacion de calibracion.
- El autor no reclama paridad bit a bit entre contextos de ejecucion; diferencias numericas entre procesos independientes quedan registradas en el informe.
- Entradas con imagenes limitadas a 10.000 tokens expandidos y 4 imagenes por peticion, con un maximo de 1.638.400 pixeles por imagen.
- El entorno de referencia es Linux con GPU NVIDIA; otros entornos no han sido medidos y pueden presentar problemas de compilacion de la extension CUDA.
- Aunque la licencia es Apache-2.0, se incluyen materiales de terceros cuyos terminos se recogen en `licenses/` y deben revisarse antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Doffe/DawDun-4B-v1.2
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
