# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF es un repositorio de cuantizaciones estaticas en formato GGUF del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, generado por el usuario ggufvault con llama.cpp. Parte de la arquitectura Qwen3_5ForConditionalGeneration (9,41 B de parametros segun la model card; 8.953.803.264 parametros de pesos completos segun los metadatos del Hub) y hereda la linea aguas arriba de trohrbaugh/Qwen3.5-9B-heretic-v2. El proposito de la cuantizacion es habilitar el despliegue local del modelo multimodal (texto e imagen) en entornos con recursos limitados mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un ajuste fino orientado a escritura creativa, generacion de tramas, subtramas, continuacion de escenas y ficcion, con plantilla de chat ChatML lista para modo thinking y para tool calling. La licencia declarada es Apache 2.0 y los idiomas indicados en los metadatos son ingles y chino. La relevancia actual reside en la disponibilidad de cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) con fichero mmproj para la parte visual, lo que permite ejecutar un modelo multimodal de casi 9 B en GPU de consumo.

Esta ficha documenta la version cuantizada publicada por ggufvault, no el modelo original de DavidAU. Los datos sobre entrenamiento, composicion del dataset del ajuste fino original, benchmark o longitud de contexto no aparecen en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, tipo no especificado con mas detalle) |
| Parametros totales | 9,41 B segun la model card (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-quants con mmproj) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); library_name: transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a una familia de transformers multimodales con soporte de texto e imagen. La plantilla Jinja2 incrustada en el GGUF gestiona entrada multimodal con tokens especiales de vision (`image_pad`, `vision_start`, `vision_end`) y video (`video_pad`), lo que indica un pipeline image-text-to-text con codificador visual separado exportado como fichero mmproj. La plantilla soporta el bloque `# Tools` y `tool_call` para function calling, y el repositorio se describe como compatible con plantillas thinking y con `--jinja`.

Sobre el entrenamiento del modelo original no hay informacion disponible: la model card de esta cuantizacion no indica numero de tokens, composicion del dataset de preentrenamiento ni si hubo RLHF, DPO o procesos de alineacion. Si se documenta el proceso de cuantizacion: se emplea el corpus de calibracion bartowski_v6 "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `calibration_datav5.txt` de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Los K-quants estaticos se generan con llama.cpp; adicionalmente existen cuantizaciones ponderadas de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en un repositorio hermano.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML (tokens de parada `<|im_start|>` y `<|im_end|>`).
- Modo razonamiento con etiquetas think, heredado de la plantilla "Thinking-Ready".
- Comprension de imagen en el pipeline image-text-to-text (con fichero mmproj y tokens de vision en la plantilla).
- Soporte de entrada de video a nivel de plantilla (tokens `video_pad`), aunque la model card no detalla capacidades de video.
- Tool calling y function calling mediante bloque `# Tools` y etiquetas `<tool_call>`.
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas y relato, segun las etiquetas del repositorio.
- Capacidades multilingues limitadas a ingles y chino segun el campo `language`.
- Generacion de codigo y matematicas se infiere indirectamente del corpus de calibracion (OpenHermes-2.5, gsm8k, Alpaca Python), pero no se declare en la model card.
- Compatibilidad con plantillas Jinja y `--jinja` en llama.cpp.

## Casos de uso

