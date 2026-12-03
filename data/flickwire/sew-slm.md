# Flickwire/sew-slm

## Resumen

SEW-SLM es un modelo de lenguaje de 13,8 millones de parámetros entrenado desde cero por Flickwire exclusivamente sobre Simple English Wikipedia. Su particularidad es que está afinado para realizar llamadas a herramientas contra la propia Wikipedia en inglés simple, de modo que puede responder sobre artículos creados o modificados después de su entrenamiento. No se apoya en memoria paramétrica: aprende a recuperar y copiar información del resultado de la herramienta.

Arquitectónicamente es un decoder estilo Llama de 6 capas, con d_model 384, 6 cabezas, RoPE, RMSNorm, SwiGLU y embeddings atados. El contexto de entrenamiento es de 512 tokens y el tokenizador es un BPE byte-level de 8192 tokens entrenado sobre el mismo corpus. El modelo completo ocupa 0,1 GB en el repositorio y se distribuye en safetensors y ONNX, incluyendo una versión cuantizada de 8 bits de unos 14 MB que funciona en navegador vía transformers.js con WASM o WebGPU.

Su relevancia actual es la de un experimento reproducible de extremo a extremo: entrenamiento completo en una única GPU de consumo (AMD Radeon RX 7700 XT con ROCm), en 26 minutos de preentrenamiento y 9 minutos de ajuste fino, con código y pipeline abiertos. Es un modelo de nicho, orientado a demostrar el patrón de tool calling en un SLM, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 6 capas, d_model 384, 6 cabezas, RoPE, RMSNorm, SwiGLU, embeddings atados |
| Parametros totales | 13.767.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | 8 bits (ONNX quantized, ~14 MB); pesos completos en safetensors y ONNX |
| Idiomas soportados | en (ingles simple) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX (full precision y quantized) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama con 6 capas, dimensión de modelo 384, 6 cabezas de atención, RoPE para codificación posicional, RMSNorm, activación SwiGLU y embeddings atados entre entrada y salida. El tokenizador es un BPE byte-level de 8192 tokens entrenado sobre el mismo corpus. El contexto de entrenamiento es de 512 tokens.

El preentrenamiento usó únicamente el dump de Simple English Wikipedia con revisión más reciente del 2026-11-02: aproximadamente 258.000 artículos y unos 77 millones de tokens convertidos a texto plano. Se realizaron 6000 pasos con batch 64×512 (unos 197 millones de tokens) en 26 minutos sobre una AMD Radeon RX 7700 XT con ROCm. El ajuste fino añadió 150.000 conversaciones de uso de herramientas construidas a partir de los mismos artículos, mezcladas 80/20 con texto de preentrenamiento, en 2000 pasos con batch 64 durante 9 minutos. No se usaron otros corpus, pesos preentrenados ni modelo profesor.

La innovación principal está en el formato de tool calling: el modelo emite llamadas del tipo `search: <query>` o `read: <title>` y recibe resultados en etiquetas de resultado, con parada de generación en los tokens de fin de llamada y fin de turno. Alrededor del 15% de las conversaciones de ajuste enseñan manejo de fallos: leer por título cuando la búsqueda falla, indicar que no se encontró artículo o señalar que no se pudo contactar con Wikipedia. La pérdida se calcula solo sobre los tokens propios del modelo, de modo que aprende a responder a partir del resultado de la herramienta y no de memoria.

## Capacidades

- Generación de texto en inglés simple, con calidad limitada fuera del contexto de recuperación.
- Llamada a herramientas (tool calling) con dos funciones: `search: <query>` (devuelve los 3 artículos principales) y `read: <title>` (devuelve los párrafos iniciales de un artículo).
- Respuesta basada en el resultado de la herramienta, copiando el contenido recuperado en lugar de generarlo de memoria.
- Manejo de fallos: lectura por título cuando la búsqueda no encuentra el artículo, mensaje de "no encontrado" y mensaje de "no se pudo contactar con Wikipedia".
- Plantilla de chat en el tokenizador que renderiza mensajes estándar con `tool_calls` y resultados con rol `tool`.
- Ejecución en navegador mediante ONNX y transformers.js (WASM o WebGPU), con KV cache.
- No soporta visión, audio, modo thinking ni razonamiento multi-paso entre varios artículos.
- No entrenado para conversación multi-turno.

## Casos de uso

