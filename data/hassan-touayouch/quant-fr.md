# Hassan-touayouch/QUANT-FR

## Resumen

QUANT-FR es un repositorio de modelos de lenguaje cuantizados a 4 bits mediante GPTQ (esquema W4A16) y calibrados especificamente con datos de conversacion en frances e ingles. Lo desarrolla el autor independiente Hassan-touayouch y agrupa en un unico repositorio tres modelos derivados de bases distintas: Qwen/Qwen3-8B, Qwen/Qwen3-4B y mistralai/Ministral-3-8B-Instruct-2512, cada uno en su propia rama (revision) del repositorio.

El objetivo es preservar el comportamiento del modelo original en 16 bits cuando se comprime a 4 bits, un escenario donde la cuantizacion estandar calibrada solo en ingles degrada notablemente el frances. Segun las mediciones del autor, la calibracion bilingue reduce la perdida en frances 2,3 veces en Qwen3-4B frente a calibrar solo en ingles. Los pesos se exportan en formato compressed-tensors y se cargan sin modificaciones en vLLM.

El modelo esta pensado para despliegue en GPU de gama media (8 GB para la variante de 4B, 16 GB para las de 8B), con licencia Apache 2.0 heredada de los modelos base y soporte de frances e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen3 y Ministral-3) |
| Parametros totales | 8B (ramas qwen3-8b y ministral-3-8b), 4B (rama qwen3-4b) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue con vLLM (--max-model-len 8192); el contexto nativo de los modelos base no se detalla en la informacion disponible |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits, formato compressed-tensors |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | compressed-tensors (compatible con vLLM); tamano por rama: 6,1 GB (qwen3-8b), 2,7 GB (qwen3-4b), 6,8 GB (ministral-3-8b) |

## Arquitectura y entrenamiento

Cada rama es una cuantizacion GPTQ de 4 bits con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) de un modelo base preentrenado y ajustado por instrucciones: Qwen3-8B, Qwen3-4B y Ministral-3-8B-Instruct-2512. No se trata de un entrenamiento desde cero, sino de un proceso de compresion post-entrenamiento con un conjunto de calibracion compuesto por datos de chat en frances e ingles.

La innovacion principal es precisamente la eleccion del conjunto de calibracion: al incluir frances junto con ingles, la cuantizacion preserva mejor la distribucion de activaciones en ese idioma. El autor reporta que en Qwen3-4B esta decision reduce la perdida en frances 2,3 veces respecto a calibrar solo en ingles. Los artefactos se empaquetan en compressed-tensors, lo que permite servirlos en vLLM sin conversion adicional. No se detalla el numero de tokens de calibracion, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento y resolucion de tareas de lenguaje general, heredados de los modelos base Qwen3 y Ministral.
- Soporte de tool calling en la rama qwen3-8b, segun la tabla de seleccion del autor ("General use, tool calling").
- Uso en modo texto exclusivamente en la rama ministral-3-8b ("text only").
- Capacidades de codigo y matematicas: no se detallan especificamente en la informacion disponible, aunque se heredan las de los modelos base.
- Modo de razonamiento extendido (etiquetas think): no se menciona en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en frances: la rama qwen3-8b, con 6,1 GB de pesos y ventana configurable de 8192 tokens, permite gestionar conversaciones multi-turno en frances con un coste de memoria compatible con una GPU de 16 GB. El autor reporta 64 usuarios concurrentes con preguntas cortas en una T4 de 16 GB.
- Despliegue en GPU de gama baja: la rama qwen3-4b (2,7 GB) cabe en 8 GB de VRAM y sirve para tareas simples de generacion y clasificacion en frances donde no se requiere el rendimiento de un modelo de 8B.
- Migracion de infraestructura existente con vLLM: al usar compressed-tensors, los modelos se sirven con el comando `vllm serve` sin cambios en el pipeline; util para equipos que ya operan vLLM y quieren reducir VRAM sin reescribir su capa de inferencia.
- Evaluacion comparativa de cuantizacion: el repositorio incluye mediciones de divergencia de tokens frente al modelo 16-bit, lo que lo convierte en un punto de partida para estudios sobre calidad de cuantizacion en idiomas distintos del ingles.
- Generacion de contenido en frances con presupuesto de memoria ajustado: la rama ministral-3-8b (6,8 GB) ofrece una alternativa de otro proveedor (Mistral AI) para tareas de texto puro en 16 GB de VRAM.
- Servicio de API compatible con OpenAI: el autor publica un servidor Docker con API compatible con OpenAI en el repositorio de GitHub, lo que facilita integrar cualquiera de las tres ramas en aplicaciones existentes que hablan ese protocolo.

