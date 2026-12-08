# Convergent-ch/Quasar-3.5-100K

## Resumen

Quasar 3.5-100K es un modelo de lenguaje conversacional en ingles desarrollado por Convergent, entrenado desde cero y disenado exclusivamente para small talk (conversacion trivial). Con solo 102.984 parametros, es el primer modelo de la linea Quasar 3.5 y esta pensado como experimento de viabilidad: demostrar que un modelo de escala extrema puede producir respuestas cortas y coherentes sin entrar en bucles repetitivos.

La arquitectura es un decoder estilo Llama de 3 capas con hidden size 56, 4 cabezas de atencion (2 KV heads) y SwiGLU, con embeddings de entrada y salida compartidos. La ventana de contexto es de 512 tokens y el vocabulario de solo 320 tokens (BPE a nivel de byte: 256 bytes, 8 tokens especiales y 56 merges). Se distribuye en float32 (safetensors) y en GGUF F16 de 210 KB.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como caso extremo para estudiar el comportamiento de modelos minimos, la calidad de respuestas con presupuestos de parametros ridiculamente bajos y el efecto de estrategias de fine-tuning como el truncado de respuestas a la ultima frase completa. No es un modelo apto para produccion ni para tareas que requieran conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 3 capas, hidden size 56, 4 cabezas (head size 14) / 2 KV heads, SwiGLU 112, RoPE |
| Parametros totales | 102.984 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF); pesos originales en float32 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), GGUF (F16, 210 KB) |
| Vocabulario | 320 tokens (256 bytes, 8 especiales, 56 merges) |
| Plantilla de chat | `<|bos|><|user|>\n...<|end|>\n<|assistant|>\n` |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 3 capas con atencion multi-cabeza agrupada (4 cabezas de consulta y 2 KV heads), normalizacion y activacion SwiGLU con dimension intermedia 112, y RoPE para codificacion posicional. Los embeddings de entrada y salida estan atados para reducir el recuento de parametros. El vocabulario de 320 tokens es una eleccion extrema que limita la expresividad pero reduce drasticamente el coste de la capa de embedding, dominante en modelos de este tamano.

El preentrenamiento se realizo desde cero en una unica NVIDIA RTX 3060 Ti, con 76.293 pasos de 256 x 512 tokens, totalizando 10.000 millones de tokens. La mezcla fue FineWeb-Edu al 75 % (sample-10BT, aproximadamente una pasada), TinyStories V2 al 20 % (1,4 pasadas) y Wikipedia en ingles simple al 5 % (2,4 pasadas). Se uso AdamW con learning rate 3e-3, 1.000 pasos de warmup, decaimiento coseno hasta el 10 % y bf16. Las perdidas de validacion finales fueron 2,054 nats/token en FineWeb-Edu, 1,425 en TinyStories y 2,223 en Wikipedia.

El fine-tuning conversacional uso 145 millones de tokens unicos de chats en ingles: receta propia de Convergent (16,4 M), SmolTalk (65,0 M), UltraChat (62,7 M), OASST2 en ingles (0,5 M) y chats de identidad (0,7 M). Se excluyeron chats de matematicas y codigo. Cada respuesta se trunco tras su ultima frase completa dentro de aproximadamente 96 tokens, una decision justificada por el autor: en un modelo tan pequeno las respuestas largas degeneran en ensalada de palabras. El entrenamiento fue de 91.573 pasos de 64 x 512 tokens (unos 3.000 millones de tokens, 15,5 pasadas) con learning rate 1e-3 y perdida solo sobre las respuestas, alcanzando una perdida de validacion de 1,373. Un paso DPO anti-bucle posterior se descarto porque de 76.779 respuestas muestreadas solo 96 fueron rechazadas y ninguna entro en bucle, por lo que los pesos publicados son los del fine-tuning sin DPO.

## Capacidades