- Escritura de ficcion asistida en local: el modelo se ajusta a tareas de generacion de tramas, subtramas y continuacion de escenas, por lo que puede usarse como asistente de redaccion en herramientas de escritura creativa sin depender de APIs externas.
- Generacion de codigo con cuantizacion Q8_0 o Q6_K: el formato GGUF permite integrarlo en editores y entornos de desarrollo con llama.cpp u Ollama, manteniendo calidad cercana al modelo original en GPUs consumer.
- Investigacion y experimentacion con modelos "uncensored": util para estudio de sesgos, evaluacion de comportamientos con menos rechazos y analisis de seguridad en entornos controlados, con las precauciones de la seccion de limitaciones.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con Q4_K_M el modelo cabe en GPUs de 8-12 GB, lo que permite ejecutar un modelo multimodal de 9 B en portatiles o equipos de escritorio.
- Chat conversacional con function calling: la plantilla ChatML y la etiqueta `<tool_call>` permiten construir agentes locales simples que invocan herramientas, con la salvedad de que no hay benchmarks publicados de fiabilidad en tool calling.
- Procesamiento de imagenes con descripcion o extraccion de texto: el pipeline image-text-to-text, con el fichero mmproj, permite asociar imagenes a prompts de texto en aplicaciones como Open WebUI o LM Studio.
- Integracion en entornos de desarrollo con Hugging Face transformers: el repositorio mantiene `library_name: transformers` y la plantilla Jinja incrustada en los GGUF, lo que facilita cargar el modelo con `transformers` en flujos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41 B de parametros; estimacion por tamano de fichero, no publicada por el autor): Q8_0 en torno a 9-10 GB; Q6_K en torno a 7-8 GB; Q5_K_M en torno a 6-7 GB; Q4_K_M en torno a 5-6 GB, mas overhead de contexto y del fichero mmproj para vision.
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, una RTX 4090 (24 GB) ejecutaria cualquier cuantizacion con contexto amplio; GPUs de 16 GB (por ejemplo RTX 4080 o A4000) ejecutarian Q8_0 con margen; GPUs de 12 GB ejecutarian Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M y contexto moderado, segun la estimacion anterior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionadas expresamente en la model card) y, dado que el repo declara libreria `transformers`, tambien mediante Hugging Face transformers.
- Latencia y throughput estimados: no disponibles (el autor no publica datos de velocidad de generacion).
- El repositorio ocupa 32,0 GB, lo que incluye todas las cuantizaciones y los ficheros mmproj; solo hay que descargar la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-...-GGUF (este) | 9,41 B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) + mmproj | Cuantizacion de DavidAU; multimodal |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9,41 B | no disponible | apache-2.0 (heredada) | Pesos originales (no especificado en la busqueda) | Modelo base sin cuantizar; ajuste fino orientado a escritura creativa |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9 B | no disponible | no disponible | no disponible | Linea aguas arriba del ajuste HERETIC |
| ggufvault/Qwen3.5-9B-...-i1-GGUF | 9,41 B | no disponible | apache-2.0 | GGUF con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Repositorio hermano con cuantizaciones ponderadas iQuants |

La comparativa con modelos de otras familias (por ejemplo, otras series densas de 7-9 B) no se incluye porque no hay datos de benchmark publicados en la informacion disponible para este modelo.

## Limitaciones y advertencias

- La etiqueta UNCENSORED y la procedencia heretic indican un ajuste fino que retira o debilita los filtros de seguridad del modelo original; el autor llama a usarlo como "HERETIC". No debe desplegarse en aplicaciones publicas sin sistemas de moderacion propios.
- No hay benchmarks publicados; cualquier afirmacion sobre "HighIQ" proviene del nombre del modelo y no esta respaldada por resultados verificables.
- Riesgo de alucinacion: no documentado por el autor; todo modelo generativo de 9 B sin alineacion fuerte presenta riesgo de inventar hechos, especialmente en modo thinking y contextos largos.
- Longitud de contexto no disponible: no se puede asumir que herede un contexto concreto de la serie Qwen3.5 sin verificarlo en los metadatos de cada GGUF.
- Idiomas: solo en y zh declarados; el rendimiento en castellano no esta garantizado y deberia evaluarse antes de usar el modelo en produccion hispanohablante.
- Licencia: apache-2.0 declarada, lo que permite uso comercial segun los terminos de la licencia; sin embargo, los metadatos de licencia del modelo original y de los ajustes intermedios no aparecen verificados en la informacion disponible.
- La calidad de la cuantizacion depende de los parametros de calibracion indicados (~20.480 tokens), insuficientes frente a corpus mayores; es previsible una degradacion apreciable en Q4_K_M respecto al modelo original, especialmente en razonamiento y en tareas sensibles a los pesos.
- El soporte de video en la plantilla no implica que el fichero mmproj procese video; la model card no lo confirma.
- El repositorio es una cuantizacion no oficial: no hay garantia de ofertas de soporte, actualizaciones ni verificacion de integridad mas alla de lo publicado por ggufvault.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linea aguas arriba (trohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio hermano iMatrix: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
