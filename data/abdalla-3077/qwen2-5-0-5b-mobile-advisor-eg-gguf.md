# abdalla-3077/Qwen2.5-0.5B-Mobile-Advisor-EG-GGUF

## Resumen

Qwen2.5-0.5B-Mobile-Advisor-EG-GGUF es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, desarrollado por el usuario abdalla-3077. Su proposito es asistir a usuarios en Egipto a la hora de elegir un telefono movil, respondiendo en arabe egipcio coloquial y recomendando dispositivos segun presupuesto y necesidades (camara, bateria, gaming). Resuelve un nicho muy concreto: un asistente conversacional de dominio restringido, en un dialecto arabe especifico y lo bastante pequeno como para ejecutarse en local sobre CPU.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-0.5B original, con aproximadamente 494 millones de parametros y una ventana de contexto declarada de 32K tokens. Se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, con un tamano de repositorio de unos 0.4 GB, lo que permite desplegarlo en hardware modesto mediante llama.cpp u Ollama.

Su relevancia es practica y no competitiva: demuestra el patron de especializacion de modelos pequenos para tareas verticales y despliegue en el dispositivo (on-device), con licencia Apache 2.0. No obstante, en el momento de la consulta el repositorio no registra descargas ni likes, y no se han publicado benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 (~0.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (declarado en la model card); el ejemplo de uso emplea n_ctx=2048 |
| Tipos de cuantizacion | Q4_K_M (4 bits); el repositorio solo incluye ese archivo |
| Idiomas soportados | Arabe (etiqueta `ar`), con enfasis en dialecto egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico fichero `Qwen2.5-0.5B-Instruct.Q4_K_M.gguf`, ~400 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 24 capas con atencion causal estandar, mecanismo de atencion con RoPE y tokenizador BPE multilingue de la familia Qwen2.5. El ajuste fino se realizo con Unsloth, segun indica el autor, y el resultado se convirtio a GGUF para su uso con llama.cpp. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT sobre datos propios.

Tampoco se detalla ninguna innovacion tecnica adicional mas alla de las heredadas del modelo base (por ejemplo, soporte de plantillas de chat Jinja para tool calling, segun el flag `--jinja` que aparece en los ejemplos de uso). La model card no documenta hiperparametros, epocas ni estrategia de cuantizacion mas alla de Q4_K_M.

## Capacidades

- Generacion de texto conversacional en arabe, con orientacion al dialecto egipcio.
- Recomendacion de telefonos moviles segun presupuesto y necesidades (camara, bateria, gaming).
- Conversacion multi-turno dentro del dominio de asesoria de compra de moviles.
- Soporte de plantillas de chat compatibles con llama.cpp (`--jinja`) y servidor local compatible con la API de OpenAI.
- Capacidades multilingues: hereda el tokenizador multilingue de Qwen2.5, pero el ajuste esta orientado al arabe; el rendimiento en otros idiomas no esta documentado.
- No se documentan capacidades de vision, audio, tool calling nativo verificado ni modo de razonamiento explicito (etiquetas think) en este fine-tune.

## Casos de uso

- Asistente de compra de moviles en tienda o app: el modelo responde en arabe egipcio a preguntas como "quiero un movil con buena camara por 10.000 libras", usando su contexto de 32K para mantener el historial de preferencias del usuario.
- Chatbot de atencion al cliente para una tienda de telefonia en Egipto: gestiona conversaciones multi-turno sobre modelos, presupuestos y caracteristicas, ejecutandose en local sin coste de API.
- Demo educativa de fine-tuning de modelos pequenos: sirve como ejemplo reproducible de especializacion de Qwen2.5-0.5B con Unsloth y exportacion a GGUF.
- Prototipo on-device: al ocupar ~400 MB en Q4_K_M, puede integrarse en aplicaciones de escritorio o moviles con llama.cpp u Ollama para asesoria offline.
- Filtro previo en un pipeline de recomendacion: el modelo puede clasificar y reformular consultas de usuarios antes de pasarlas a un sistema de recomendacion basado en catalogo real.
- Pruebas de robustez de asistentes en dialecto: util para evaluar como se comporta un modelo pequeno ante variaciones del arabe egipcio en tareas de dominio cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero Q4_K_M (~400 MB) mas overhead de contexto; con n_ctx=2048 el consumo es minimo.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer y en CPU: es uno de los puntos fuertes del modelo por su tamano de 0.5B.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`), llama-cpp-python; no se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; al ser un modelo de 0.5B en 4 bits, se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Mobile-Advisor-EG-GGUF | ~0.49B | 32K (declarado) | Apache 2.0 | GGUF Q4_K_M | Fine-tune de dominio, arabe egipcio |
| Qwen2.5-0.5B-Instruct | ~0.49B | 32K | Apache 2.0 | Safetensors, GGUF | Modelo base generalista |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32K | Apache 2.0 | Safetensors, GGUF | Mayor capacidad general, mas recursos |
| SmolLM2-360M-Instruct | ~0.36B | 8K (segun version) | Apache 2.0 | Safetensors, GGUF | Alternativa pequena generalista, no especializada en arabe |

La comparativa se basa en caracteristicas publicas de los modelos; no hay datos de rendimiento del fine-tune para comparar calidad.

## Limitaciones y advertencias

- Precios, disponibilidad y modelos del mercado egipcio cambian con frecuencia; el modelo solo conoce lo que hubiera en sus datos de entrenamiento.
- Con 0.5B parametros, puede inventar especificaciones o precios; la propia model card recomienda verificar con un minorista o el fabricante.
- Las respuestas fuera del dominio de asesoria de moviles pueden ser poco fiables.
- No esta pensado como asistente general ni como unica fuente para una decision de compra.
- El ajuste esta orientado al arabe egipcio; el rendimiento en arabe estandar moderno u otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud de datos de producto.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdalla-3077/Qwen2.5-0.5B-Mobile-Advisor-EG-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Perfil del autor: https://huggingface.co/abdalla-3077
