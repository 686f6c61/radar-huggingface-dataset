# KrynexLabs/KrynexAI-1.1.5-10M-Instruct

## Resumen

KrynexAI 1.1.5 Instruct es un modelo de lenguaje muy pequeno (10 787 712 parametros, unos 10,79 millones) desarrollado por KrynexLabs y entrenado desde cero en CPU con una implementacion propia en NumPy, sin PyTorch ni la libreria Transformers. Se trata de un transformer decoder-only de estilo GPT con 6 capas, dimension oculta de 384, 6 cabezas de atencion y un MLP de 1536, disenado como proyecto educativo y de experimentacion con modelos on-device.

El modelo trabaja unicamente en ingles y utiliza un tokenizador a nivel de byte con un vocabulario de 261 entradas (256 bytes mas 5 tokens especiales), lo que elimina practicamente los problemas de tokens desconocidos pero limita la eficiencia de la representacion. Su ventana de contexto es de solo 128 tokens, un valor muy reducido frente a los modelos actuales. El formato de dialogo es de tipo instruct, con alternancia de etiquetas de usuario y asistente.

Su relevancia es fundamentalmente formativa: demuestra que es viable entrenar e inferir un transformer completo con NumPy puro y pesar apenas unos megabytes, en FP32, con licencia Apache 2.0. No es un modelo competitivo para tareas de produccion reales, sino una referencia para entender el ciclo completo de entrenamiento, tokenizacion y despliegue con dependencias minimas, y un ejemplo de despliegue extremo en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), atencion causal, MLP con GELU, LayerNorm, embeddings y LM head atados |
| Parametros totales | 10 787 712 (~10,79 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32 y en formato NumPy) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y NumPy (.npz) |

Datos adicionales de configuracion: 6 capas, dimension oculta 384, 6 cabezas de atencion, tamano de MLP 1536, vocabulario de 261 tokens (256 bytes mas 5 tokens especiales: los de pad, unk, user, assistant y end) y precision FP32.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico inspirado en GPT: autoatencion causal, normalizacion con LayerNorm, capas MLP con activacion GELU y embeddings de tokens compartidos con la cabeza de lenguaje (weight tying). El tokenizador es a nivel de byte, con un vocabulario de 261 entradas. El modelo no incluye atencion lineal, decodificacion especulativa ni mecanismos hibraridos, y no se ha reportado ninguna innovacion arquitectonica destacable mas alla del propio entrenamiento en NumPy puro.

El entrenamiento se realizo con un script propio (`train.py`) escrito en NumPy, usando el optimizador AdamW, tamano de lote de 1 y una ventana de 128 tokens. Los datos provienen de un pequeno conjunto sintetico en ingles generado localmente por `prepare.py`, con ejemplos basicos de preguntas y respuestas y dialogos instruct. No se menciona entrenamiento con RLHF ni DPO; segun la model card, se incluyeron algunos ejemplos basicos de rechazo en los datos, pero sin un ajuste de seguridad robusto. El proceso consistio en entrenamiento desde cero seguido de runs de fine-tuning o reanudacion, documentados en `train.log`. No se informa del numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles, con soporte del formato de dialogo instruct (`user`, `assistant` y `end`).
- Conversacion simple de un turno o de corta longitud, limitada por la ventana de 128 tokens.
- Respuestas a preguntas basicas de QA y dialogos de dominio reducido, presentes en el conjunto sintetico de entrenamiento.
- Tokenizacion a nivel de byte que permite representar cualquier texto en ingles sin tokens desconocidos.
- No dispone de vision, audio, tool calling, function calling, modo de razonamiento ni capacidades de agentes o razonamiento multi-paso.
- Multilingue no disponible: solo ingles.
- El modelo puede identificarse como KrynexAI, creado por KrynexLabs.

## Casos de uso

