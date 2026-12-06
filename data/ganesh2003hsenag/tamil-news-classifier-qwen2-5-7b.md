# Ganesh2003hsenag/tamil-news-classifier-qwen2.5-7b

## Resumen
Tamil News Classifier es un ajuste fino supervisado del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario Ganesh2003hsenag, orientado a la clasificación de noticias regionales de Tamil Nadu en una taxonomía cerrada y estandarizada de categorías temáticas. El modelo parte de la arquitectura transformer densa de Qwen2.5, con 7.615.616.512 parámetros totales, y se ha entrenado mediante Unsloth sobre la variante cuantizada a 4 bits del modelo base. Su función es asignar etiquetas de dominio (política autonómica, infraestructura cívica, medio ambiente, accidentes, crimen y justicia, asuntos nacionales e internacionales) a artículos en tamil e inglés.

El interés del modelo reside en su especialización: cubre una taxonomía jerárquica de más de 40 etiquetas con equivalentes en tamil, lo que permite clasificar prensa regional con terminología concreta (por ejemplo, TASMAC, TNEB, CMRL, DVAC) que los modelos generalistas no suelen resolver con precisión. Se distribuye en dos formatos: adaptador LoRA en safetensors y GGUF Q4_K_M para Ollama y llama.cpp, lo que facilita su despliegue en entornos locales.

La licencia Apache 2.0 del modelo base se mantiene, y el modelo declara soporte para tamil e inglés. No se han publicado resultados de evaluación ni detalles sobre el volumen o composición del conjunto de datos de ajuste fino.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | 4-bit (bitsandbytes, usado en entrenamiento); GGUF Q4_K_M para inferencia |
| Idiomas soportados | tamil (ta), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer densa decoder-only de Qwen2.5-7B-Instruct, con atención por ventanas deslizantes y mecanismos estándar de la familia Qwen2. El ajuste fino se realizó con Unsloth sobre la variante `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, es decir, entrenamiento con cuantización de 4 bits para reducir los requisitos de memoria. Se trata de un ajuste supervisado orientado a clasificación, no de un modelo entrenado desde cero.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La innovación principal es la definición de una taxonomía jerárquica bilingüe (tamil e inglés) con más de 40 etiquetas específicas del dominio periodístico de Tamil Nadu, que el modelo aprende a asignar como salida estructurada.

## Capacidades
- Clasificación de noticias en una taxonomía cerrada de más de 40 categorías agrupadas en seis dominios: política autonómica y gobernanza, asuntos nacionales e internacionales, organismos locales e infraestructura cívica, medio ambiente y desastres, accidentes y seguridad, y crimen y justicia.
- Comprensión de texto en tamil e inglés, con etiquetas y descripciones bilingües.
- Generación de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Capacidad de razonamiento y generación de código del modelo base, aunque no es el objetivo del ajuste fino.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente en este ajuste).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en este ajuste.

## Casos de uso
- Clasificación automática de artículos de prensa regional: el modelo asigna una etiqueta de la taxonomía a cada noticia en tamil o inglés, adecuado para agregadores que necesitan categorizar grandes volúmenes de texto con terminología local.
- Monitorización de medios locales: permite agrupar noticias por dominio (por ejemplo, crimen, infraestructura, política) para detectar tendencias o alertas tempranas en medios de Tamil Nadu.
- Enrutamiento de noticias en redacciones: clasifica las piezas entrantes para dirigirlas al equipo editorial correspondiente (sucesos, política, medio ambiente).
- Análisis de sentimiento y temática en estudios de comunicación: sirve como etiquetador previo para investigaciones sobre cobertura mediática de temas como TASMAC, TNEB o esquemas de bienestar.
- Moderación y filtrado de contenido: identifica categorías sensibles (crímenes sexuales, narcóticos, fraude) para aplicar políticas de revisión.
- Construcción de datasets etiquetados: el modelo puede preetiquetar corpus de noticias en tamil para su posterior revisión humana, reduciendo el coste de anotación.
- Despliegue local en Ollama o llama.cpp: gracias al formato GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU de datacenter para tareas de clasificación por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB para los 7.615 millones de parámetros, más overhead de contexto.
- VRAM estimada en 4-bit (GGUF Q4_K_M): aproximadamente 5-6 GB, adecuada para GPU de consumo.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput en FP16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando cuantización Q4_K_M; en 6 GB puede requerir contextos reducidos.
- Opciones de despliegue: Ollama y llama.cpp para GGUF; Transformers con Unsloth o PEFT para el adaptador LoRA; vLLM y TGI no están documentados para este ajuste.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Tamil News Classifier (Qwen2.5-7B) | 7.615 M | no disponible | Apache 2.0 | Clasificacion de noticias en tamil e ingles | Hugging Face, GGUF, Ollama |
| Qwen2.5-7B-Instruct | 7.615 M | 32.768 tokens (modelo base) | Apache 2.0 | Proposito general, multilingue | Hugging Face, amplia adopcion |
| Modelos de clasificacion de noticias multilingues genericos | variable | variable | variable | Clasificacion generica, sin taxonomia regional | Depende del proveedor |

La comparativa se limita al modelo base y a clasificadores genericos, ya que no se dispone de datos de rendimiento de alternativas especializadas en tamil en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado métricas de evaluación (exactitud, F1) sobre el conjunto de prueba, por lo que el rendimiento real en producción es desconocido.
- El ajuste fino se realizó sobre una variante cuantizada a 4 bits, lo que puede introducir una ligera degradación respecto a un entrenamiento en precisión completa.
- La taxonomía es cerrada y específica de Tamil Nadu; noticias de otras regiones o temáticas fuera de las 40 etiquetas pueden clasificarse incorrectamente.
- Riesgo de alucinación inherente al modelo base: puede generar etiquetas no válidas o justificaciones inventadas si se le pide razonamiento abierto.
- Sesgos potenciales derivados de los datos de ajuste fino, cuya composición y procedencia no se documentan; posible infrarrepresentación de ciertos temas o registros.
- El soporte de tamil puede verse limitado por el tokenizador del modelo base, no optimizado específicamente para esa lengua.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene muy baja adopción (298 descargas, 1 like) y no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Ganesh2003hsenag/tamil-news-classifier-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante de entrenamiento: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
