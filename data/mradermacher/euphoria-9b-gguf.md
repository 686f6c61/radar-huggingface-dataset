# mradermacher/Euphoria-9B-GGUF

## Resumen

Euphoria-9B-GGUF es la version cuantizada en formato GGUF del modelo ProjectEuphoria/Euphoria-9B, un modelo de lenguaje de aproximadamente 8,95 mil millones de parametros especializado en escritura creativa. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF para modelos open source, y esta disenada para su uso con llama.cpp, Ollama y otros motores de inferencia local.

El modelo base ha sido sometido a un proceso de continued pretraining sobre el corpus Euphoria-Writing-Corpus-70M y posteriormente ajustado mediante tecnicas de reinforcement learning guiado por rubricas (rubric-guided RL) sobre el dataset Euphoria-Creative-Writing-Reasoning-SFT-300k. Esta combinacion de entrenamiento apunta a mejorar la calidad narrativa, la coherencia estilistica y el razonamiento creativo en tareas de escritura.

El repositorio ofrece un amplio abanico de cuantizaciones, desde Q2_K (4,0 GB) hasta f16 (18,0 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 6-8 GB de VRAM hasta estaciones de trabajo con GPUs profesionales. El modelo esta etiquetado como solo para ingles y su licencia no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; no disponible) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones), safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de detalles especificos sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones de los estados ocultos, uso de GQA o MHA, etc.) en la informacion proporcionada. Los metadatos indican que se trata de un transformer de aproximadamente 8,95 mil millones de parametros, lo que lo situa en la categoria de modelos de ~9B.

El entrenamiento del modelo base ha seguido un pipeline en dos fases documentadas: primero un continued pretraining sobre el Euphoria-Writing-Corpus-70M (un corpus de 70 millones de tokens orientado a escritura) y despues un ajuste mediante reinforcement learning guiado por rubricas sobre el dataset Euphoria-Creative-Writing-Reasoning-SFT-300k (300.000 ejemplos de SFT con razonamiento creativo). El pipeline del Hub esta etiquetado como "reinforcement-learning". No se especifica si hubo fases adicionales de DPO, RLHF clasico u otras tecnicas de alineacion. La presencia de archivos mmproj en el repositorio sugiere soporte multimodal (probablemente vision), aunque no se detalla en la model card.

## Capacidades

- Generacion de texto creativo: escritura narrativa, ficcion, dialogos y prosa estilizada, segun los datasets de entrenamiento orientados a creative writing.
- Razonamiento creativo: el ajuste con rubric-guided RL y el dataset de reasoning SFT sugiere capacidad para planificar y estructurar textos con coherencia interna.
- Conversacion multi-turno: el tag "conversational" indica soporte para interacciones conversacionales.
- Soporte multimodal potencial: la presencia de archivos mmproj (multi-modal supplement) apunta a capacidad de procesamiento de imagenes junto con texto, aunque no se detalla el alcance.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta especializado en escritura creativa gracias al continued pretraining sobre Euphoria-Writing-Corpus-70M, por lo que es adecuado para generar relatos, capitulos de novela, guiones y dialogos con estilo consistente.
- Asistencia a escritores en borradores: puede utilizarse como herramienta de continuacion de texto o reescritura estilistica en un editor, aprovechando su ajuste con rubric-guided RL para mantener coherencia narrativa en pasajes largos.
- Generacion de contenido para videojuegos: dialogo procedural para NPCs, descripciones de objetos y misiones, con la ventaja de poder ejecutarse localmente en GPUs de consumo gracias a las cuantizaciones Q4_K_M (5,8 GB).
- Prototipado de chatbots creativos: el tag "conversational" y el formato GGUF permiten desplegar rapidamente un asistente conversacional orientado a entretenimiento o escritura en Ollama o llama.cpp sin infraestructura cloud.
- Fine-tuning y experimentacion en investigacion: al estar disponible en GGUF y con modelo base en safetensors, sirve como punto de partida para experimentos de RL o SFT en dominio creativo, especialmente en entornos academicos con recursos limitados.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente con llama.cpp, permite generar contenido creativo sin enviar datos a servicios externos, util en editoriales o estudios que manejan material confidencial.
- Procesamiento multimodal ligero: si se confirma el soporte de los archivos mmproj, podria usarse para generar descripciones creativas de imagenes o narraciones a partir de ilustraciones, aunque esta capacidad no esta documentada en detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (4,0 GB): ~4-5 GB de VRAM, cabe en GPUs de 6 GB.
  - Q3_K_M (4,8 GB): ~5-6 GB de VRAM.
  - IQ4_XS (5,4 GB) y Q4_K_S (5,5 GB): ~6 GB de VRAM, aptos para RTX 3060 6 GB o superiores.
  - Q4_K_M (5,8 GB): ~6-7 GB de VRAM, recomendado para RTX 3060/4060 8 GB.
  - Q5_K_M (6,6 GB): ~7-8 GB de VRAM, cabe en RTX 3070/4070 8 GB.
  - Q6_K (7,5 GB): ~8-9 GB de VRAM, requiere GPU de 10-12 GB (RTX 3080 10 GB, RTX 4070 Ti).
  - Q8_0 (9,6 GB): ~10-11 GB de VRAM, requiere RTX 4080/4090 o GPUs profesionales.
  - f16 (18,0 GB): ~18-20 GB de VRAM, requiere A100 40 GB, H100 o RTX 4090 24 GB con margen.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias-altas; A100/H100 para f16 o despliegues de alta concurrencia.
- Cabe en consumer GPU: si, desde Q2_K en GPUs de 6 GB hasta Q8_0 en RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede servirse con vLLM o TGI, aunque las cuantizaciones GGUF estan orientadas a llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general para modelos de ~9B en Q4_K_M sobre RTX 4090, cabria esperar decenas de tokens por segundo, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-9B-GGUF | ~8,95 B | no disponible | Escritura creativa | no disponible | GGUF en HF |
| Llama 3.1 8B Instruct | 8 B | 128K | Generalista | Llama 3.1 Community | GGUF, safetensors |
| Mistral 7B Instruct | 7,3 B | 32K | Generalista | Apache 2.0 | GGUF, safetensors |
| Qwen 2.5 7B Instruct | 7,6 B | 128K | Generalista multilingue | Apache 2.0 | GGUF, safetensors |

La comparativa se ofrece como referencia de categoria (modelos ~7-9B). Euphoria-9B se diferencia por su especializacion en escritura creativa y su pipeline de rubric-guided RL, pero carece de datos publicos de benchmarks, contexto y licencia que permitan una comparacion cuantitativa rigurosa frente a los generalistas citados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado principalmente en ingles y en un corpus creativo, puede reflejar sesgos culturales y estilisticos del dataset Euphoria-Writing-Corpus-70M.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en tareas factuales fuera de su dominio creativo el riesgo de alucinacion es probablemente alto.
- Limitaciones de contexto e idioma: el modelo esta etiquetado solo para ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas. La longitud de contexto no esta documentada, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse si el uso comercial esta permitido. Es imprescindible consultar el repositorio del modelo base antes de usarlo en produccion.
- Caveats para produccion: no hay benchmarks publicados, no se especifica el contexto maximo, el pipeline de RL no esta detallado y la ausencia de licencia explicita bloquea su adopcion comercial sin verificacion previa. Ademas, el modelo esta orientado a escritura creativa, por lo que no es adecuado para tareas de razonamiento tecnico o codigo sin evaluacion previa.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad narrativa; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Euphoria-9B-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Euphoria-9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Euphoria-9B-GGUF
- Dataset de continued pretraining: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT con razonamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
