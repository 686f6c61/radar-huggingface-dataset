# HeartMuLa/HeartMuLa-oss-3B-happy-new-year

## Resumen

HeartMuLa-oss-3B-happy-new-year es un modelo generativo de música de código abierto desarrollado por MuLa Labs, publicado en Hugging Face con licencia Apache 2.0. Se trata de un modelo de texto-a-audio especializado en la síntesis de canciones a partir de letras y descripciones textuales, con un enfoque declarado en la controlabilidad de la letra y la calidad musical. Con 3.938.113.536 parámetros (aproximadamente 3.900 millones), se posiciona como una de las propuestas abiertas más grandes para generación musical en el momento de su publicación.

El modelo forma parte de una familia más amplia que incluye el códec de audio HeartCodec-oss y el transcriptor HeartTranscriptor-oss, lo que permite construir un pipeline completo de generación, codificación y transcripción musical. La variante "happy-new-year" se presenta en la model card como la versión recomendada frente a HeartMuLa-oss-3B, y el repositorio ocupa 15,8 GB en formato safetensors.

Su relevancia actual radica en que ofrece generación musical de alta calidad con pesos abiertos y licencia permisiva, algo poco habitual en un dominio dominado por modelos cerrados. Soporta múltiples idiomas (chino, inglés, japonés, coreano y español) y está pensado tanto para experimentación local como para integración en productos de creación musical.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de audio/música; detalles no especificados en la información proporcionada) |
| Parámetros totales | 3.938.113.536 (~3,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingual, zh, en, ja, ko, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-audio |
| Tamaño del repositorio | 15,8 GB |
| Fecha de creación | 2026-02-13 |
| Última actualización | 2026-12-01 |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, diseño del decodificador de audio ni esquema de condicionamiento texto-a-audio). La model card describe el modelo como un sistema de generación musical de texto a audio centrado en la controlabilidad de la letra, pero no especifica la composición del dataset de entrenamiento, el número de tokens o muestras utilizadas, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí se conoce es que el modelo se integra en un ecosistema con componentes separados: HeartCodec-oss, que actúa como códec de audio (tokenizador/decodificador), y HeartTranscriptor-oss, orientado a transcripción. El paper asociado (arXiv:2601.10547) se titula "HeartMuLa: A Family of Open Sourced Music Foundation Models" y probablemente contiene los detalles técnicos de arquitectura y entrenamiento, aunque esos datos no están incluidos en la información disponible para esta ficha.

## Capacidades

- Generación de música a partir de letras y descripciones textuales (text-to-audio).
- Control de la letra cantada, que la model card destaca como principal fortaleza frente a alternativas.
- Creación de covers y remixes de canciones existentes (según la descripción del producto online).
- Edición de pasajes concretos de una canción en el entorno MuLa Studio (funcionalidad del producto, no necesariamente del modelo abierto).
- Soporte multilingüe en la generación: chino, inglés, japonés, coreano y español.
- Integración con HeartCodec-oss para codificación/decodificación de audio y con HeartTranscriptor-oss para transcripción.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Composición de canciones con letra controlada: el modelo permite introducir una letra y obtener una pieza cantada, lo que resulta útil para maquetas rápidas de autores y productores que necesitan explorar melodías sobre un texto concreto.
- Generación de jingles y música publicitaria: al soportar descripciones textuales y varios idiomas, se puede producir música breve adaptada a campañas en español, inglés o chino sin depender de un estudio.
- Prototipado en producción musical: compositores pueden generar varias versiones de un estribillo o una sección y seleccionar la mejor antes de grabar con músicos reales, reduciendo el coste de iteración.
- Localización de contenido musical: la cobertura de zh, en, ja, ko y es permite adaptar canciones o piezas promocionales a distintos mercados con una única herramienta.
- Investigación en generación musical: al ser Apache 2.0 y publicar pesos en safetensors, sirve como base para experimentos académicos sobre condicionamiento por letra y evaluación de calidad musical.
- Creación de contenido para vídeo y streaming: generación de bandas sonoras libres de derechos para vídeos, pódcasts o directos, aprovechando la licencia permisiva.
- Integración en herramientas de edición de audio: combinado con HeartCodec-oss y HeartTranscriptor-oss, permite construir pipelines de generación, análisis y transcripción dentro de un DAW o una aplicación web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~3,9 B parámetros en precisión completa (fp32) requeriría del orden de 15-16 GB solo para los pesos, y en fp16/bf16 alrededor de 8 GB, sin contar el códec de audio y los buffers de generación; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría esperar que funcione en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090/4090 de 24 GB) en precisión reducida, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No confirmado; depende de la cuantización y del componente de códec, no documentados.
- Opciones de despliegue: el repositorio GitHub oficial (heartlib) ofrece instrucciones de quickstart y despliegue local. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación musical texto-a-audio de código abierto) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La información técnica es escasa: no se documentan arquitectura, datos de entrenamiento, cuantizaciones soportadas ni benchmarks, lo que dificulta una evaluación rigurosa previa a producción.
- Riesgo de alucinación y artefactos de audio: como todo modelo generativo, puede producir letras mal pronunciadas, secciones incoherentes o calidad variable; no hay métricas publicadas que cuantifiquen este riesgo.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con datos musicales multilingües es probable que refleje sesgos de estilo y de representación cultural; no hay información al respecto.
- Limitaciones de idioma: aunque se listan cinco idiomas, no se especifica el nivel de calidad por idioma ni si el español tiene el mismo rendimiento que el chino o el inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento y de los componentes auxiliares (HeartCodec, HeartTranscriptor) antes de desplegar en producción.
- La model card incluye enlaces con parámetros UTM y promociona el servicio online heartmula.com; parte de las capacidades descritas (covers, remixes, edición por pasajes) corresponden al producto comercial y no necesariamente al modelo abierto.
- No hay información sobre longitud máxima de audio generado, latencia ni estabilidad en generaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Variante base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Códec recomendado: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- Códec alternativo: https://huggingface.co/HeartMuLa/HeartCodec-oss
- Transcriptor: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Sitio web: https://heartmula.com/
- Demo: https://heartmula.github.io/
- Contacto: contact@mulalabs.ai
