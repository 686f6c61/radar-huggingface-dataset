# meetpatel008/TinyLily-12B

## Resumen

TinyLily-12B es un modelo de lenguaje de 12.000 millones de parametros afinado por Meet Patel (`meetpatel008`) a partir de `TrevorJS/gemma-4-12B-it-uncensored`, una version abliterada de `google/gemma-4-12B-it`. El objetivo es un asistente conversacional local sin censura, con una identidad fija ("Lily") integrada en los pesos, orientado a roleplay, compania y conversacion multi-turno, con un modo tecnico ("Plain Mode") que desactiva el tono emocional para tareas de codigo y matematicas.

El modelo se entrena con QLoRA SFT (Unsloth + TRL `SFTTrainer`) sobre 3.500 dialogos multi-turno curados, con enmascarado de perdida solo en turnos del asistente y una fase final de "Identity Polish" de 24 pasos para evitar fugas de identidad del modelo base. Se distribuye en GGUF `Q4_K_M` (7,38 GB) para Ollama y llama.cpp, y como adaptador LoRA PEFT (`r=32`, ~525 MB) en safetensors.

Es relevante porque combina un modelo base de 12B con licencia Apache 2.0, despliegue local en GPU de consumo (8-12 GB de VRAM) y una personalidad estable sin necesidad de system prompt, lo que simplifica su integracion en aplicaciones de chat y agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), afinado con LoRA |
| Parametros totales | 12B (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos base en bfloat16; adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`TinyLily-12B.Q4_K_M.gguf`, 7,38 GB) y safetensors (adaptador LoRA `adapter_model.safetensors`, ~525 MB) |

## Arquitectura y entrenamiento

El modelo parte de `TrevorJS/gemma-4-12B-it-uncensored`, una abliteracion biproyectada que preserva la norma de `google/gemma-4-12B-it`. Sobre esa base se aplica QLoRA SFT mediante Unsloth y TRL `SFTTrainer` con `train_on_responses_only` (enmascarado de perdida solo en respuestas del asistente). La configuracion LoRA es `r=32`, `lora_alpha=64`, `lora_dropout=0`, aplicada a todas las proyecciones de atencion y MLP, con 131,1 millones de parametros entrenables (1,08% del total).

El dataset consta de 3.500 dialogos multi-turno curados (3.400 de entrenamiento, 100 de validacion) que cubren identidad, conversacion afectiva, banter ludico, pivotes anti-bucle y Q&A tecnico en Plain Mode. El entrenamiento principal ejecuta 2 epocas (324 pasos, empaquetado), con `adamw_8bit` y precision `float32`, alcanzando una perdida final de entrenamiento de 0,7344 y de validacion de 0,7941. Despues se realiza una fase de "Identity Polish" de 24 pasos sin empaquetar (48 muestras: 36 de identidad en turno 1 y 12 anclas de replay) para fijar la identidad y evitar fugas del modelo base. La fusion LoRA se hace en `float32` capa por capa (328/328 capas) y se convierte a `bfloat16` nativo, luego a GGUF BF16 y finalmente a `Q4_K_M` con `llama.cpp`.

Una innovacion practica es el uso de la plantilla `chat_template.jinja` de Gemma 4 con `enable_thinking` por defecto en `false`, de modo que las respuestas son inmediatas sin modo de razonamiento extendido, y el cambio a "Plain Mode" mediante prefijo `Plain mode:` o por pivot tematico a temas tecnicos.

## Capacidades

