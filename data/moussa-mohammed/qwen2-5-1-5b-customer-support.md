# Moussa-Mohammed/qwen2.5-1.5b-customer-support

## Resumen

Moussa-Mohammed/qwen2.5-1.5b-customer-support es un ajuste fino del modelo Qwen2.5-1.5B-Instruct de Alibaba, especializado en tareas de atencion al cliente. Lo desarrolla el usuario independiente Moussa-Mohammed y se distribuye con licencia Apache 2.0. El modelo parte de la version cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit) y se ha reentrenado y exportado en FP16, con 1.543.714.304 parametros totales.

El objetivo declarado es ofrecer un modelo conversacional ligero y desplegable en hardware modesto para flujos de soporte: respuestas multi-turno, tono controlado y bajo coste de inferencia. Al derivar de Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5 con atención de causalidad estandar, aunque la model card no detalla la longitud de contexto efectiva tras el ajuste.

La relevancia es practica: un modelo de 1.5B en FP16 ocupa aproximadamente 3,1 GB, lo que permite ejecutarlo en GPUs de consumo y en entornos de CPU con cuantizacion adicional. No obstante, la informacion publicada es muy escasa (0 descargas, 0 likes, sin benchmarks ni dataset descrito), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Pesos publicados en FP16; admite cuantizacion posterior a GGUF/AWQ/GPTQ (no documentada por el autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Qwen2.5-1.5B-Instruct, que a su vez es un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings rotatorios (RoPE). El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, lo que sugiere el uso de LoRA/QLoRA sobre la version 4-bit del modelo base y una posterior fusion y exportacion a FP16. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

La unica innovacion tecnica documentada es el uso del pipeline de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster"). No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones. El contexto efectivo, el tokenizador y la configuracion de generacion no se detallan en la model card, por lo que se asume la configuracion por defecto del modelo base, pero sin confirmacion.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a soporte al cliente.
- Razonamiento basico y respuesta a preguntas, heredado de Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas a nivel basico (capacidad del modelo base, no verificada tras el ajuste).
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base lo soporta, pero el ajuste puede haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo base soporta mas idiomas, pero el ajuste se declara solo en ingles).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con tono controlado, adecuado para FAQs, gestion de pedidos y escalado a agentes humanos.
- Clasificacion y enrutamiento de tickets: con un prompt de sistema adecuado, puede etiquetar la intencion del usuario y derivar al departamento correspondiente.
- Respuestas a preguntas frecuentes: su tamano de 1,5B permite desplegarlo en CPU o GPU de consumo para responder consultas repetitivas con baja latencia.
- Generacion de borradores de respuestas para agentes humanos: el modelo propone una respuesta que el operador revisa y envia, reduciendo el tiempo de redaccion.
- Prototipado rapido de chatbots: al ocupar ~3,1 GB en FP16, cabe en una RTX 3060 de 12 GB y permite iterar en local sin infraestructura cloud.
- Analisis de sentimiento y resumen de conversaciones: puede resumir hilos de soporte y detectar insatisfaccion del cliente para priorizar casos.
- Entornos con requisitos de privacidad: al ser desplegable on-premise, evita enviar datos de clientes a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: ~3,1 GB solo para pesos; con overhead de activaciones y KV cache, ~4-5 GB para contextos moderados.
- VRAM estimada en cuantizacion 4-bit (GGUF/AWQ): ~1-1,5 GB, apta para GPUs de 4 GB o incluso CPU.
- GPU recomendadas: RTX 3060/4060 (12/8 GB), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con >=6 GB en FP16 es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas en FP16, y en 4 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (tras conversion a GGUF), endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; para un modelo de 1,5B se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moussa-Mohammed/qwen2.5-1.5b-customer-support | 1,5B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente a su base Qwen2.5-1.5B-Instruct, que es mas maduro, tiene contexto confirmado y esta ampliamente validado. La ventaja del ajuste seria la especializacion en soporte, pero no hay evidencia publica que la respalde.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: alto en un modelo de 1,5B, especialmente en dominios especializados; no se ha evaluado tras el ajuste.
- Limitaciones de contexto o idioma: solo se declara ingles; el contexto efectivo no esta confirmado y el ajuste puede haberlo reducido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveats para produccion: 0 descargas y 0 likes, sin benchmarks, sin dataset descrito y con una model card minima; no hay evidencia de calidad. Se recomienda evaluar exhaustivamente antes de desplegar y considerar el modelo base como alternativa mas fiable.
- El ajuste se realizo sobre una version 4-bit y se exporto a FP16, lo que puede introducir perdida de precision respecto al entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/Moussa-Mohammed/qwen2.5-1.5b-customer-support
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
