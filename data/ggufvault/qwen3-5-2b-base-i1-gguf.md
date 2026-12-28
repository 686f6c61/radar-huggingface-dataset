# ggufvault/Qwen3.5-2B-Base-i1-GGUF

## Resumen

Qwen3.5-2B-Base-i1-GGUF es una redistribución cuantizada del modelo base Qwen/Qwen3.5-2B-Base, publicada por ggufvault el 21 de diciembre de 2026. Se trata de un paquete de archivos GGUF en cuantización IQ4_XS construidos con llama.cpp, pensados para despliegue local mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI, además de ser compatible con transformers.

El modelo subyacente pertenece a la familia Qwen3.5 y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, lo que deja abierta la puerta a entradas de tipo imagen y vídeo según la etiqueta `image-text-to-text` y la plantilla Jinja embebida (que admite esos tipos en el contenido), aunque la tarea principal declarada es text-generation con formato conversacional ChatML. Cuenta con 1.942.653.248 parámetros en los metadatos del Hub (2,27B según la model card) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo Qwen3.5 de ~2B en hardware de consumo, con cuantización de tipo no lineal protegida con tensores Q8_0 en salida y embeddings, calibrada con un corpus mixto de chat, herramientas, razonamiento matemático y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, base Qwen3.5) |
| Parametros totales | 1.942.653.248 (metadatos Hub) / 2,27B (model card) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (edición i1-GGUF con iMatrix); existen Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/Qwen3.5-2B-Base-GGUF |
| Idiomas soportados | no disponible (campo de idiomas no informado en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI); etiqueta transformers |
| Tamaño del repo | 1,4 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Perfil de cuantizacion | Protegido por tensores (`kaggle_27b_q8`, corpus de referencia `bartowski_v6`) |
| Descargas / likes | 1.323 descargas / 0 likes |

## Arquitectura y entrenamiento

La cuantización se realiza sobre Qwen/Qwen3.5-2B-Base con la herramienta llama.cpp. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer con soporte multimodal en la plantilla de chat (etiquetas de visión para imagen y vídeo: `vision_start`, `image_pad`, `video_pad`, `vision_end`). No se han publicado detalles de la arquitectura interna del modelo base (tipo de atención, número de capas, configuración de expertos) en la información disponible.

El proceso de cuantización utiliza cuantizaciones no lineales compactas IQ* con protección de los tensores de salida y de embeddings en Q8_0 bajo el perfil `kaggle_27b_q8`, calibradas con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, uso de herramientas, código y cadena de pensamiento). La composición exacta del conjunto de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No hay información sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO) en este repositorio.

## Capacidades