- Demostración educativa de tool calling en un SLM: sirve para ilustrar cómo un modelo pequeño puede delegar la veracidad en una fuente externa y copiar la respuesta del resultado, con un pipeline reproducible de principio a fin.
- Asistente de consulta sobre Wikipedia en inglés simple: dado un artículo, el modelo formula la búsqueda, recupera el artículo y responde con las primeras frases, adecuado para preguntas del tipo "what/who/where is X" o "tell me about X".
- Consulta de contenido reciente: al apoyarse en la web en vivo (simple.wikipedia.org), puede responder sobre artículos creados o modificados después de su entrenamiento, algo que un modelo de 13,8M parámetros no podría hacer de memoria.
- Despliegue en navegador o en dispositivos muy limitados: la versión ONNX cuantizada de 8 bits (~14 MB) permite ejecutar el modelo en WASM o WebGPU sin servidor, útil para demos interactivas o widgets educativos.
- Evaluación de robustez ante fallos de herramienta: el modelo está entrenado para responder "no encontrado" o "no se pudo contactar" cuando la herramienta falla, lo que lo hace útil como caso de estudio de manejo de errores en agentes.
- Base para experimentos de ajuste fino con tool calling: al ser un modelo pequeño, entrenado desde cero y con código abierto, sirve como banco de pruebas para investigar formatos de llamada, mezclas de datos y estrategias de pérdida enmascarada.

## Benchmarks y rendimiento

| Preguntas de consulta | Preguntas | Herramienta invocada | Artículo encontrado | Respuesta copiada del artículo | F1 de respuesta |
|---|---|---|---|---|---|
| Artículos aleatorios del dump de entrenamiento (herramienta offline) | 200 | 100% | 98% | 94% | 0,94 |
| La búsqueda nunca devuelve el artículo (debe leerlo por título) | 200 | 100% | 66% | 56% | 0,63 |
| Artículos creados después del dump (herramienta en vivo) | 30 | 100% | 93% | 93% | 0,89 |

| Manejo de fallos | Preguntas | Herramienta invocada | Respuesta esperada |
|---|---|---|---|
| Artículo inexistente (debe decir que no encontró nada) | 200 | 100% | 84% |
| Todas las llamadas fallan (debe decir que no pudo contactar) | 200 | 100% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (13,8M parámetros, ~55 MB en fp32 o ~28 MB en fp16); la versión ONNX cuantizada de 8 bits ronda los 14 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original se hizo en una AMD Radeon RX 7700 XT con ROCm. Para inferencia basta con CPU o GPU integrada.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en CPU y en navegador.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (WASM/WebGPU), text-generation-inference (tag `text-generation-inference` en el repositorio), y el script `agent.py` del repositorio para el bucle de herramientas.
- Latencia y throughput: no disponibles de forma numérica; el tamaño del modelo permite ejecución interactiva en local, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEW-SLM | 13,8M | 512 | Tool calling sobre Simple English Wikipedia, entrenado desde cero | CC BY-SA 4.0 | Hugging Face, ONNX y navegador |
| SmolLM2-135M | 135M | 8192 | Modelo generalista pequeño | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32768 | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Modelo generalista de 1B | Apache 2.0 | Hugging Face |

Los modelos comparables son generalistas y de mayor tamaño; SEW-SLM no compite en rendimiento general, sino en el patrón específico de recuperación con herramientas y en su reproducibilidad desde cero. No hay datos de benchmarks comunes en la información disponible para comparar de forma directa.

## Limitaciones y advertencias

- A este tamaño el modelo es principalmente un lector de lo que devuelve la herramienta; por sí solo escribe texto simple pero a menudo inexacto. No debe usarse para datos factuales sin un resultado de herramienta.
- Solo maneja preguntas únicas del tipo "what/who/where is X" o "tell me (more) about X"; no fue entrenado para chat multi-turno ni para razonamiento sobre varios artículos.
- La precisión de las respuestas depende exclusivamente de la calidad del artículo de Simple English Wikipedia recuperado.
- El contexto es de solo 512 tokens, lo que limita la cantidad de resultado de herramienta que puede procesar.
- El idioma soportado es únicamente inglés simple; no hay capacidades multilingües.
- Licencia CC BY-SA 4.0: impone atribución y compartir igual, lo que condiciona el uso comercial y la distribución de obras derivadas.
- El modelo está entrenado sobre contenido de Wikipedia bajo CC BY-SA 4.0 y no está afiliado ni respaldado por la Wikimedia Foundation; "Wikipedia" es una marca de dicha fundación.
- Riesgo de alucinación elevado fuera del bucle de herramientas, y de respuestas incompletas cuando la búsqueda falla y debe recurrir a la lectura por título (66% de artículo encontrado en ese escenario).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flickwire/sew-slm
- Código, pipeline de entrenamiento y herramientas: https://github.com/Flickwire/sew-slm
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Simple English Wikipedia: https://simple.wikipedia.org
- Dumps de Simple English Wikipedia: https://dumps.wikimedia.org/simplewiki/
