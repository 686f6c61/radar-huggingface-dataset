# IvmeLabs/Ivme-Conversate-v3.1-Instruct

## Resumen

İvme-Conversate-v3.1-Instruct es la versión afinada para chat del modelo base İvme-Conversate-v3.1-Base, un modelo de lenguaje decoder-only de tan solo 24.956.480 parámetros desarrollado por IvmeLabs. Se ha entrenado mediante supervisión fina (SFT) sobre el modelo base para seguir un formato de conversación sencillo, dar respuestas cortas que terminan por sí solas, realizar aritmética básica en forma escrita y responder de manera segura ante peticiones de autolesión o claramente dañinas.

El modelo emplea una arquitectura transformer decoder-only de 16 capas, dimensión oculta 320, FFN SwiGLU de 864 y 8 cabezas de atención (dimensión de cabeza 40), con atención completa que incorpora QK-Norm y XSA (Exclusive Self-Attention, arXiv:2603.09078). Usa RoPE con theta 10.000, vocabulario BPE de 16.000 tokens con dígitos atómicos, embeddings de entrada/salida atados y una longitud de contexto de 1024 tokens.

Su relevancia radica en ser un modelo extremadamente pequeño (25M de parámetros) que cabe en cualquier hardware, con licencia Apache 2.0 y código de arquitectura personalizado incluido en el repositorio. Está pensado para conversaciones cortas y amistosas, no para razonamiento multi-paso ni para tareas que requieran precisión factual, tal y como advierte el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 16 capas, hidden 320, SwiGLU FFN 864, 8 cabezas (head dim 40), atención completa con QK-Norm y XSA (Exclusive Self-Attention) |
| Parámetros totales | 24.956.480 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en float32; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 16 capas con dimensión oculta 320, FFN SwiGLU de 864 y 8 cabezas de atención de dimensión 40. Emplea atención completa con QK-Norm y XSA (Exclusive Self-Attention, descrita en arXiv:2603.09078), posiciones RoPE con theta 10.000, vocabulario BPE de 16.000 tokens con dígitos atómicos y embeddings de entrada/salida atados. La arquitectura no forma parte de la librería `transformers`, por lo que el código se distribuye en el repositorio y requiere `trust_remote_code=True`. No dispone de KV cache: cada token nuevo re-ejecuta el contexto completo.

El entrenamiento consistió en SFT sobre el modelo base, con aproximadamente 94,8M tokens por época, de los cuales 51,5M portaban pérdida (calculada solo sobre las respuestas del asistente y el `<|endoftext|>` posterior; los prompts se enmascaran). Los ejemplos se empaquetaron en secuencias de 1024 tokens sin dividirlos. Los datos provienen de smol-smoltalk (128.225 conversaciones, 44,0M tokens), OpenThink hybrid (42.960 conversaciones con repetición ×2, 10,9M tokens), LibreMath-v1 (52.137 conversaciones, 6,6M tokens), everyday-conversations-llama3.1-2k (2.260 conversaciones con repetición ×5, 2,2M tokens), un conjunto de seguridad escrito a mano (2.522 ejemplos, 0,16M tokens) y chats casuales cortos más aritmética (2.224 ejemplos, 0,07M tokens). Se eliminaron subconjuntos como `longalign`, `smol-summarize-5k`, `self-oss-instruct`, respuestas que mencionaban "SmolLM", filas de OpenThink con soluciones inconsistentes y elementos `find_the_mistake` de LibreMath. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con respuestas cortas y autocontenidas.
- Conversación multi-turno breve siguiendo un formato de chat de texto plano (`User:`, `System:`, `Assistant:`).
- Aritmética básica en forma escrita (por ejemplo, "5 + 5 = 10.").
- Respuestas seguras ante peticiones de autolesión y solicitudes claramente dañinas, gracias al conjunto de seguridad incluido en el entrenamiento.
- Manejo de instrucciones simples y preguntas cotidianas.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso de forma fiable (el autor lo indica explícitamente).
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Chatbot de demostración y prototipado: permite validar pipelines de conversación y plantillas de chat en entornos con recursos mínimos, ya que el modelo ocupa 0,1 GB en disco y se ejecuta en CPU sin problemas.
- Asistente conversacional embebido en dispositivos de bajos recursos: su tamaño de 25M de parámetros y su contexto de 1024 tokens lo hacen adecuado para integrarse en aplicaciones de IoT o entornos sin GPU.
- Generación de respuestas cortas en inglés para formularios o FAQs: el modelo produce replies breves que terminan por sí solas, lo que simplifica el post-procesado en flujos de atención al cliente simples.
- Ejercicios de aritmética elemental: puede resolver sumas y operaciones sencillas en formato escrito, útil para herramientas educativas básicas o tests de razonamiento numérico.
- Filtrado y respuesta segura en moderación de contenido: el conjunto de seguridad entrenado le permite rechazar peticiones dañinas o de autolesión en contextos de chat controlados.
- Investigación y educación en modelos pequeños: sirve como caso de estudio de arquitecturas XSA y QK-Norm, y para experimentar con SFT en modelos de menos de 30M de parámetros con licencia permisiva.
- Pruebas de integración con `transformers` y `trust_remote_code`: útil para validar flujos de carga de código personalizado en pipelines de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (modelo de 0,1 GB en disco); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (pipeline de text-generation o `generate()` directo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber versiones GGUF ni cuantizaciones publicadas, estas opciones no están disponibles de forma directa.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que al no tener KV cache cada token re-ejecuta el contexto completo, pero a 25M de parámetros sigue siendo rápido y el consumo de memoria es bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| İvme-Conversate-v3.1-Instruct | 24.956.480 | 1024 | Apache 2.0 | Inglés | Hugging Face (transformers, custom code) |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | Apache 2.0 | Inglés | Hugging Face (transformers, GGUF) |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 135M | 8192 | Apache 2.0 | Inglés | Hugging Face (transformers, GGUF) |
| Qwen2.5-0.5B-Instruct | 494M | 32768 | Apache 2.0 | Multilingüe | Hugging Face (transformers, GGUF) |

Los modelos comparables de la misma categoría (small language models) tienen más parámetros y mayor contexto, pero İvme-Conversate-v3.1-Instruct destaca por su tamaño extremadamente reducido y su licencia permisiva. No se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El autor advierte que el modelo a menudo se equivoca en datos factuales y no puede realizar razonamiento multi-paso de forma fiable.
- No es AGI ni un modelo de propósito general; su uso está limitado a conversaciones cortas y amistosas.
- Contexto muy limitado (1024 tokens), lo que restringe conversaciones largas y documentos extensos.
- Solo soporta inglés; no hay capacidades multilingües.
- Sin KV cache: las generaciones largas se ralentizan progresivamente al re-ejecutar el contexto completo en cada token.
- Riesgo de alucinación elevado por su tamaño reducido y su entrenamiento centrado en conversación y aritmética básica.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al entrenarse con smol-smoltalk y otros datasets, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de usarlo en producción.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita su despliegue en herramientas como llama.cpp u Ollama sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Instruct
- Modelo base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset OpenThink: https://huggingface.co/datasets/slmconsortium/OpenThink
- Dataset LibreMath-v1: https://huggingface.co/datasets/opencerebral/LibreMath-v1
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
