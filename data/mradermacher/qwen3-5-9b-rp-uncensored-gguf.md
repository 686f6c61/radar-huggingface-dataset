# mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-9B-RP-Uncensored, un fine-tuning orientado a roleplay y escritura creativa sin rechazos, derivado de la familia Qwen3.5. El trabajo de cuantizacion lo firma mradermacher, autor habitual de conversiones GGUF en Hugging Face, mientras que el modelo base original pertenece a master-is-six. El resultado es un unico repositorio que empaqueta hasta trece variantes de cuantizacion mas dos ficheros de proyeccion multimodal, pensado para inferencia local en llama.cpp y entornos compatibles.

El modelo parte de una arquitectura transformer densa de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y se presenta con capacidades multimodales (vision-lenguaje) segun las etiquetas del autor. La model card lo describe como "abliterated" y "zero-refusal", es decir, con las capas de rechazo atenuadas o eliminadas mediante tecnicas de abliteracion, y con un modo dual que permite alternar entre comportamiento censurado y no censurado. Esta orientacion lo hace relevante para desarrolladores que necesitan un modelo conversacional sin filtros para ficcion, juegos de rol o generacion creativa, pero tambien exige cautela por sus implicaciones eticas y legales.

La relevancia actual del repositorio radica en su caracter practico: ofrece cuantizaciones listas para usar desde Q2_K (4,1 GB) hasta f16 (18,5 GB), lo que permite desplegarlo desde portatiles con GPU modesta hasta estaciones de trabajo. La licencia Apache 2.0 facilita su adopcion comercial, aunque el contenido del modelo y su naturaleza sin censura trasladan al usuario la responsabilidad sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), familia Qwen3.5 |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyeccion multimodal mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con aproximadamente 9,2 mil millones de parametros y capacidades multimodales, segun las etiquetas `multimodal` y `vlm` del autor. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. Lo que si se explicita es el proceso de post-entrenamiento orientado a roleplay y escritura creativa, con tecnicas de abliteracion para reducir los rechazos y un diseno de "modo dual" que permite alternar entre respuestas censuradas y sin censura. Tambien se menciona un enfoque "anti-slop" para evitar texto generico o de relleno, y compatibilidad con SillyTavern, el frontend habitual para roleplay con modelos locales.

La innovacion tecnica mas destacable del repositorio es la propia cuantizacion: mradermacher publica tanto cuantizaciones estaticas (este repositorio) como versiones con imatrix en un repositorio separado (`Qwen3.5-9B-RP-Uncensored-i1-GGUF`). La presencia de ficheros `mmproj` confirma que el modelo conserva la torre de vision del base, de modo que puede procesar imagenes ademas de texto. No se dispone de informacion sobre la longitud de contexto original ni sobre tecnicas de atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay multi-turno y ficcion.
- Escritura creativa sin filtros de rechazo (zero-refusal) gracias a la abliteracion.
- Modo dual: alternancia entre comportamiento censurado y no censurado.
- Capacidades multimodales de vision-lenguaje mediante los ficheros mmproj (procesamiento de imagenes junto a texto).
- Soporte de personajes y system prompts orientados a SillyTavern.
- Enfoque "anti-slop" para reducir respuestas genericas o repetitivas.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Roleplay conversacional local: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones multi-turno, y su integracion con SillyTavern permite cargarlo en un PC domestico con la cuantizacion Q4_K_M (5,9 GB) sin depender de servicios en la nube.
- Escritura creativa y narrativa: la orientacion sin censura y el enfoque anti-slop lo hacen adecuado para generar ficcion, dialogos y tramas sin las restricciones habituales de los modelos alineados, util para autores que necesitan borradores rapidos.
- Generacion de contenido para videojuegos y narrativa interactiva: puede actuar como motor de dialogos de PNJ en prototipos, con la ventaja de que la licencia Apache 2.0 permite integrarlo en productos comerciales.
- Analisis de imagenes con descripcion creativa: gracias a los ficheros mmproj, puede recibir una imagen y generar descripciones narrativas o contextuales, util en herramientas de storyboarding o generacion de escenas.
- Investigacion sobre alineacion y abliteracion: el modelo sirve como caso de estudio para comparar el comportamiento de un modelo abliterado frente a su version original, midiendo tasas de rechazo y calidad en tareas controladas.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q2_K (4,1 GB) y Q3_K_S (4,5 GB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM o incluso en CPU con llama.cpp, lo que facilita pruebas y demos en portatiles.
- Traduccion y generacion bilingue ingles-chino: aunque no es su especialidad, el soporte de ambos idiomas permite tareas de traduccion creativa o localizacion de dialogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. A estas cifras hay que sumar el fichero mmproj (~0,7-1,0 GB) si se usa la parte multimodal y el espacio para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB o incluso GPUs de 8 GB con cuantizaciones Q3 o Q4; en CPU funciona con llama.cpp aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, KoboldCpp y SillyTavern como frontend. Para servidores con concurrencia, vLLM o TGI requeririan los pesos safetensors del modelo base, no el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | ~9,2 B | no disponible | Apache 2.0 | GGUF | Multimodal, abliterado, orientado a roleplay |
| Modelo base master-is-six/Qwen3.5-9B-RP-Uncensored | ~9,2 B | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar |
| Qwen3.5-9B (base oficial) | ~9,2 B | no disponible | no disponible | safetensors | Modelo alineado con rechazos, sin fine-tuning de roleplay |
| Qwen2.5-7B-Instruct (referencia de generacion anterior) | ~7,6 B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Alternativa mas pequena y alineada, sin capacidades de roleplay sin censura |

La comparativa con modelos de la misma categoria se limita a las alternativas derivadas del propio Qwen3.5 y a la generacion anterior Qwen2.5, ya que no se dispone de datos de rendimiento del modelo para comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: puede generar contenido ofensivo, sexual, violento o ilegal. El usuario es responsable del uso y de aplicar sus propios filtros si lo despliega en produccion.
- Riesgo elevado de alucinacion en tareas factuales: el fine-tuning esta orientado a creatividad y roleplay, no a precision factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- No se documenta soporte de tool calling ni de razonamiento agente, por lo que no es adecuado para pipelines de automatizacion que dependan de function calling.
- La longitud de contexto no esta especificada; conviene verificarla empiricamente antes de disenar aplicaciones con ventanas largas.
- La licencia Apache 2.0 cubre los pesos, pero el contenido generado y su conformidad con normativas locales (por ejemplo, sobre material sexual o violento) son responsabilidad del desplegador.
- El repositorio tiene 0 likes y unas 2.581 descargas, lo que sugiere una validacion comunitaria limitada; no hay benchmarks publicados que respalden su calidad frente a alternativas.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la informacion convencional, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo base original: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-RP-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