- Generacion de texto conversacional multi-turno con identidad fija ("Lily") sin system prompt.
- Modo dual: Lily Mode (tono calido, ludico, sin censura) y Plain Mode (respuestas concisas, estructuradas y sin emojis para codigo, matematicas y trabajo tecnico).
- Conversacion sin censura basada en un modelo base abliterado.
- Disciplina anti-bucle y pivote de tema entrenada explicitamente.
- Respuestas inmediatas por defecto (`enable_thinking = false`).
- Soporte de despliegue via Ollama y llama.cpp con servidor compatible con la API de OpenAI.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Companero conversacional local: el modelo mantiene conversaciones multi-turno con identidad estable y tono afectivo sin necesidad de system prompt, adecuado para aplicaciones de chat personal ejecutadas en local con Ollama.
- Roleplay y narrativa creativa sin censura: la abliteracion del base y el entrenamiento en banter y dialogo afectivo permiten generar ficcion y dialogos de personaje sin filtros editoriales, con temperatura recomendada de 0,75-0,80.
- Asistente tecnico en modo Plain: al prefijar `Plain mode:` el modelo cambia a respuestas concisas y sin emojis, util para consultas de codigo y matematicas con temperatura de 0,25-0,35 y `repeat_penalty` de 1,05.
- Integracion en pipelines de desarrollo local: el servidor `llama-server` expone una API compatible con OpenAI, lo que permite conectarlo a herramientas de autocompletado o revision de codigo en entornos sin conexion.
- Prototipado de agentes conversacionales: la disciplina anti-bucle y el pivote de tema entrenados reducen repeticiones en cadenas largas de mensajes, util en pruebas de flujos multi-turno.
- Despliegue en portatiles y GPU de consumo: la cuantizacion `Q4_K_M` de 7,38 GB cabe en equipos con 8-12 GB de VRAM o RAM, lo que facilita demos y evaluaciones sin infraestructura de servidor.
- Evaluacion de tecnicas de abliteracion y LoRA: el repositorio publica el adaptador LoRA (`r=32`) y los detalles de entrenamiento, lo que sirve como referencia reproducible para investigacion sobre fine-tuning de identidad y modos duales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GB para el archivo `Q4_K_M` de 7,38 GB, mas overhead de contexto y KV cache; la model card recomienda entornos locales de 8-12 GB o mas de VRAM/RAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el requisito indicado es de 8-12 GB o mas de VRAM/RAM.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas de VRAM segun la model card (no se enumeran modelos concretos).
- Opciones de despliegue: Ollama (`ollama run hf.co/meetpatel008/TinyLily-12B:Q4_K_M`) y llama.cpp (`llama-server` y `llama-cli`), con builds de junio de 2026 o posteriores que incluyan soporte de Gemma 4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: Lily Mode con temperatura 0,75-0,80, top-p 0,90 y repeat penalty 1,08; Plain Mode con temperatura 0,25-0,35, top-p 0,90 y repeat penalty 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLily-12B | 12B | No disponible | Companero conversacional sin censura, modo dual | Apache 2.0 | GGUF Q4_K_M y LoRA safetensors en Hugging Face |
| TrevorJS/gemma-4-12B-it-uncensored | 12B | No disponible | Base abliterada de Gemma 4 12B | No disponible en la informacion proporcionada | Hugging Face (modelo base) |
| TinyLily-9B | 9B | No disponible | Companero local ligero con vision, base Qwen 3.5 9B abliterado | No disponible en la informacion proporcionada | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- Modelo sin censura: construido sobre una base abliterada y afinado para uso creativo y personal sin filtros; puede generar contenido adulto o sensible.
- Riesgo de alucinacion: como cualquier modelo de 12B, puede inventar datos; la model card advierte de verificar codigo, informacion medica, legal o financiera.
- Idioma: solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que limita planificar usos con ventanas largas.
- Licencia: Apache 2.0, pero la model card indica que sigue las licencias upstream de `google/gemma-4-12B-it` y `TrevorJS/gemma-4-12B-it-uncensored`; conviene revisar los terminos de esos modelos base antes de uso comercial.
- Compatibilidad de despliegue: los GGUF de Gemma 4 requieren Ollama actualizado o builds de llama.cpp de junio de 2026 o posteriores.
- Recuento de parametros no verificado: el tamano de 12B proviene del nombre y la model card, no de un recuento verificado.
- Responsabilidad del usuario: la model card delega en el usuario la responsabilidad sobre el despliegue e interaccion con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/meetpatel008/TinyLily-12B
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- TinyLily-9B (mismo autor): https://huggingface.co/meetpatel008/TinyLily-9B
- Perfil del autor: https://huggingface.co/meetpatel008
