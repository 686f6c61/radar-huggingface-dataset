# Localsong/prismflow_audio

## Resumen

PrismFlow-Audio es un modelo de generacion de audio instrumental publicado por el usuario Localsong, orientado a la sintesis de bandas sonoras para videojuegos y anime. Genera clips de 95,1 segundos (1024 frames) en estereo a 44,1 kHz, combinando el autoencoder SAME-L de Stable Audio 3 con un codificador de texto T5Gemma-2-270M truncado. Su arquitectura y codigo proceden del modelo base data-archetype/prismflow_2b_research_preview.

Se trata de una release de inferencia independiente ("standalone inference release") de caracter investigador. El modelo puede producir sonidos vocales, pero no letras cantadas. El repositorio ocupa 5,8 GB en formato safetensors y no dispone de licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

La relevancia actual radica en que ofrece generacion de audio de casi minuto y medio en estereo de calidad CD con un modelo de texto-a-audio relativamente compacto (codificador de texto de 270M), lo que facilita su ejecucion en entornos de investigacion y prototipado de audio para juegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de audio texto-a-audio; autoencoder SAME-L (Stable Audio 3) + codificador de texto T5Gemma-2-270M truncado; arquitectura base de prismflow_2b_research_preview |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (salida de 1024 frames / 95,1 s de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (remite a la LICENSE de data-archetype/prismflow_2b_research_preview) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema texto-a-audio en el que un codificador de texto T5Gemma-2-270M (truncado) procesa las etiquetas descriptivas y un autoencoder SAME-L, procedente de Stable Audio 3, codifica y decodifica el audio en un espacio latente. La salida se reconstruye como audio estereo a 44,1 kHz con 1024 frames, equivalentes a 95,1 segundos. La arquitectura y el codigo del modelo provienen de data-archetype/prismflow_2b_research_preview, cuyo nombre sugiere un modelo base de aproximadamente 2B de parametros, aunque el tamano exacto de esta release no se especifica.

El entrenamiento se realizo sobre un conjunto especifico de etiquetas (tags), documentadas en el archivo tags.txt del repositorio. El autor indica que muchas de esas etiquetas no han sido probadas y recomienda incluir etiquetas de fuente (source), juego (game), instrumento (instrument), paleta (palette), estado de animo (mood) y genero (genre) para obtener mejores resultados. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de audio instrumental de 95,1 segundos (1024 frames) en estereo a 44,1 kHz.
- Generacion de bandas sonoras para videojuegos y anime, con control mediante etiquetas de fuente, juego, instrumento, paleta, estado de animo y genero.
- Produccion de sonidos vocales (no letras cantadas).
- Condicionamiento por texto a traves de T5Gemma-2-270M truncado.
- Interfaz web local mediante `uv run python -m prismflow_audio.webui`.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Prototipado de bandas sonoras para videojuegos: el modelo genera pistas instrumentales de hasta 95,1 segundos con etiquetas de genero y estado de animo, adecuadas para loops de musica de fondo en fases de preproduccion.
- Musica de fondo para proyectos de anime o animacion: la salida estereo a 44,1 kHz permite integrar directamente las pistas en lineas de montaje sin remuestreo.
- Generacion de ambientes musicales por etiquetas: usando etiquetas de paleta e instrumento se pueden obtener variaciones controladas de un mismo tema para distintas zonas de un nivel.
- Investigacion en generacion de audio: al ser una release de investigacion con codigo y arquitectura abiertos (sujetos a la licencia del modelo base), sirve para experimentar con el espacio latente SAME-L y el condicionamiento textual.
- Creacion rapida de librerias de referencia: util para generar material de escucha previa que guie a compositores o disenadores de sonido antes de producir pistas definitivas.
- Pruebas de concepto de pipelines texto-a-audio locales: la interfaz web incluida permite validar flujos de generacion en maquinas de investigacion sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 5,8 GB en safetensors, pero no se especifica el tamano de pesos ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: interfaz web propia del repositorio (`uv sync` y `uv run python -m prismflow_audio.webui`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismFlow-Audio (Localsong) | no disponible | 95,1 s de audio estereo 44,1 kHz | no disponible | Hugging Face (safetensors, 5,8 GB) |
| data-archetype/prismflow_2b_research_preview | ~2B (segun nombre, no verificado) | no disponible | ver LICENSE del modelo base | Hugging Face |
| Stable Audio 3 (referencia del autoencoder SAME-L) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento o calidad de audio con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo describe explicitamente como research model, no como un producto listo para produccion.
- No genera letras cantadas; solo sonidos vocales.
- El entrenamiento se limito a un conjunto concreto de etiquetas (tags.txt) y muchas de ellas no han sido probadas, por lo que el comportamiento fuera de ese vocabulario es incierto.
- Licencia no declarada en la ficha de Hugging Face; el uso comercial queda sujeto a la LICENSE del modelo base data-archetype/prismflow_2b_research_preview, que debe revisarse antes de cualquier despliegue.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad subjetiva.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repositorio.
- No se documentan idiomas soportados ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Localsong/prismflow_audio
- Modelo base (arquitectura y codigo): https://huggingface.co/data-archetype/prismflow_2b_research_preview
