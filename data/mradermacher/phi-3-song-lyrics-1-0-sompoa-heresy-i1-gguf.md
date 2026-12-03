# mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF

## Resumen

Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF es una cuantizacion en formato GGUF del modelo MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy, un ajuste fino de la familia Phi-3 de Microsoft orientado a la generacion de letras de canciones. El modelo base parte de una arquitectura transformer de 3.821 millones de parametros (aproximadamente 3.8B) y ha sido sometido a un proceso de "abliteration" o "decensoring" que elimina las capas de rechazo y alineacion de seguridad del modelo original, segun indican las etiquetas heretic, uncensored, decensored y abliterated.

Esta version concreta ha sido producida por mradermacher, un conocido cuantizador de la comunidad open source, aplicando cuantizaciones ponderadas con imatrix (i1) sobre el modelo base. El repositorio pone a disposicion mas de veinte variantes de cuantizacion que van desde IQ1_S (1.1 GB) hasta Q5_K_M (2.9 GB), lo que permite desplegar el modelo en hardware muy modesto, incluidos equipos de consumo sin GPU dedicada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo pequeno y eficiente (3.8B), una especializacion muy concreta (letras de canciones en ingles) y una desactivacion deliberada de los filtros de seguridad. Esto lo hace util para experimentacion creativa y generacion de contenido sin restricciones, pero tambien plantea consideraciones importantes sobre sesgos, calidad y uso responsable que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3 de Microsoft) |
| Parametros totales | 3.821.079.552 (aproximadamente 3.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Phi-3 base soporta 4K nativos, ampliables a 128K, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-Q2_K_S, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q3_K_L, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Phi-3, la familia de modelos pequenos de Microsoft presentada en 2024. Phi-3-mini emplea una arquitectura transformer decoder-only con 3.8B parametros, atencion con RoPE y un vocabulario de aproximadamente 32.000 tokens. El ajuste fino especifico (Phi-3-song-lyrics-1.0-SOMPOA-heresy) ha sido entrenado por el usuario MuXodious para la generacion de letras de canciones, presumiblemente mediante fine-tuning supervisado sobre un corpus de letras en ingles.

El sufijo "heresy" y las etiquetas "abliterated", "decensored" y "uncensored" indican que el modelo ha sido sometido a una tecnica de abliteration: la identificacion y eliminacion de la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a generar contenido que el modelo original rechazaria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta etapa. La cuantizacion i1 de mradermacher utiliza un fichero imatrix generado a partir de un dataset de calibracion para mejorar la calidad de las cuantizaciones de baja precision, especialmente en los rangos IQ.

## Capacidades

- Generacion de letras de canciones en ingles, presumiblemente con estructura versos-estribillo y estilo lirico.
- Generacion de texto conversacional en ingles (etiqueta conversational en el repositorio).
- Generacion de contenido sin los filtros de rechazo habituales del modelo original (abliterated).
- Razonamiento basico y generacion de texto general heredados de Phi-3, aunque degradados por el ajuste fino especializado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de letras para composicion musical: el modelo puede producir borradores de letras en ingles a partir de una tematica, genero o estructura dados, sirviendo como punto de partida para compositores y letristas que buscan inspiracion rapida.
- Prototipado creativo en estudios musicales: util para generar variaciones de estribillos o versos alternativos que luego se refinan manualmente, gracias a su bajo coste de inferencia en cuantizaciones de 2-3 GB.
- Experimentacion con modelos sin censura en entornos controlados: investigadores que estudian el comportamiento de modelos abliterated pueden usar esta version para comparar respuestas frente al Phi-3 original.
- Despliegue en hardware de consumo: al caber en cuantizaciones de 2-3 GB, puede ejecutarse en portatiles con CPU o GPUs integradas mediante llama.cpp u Ollama, lo que lo hace accesible para talleres y demos.
- Generacion de contenido para juegos de rol o narrativa interactiva: el modelo puede producir texto creativo sin restricciones tematicas, util en entornos de ficcion controlados.
- Educacion y divulgacion sobre IA: sirve como ejemplo practico de cuantizacion GGUF, tecnicas de abliteration y despliegue local, adecuado para cursos y tutoriales.
- Investigacion sobre sesgos y seguridad: permite analizar que tipo de contenido emerge cuando se eliminan las capas de alineacion, con fines de auditoria y estudio academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5-2 GB para cuantizaciones IQ1/IQ2, 2.5-3.5 GB para Q4_K_M y Q5_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; vLLM y TGI son compatibles con GGUF pero menos habituales para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 con Q4_K_M se puede esperar decenas de tokens por segundo, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF | 3.8B | no disponible | MIT | GGUF en HF | Especializado en letras, abliterated |
| Phi-3-mini original (Microsoft) | 3.8B | 4K-128K | MIT | safetensors, GGUF | Modelo general con alineacion de seguridad |
| Llama 3.2 3B | 3.2B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo general multilingue |
| Qwen2.5 3B | 3.1B | 32K | Apache 2.0 | safetensors, GGUF | Modelo general multilingue |

La comparativa se limita a modelos de tamano similar; no se dispone de benchmarks que permitan comparar el rendimiento especifico en generacion de letras.

## Limitaciones y advertencias

- El modelo ha sido abliterated, lo que elimina los filtros de seguridad; puede generar contenido ofensivo, explicito o inapropiado sin advertencia.
- Riesgo elevado de alucinacion: al ser un ajuste fino especializado sobre un modelo pequeno, su conocimiento factual general es limitado y puede inventar datos.
- Capacidad multilingue practicamente nula fuera del ingles; la model card solo declara soporte de en.
- La licencia MIT permite uso comercial, pero el contenido generado puede infringir derechos de autor si reproduce letras existentes; el usuario es responsable del uso.
- La especializacion en letras de canciones degrada el rendimiento en tareas generales de razonamiento, codigo o matematicas respecto al Phi-3 original.
- No hay informacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos especificos ni la procedencia del contenido.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.
- El repositorio tiene 0 likes y unas 1.018 descargas, lo que sugiere poca validacion comunitaria; conviene probar antes de usar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