- Demostracion educativa de un transformer completo: sirve para ensenar el ciclo de tokenizacion a nivel de byte, entrenamiento con NumPy, guardado en safetensors y generacion autoregresiva sin dependencias de aprendizaje profundo.
- Prototipado de un chatbot de juguete en local: con el script `chat.py` se puede montar una interfaz de chat basica en ingles para probar el bucle de conversacion y el formato de prompt.
- Inferencia en dispositivos sin GPU: al pesar pocos megabytes y ejecutarse en NumPy, puede correr en un portatil, una Raspberry Pi o un entorno sin CUDA para validar flujos de despliegue minimos.
- Pruebas de canalizacion e infraestructura de modelos: util como modelo de relleno (dummy) para validar pipelines de subida a Hugging Face, versionado de pesos o servidores de inferencia personalizados.
- Fine-tuning academico: la retencion del script de entrenamiento y la reanudacion documentada permiten experimentar con distintas tasas de aprendizaje o datos sinteticos propios para comparar curvas de perdida.
- Investigacion del efecto del tamano de contexto: con solo 128 tokens, es un caso de estudio extremo para analizar los limites de la ventana de contexto y la degradacion de la coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa pocos megabytes (unos 43 MB en FP32 para 10,79 M de parametros, aparte de los activos), por lo que cabe en cualquier GPU y en memoria RAM de CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usarla, cualquier GPU de consumo vale, como una RTX 3050, 3060, 4090 o incluso iGPU.
- Cabe en GPU de consumo, en moviles y en dispositivos embebidos sin problema de memoria.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no usa PyTorch ni convertidores GGUF; se ejecuta con los scripts propios basados en NumPy (`chat.py`, `train.py`).
- Latencia y throughput: la model card indica que la inferencia es lenta en la implementacion actual en NumPy puro; no se proporcionan cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| KrynexAI 1.1.5 Instruct | 10,79 M | 128 tokens | Ingles | Apache 2.0 | NumPy propio | Hugging Face |
| TinyStories-8M/33M (Microsoft) | 8 M / 33 M | 512 tokens aprox. | Ingles | MIT (hub, segun version) | PyTorch / Transformers | Hugging Face |
| SmolLM2-135M | 135 M | 2048 tokens aprox. | Ingles | Apache 2.0 | PyTorch / Transformers | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Multilingue | Apache 2.0 | PyTorch / Transformers | Hugging Face |

Los datos de comparacion corresponden a la informacion publica general de estos modelos y no a resultados off-line sobre KrynexAI; para KrynexAI no hay cifras de rendimiento comparativo disponibles. La diferencia clave es que KrynexAI prioriza la independencia de dependencias (NumPy puro) frente a la capacidad, con un orden de magnitud menos de parametros y una ventana de contexto mucho menor que cualquiera de los modelos de la tabla. La comparativa de benchmarks, no disponible.

## Limitaciones y advertencias

- Capacidad muy limitada: con 10,79 M de parametros y 6 capas, la profundidad y el conocimiento del modelo son muy reducidos.
- Conjunto de entrenamiento pequeno y sintetico: el conocimiento y la variedad textual son estrechos, por lo que las respuestas pueden ser pobres.
- Riesgo alto de salidas incoherentes, repetitivas o incorrectas; la model card indica explicitamente que puede generar texto garbled, repetitivo o erróneo y que alucina informacion.
- Contexto de solo 128 tokens: es insuficiente para dialogo multi-turno, documentos, resumen o codigo.
- Solo ingles; no hay soporte multilingue.
- Alineacion de seguridad debil: la model card senala que la identidad y el comportamiento no estan robustamente alineados, que solo se incluyeron ejemplos de rechazo en los datos y que no es adecuado para asesoramiento medico, legal o financiero ni para decisiones de alto riesgo.
- Licencia Apache 2.0: permite uso comercial, pero no garantiza calidad ni seguridad; el uso comercial real no es recomendable con este modelo.
- Rendimiento de inferencia lento en el runtime actual de NumPy puro; no hay cifras publicadas de latencia.
- Repo con tamano reportado de 0.0 GB y cero descargas: no hay verificacion externa ni actividad de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.1.5-10M-Instruct
- No se han encontrado otros enlaces (papers, blog, demos o repositorios) en la informacion disponible.
