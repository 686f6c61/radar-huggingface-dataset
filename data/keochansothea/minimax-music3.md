# keochansothea/MiniMax-Music3

## Resumen

MiniMax Music 3 es un modelo de generacion de musica texto-a-audio desarrollado por MiniMax, publicado de forma no oficial en el repositorio `keochansothea/MiniMax-Music3` de Hugging Face. Genera canciones completas de hasta cinco minutos de duracion condicionadas por letras y una descripcion musical detallada, manteniendo coherencia estructural a lo largo de toda la pieza (introduccion, estrofa, estribillo, puente, interludios instrumentales y outro).

Su arquitectura es hibrida y jerarquica: combina un LLM global de 8B parametros (inicializado desde Qwen3-8B) que modela la estructura musical a largo plazo, un LLM local de 0.6B que captura el detalle acustico por frame, y un modulo de sintesis continuo basado en Flow Matching (2.4B) y un decoder Flow-VAE (123M) que produce audio estereo a 32 kHz y 16 bits.

Es relevante porque separa el modelado semantico global del acustico local, lo que permite mantener identidad vocal, tema musical y progresion de arreglos durante secuencias largas, algo habitualmente problematico en modelos de musica autoregresivos. La presencia de la libreria `diffusers` y el tag `sglang-omni` indica que el modelo esta integrado en flujos de inferencia basados en difusion y servidores de inferencia optimizados. El repositorio ocupa 57.3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida jerarquica: Global LLM (8B) + Local LLM (0.6B) + Flow Matching (2.4B) + Flow-VAE Decoder (123M) |
| Parametros totales | 8B (Global LLM) + 0.6B (Local LLM) + 2.4B (Flow Matching) + 123M (Flow-VAE Decoder) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (soporta canciones de hasta cinco minutos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; se apunta a un archivo LICENSE en el repositorio oficial de MiniMax |
| Formato de pesos | safetensors (libreria: diffusers, PyTorch) |

## Arquitectura y entrenamiento

MiniMax Music 3 emplea una arquitectura autoregresiva jerarquica que separa el modelado musical global del modelado acustico local. El Global LLM (8B) predice el primer codebook RVQ frame a frame y aprende la progresion semantica y estructural de la cancion. El Local LLM (0.6B) predice los codebooks acusticos restantes dentro de cada frame. El Global LLM se inicializa a partir de Qwen3-8B; durante el entrenamiento se adaptan primero las capas de embedding y salida a tokens musicales semanticos, y despues ambos LLM se entrenan conjuntamente para modelar todos los codebooks RVQ.

La sintesis no se hace solo a partir de tokens RVQ discretos: el modulo de sintesis fusiona los hidden states finales de los LLM global y local. Esa representacion continua alimenta un Flow Matching de 2.4B que produce un latente Flow-VAE, y finalmente un decoder Flow-VAE de 123M genera audio estereo a 32 kHz y 16 bits. La arquitectura Flow-VAE esta adaptada de MiniMax Speech y reentrenada para el rango dinamico y las caracteristicas espectrales de la musica.

El tokenizador musical de entrenamiento usa ocho capas de Residual Vector Quantization (RVQ): el primer codebook semantico contiene 16.384 entradas y captura la semantica y estructura musical principal, mientras que los siete codebooks acusticos restantes contienen 1.024 entradas cada uno para el detalle acustico residual. El entrenamiento optimiza primero el codebook semantico y despues entrena todos los codebooks de forma conjunta. En inferencia, la sintesis de la forma de onda utiliza los hidden states fusionados de los LLM y no requiere el decoder del tokenizador discreto. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de musica texto-a-audio completa de hasta cinco minutos con estructura intro, estrofa, pre-estribillo, estribillo, post-estribillo, puente, interludio instrumental, solo y outro.
- Condicionamiento por letras: acepta letras con etiquetas explicitas de seccion como [Intro], [Verse], [Pre-Chorus], [Chorus], [Post-Chorus], [Bridge], [Instrumental], [Solo] y [Outro].
- Condicionamiento por descripcion musical: admite un Structured Caption con tres bloques (Global Metadata, Vocal Details y Arrangement) para controlar genero, BPM, tonalidad, escala, progresion emocional, timbre vocal, armonia, instrumentacion y efectos espaciales.
- Coherencia a largo plazo: mantiene tema musical, ritmo, identidad vocal y progresion de arreglos a lo largo de secuencias largas.
- Sintesis de audio estereo a 32 kHz y 16 bits.
- Etiquetas de razonamiento: no se mencionan etiquetas think en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingues: no disponibles (los idiomas soportados no se enumeran).
- Capacidades de vision o audio de entrada: no disponibles; el modelo es texto a musica.

## Casos de uso

- Composicion de canciones completas para lanzamiento digital: el modelo puede generar una pieza entera de hasta cinco minutos a partir de letras etiquetadas por secciones y una descripcion estructurada de estilo, vocalizacion y arreglo, manteniendo coherencia entre intro, estrofas y estribillos.
- Prototipado rapido de maquetas musicales: productores y autores pueden iterar sobre descripciones de estilo (BPM, tonalidad, instrumentacion) para explorar variantes de arreglo antes de la grabacion en estudio.
- Generacion de bandas sonoras y musica para videojuegos: el control por secciones [Instrumental], [Solo] y [Outro] permite construir piezas con cortes estructurales previsibles para escenas y loops.
- Creacion de contenido para redes y publicidad: la capacidad de generar canciones cortas con letra e identidad vocal concreta permite producir jingles y pistas promocionales adaptadas a un brief.
- Musica de fondo personalizada para audiolibros y podcasts: el modelo puede producir piezas instrumentales con progresion emocional definida en la Global Metadata.
- Investigacion en generacion musical: la separacion entre Global LLM, Local LLM y sintesis continua facilita experimentos sobre coherencia a largo plazo, tokenizacion RVQ y fusion de hidden states.
- Generacion de demos vocales para compositores: el control de Vocal Details (genero de voz, timbre, estilo interpretativo) permite obtener demos cantadas antes de contratar un interprete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial. A partir del peso de los componentes declarados (8B + 0.6B + 2.4B + 123M, en total unos 11B parametros), la inferencia en precision completa requiere del orden de 22-25 GB de VRAM solo para pesos, sin contar cache y activaciones; en cuantizacion de 8 bits o 4 bits el requisito se redujeria aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: no disponible como dato oficial. Por tamano de pesos, encajan GPUs de 24 GB o superiores (RTX 4090, A10G, L4) en cuantizacion, y A100/H100 de 40-80 GB para precision completa.
- Compatibilidad con GPU consumer: probable en RTX 4090 con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: la model card menciona `diffusers` como libreria y el tag `sglang-omni`, lo que apunta a servidores de inferencia basados en SGLang. No se indican soportes para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporciona informacion sobre modelos comparables en la documentacion disponible. No obstante, por categoria, el modelo se situa en la familia de generadores texto-a-musica completo; los datos oficiales de comparacion con alternativas no estan disponibles en esta ficha.

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax Music 3 | 8B + 0.6B + 2.4B + 123M | Canciones de hasta 5 minutos | no disponible | Hugging Face (repo no oficial) |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio analizado (`keochansothea/MiniMax-Music3`) no es una publicacion oficial verificada; el autor de Hugging Face no coincide con la organizacion MiniMaxAI y presenta 0 descargas y 0 likes, por lo que conviene contrastar el contenido con el repositorio oficial de MiniMax.
- Licencia: no disponible en la model card; se enlaza a un archivo LICENSE en el repositorio oficial de MiniMax. No se confirma si permite uso comercial.
- Idiomas soportados: no disponibles; no se especifica que lenguas pueden cantarse ni con que calidad.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- No hay informacion sobre cuantizaciones disponibles ni sobre requisitos minimos de VRAM, lo que dificulta planificar despliegues en produccion.
- La generacion de musica puede verse afectada por sesgos en los datos de entrenamiento (composicion del dataset no disponible), con riesgo de alucinacion en letras y coherencia de arreglos.
- La duracion maxima es de cinco minutos; piezas mas largas requeriran truncado o extension manual.
- No se detalla si el modelo soporta tool calling, agentes o entrada multimodal.
- El elevado tamano del repositorio (57.3 GB) puede suponer un cuello de botella para descarga y almacenamiento en entornos de desarrollo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keochansothea/MiniMax-Music3
- Organizacion oficial de MiniMax en Hugging Face: https://huggingface.co/MiniMaxAI
- Repositorio de GitHub: https://github.com/MiniMax-AI/MiniMax-Music3
- Demo: https://minimax-ai.github.io/music3-demo/
- Web de MiniMax: https://www.minimax.io
- MiniMax Code: https://agent.minimax.io/
- Documentacion de API: https://platform.minimax.io/docs/guides/text-generation
- Contacto / FAQ: https://platform.minimaxi.com/docs/faq/contact-us
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/DPC4AHFCBw
- Licencia en repositorio oficial: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
