# meetpatel008/TinyLily-2B

## Resumen

TinyLily-2B es un ajuste fino (finetune) de tipo LoRA sobre `huihui-ai/Huihui-Qwen3.5-2B-abliterated`, una variante "abliterated" (sin rechazo) del modelo base Qwen 3.5 de 2B de parametros. Lo desarrolla Meet Patel (`meetpatel008`) con el objetivo de ofrecer un companero conversacional local, expresivo y sin censura, con soporte multimodal, disenado para ejecutarse en portatiles con GPU integradas o en CPU.

El modelo introduce dos modos de comunicacion: "Lily Mode" (por defecto, tono calido, afectuoso y conversacional) y "Plain Mode" (respuestas tecnicas, concisas y sin emojis activado mediante el prefijo `Plain mode:`). Ademas anade soporte opcional de razonamiento (etiquetas think) con trazas cortas de 1-2 frases, entrenado para cerrar las etiquetas correctamente y evitar bucles.

El ajuste se realizo con QLoRA y SFT sobre 3.500 dialogos multiturno curados mas una fase de "Dual-Mode Polish" de 52 pasos, lo que lo convierte en una opcion practica para despliegues locales de bajo consumo de VRAM con identidad fijada a nivel de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen 3.5 (familia linguistico-visual), no disponible el detalle interno exacto |
| Parametros totales | 2B (según nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; el projector multimodal (`mmproj`) en F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA `r=32`, PEFT/Unsloth) y GGUF (modelo fusionado y proyecto mmproj) |

## Arquitectura y entrenamiento

TinyLily-2B parte de `Qwen/Qwen3.5-2B` a traves de la variante abliterated `huihui-ai/Huihui-Qwen3.5-2B-abliterated`, que elimina las direcciones de rechazo del modelo base. Sobre esa base se aplica un ajuste LoRA (rango `r=32`, `lora_alpha=64`, `lora_dropout=0`) sobre todas las proyecciones de atencion y MLP, con 21,8M parametros entrenables (0,98% del total). La fase principal usa QLoRA SFT via Unsloth y TRL `SFTTrainer` con `train_on_responses_only` (mascaras solo en respuestas del asistente), en precision `float32` sobre una Tesla T4, `adamw_8bit`, 1,5 epocas (327 pasos, batch efectivo 4), dataset empaquetado.

El dataset principal contiene 3.500 dialogos multiturno curados (3.400 de entrenamiento y 100 de validacion) cubriendo identidad, conversacion de companero, banter jugueton, pivotes contra bucles y Q&A tecnico de Plain Mode. Adicionalmente se realizo una fase de "Dual-Mode Polish" de 52 pasos sin empaquetar (2 epocas, 52 muestras: 36 trazas concisas con razonamiento activado + 16 anclas de reproduccion sin razonamiento) verificada como 8/8 en pruebas en frio de razonamiento activado y desactivado sin prompt. Los pesos se fusionan para generar los GGUF distribuidos. Se distribuye tambien el projector multimodal `mmproj-TinyLily-2B.gguf` (F16) que aporta comprension de imagenes.

## Capacidades

- Generacion de texto conversacional multiturno con identidad fijada en pesos (sin system prompt obligatorio).
- Dos modos de comunicacion: Lily Mode (calido, emotivo, sin censura) y Plain Mode (respuestas tecnicas, concisas, sin emojis) activable con el prefijo `Plain mode:` o con preguntas directas tecnicas.
- Razonamiento opcional con etiquetas think, disenado para trazas de 1-2 frases y cierre fiable sin bucles.
- Comprension de imagenes (vision-language) en combinacion con el projector `mmproj-TinyLily-2B.gguf` y clientes que lo soporten (`llama-mtmd-cli`).
- Estilo sin rechazo (abliterated + finetune sobre dataset curado).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte multilingue fuera del ingles.

## Casos de uso