## Benchmarks y rendimiento

El autor no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). La unica metrica reportada es la proporcion de tokens que difieren del modelo original en 16 bits cuando se impone la respuesta de este, sobre prompts en frances (menor es mejor):

| Tokens diferentes del modelo 16-bit, frances | QUANT-FR | GPTQ publico | AWQ publico |
|---|---|---|---|
| Qwen3-8B | 5,0 % | 6,0 % | 5,5 % |
| Qwen3-4B | 5,5 % | 7,1 % | 7,4 % |
| Ministral-3-8B | 6,8 % | no disponible | no disponible |

Todas las mediciones se realizaron en GPU T4 con vLLM 0.34.0, segun el autor. No hay datos de rendimiento en tareas downstream ni comparaciones con modelos no cuantizados en benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: 2,7 GB de pesos para qwen3-4b (8 GB de GPU recomendados), 6,1 GB para qwen3-8b y 6,8 GB para ministral-3-8b (16 GB de GPU recomendados).
- GPU recomendadas: T4 de 16 GB (mediciones del autor), cualquier GPU consumer con 8 GB o mas para la rama de 4B y con 16 GB o mas para las de 8B (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Cabe en GPU consumer: si, la rama qwen3-4b en GPUs de 8 GB y las ramas de 8B en GPUs de 16 GB.
- Opciones de despliegue: vLLM (soportado de forma nativa con compressed-tensors); el autor tambien publica un servidor Docker con API compatible con OpenAI. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras de latencia ni tokens por segundo. El unico dato de concurrencia es que los modelos Qwen3 sirven 64 usuarios concurrentes con preguntas cortas en una T4 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUANT-FR qwen3-8b | 8B | 8192 (configurado en vLLM) | GPTQ W4A16, 4 bits | Apache 2.0 | Hugging Face, rama qwen3-8b |
| QUANT-FR qwen3-4b | 4B | 8192 (configurado en vLLM) | GPTQ W4A16, 4 bits | Apache 2.0 | Hugging Face, rama qwen3-4b |
| QUANT-FR ministral-3-8b | 8B | 8192 (configurado en vLLM) | GPTQ W4A16, 4 bits | Apache 2.0 | Hugging Face, rama ministral-3-8b |
| Qwen/Qwen3-8B (original 16-bit) | 8B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (original 16-bit) | 4B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face |
| GPTQ publico de Qwen3-8B (calibrado en ingles) | 8B | no disponible | GPTQ 4 bits | Apache 2.0 | Hugging Face (referencia del autor) |

La diferencia frente a las cuantizaciones publicas de GPTQ y AWQ es la calibracion bilingue: el autor reporta 5,0 % frente a 6,0 % (GPTQ) y 5,5 % (AWQ) en Qwen3-8B, y 5,5 % frente a 7,1 % y 7,4 % en Qwen3-4B. No se dispone de comparativas con otros modelos cuantizados en frances de otros autores.

## Limitaciones y advertencias

- La unica metrica publicada es la divergencia de tokens frente al modelo 16-bit en frances; no hay evaluaciones en benchmarks estandar ni en tareas downstream, por lo que el impacto real en calidad es dificil de acotar.
- La cuantizacion a 4 bits introduce degradacion inevitable respecto al modelo original, incluso con calibracion bilingue (5,0 % a 6,8 % de tokens distintos).
- El soporte de idiomas se limita a frances e ingles; el rendimiento en castellano u otros idiomas no esta medido ni garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre sesgos, datos de calibracion ni pruebas de seguridad.
- La rama ministral-3-8b es solo texto; no se debe asumir soporte multimodal.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base deben verificarse por separado (Qwen3 y Ministral-3 tambien son Apache 2.0 segun la informacion disponible).
- El contexto maximo practico depende de la configuracion de vLLM; el ejemplo usa 8192 tokens, pero no se documenta el limite nativo de cada base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es una caracteristica heredada de los modelos base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hassan-touayouch/QUANT-FR
- Rama qwen3-8b: https://huggingface.co/Hassan-touayouch/QUANT-FR/tree/qwen3-8b
- Rama qwen3-4b: https://huggingface.co/Hassan-touayouch/QUANT-FR/tree/qwen3-4b
- Rama ministral-3-8b: https://huggingface.co/Hassan-touayouch/QUANT-FR/tree/ministral-3-8b
- Codigo, servidor Docker y mediciones: https://github.com/Touayouch/quant-fr
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
