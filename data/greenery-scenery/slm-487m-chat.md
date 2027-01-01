# greenery-scenery/slm-487m-chat

## Resumen
SLM 487M Chat es un modelo de lenguaje conversacional de pequeno tamano (486.736.896 parametros) desarrollado por greenery-scenery y publicado en Hugging Face. Se trata de un ajuste fino (SFT) orientado a conversaciones con formato ChatML, disenado para ejecutarse en el navegador mediante wllama (GGUF `q4_0`) u ONNX (por defecto `q4_b128`), lo que lo convierte en una opcion practica para inferencia local y en cliente sin GPU dedicada.

El modelo deriva de un checkpoint seleccionado de un proyecto de entrenamiento en JAX (`greenery-nus/jax-chatbot/chat-sft-0-1-from1104:latest-chat`, update 2298) y se distribuye como snapshot mientras el entrenamiento puede seguir en curso. Su contexto de entrenamiento es de 2047 tokens incluyendo el prompt, lo que limita las conversaciones a ventanas relativamente cortas.

Su relevancia actual radica en su enfoque: un modelo sub-500M con exportaciones listas para navegador (GGUF y ONNX cuantizados), orientado a despliegues ligeros. No obstante, la model card advierte explicitamente de que la paridad de compresion no constituye una evaluacion de calidad conversacional, y no se publican datos de benchmarks ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA, 32 capas, RoPE analitico fijo, embeddings de entrada y salida separados |
| Parametros totales | 486.736.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2047 tokens (contexto de entrenamiento, incluyendo prompt) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_0; ONNX: Q4 Compact (bloques de 128), Q4 Balanced (bloques de 32), Q8 (WASM CPU), FP16 (pesos float16, activaciones/caches float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que la conversion no concede nueva licencia; se aplican los terminos del modelo original y de los datos de entrenamiento) |
| Formato de pesos | safetensors (repo), GGUF, ONNX |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer de tipo LLaMA con 32 capas, RoPE analitico fijo (fixed analytical RoPE) y embeddings de entrada y salida separados (no atados). El checkpoint publicado corresponde al ajuste fino por instrucciones `chat-sft-0-1-from1104:latest-chat` en el update 2298 de un proyecto entrenado en JAX; se trata de un snapshot y el entrenamiento podria continuar.

Los datos de conversacion provienen del dataset `greenery-scenery/chat-mix-0.1`, cuyo numero de tokens y composicion detallada no se especifica en la informacion disponible. No se documenta el uso de RLHF o DPO. La model card incluye ficheros `provenance.json` y `validation.json` con identidad de origen y comprobaciones numericas basicas ("numerical smoke checks"), pero aclara que la paridad de compresion no equivale a una evaluacion de calidad como chatbot.

## Capacidades
- Generacion de texto conversacional en formato ChatML (multi-turno).
- Inferencia en navegador mediante wllama (GGUF) y ONNX Runtime Web (Q8 en WASM CPU, FP16, Q4).
- Compatible con llama.cpp mediante los ficheros GGUF.
- Ejecucion local en entornos con recursos limitados gracias a su tamano sub-500M.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso
- Asistente conversacional embebido en una web: el modelo puede ejecutarse en el navegador con wllama + GGUF `q4_0` y responder en conversaciones cortas (hasta 2047 tokens incluyendo prompt), evitando el coste de servidor y manteniendo la privacidad del usuario.
- Chatbot offline en aplicaciones de escritorio o moviles: los ficheros GGUF son compatibles con llama.cpp, lo que permite integrar un asistente local sin conexion en dispositivos con poca VRAM.
- Prototipado de pipelines de chat con ChatML: sirve como modelo de referencia rapido para validar plantillas de prompt y flujos de conversacion antes de escalar a modelos mayores.
- Demos educativas y experimentos de investigacion sobre cuantizacion: al ofrecer F16, Q8_0, Q4_0 en GGUF y Q4/Q8/FP16 en ONNX, permite comparar el impacto de la cuantizacion en un modelo pequeno en condiciones controladas.
- Inferencia en CPU via WASM: la exportacion ONNX Q8 en WASM CPU posibilita desplegar el modelo en entornos sin GPU ni aceleradores, util para aplicaciones ligeras de clasificacion de intenciones o respuestas de FAQ.
- Evaluacion de la paridad de compresion entre runtimes: los ficheros `browser-manifest.json` con tamanos y hashes permiten verificar consistencia numérica entre exportaciones GGUF y ONNX en pipelines de CI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia): aproximadamente 1 GB en F16 para los 486,7M de parametros (solo pesos); ~0,5 GB en Q8_0; ~0,25-0,3 GB en Q4_0 o Q4. Con activaciones y cache KV para 2047 tokens, el uso total es cercano a 1 GB o inferior segun cuantizacion.
- GPU recomendadas: practicamente cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) puede ejecutarlo con holgura; tambien es viable en GPU profesionales (A100, H100) aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, y tambien en CPU via llama.cpp u ONNX WASM.
- Opciones de despliegue: wllama (navegador, GGUF por defecto `q4_0`), llama.cpp (GGUF), ONNX Runtime Web (Q4/Q8/FP16).
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones numericas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SLM 487M Chat | 486.736.896 | 2047 tokens | no disponible | GGUF, ONNX, safetensors | Enfoque navegador; sin benchmarks publicados |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 (segun su model card) | safetensors, GGUF, ONNX | Alternativa sub-200M con licencia permisiva |
| SmolLM-360M | 360M | 2048 tokens | Apache 2.0 (segun su model card) | safetensors, GGUF, ONNX | Tamano comparable; ecosistema y soporte amplios |
| Qwen2.5-0.5B | ~500M | 32K tokens | Apache 2.0 (segun su model card) | safetensors, GGUF | Contexto mucho mayor y cobertura multilingue |

Nota: los datos de los modelos comparables proceden de informacion externa a la fuente proporcionada y pueden variar; no se dispone de benchmarks publicados para SLM 487M Chat, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje sub-500M; la model card no aporta evaluaciones al respecto.
- Limitacion de contexto: 2047 tokens incluyendo el prompt, insuficiente para conversaciones largas o documentos extensos.
- Idiomas: no se especifican; se desconoce el alcance multilingue.
- Licencia: no disponible. La model card indica que la conversion no concede nueva licencia y que se aplican los terminos del modelo original y de los datos de entrenamiento (`chat-mix-0.1`); es necesario revisarlos antes de uso comercial.
- Snapshot de entrenamiento: el checkpoint publicado es un snapshot y el entrenamiento podria continuar, por lo que el comportamiento puede cambiar en versiones posteriores.
- Cuantizacion: Q4_0 es un formato de 4 bits simple (no Q4_K_M), y la model card advierte de que la cuantizacion puede degradar la calidad, especialmente en modelos pequenos.
- Evaluacion de calidad: la paridad de compresion entre exportaciones no constituye una evaluacion de calidad conversacional; no hay benchmarks publicados que respalden el rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/greenery-scenery/slm-487m-chat
- Dataset de datos de chat: https://huggingface.co/datasets/greenery-scenery/chat-mix-0.1
