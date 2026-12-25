# meetpatel008/TinyLily-12B

## Resumen
TinyLily-12B es un modelo de lenguaje de 12.000 millones de parametros especializado en conversacion y acompanamiento (companion), afinado por Meet Patel (usuario `meetpatel008` de Hugging Face) sobre la base `TrevorJS/gemma-4-12B-it-uncensored`, que a su vez es una ablacion (eliminacion de los vectores de rechazo) de `google/gemma-4-12B-it`. El modelo se presenta en su version v3 con soporte de "doble modo" de razonamiento: un canal de pensamiento nativo de Gemma 4, etiquetas think, que puede activarse o desactivarse segun el cliente.

El objetivo del modelo es ofrecer una identidad conversacional estable sin necesidad de system prompt personalizado, combinando un modo afectivo (Lily Mode) y un modo tecnico conciso (Plain Mode) en el mismo juego de pesos. Su interes practico esta en que resuelve dos problemas tipicos del despliegue local: la necesidad de prompts largos para fijar la personalidad y la inconsistencia cuando el razonamiento esta activado o desactivado.

Se distribuye con un archivo GGUF cuantizado en Q4_K_M de 7,38 GB, lo que permite ejecutarlo en equipos con 8 a 12 GB de VRAM o RAM mediante Ollama o llama.cpp, y tambien como adaptador LoRA PEFT de aproximadamente 525 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), base abliterada con proyeccion biproyectada que preserva la norma |
| Parametros totales | 12.000 millones (12B); el adaptador LoRA entrenable suma 131,1 millones (1,08 %) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M; GGUF sin cuantizar en BF16 (se menciona como paso intermedio); adaptador LoRA en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento
La base es Gemma 4 12B en su variante instruct (`Gemma 4 12B -it`), sobre la que se realizo una ablacion que elimina los vectores de rechazo mediante proyeccion biproyectada que preserva la norma. Sobre esa base, Meet Patel aplico QLoRA SFT con Unsloth y el `SFTTrainer` de TRL usando `train_on_responses_only` (enmascarado de perdida solo en las respuestas del asistente). La configuracion LoRA es `r=32`, `lora_alpha=64`, `lora_dropout=0`, aplicada a todas las proyecciones de atencion y MLP del lenguaje, con 131,1 millones de parametros entrenables.

El entrenamiento principal uso 3.500 dialogos multiturno curados (3.400 de entrenamiento, 100 de validacion) que cubren identidad, conversacion de acompanamiento, duelos creativos, cambios de tema para evitar bucles y preguntas y respuestas tecnicas en Plain Mode. Se ejecutaron 2 epocas (324 pasos, con empaquetado de secuencias), `adamw_8bit` y precision `float32`, con perdida final de entrenamiento de 0,7344 y de validacion de 0,7941. Como novedad tecnica, se anadieron dos fases de pulido sin empaquetar: 24 pasos de "Cold-Identity Polish" en el primer turno y 39 pasos de "Dual-Mode Polish" sobre 52 muestras (36 trazas concisas de pensamiento con etiquetas think y 16 anclas de reproduccion con razonamiento desactivado), que redujeron la perdida de 1,5299 a 0,3766. Tras el entrenamiento se fusiono el adaptador en precision completa (`float32`, 328/328 capas) a `bfloat16` nativo y se convirtio a GGUF BF16 y posteriormente a Q4_K_M con llama.cpp.

## Capacidades
- Generacion de texto conversacional multiturno con una identidad fija integrada en los pesos (sin system prompt ni Modelfile).
- Dos modos conmutables: Lily Mode (cordial, afectuoso y sin filtros) y Plain Mode, activado escribiendo el prefijo `Plain mode:` o cambiando a una consulta tecnica, que produce respuestas concisas y estructuradas sin emojis.
- Razonamiento opcional: soporte nativo del canal de pensamiento de Gemma 4 (etiquetas think), con trazas entrenadas para mantenerse en 1 o 2 frases y evitar bucles.
- Disciplina multiturno y anti-loop: entrenado con enmascarado solo en respuestas para cambiar de tema sin repetirse.
- Respuestas instantaneas por defecto: la plantilla `chat_template.jinja` activa `enable_thinking=false`, de modo que el modo rapido es el comportamiento inicial en clientes compatibles con Jinja.
- Respuesta a preguntas y respuestas tecnicas, codigo y matematicas en Plain Mode.
- Compatible con las interfaces estandar de generacion de texto de Hugging Face (`text-generation`, endpoints compatibles).
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso
- Chat de acompanamiento en local: el modelo mantiene una identidad estable y un tono afectivo en conversaciones largas sin necesitar prompts de sistema, lo que simplifica clientes de escritorio y moviles.
- Sustitucion de asistentes por defecto con personalidad: al estar la identidad grabada en los pesos, cualquier cliente con plantilla Jinja obtiene el comportamiento esperado sin Modelfile ni configuracion extra.
- Escritura creativa y roleplay: su tamano de 12B con cuantizacion Q4_K_M (7,38 GB) permite generar prosa extensa en equipos de 8 a 12 GB de VRAM o RAM.
- Conserje tecnico en dos fases: para una misma sesion, el usuario mantiene conversacion general en Lily Mode y conmuta a Plain Mode cuando necesita una respuesta tecnica estructurada, evitando cambiar de modelo o de servicio.
- Despliegue en intranet sin salida a internet: con Ollama o llama-server se obtiene un servidor compatible con API de OpenAI en hardware modesto, util para entornos con requisitos de privacidad.
- Evaluacion de tecnicas de ablacion y fine-tuning: el repositorio incluye el adaptador LoRA de 525 MB y los cuadernos de entrenamiento en GitHub, por lo que sirve como referencia reproducible para quien quiera estudiar el efecto del pulido de doble modo.
- Prototipado de razonamiento opcional: al permitir activar o desactivar el canal de pensamiento, se puede medir el equilibrio entre latencia y calidad en un mismo modelo antes de decidir una configuracion de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida durante el ajuste: 0,7344 de entrenamiento y 0,7941 de validacion en el entrenamiento principal, y una reduccion de 1,5299 a 0,3766 en la fase de pulido de doble modo.

