# AZERDSQ/G0-nano-instruct

## Resumen

G0-nano-instruct es un modelo de lenguaje causal de 62,1 millones de parametros, desarrollado por AZERDSQ, que corresponde al checkpoint con ajuste fino por instrucciones del modelo base G0-nano. Se entrenó desde cero (pretraining y SFT) en una unica NVIDIA Jetson con 8 GB de memoria unificada, lo que lo convierte en un ejemplo de entrenamiento de un transformer completo bajo restricciones muy estrictas de hardware.

La arquitectura es un decoder-only estilo Llama con 12 capas, atencion GQA (10 cabezas de consulta y 2 de clave-valor), RoPE y FFN SwiGLU, con embeddings compartidos con la cabeza de lenguaje y una ventana de contexto de 1024 tokens. El vocabulario es de 16.388 tokens (SentencePiece de 16.384 mas 4 tokens de chat).

Su relevancia es principalmente educativa y de investigacion: sirve como artefacto de laboratorio para estudiar el ciclo completo from-scratch, el ajuste fino supervisado y el despliegue en hardware de bajo consumo, no como asistente factual. El repositorio de entrenamiento de G0 es publico, lo que facilita reproducir el pipeline. El modelo esta pensado para intercambios cortos de un solo turno y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 62.113.920 (embeddings compartidos con la cabeza LM) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; disponible via Ollama) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama con 12 capas, dimension oculta 640, atencion con grouped-query attention (10 cabezas de consulta y 2 cabezas KV, head_dim 64), codificacion posicional RoPE con theta=10000, FFN SwiGLU de dimension intermedia 1728 y normalizacion RMSNorm. Los embeddings de entrada estan atados (tied) a la proyeccion de salida del lenguaje, lo que reduce el recuento de parametros. El vocabulario consta de 16.384 tokens SentencePiece mas 4 tokens especiales de chat. La implementacion es personalizada y se carga con `trust_remote_code=True`.

El entrenamiento consta de dos fases: pretraining con objetivo de prediccion causal del siguiente token sobre texto web y libros en ingles, y despues ajuste fino supervisado (SFT) sobre datos publicos de instrucciones en ingles. Todo el proceso se realizo en una unica NVIDIA Jetson de 8 GB de memoria unificada. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. No se emplean tecnicas como decodificacion especulativa o atencion linear.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto corto (hasta 1024 tokens).
- Seguimiento de instrucciones basicas en formato de chat de un solo turno.
- Formato de chat con plantilla integrada (tokens user, end, assistant y otro token adicional).
- Razonamiento basico y respuesta a preguntas simples; en tareas de sentido comun y comprension lectora, el rendimiento es limitado (ver benchmarks).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de pensamiento (thinking mode).
- No dispone de capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion educativa sobre entrenamiento from-scratch: permite estudiar el ciclo completo pretraining + SFT sobre hardware de bajo consumo (8 GB), usando el repositorio publico de G0 como referencia reproducible.
- Experimentos de fine-tuning de bajo presupuesto: con 62M de parametros y licencia Apache 2.0, es un candidato barato para probar tecnicas de adaptacion (LoRA, full fine-tuning) en un solo GPU.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines con transformers (con `trust_remote_code`), Ollama, vLLM o llama.cpp antes de migrar a modelos mayores, dado su reducido coste de carga.
- Demostraciones de chat en dispositivos perifericos o edge: al caber sobradamente en GPU consumer y placas como la propia Jetson, permite prototipar interfaces conversacionales cortas sin conexion.
- Evaluacion de harnesses de benchmarks: util como modelo de control en `lm-evaluation-harness` para validar configuraciones de evaluacion y comparar contra checkpoints mayores.
- Generacion de texto corto y plantillas en ingles: tareas como completar frases, generar respuestas breves o etiquetar textos en entornos de prueba, siempre asumiendo baja fiabilidad factual.
- Base para comparaciones de escalado: permite medir el efecto de escalar SQL/llamar a la longitud de entrenamiento en un regimen de parametros minimo.

