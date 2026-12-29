# AATensorPlay/SoulPlay-27B-W4A16

## Resumen

SoulPlay-27B-W4A16 es la edicion pre-cuantizada a INT4 en pesos con activaciones en BF16 de SoulPlay-27B, un modelo de 27.000 millones de parametros desarrollado por AATensorPlay sobre la base de Qwen/Qwen3.8-27B. Se distribuye en el formato nativo `.mega` (megatensors) de TensorPlay, disenado para ejecutarse en una unica GPU de 24 GB o en aceleradores domesticos MetaX C550 mediante MegaInfer.

El modelo conserva en BF16 las capas de comprension de imagen, los embeddings y las normas, mientras cuantiza los pesos lineales a 4 bits, reduciendo el peso del repositorio a 18,12 GiB frente a los 51,75 GiB de la version BF16. Su enfoque principal es la conversacion multimodal y la inteligencia emocional, con un modo de razonamiento configurable (`reasoning_effort="medium"` por defecto).

Es relevante para desarrolladores que necesitan desplegar un modelo de ~27B multimodal en hardware de consumo o de un solo nodo con 24 GB de VRAM, y para quienes operan en el ecosistema de hardware MetaX en China continental, donde existe un espejo en ModelScope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.8-27B (no se detalla si es densa o MoE) |
| Parametros totales | 27B (segun la denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16); vision, embeddings y normas en BF16 |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mega` (megatensors / compressed-tensors); la edicion GGUF existe en repositorio separado |

Datos adicionales: tamano del repositorio 19,5 GB; tamano de los pesos segun la model card 18,12 GiB; descargas 177; creado el 2026-12-26 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B y se cuantiza con la herramienta TensorPlay Mega, ejecutada sobre GPU MetaX C550. La cuantizacion es W4A16: los pesos de las capas lineales se almacenan en INT4, mientras que las activaciones se mantienen en BF16. Las capas multimodales de vision, los embeddings y las operaciones de normalizacion se conservan integras en BF16, lo que preserva la calidad de la comprension de imagen.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. Tampoco detalla mecanismos tecnicos como decodificacion especulativa o atencion lineal. El modelo incorpora un parametro de esfuerzo de razonamiento (`reasoning_effort`, valor por defecto `medium`), lo que sugiere un modo de pensamiento configurable explicito; la model card menciona etiquetas think como parte del formato de razonamiento, aunque no se especifican detalles de su implementacion.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Comprension multimodal de imagenes (image understanding), conservada en BF16.
- Inteligencia emocional y conversacion empatica, evaluada con EQ-Bench.
- Razonamiento configurable mediante `reasoning_effort`, con nivel `medium` por defecto.
- Compatibilidad con API compatible con OpenAI a traves de `megainfer-server`.
- Conexion desde clientes de escritorio y moviles (LM Studio, PocketPal AI, ChatterUI) mediante el endpoint OpenAI-compatible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Chat de compania y apoyo emocional: el modelo esta orientado a conversacion con inteligencia emocional y obtiene 76,80 en EQ-Bench (50 items), por lo que resulta adecuado para asistentes conversacionales en chino e ingles desplegados en una sola GPU de 24 GB.
- Atencion al cliente con entrada de imagenes: al mantener la torre de vision en BF16, puede procesar capturas, fotos de productos o documentos enviados por el usuario dentro de un flujo conversacional.
- Despliegue en hardware de chincheta 24 GB: con 18,12 GiB en `.mega`, se puede servir el modelo completo en una RTX 4090, A6000 o una MetaX C550 sin paralelismo de tensor.
- Integracion en aplicaciones de escritorio y moviles: `megainfer-server` expone una API compatible con OpenAI que LM Studio, PocketPal AI o ChatterUI pueden consumir, permitiendo usar la GPU de un PC como backend de clientes ligeros.
- Inferencia en entornos con requisitos de soberania de datos en China: la disponibilidad en ModelScope y el soporte de GPU MetaX C550 permiten despliegues sin depender de hardware NVIDIA.
- Investigacion en cuantizacion W4A16: el repositorio sirve como referencia para evaluar la perdida de calidad al cuantizar a INT4 un modelo multimodal de 27B, comparando contra la version BF16 publicada.
- Prototipado rapido de interfaces conversacionales: con la API OpenAI-compatible se puede sustituir un modelo en la nube por este modelo local sin reescribir el codigo cliente.

## Benchmarks y rendimiento

| Modelo | Precision | EQ-Bench (50) | Parse Rate | MAE (↓) |
|---|---|---|---|---|
| SoulPlay-27B | BF16 | 76,80 | 100% (50/50) | 1,160 |
| OmniDimen/OmniDimen-e | BF16 | 73,60 | 100% (50/50) | 1,320 |
| OmniDimen/OmniDimen-e | Q4_K_M | 72,80 | 98% (49/50) | no disponible |

Las evaluaciones se realizaron con ajustes deterministas identicos (`temperature=0.0`, `max_tokens=2048`) sobre el conjunto oficial EQ-Bench de 50 items. La model card no publica resultados del propio SoulPlay-27B-W4A16 en EQ-Bench, solo del modelo base en BF16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 24 GB para cargar los 18,12 GiB de pesos en `.mega` con margen para KV cache y activaciones; funciona en una unica GPU de 24 GB segun la model card.
- GPU recomendadas: NVIDIA Ampere o superior para MegaInfer; GPU domesticas MetaX C550 como plataforma de referencia de construccion.
- GPU de consumo: si cabe en tarjetas de 24 GB como la RTX 4090 o RTX 3090; no se indica compatibility con tarjetas de menos VRAM en este formato.
- Opciones de despliegue: MegaInfer (inferencia offline y servidor `megainfer-server` con API OpenAI-compatible) para `.mega`; alternativamente, `llama.cpp` y Ollama mediante el repositorio separado AATensorPlay/SoulPlay-27B-GGUF con el proyector de vision `mmproj-F16`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere la instalacion de `megatensors` (`pip install megatensors`) para usar el formato `.mega`.
- Dependencias de cliente: LM Studio, PocketPal AI o ChatterUI apuntando a `http://<host>:8000/v1` con nombre de modelo `SoulPlay-27B-W4A16`.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | EQ-Bench (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulPlay-27B-W4A16 | 27B | W4A16 (INT4/BF16) | no disponible para la version cuantizada (76,80 en BF16) | Apache-2.0 | Hugging Face y ModelScope |
| SoulPlay-27B | 27B | BF16 | 76,80 | Apache-2.0 | Hugging Face y ModelScope |
| OmniDimen/OmniDimen-e (BF16) | no disponible | BF16 | 73,60 | no disponible | no disponible |
| OmniDimen/OmniDimen-e (Q4_K_M) | no disponible | Q4_K_M | 72,80 | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre contexto, parametros y licencia de OmniDimen-e en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran idiomas chino e ingles; el rendimiento en castellano no esta documentado.
- La evaluacion publicada cubre unicamente EQ-Bench; no hay datos de codigo, matematicas, razonamiento general ni seguimiento de instrucciones.
- No se ha publicado la longitud de contexto, dato critico para dimensionar KV cache y aplicaciones de contexto largo.
- La model card no documenta sesgos conocidos ni tasa de alucinacion del modelo.
- La version W4A16 no tiene resultados propios en EQ-Bench; el rendimiento de la cuantizacion INT4 frente a BF16 no esta medido en la informacion disponible.
- Requiere tooling especifico: el formato `.mega` necesita `megatensors`/MegaInfer, por lo que no es directamente compatible con vLLM, TGI o `llama.cpp` sin conversion al formato GGUF alternativo.
- El modelo se construyo sobre MetaX C550; no se documenta el rendimiento en NVIDIA en terminos de latencia o throughput.
- Licencia Apache-2.0: permite uso comercial segun los terminos de la licencia, aunque no se detallan restricciones adicionales del autor del modelo base.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- Modelo base BF16: https://huggingface.co/AATensorPlay/SoulPlay-27B
- Edicion GGUF y vision: https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- Espejo en ModelScope: https://modelscope.cn/models/TensorPlay/SoulPlay-27B-W4A16
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- TensorPlay Mega: https://www.tensorplay.cn/
- MegaInfer (repositorio): https://github.com/ohtensorplay/megainfer
- Organizacion TensorPlay en GitHub: https://github.com/ohtensorplay
- Blog de publicacion (ingles): https://blog.tensorplay.cn/en/posts/soulplay-27b-tensorplay-mega/
- Blog de publicacion (chino): https://blog.tensorplay.cn/zh/posts/soulplay-27b-tensorplay-mega/
- Blog de ingenieria: https://blog.tensorplay.cn/
- Sitio de SoulPlay: https://soul.tensorplay.cn/
- Guia de despliegue: https://soul.tensorplay.cn/deploy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