- Generacion de texto conversacional corto en ingles: saludos, presentaciones, agradecimientos y respuestas breves de cortesia.
- Identidad consistente: pasa 6 de 6 comprobaciones de identidad en el test interno del autor.
- Respuestas sin bucles: 0 respuestas con bucles de 180 evaluadas, gracias al truncado de respuestas en el fine-tuning.
- Instrucciones simples con restriccion verificable: 6 de 30 comprobaciones superadas.
- Edicion basica de texto: 3 de 15 comprobaciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingues: solo ingles.
- No tiene modo thinking, vision ni audio.
- No responde correctamente a preguntas de conocimiento (0 de 36) ni a problemas de palabras (0 de 24).

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el modelo permite reproducir el pipeline completo (preentrenamiento, fine-tuning, evaluacion y exportacion a GGUF) en una unica GPU de consumo, lo que lo hace idoneo para cursos y talleres sobre LLMs.
- Pruebas de infraestructura de inferencia: con 210 KB en GGUF y contexto de 512 tokens, sirve para validar pipelines de despliegue (Ollama, llama.cpp, TGI) sin consumir recursos de GPU.
- Investigacion sobre modelos minimos: util para estudiar la relacion entre presupuesto de parametros, vocabulario y calidad conversacional, y para comparar estrategias de truncado de respuestas.
- Chatbot de cortesia en entornos controlados: puede gestionar saludos y respuestas sociales basicas donde no se requiera contenido factual, con la advertencia de que no debe usarse para nada que importe.
- Generacion de respuestas cortas para pruebas A/B de UX: permite simular interacciones conversacionales breves en prototipos de interfaz sin coste de inferencia significativo.
- Benchmark de referencia para modelos pequenos: su test interno de 60 prompts y 111 comprobaciones sirve como linea base contra la que medir modelos mayores de la misma familia (Quasar Talk-105M, Quasar 3.0 Max 800M).
- Experimentos de tokenizacion: su vocabulario de 320 tokens es un caso extremo para estudiar el impacto del tamano de vocabulario en modelos de muy baja escala.

## Benchmarks y rendimiento

Resultados del test interno de Convergent: 60 prompts escritos a mano, cada uno respondido tres veces (semillas 7, 1, 2; temperatura 0.3, top_p 0.9, penalizacion de repeticion 1.15). 37 prompts tienen comprobacion automatica, con 111 comprobaciones en total. Un bucle se define como una secuencia de 6 palabras que aparece al menos tres veces en una misma respuesta.

| Metrica | Quasar 3.5-100K | Quasar Talk-105M | Quasar 3.0 Max 800M |
|---|---:|---:|---:|
| Comprobaciones superadas (de 111) | 15 | 37 | 73 |
| Respuestas con bucles (de 180) | 0 | no disponible | no disponible |
| Identidad | 6/6 | no disponible | no disponible |
| Instrucciones | 6/30 | no disponible | no disponible |
| Edicion | 3/15 | no disponible | no disponible |
| Conocimiento | 0/36 | no disponible | no disponible |
| Problemas de palabras | 0/24 | no disponible | no disponible |
| Palabras medias por respuesta | 14,8 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 (102.984 parametros x 4 bytes) y aproximadamente 210 KB en GGUF F16; cualquier GPU con mas de 1 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU de consumo, incluida una GTX 1050 o integradas modernas; el autor entreno el modelo en una unica RTX 3060 Ti.
- Cabe en cualquier GPU de consumo y en CPU sin problemas.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp (via GGUF), transformers, text-generation-inference (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, la latencia sera despreciable en cualquier hardware moderno.
- Parametros de muestreo recomendados: temperatura 0.3, top_k 40, top_p 0.9, repeat_penalty 1.15, num_ctx 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test interno (de 111) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Quasar 3.5-100K | 102.984 | 512 | 15 | Apache-2.0 | Hugging Face, GGUF |
| Quasar Talk-105M | ~105 M | no disponible | 37 | no disponible | Hugging Face |
| Quasar 3.0 Max 800M | ~800 M | no disponible | 73 | no disponible | Hugging Face |

La comparativa se limita a la propia familia Quasar porque no se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada. La diferencia de rendimiento entre Quasar 3.5-100K y Quasar Talk-105M (unas 1.000 veces mas parametros) es de 15 frente a 37 comprobaciones superadas, lo que ilustra el techo de calidad de la escala de 100K parametros.

## Limitaciones y advertencias

- Solo ingles y solo small talk; no responde a preguntas de conocimiento (0 de 36) ni a problemas de palabras (0 de 24).
- Las respuestas son cortas (14,8 palabras de media) y a menudo no encajan con la pregunta; a veces se presenta sin que se le pregunte.
- No conoce hechos y no debe usarse para nada que importe; el propio autor lo advierte explicitamente.
- Riesgo de alucinacion muy alto en cualquier consulta factual, aunque el truncado de respuestas reduce la generacion de texto largo incoherente.
- Vocabulario de solo 320 tokens, lo que limita gravemente la expresividad y la calidad del texto.
- Contexto de 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Licencia Apache-2.0 para pesos y codigo, lo que permite uso comercial; las licencias de los datos de entrenamiento son ODC-BY (FineWeb-Edu), CDLA-Sharing-1.0 (TinyStories), CC BY-SA 4.0 (Wikipedia), Apache-2.0 (SmolTalk), MIT (UltraChat) y Apache-2.0 (OASST2), sin restricciones adicionales conocidas para uso comercial.
- No apto para produccion real: su uso debe limitarse a experimentacion, docencia y pruebas de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.5-100K
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraChat: https://huggingface.co/datasets/stingning/ultrachat
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