- Generación de texto conversacional en formato ChatML con soporte para modo de pensamiento ("thinking-ready").
- Soporte de tool calling / function calling, con plantilla Jinja específica para invocar funciones en formato `<tool_call><function=...>` con parámetros nombrados.
- Plantilla multimodal que acepta imágenes y vídeos en los mensajes (etiquetas `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), según la plantilla embebida y la etiqueta `image-text-to-text`.
- Compatibilidad con endpoints compatibles (`endpoints_compatible`).
- El corpus de calibración y la plantilla sugieren cobertura de razonamiento matemático (gsm8k) y código Python, aunque no hay evaluación publicada en este repo que lo cuantifique.
- No hay información declarada sobre capacidades de audio ni sobre límites exactos de contexto.

## Casos de uso

- Asistente conversacional local de bajo coste: el modelo, cuantizado a IQ4_XS (~1,4 GB el repo), puede servir respuestas multi-turno en aplicaciones de escritorio con LM Studio o Jan, manteniendo el modelo completo en memoria de una GPU de gama media o incluso en CPU.
- Agentes con function calling en local: la plantilla ChatML con soporte de herramientas permite integrar el modelo en pipelines que llamen a APIs internas, bases de datos o scripts Python, con control total de la privacidad y sin dependencia de servicios en la nube.
- Generación de código en entornos de desarrollo integrado: el corpus de calibración incluye `python_code_instructions_18k_alpaca`, lo que resulta adecuado para autocompletado y generación de scripts en herramientas con Open WebUI o extensiones locales de Ollama.
- Razonamiento matemático asistido: el dataset de calibración de gsm8k indica que el modelo se ha optimizado para tareas de cálculo de paso a paso, útil en tutores educativos o validación de cálculos sencillos dentro de flujos internos.
- Procesamiento de imágenes en local: gracias a la plantilla multimodal con etiquetas de visión, el modelo puede emplearse en tareas de descripción o extracción de contenido en herramientas que pasen las imágenes como entrada; el despliegue depende del soporte de `image_pad` y `video_pad` en la versión de llama.cpp usada.
- Servicio de chat en dispositivo (edge): al ocupar ~1-1,4 GB en disco y disponer de cuantizaciones Q4_K_M/Q5_K_M alternativas, se puede desplegar en Raspberry Pi con accelerador, mini-PCs o portátiles sin GPU dedicada para tareas de asistencia offline.
- Integración en entornos con requisitos de privacidad: al ejecutarse completamente on-premise bajo Apache 2.0, es apropiado para prototipos internos donde no se puedan enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,4 GB en IQ4_XS; en la práctica hay que añadir el contexto KV. No hay datos oficiales de VRAM por cuantización en la información suministrada, pero con 2,27B parámetros se mueve entre ~1,3 GB y ~2 GB en Q4/IQ4 y ~2-3 GB en Q8_0/Q6_K, más la caché KV.
- GPU recomendadas: por el tamaño del modelo, corre holgadamente en RTX 3060 (12 GB), RTX 4060 (8-16 GB), RTX 4090 (24 GB) y cabe en cualquier A10/A100/H100; no requiere GPUs de centro de datos.
- Cabe en consumer GPU: sí, en cualquier GPU con ≥4 GB de VRAM en cuantizaciones IQ4/Q4; incluso en GPUs integradas modernas con offload parcial.
- Opciones de despliegue: llama.cpp (motor de referencia), Ollama, LM Studio, Jan, Open WebUI; también `transformers` según la librería declarada, aunque el formato es GGUF.
- Latencia y throughput: no disponibles (no publicados en la información suministrada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base (original) | 1,94-2,27B | no disponible | apache-2.0 | safetensors / transformers | Pesos originales sin cuantizar |
| Qwen3.5-2B-Base-GGUF (ggufvault) | 1,94-2,27B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quants estándar del mismo autor |
| Qwen3.5-2B-Base-i1-GGUF (este) | 1,94-2,27B | no disponible | apache-2.0 | GGUF (IQ4_XS) | iMatrix, tensores Q8_0 protegidos, plantilla ChatML multimodal |

No se dispone en la información suministrada de datos sobre modelos comparables de terceros (por ejemplo, otros Qwen3 de 1-3B o alternativas de tamaño similar).

## Limitaciones y advertencias

- No se han publicado benchmarks; el rendimiento real es desconocido y las afirmaciones sobre calidad deben tomarse con cautela.
- La model card solo aporta la información del proceso de cuantización; no describe los sesgos, la composición de idiomas ni el cumplimiento de seguridad del modelo base.
- El campo de idiomas del Hub no está informado, por lo que la calidad multilingüe no está garantizada en el repositorio.
- Riesgo de alucinación: inherente a un modelo de ~2B; no hay datos de evaluación que lo cuantifiquen.
- La etiqueta `image-text-to-text` y la plantilla multimodal indican soporte de visión, pero el repo no incluye el modelo de visión (posiblemente se delega en el modelo base) ni se ha verificado en esta información; su funcionamiento depende del runtime GGUF y del soporte de `image_pad`.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; para tareas críticas se recomienda consultar las cuantizaciones K-quants estándar del repositorio hermano.
- Licencia Apache 2.0 permite uso comercial, pero al ser una redistribución de un modelo de terceros conviene revisar los términos del repositorio original Qwen/Qwen3.5-2B-Base antes de explotarlo en producción.
- El modelo es de12月底-2026; no hay garantías de mantenimiento del repositorio por parte del autor.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio hermano de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
