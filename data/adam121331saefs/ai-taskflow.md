# ADAM121331SAEFS/ai-taskflow

## Resumen

w2m intelligence (publicado en Hugging Face como `ADAM121331SAEFS/ai-taskflow`) es un ajuste fino del modelo Qwen2.5-1.5B-Instruct orientado a la generacion de estructuras de planificacion y control bajo el denominado lenguaje W2M/2. El autor, ADAM MAHMOUD ABDELALIM, lo presenta como un modelo "estricto" que traduce instrucciones en lenguaje natural a cinco esquemas concretos: FLOWCHART, TABLE, PLAN, DESIGN y MOTION/OPENFILM. El modelo base es el transformer decoder-only de Alibaba Qwen, de 1.543.714.304 parametros, con licencia Apache 2.0 en origen y redistribuido aqui bajo licencia MIT.

La propuesta del autor no es competir en capacidades generales de razonamiento, sino forzar la adherencia sintactica a una gramatica cerrada de nodos y propiedades, evitando que el modelo emita texto explicativo o formas geometricas no permitidas. Segun la model card, el ajuste eleva la tasa de adherencia sintactica del 35 % en el modelo base al 100 % en este modelo, y elimina la salida en prosa sustituyendola por bloques estructurados directos. Es relevante para quien necesite un generador de diagramas o planes determinista y ligero, ejecutable en hardware modesto.

El repositorio ocupa 12 GB e incluye pesos en safetensors y GGUF, con soporte declarado para arabe e ingles. La ficha tecnica que sigue se limita a los datos publicados en la model card y en los metadatos de Hugging Face; cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5, no confirmada por el autor) |
| Tipos de cuantizacion | GGUF incluido en el repositorio; niveles concretos no disponibles |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y sesgo QKV, segun la arquitectura publica de la familia Qwen2.5. No se documenta ninguna modificacion estructural respecto al modelo base: el trabajo del autor se concentra en el ajuste de comportamiento, no en la arquitectura.

La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. El autor define tres modos operativos (CHAT, GENERATE y EDIT/REPAIR) y una gramatica cerrada de nodos por esquema, con mapeo automatico de formas prohibidas (por ejemplo, `oval` a terminator y `diamond` a decision). Esta restriccion de salida, junto con la supresion del texto explicativo, es la innovacion declarada; no se aportan detalles sobre el mecanismo de entrenamiento que la implementa. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en modo CHAT, con atribucion de autoria al desarrollador.
- Generacion de estructuras W2M/2 en modo GENERATE para cinco esquemas: FLOWCHART, TABLE, PLAN, DESIGN y MOTION/OPENFILM.
- Reparacion de estructuras corruptas en modo EDIT/REPAIR, convirtiendo nodos no permitidos en elementos compatibles.
- Adherencia estricta a la gramatica de nodos de flowchart (terminator, process, decision, data, display), sin nombres geometricos personalizados.
- Validacion de comillas en columnas y celdas para el esquema TABLE, con escape de comillas internas en consultas SQL anidadas.
- Salida directa en bloque sin parrafos markdown explicativos.
- Soporte bilingue declarado arabe-ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de diagramas de flujo en herramientas internas: el modelo recibe una descripcion textual de un proceso y devuelve un bloque FLOWCHART con nodos permitidos, lo que permite renderizarlo directamente sin postprocesado de formas invalidas.
- Construccion de tablas de datos estructuradas: en pipelines de extraccion, el modo TABLE valida comillas y celdas, util para generar tablas SQL o CSV a partir de lenguaje natural con comillas anidadas.
- Planificacion de proyectos con parametros numericos: el esquema PLAN exige numeros exactos sin letras de unidad dentro de los limites WALL, adecuado para generar especificaciones de obra o configuraciones de planta.
- Definicion de flujos de diseno con estados y propiedades: el esquema DESIGN permite modelar secuencias de estados, util en herramientas de prototipado o configuracion de sistemas.
- Guiones y timelines cinematograficos: el esquema MOTION/OPENFILM genera configuraciones de linea de tiempo, aplicable a herramientas de previsualizacion o storyboarding.
- Reparacion de estructuras generadas por otros modelos: el modo EDIT/REPAIR corrige salidas corruptas de LLM previos, actuando como capa de normalizacion en un pipeline multi-modelo.
- Despliegue en entornos con recursos limitados: con 1.5B parametros y pesos GGUF, puede ejecutarse en CPU o GPU de gama media para tareas de generacion estructurada de baja latencia.

## Benchmarks y rendimiento

La model card incluye una comparacion cualitativa entre el modelo base y el ajuste, sin cifras de benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproduce la tabla tal como la publica el autor:

| Metrica | Qwen2.5-1.5B-Instruct | w2m intelligence |
|---|---|---|
| Reconocimiento de identidad (ADAM MAHMOUD) | No (Alibaba Cloud) | Si (100 % ligado a identidad) |
| Adherencia sintactica W2M/2 | No (alucina formas invalidas) | Si (gramaticas estrictas al 100 %) |
| Filtrado de formas invalidas (`oval`) | No (genera oval/diamond) | Si (mapea a terminator/decision) |
| Salida sin texto explicativo | No (parrafos markdown largos) | Si (bloque directo) |
| Parseo de comillas anidadas complejas | No (falla con SQL interno) | Si (formato CELL escapado) |

El autor representa la tasa de adherencia sintactica como 35 % en el modelo base y 100 % en el ajuste, sin detallar el conjunto de evaluacion ni la metodologia. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entorno a 4-6 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF): aproximadamente 1-1,5 GB de pesos, con margen para contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090), asi como A100 o H100 para despliegues con alta concurrencia.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (segun el snippet de la model card), llama.cpp u Ollama con los pesos GGUF, y servidores compatibles con endpoints (el repositorio incluye la etiqueta `endpoints_compatible`). vLLM y TGI no estan confirmados por el autor, aunque la arquitectura Qwen2 es compatible con ambos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| w2m intelligence (este modelo) | 1,54B | no disponible | Generacion estructurada W2M/2 | MIT | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Codigo y generacion estructurada | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion de Hugging Face) | Instrucciones generales ligeras | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento comparables en benchmarks estandar para w2m intelligence.

## Limitaciones y advertencias

- El modelo esta especializado en la gramatica W2M/2; su utilidad fuera de esos cinco esquemas no esta documentada y previsiblemente es inferior a la del modelo base.
- La tasa de adherencia del 100 % la declara el propio autor sin metodologia de evaluacion publicada; conviene validarla con un conjunto propio antes de usarla en produccion.
- Riesgo de alucinacion en la generacion de estructuras: aunque el formato sea estricto, el contenido semantico (nombres de nodos, valores numericos, relaciones) puede ser incorrecto.
- Cobertura limitada a arabe e ingles; no se declara soporte de castellano.
- La licencia MIT permite uso comercial, pero el modelo deriva de Qwen2.5-1.5B-Instruct (Apache 2.0); conviene conservar los avisos de atribucion correspondientes.
- El repositorio ocupa 12 GB, lo que sugiere la presencia de multiples formatos de pesos; verificar el archivo descargado antes de desplegar.
- No hay documentacion sobre sesgos, filtrado de contenido ni comportamiento en dominios sensibles.
- La model card incluye afirmaciones de identidad y marketing no verificables tecnicamente; deben tratarse como declaraciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ADAM121331SAEFS/ai-taskflow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentacion de la familia Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio oficial de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- No se han encontrado papers, blogs, repositorios ni demos adicionales especificos de w2m intelligence en la informacion disponible.
