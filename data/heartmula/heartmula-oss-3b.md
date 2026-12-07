# HeartMuLa/HeartMuLa-oss-3B

## Resumen

HeartMuLa-oss-3B es un modelo de lenguaje musical de código abierto desarrollado por MuLa Labs que genera canciones completas con voces a partir de letras y etiquetas de estilo. Con 3.938.113.536 parámetros (aproximadamente 3,9 mil millones), se distribuye bajo licencia Apache 2.0 y forma parte de una familia de modelos de fundamentos musicales que incluye componentes complementarios como HeartCodec-oss (códec de audio) y HeartTranscriptor-oss (transcriptor).

El modelo aborda el problema de la síntesis de música completa end-to-end: en lugar de limitarse a generar acompañamiento instrumental o voces por separado, produce una pista de audio con voces a partir de una entrada textual estructurada (letra más estilo). Está etiquetado como pipeline `text-to-audio` y soporta cinco idiomas: chino, inglés, japonés, coreano y español, además de una etiqueta genérica multilingüe.

Su relevancia actual radica en que ofrece una alternativa abierta y comercialmente permisiva (Apache 2.0) frente a sistemas propietarios de generación musical, con pesos en formato safetensors y un repositorio de 15,8 GB. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; los detalles técnicos de la familia se remiten al paper arXiv:2601.10547.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje musical; detalles en el paper arXiv:2601.10547) |
| Parametros totales | 3.938.113.536 (aproximadamente 3,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue, chino (zh), ingles (en), japones (ja), coreano (ko), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, uso de codec de audio, etc.). La model card lo describe como un modelo de lenguaje musical de 3B parametros que genera canciones completas con voces a partir de letras y etiquetas de estilo, y lo encuadra dentro de una familia de modelos de fundamentos musicales junto a HeartCodec-oss y HeartTranscriptor-oss.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La referencia tecnica disponible es el paper "HeartMuLa: A Family of Open Sourced Music Foundation Models" (arXiv:2601.10547), que no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de audio musical completo con voces a partir de letras y etiquetas de estilo (pipeline text-to-audio).
- Creacion de canciones en cinco idiomas: chino, ingles, japones, coreano y espanol.
- Generacion condicionada por estilo musical mediante etiquetas.
- Integracion con el ecosistema de la familia HeartMuLa (codec de audio HeartCodec-oss y transcriptor HeartTranscriptor-oss) para tareas complementarias de codificacion y transcripcion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de proposito general).
- Capacidades especiales (modo thinking, vision, audio de entrada): no disponible en la informacion proporcionada.

## Casos de uso

- Composicion musical asistida: un artista introduce una letra y etiquetas de estilo para obtener una maqueta cantada completa, lo que acelera la fase de preproduccion antes de grabar con musicos reales.
- Generacion de bandas sonoras para contenido audiovisual: creadores de video pueden producir pistas originales con voz para cortometrajes, podcasts o videos de YouTube sin depender de bibliotecas con licencia.
- Prototipado rapido de jingles publicitarios: agencias pueden iterar sobre variaciones de estilo y letra en minutos para presentar opciones al cliente antes de contratar produccion profesional.
- Localizacion musical multilingue: al soportar chino, ingles, japones, coreano y espanol, permite adaptar una misma composicion a distintos mercados generando versiones cantadas en cada idioma.
- Educacion musical y experimentacion: estudiantes e investigadores pueden explorar como distintas etiquetas de estilo y estructuras de letra afectan al resultado sonoro, usando el modelo como banco de pruebas reproducible.
- Investigacion en generacion de audio: al ser Apache 2.0 y distribuirse en safetensors, sirve como base para fine-tuning y para estudios academicos sobre modelos de fundamentos musicales, junto con HeartCodec-oss y HeartTranscriptor-oss.
- Creacion de covers y remezclas: la familia de herramientas del equipo (MuLa Studio) sugiere flujos de edicion de pasajes y cambio de letra manteniendo la voz; el modelo abierto puede integrarse en pipelines propios de postproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (3,9 mil millones de parametros), en precision completa (fp32) requeriria del orden de 15-16 GB solo para pesos, en bf16 alrededor de 8 GB, y en cuantizaciones de 8 bits o 4 bits aproximadamente 4-5 GB y 2-3 GB respectivamente; estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar funcionamiento en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090 en bf16), pero no esta confirmado por el autor.
- Compatibilidad con GPU de consumo: probable por el tamano del modelo, si bien no se confirma en la model card.
- Opciones de despliegue: el autor remite al repositorio GitHub (github.com/HeartMuLa/heartlib) para el quickstart y el despliegue local. No se especifica soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (generacion musical text-to-audio de tamano similar) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo generativo de musica entrenado con datos no especificados, puede reproducir estilos o sesgos presentes en el corpus de entrenamiento.
- Riesgo de alucinacion en el sentido de letras mal pronunciadas, estructuras musicales incoherentes o desviaciones respecto al estilo solicitado; no cuantificado en la informacion disponible.
- No se especifica la longitud de contexto ni la duracion maxima de audio generable, lo que limita la planificacion de producciones largas.
- El soporte linguistico se limita a cinco idiomas declarados (zh, en, ja, ko, es); el rendimiento en cada uno no esta documentado.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de los datasets de entrenamiento y de los componentes auxiliares (HeartCodec-oss, HeartTranscriptor-oss) antes de desplegar en produccion.
- La informacion tecnica publica es escasa (sin benchmarks ni detalles de arquitectura en la model card), lo que dificulta una evaluacion rigurosa previa a la adopcion.
- El modelo esta orientado a generacion musical; no debe emplearse como modelo de lenguaje general ni para tareas de razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Paper: https://arxiv.org/abs/2601.10547
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Demo: https://heartmula.github.io/
- Sitio web: https://heartmula.com/
- HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
- HeartTranscriptor-oss: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Herramienta de cambio de letra: https://heartmula.com/change-song-lyrics
- Generador de covers: https://heartmula.com/ai-cover-song-generator
- Anadir voces a instrumental: https://heartmula.com/add-vocals-to-instrumental
- Anadir musica a voces: https://heartmula.com/add-music-to-vocals
- Editor de canciones online: https://heartmula.com/ai-song-editor