## Benchmarks y rendimiento

Resultados zero-shot, conjuntos de prueba completos, `lm-evaluation-harness` 0.4.11, metrica `acc`:

| Tarea | G0-nano-instruct | G0-nano-base |
|---|---:|---:|
| LAMBADA (OpenAI) | 18,34 % | 19,39 % |
| PIQA | 59,09 % | 58,98 % |
| WinoGrande | 51,70 % | 52,17 % |
| ARC-Easy | 43,31 % | 45,66 % |
| ARC-Challenge | 20,99 % | 18,17 % |
| HellaSwag | 27,21 % | 27,21 % |
| SciQ | 66,80 % | 66,70 % |
| **Media** | **41,06 %** | **41,18 %** |

El ajuste por instrucciones no mejora la media agregada frente al modelo base (diferencia de 0,12 puntos), lo que es coherente con la limitacion de 62M de parametros: la ganancia principal es de formato de chat y seguimiento de instrucciones, no de conocimiento factual.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25-0,3 GB en fp32 (62M parametros x 4 bytes), aproximadamente 0,15-0,2 GB en fp16/bf16 y menos de 0,1 GB en cuantizacion de 8 bits (estimaciones a partir del recuento de parametros; no publicadas por el autor).
- GPU recomendadas: cabe en cualquier GPU consumer (RTX 4090, RTX 4080, RTX 3060, etc.) e incluso en iGPU o en la propia Jetson de 8 GB; tambien se ejecuta en CPU sin problema.
- Cabe ampliamente en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True`; Ollama (`ollama run azerdsq/g0-nano-instruct`); llama.cpp/vLLM/TGI segun conversores o soporte del run-time (no documentado oficialmente para este modelo). El autor solo documenta transformers y Ollama.
- Latencia y throughput estimados: no disponibles. La generacion es solo de una secuencia individual (no soporta inferencia por lotes con padding).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| G0-nano-instruct (AZERDSQ) | 62,1M | 1024 | Apache 2.0 | safetensors + Ollama | Entrenado from-scratch en Jetson 8 GB |
| G0-nano-base (AZERDSQ) | 62,1M | 1024 | Apache 2.0 | safetensors | Checkpoint base sin SFT |
| No se dispone de otros modelos comparables en la informacion proporcionada | - | - | - | - | - |

La unica comparativa documentada por el autor es contra el propio checkpoint base; no se han publicado comparaciones frente a modelos de otros desarrolladores en el material disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento en texto web y libros en ingles hereda los sesgos habituales de ese tipo de datos.
- Riesgo de alucinacion: alto. Con 62M de parametros, la capacidad de conocimiento factual es muy limitada; el propio autor advierte de respuestas fluidas pero frecuentemente incorrectas.
- Limitaciones de contexto e idioma: contexto de solo 1024 tokens, solo ingles, y disenado para intercambios cortos de un solo turno; no es un modelo conversacional de contexto largo.
- Limitacion de inferencia: solo genera una secuencia individual, sin soporte de inferencia en lotes con padding.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero solo se liberan los pesos, el tokenizer y el codigo de inferencia (`trust_remote_code`); los datos, el codigo de entrenamiento y los checkpoints intermedios no estan incluidos. Para G0, el repositorio de entrenamiento es publico en GitHub; no asi los de G1.
- Caveat de produccion: el autor prohibe explicitamente su uso en decisiones de alto impacto, verificacion factual, asesoramiento medico o legal ni acciones autonomas.
- Riesgo de seguridad al cargar el modelo: requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar la implementacion antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G0-nano-instruct
- Checkpoint base: https://huggingface.co/AZERDSQ/G0-nano-base
- Repositorio de entrenamiento (G0, publico): https://github.com/AZERDSQ131/G0-nano
- Pagina de Ollama: https://ollama.com/azerdsq/g0-nano-instruct
- Organizacion en Hugging Face: https://huggingface.co/AZERDSQ