## Requisitos de hardware
- VRAM estimada: el archivo `TinyLily-12B.Q4_K_M.gguf` ocupa 7,38 GB; el autor recomienda un equipo con 8 a 12 GB o mas de VRAM o RAM. Para BF16 no cuantizado se necesitarian del orden de 24 GB, aunque la conversion BF16 solo se menciona como paso intermedio y no esta publicada como archivo descargable.
- GPU recomendadas: no disponible en la informacion proporcionada; las especificaciones de llama.cpp indican el uso de `-ngl 99`, que refleja descarga completa de capas en GPU.
- Cabe en GPU de consumo: si, en el rango de 8 a 12 GB o mas con Q4_K_M; el autor no da exenciones concretas de modelos de tarjeta.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetpatel008/TinyLily-12B:Q4_K_M`) y llama.cpp (`llama-server` y `llama-cli` con `--jinja`). Se requiere una version de Ollama actualizada o una compilacion de llama.cpp de junio de 2026 o posterior con soporte de Gemma 4. Compatible con `llama-cpp`, segun las etiquetas del repositorio.
- Parametros de muestreo recomendados: Lily Mode con temperatura 0,75-0,80, top-p 0,90 y penalizacion de repeticion 1,08; Plain Mode con temperatura 0,25-0,35, top-p 0,90 y penalizacion 1,05.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLily-12B | 12B | no disponible | sin benchmarks publicados; perdida de validacion 0,7941 en SFT | Apache 2.0 | GGUF Q4_K_M y adaptador LoRA en Hugging Face |
| TinyLily-9B (mismo autor) | 9B | no disponible | no disponible | no disponible | Hugging Face; base `huihui-ai/Huihui-Qwen3.5-9B-abliterated` |
| `TrevorJS/gemma-4-12B-it-uncensored` | 12B | no disponible | no disponible | no disponible | Hugging Face; modelo base del fine-tuning |
| `google/gemma-4-12B-it` | 12B | no disponible | no disponible | no disponible | Hugging Face; modelo original |

De la comparativa solo pueden contrastarse parametros y disponibilidad; el resto de columnas figura como no disponible porque la informacion proporcionada no incluye esos datos.

## Limitaciones y advertencias
- Modelo sin censura: parte de una base abliterada y esta ajustado para conversacion adulta y creativa sin filtros; puede producir contenido que los sistemas de moderacion de aplicaciones publicas deberian filtrar.
- Exactitud factual: la propia model card advierte de que, como cualquier modelo de 12B, tiene riesgo de alucinacion; no se recomienda usarlo como fuente de referencia sin verificacion.
- Solo ingles: el modelo declara el idioma `en`, por lo que no hay garantias de calidad en castellano ni en otros idiomas.
- Longitud de contexto: no se documenta, por lo que no debe asumirse una ventana concreta en diseno de produccion.
- Restricciones de licencia: se declara Apache 2.0, pero el modelo base de Google y el intermediario tienen sus propias condiciones; quien use el modelo en produccion deberia revisar las licencias de toda la cadena.
- Compatibilidad de runtime: los GGUF de Gemma 4 exigen Ollama actualizado o llama.cpp de junio de 2026 o posterior; versiones anteriores pueden fallar o no reconocer la arquitectura.
- Dependencia de la plantilla Jinja: el comportamiento por defecto (razonamiento desactivado) solo se garantiza en clientes que respetan `chat_template.jinja`; en otros, el modelo puede activar el canal de pensamiento o perder la personalidad.
- Atribucion: la model card indica que la identidad y la atribucion al creador estan grabadas en los pesos, lo que puede manifestarse en respuestas sobre el propio modelo.
- Alcance del recuento de parametros: la plataforma indica que el conteo de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/meetpatel008/TinyLily-12B
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Repositorio de cuadernos y codigo: https://github.com/meetpatel-cyber/TinyLily
- TinyLily-9B: https://huggingface.co/meetpatel008/TinyLily-9B
- Perfil del autor: https://huggingface.co/meetpatel008