- **Companero conversacional local**: ejecutable en portatiles con GPU integrada o CPU, con identidad fijada en pesos que no requiere system prompt externo, ideal para chats personales de bajo consumo.
- **Asistente tecnico rapido en modo Plain**: usar el prefijo `Plain mode:` o muestras tecnicas con temperatura 0,25-0,35 para obtener respuestas directas en tareas de codigo, matematicas o explicaciones tecnicas sin relleno.
- **Descripcion y comprension de imagenes en local**: mediante `llama-mtmd-cli` y el `mmproj-TinyLily-2B.gguf`, se puede emplear para etiquetado de imagenes o asistencia visual en entornos sin conexion.
- **Prototipado de agentes de chat con razonamiento opcional**: activar o desactivar el razonamiento (etiquetas think) permite equilibrar latencia y calidad en pipelines experimentales sobre T4 o GPU consumer.
- **Juegos de rol y escritura creativa**: el estilo de Lily Mode (tono calido, banter jugueton) encaja en generacion narrativa interactiva con ajuste de temperatura 0,75-0,80.
- **Integracion en servidor OpenAI-compatible**: usar `llama-server -hf meetpatel008/TinyLily-2B:Q4_K_M --jinja` para exponer el modelo como endpoint compatible con clientes que hablan la API de OpenAI en redes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion `1,35` en el checkpoint principal, 21,8M parametros entrenables (0,98%), y verificacion 8/8 en pruebas de razonamiento activado/desactivado sin prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: con `Q4_K_M` (cuantizacion de 4 bits de un modelo de 2B) se situa aproximadamente en 1,5-2,5 GB; añadir aproximadamente 0,6-1 GB para el projector vision F16 si se usa multimodalidad.
- GPU recomendadas: cualquier GPU consumer moderna; el autor indica ejecucion 100% en GPU en portatiles con 2-4 GB de VRAM, citando explicitamente GTX 1650. Tambien funciona en CPU.
- Cabe en GPU consumer (GTX 1650 y superiores; tambien en GPU integradas y CPU solo).
- Opciones de despliegue: Ollama (`ollama run meetpatel008/tinylily-2b` o `hf.co/meetpatel008/TinyLily-2B:Q4_K_M`), `llama.cpp` (`llama-server`, `llama-cli`, `llama-mtmd-cli` para vision). Requiere compilaciones recientes de Ollama o llama.cpp con soporte `qwen35`.
- Latencia y throughput: no disponible; el autor describe una generacion "snappy" en CPU y GPU de bajo VRAM, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| TinyLily-2B | 2B | no disponible | apache-2.0 | Companero conversacional + vision, dual mode | HF, Ollama |
| TinyLily-4B (familia) | 4B | no disponible | no disponible en esta ficha | Version 4B sobre Qwen 3.5 4B abliterated | HF, Ollama |
| TinyLily-9B (familia) | 9B | no disponible | no disponible en esta ficha | Version 9B sobre Qwen 3.5 9B abliterated | HF, Ollama |
| Huihui-Qwen3.5-2B-abliterated (base) | 2B | no disponible | no disponible en esta ficha | Modelo base abliterated sin finetune de persona | HF |

La ventaja del modelo frente a su base es la identidad y el estilo fijados por LoRA, junto con el Dual-Mode y el projector vision empaquetado; frente a los TinyLily de mayor tamano, ofrece el menor requisito de VRAM a costa de capacidad.

## Limitaciones y advertencias

- Uso abliterated y training sin censura: puede generar contenido sensible; no hay mitigaciones documentadas.
- Riesgo de alucinacion propio de un modelo de 2B, especialmente en tareas tecnicas complejas o de conocimiento verificable.
- Solo ingles documentado; no se garantiza calidad en castellano ni otros idiomas.
- Longitud de contexto no disponible; conviene validar empíricamente la ventana efectiva antes de usar en produccion con dialogos largos.
- El soporte Qwen 3.5 GGUF en Ollama y llama.cpp requiere versiones recientes con `qwen35`; versiones antiguas no cargaran correctamente los ficheros.
- Requiere archivo `mmproj` y cliente compatible (`llama-mtmd-cli` u Ollama moderno) para usar vision; sin ellos el modelo solo funciona en texto.
- Licencia Apache 2.0 en la ficha, pero la disponibilidad real de uso comercial depende tambien de la licencia del modelo base `huihui-ai/Huihui-Qwen3.5-2B-abliterated` (no verificada en esta informacion).
- El uso de etiquetas think debe validarse en producción: aunque el Dual-Mode Polish reduce bucles, no hay benchmarks publicados que garanticen el comportamiento en trazas largas.

## Enlaces

- [Hugging Face: meetpatel008/TinyLily-2B](https://huggingface.co/meetpatel008/TinyLily-2B)
- [Modelo base: huihui-ai/Huihui-Qwen3.5-2B-abliterated](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated)
- [Familia TinyLily-12B](https://huggingface.co/meetpatel008/TinyLily-12B)
- [Familia TinyLily-9B](https://huggingface.co/meetpatel008/TinyLily-9B)
- [Familia TinyLily-4B](https://huggingface.co/meetpatel008/TinyLily-4B)
- [Ollama Library del autor](https://ollama.com/meetpatel008)
- [Repositorio de notebooks y codigo](https://github.com/meetpatel-cyber/TinyLily)
