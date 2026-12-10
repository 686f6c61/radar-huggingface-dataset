# mradermacher/Mage-VL-i1-GGUF

## Resumen

Mage-VL-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir de microsoft/Mage-VL, un modelo de visión-lenguaje (VLM) desarrollado por Microsoft Research. El modelo base resuelve tareas de comprensión de imagen y vídeo, con especial énfasis en comprensión de vídeo en streaming, y esta versión empaqueta sus pesos en formatos GGUF con cuantización de tipo imatrix para facilitar su despliegue en llama.cpp y herramientas compatibles.

El modelo base cuenta con 4.411.424.256 parámetros (aproximadamente 4,4 mil millones) en formato safetensors, lo que lo sitúa en la gama compacta de los VLM y permite su ejecución en GPUs de consumo. La licencia Apache 2.0 del modelo base se mantiene en esta redistribución, lo que facilita su uso comercial sin restricciones adicionales.

Esta ficha se centra en la versión cuantizada, que ofrece 24 variantes de cuantización desde IQ1_S (1,3 GB) hasta Q6_K (3,7 GB), además del fichero imatrix para generar cuantizaciones propias. La relevancia actual radica en que permite ejecutar un VLM especializado en vídeo en hardware modesto, algo poco habitual en esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformers); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base microsoft/Mage-VL mas alla de su naturaleza multimodal (vision-lenguaje). Se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF/DPO o innovaciones como decodificacion especulativa o attention lineal.

Lo que si se conoce es el proceso de cuantizacion aplicado por mradermacher: se han generado cuantizaciones de tipo imatrix (importance matrix), que emplean una matriz de importancia calculada sobre datos de calibracion para preservar mejor la calidad en bits bajos. El repositorio incluye el fichero `Mage-VL.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Las cuantizaciones estaticas (sin imatrix) estan disponibles en el repositorio hermano mradermacher/Mage-VL-GGUF, que tambien aloja los ficheros mmproj necesarios para el procesamiento de vision.

## Capacidades

- Comprension de imagen: al ser un modelo vision-lenguaje, procesa entradas visuales y genera descripciones, respuestas y analisis sobre ellas.
- Comprension de video: la etiqueta `video-understanding` de la model card indica capacidad para analizar contenido de video.
- Video en streaming: la etiqueta `streaming` sugiere soporte para procesamiento de video en tiempo real o por flujos.
- Generacion de texto conversacional: la etiqueta `conversational` indica uso en dialogos multi-turno.
- Capacidades multimodales: combina entrada visual (imagenes y video) con salida de texto.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura de endpoints compatible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de video en streaming: el modelo puede procesar flujos de video continuos para generar descripciones o alertas en tiempo real, aprovechando su etiqueta de streaming y su tamano compacto que permite baja latencia.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes o videos para detectar contenido inapropiado, desplegable en GPUs de consumo gracias a las cuantizaciones de 2-3 GB.
- Accesibilidad: generacion de descripciones textuales de videos para personas con discapacidad visual, usando la cuantizacion Q4_K_M (2,8 GB) en hardware modesto.
- Indexado y busqueda de archivos multimedia: extraccion de descripciones y metadatos de grandes volumenes de video para su posterior busqueda semantica, con la ventaja de poder ejecutarse en local sin depender de APIs.
- Vigilancia y monitorizacion: analisis de camaras de seguridad en tiempo real con procesamiento en el borde (edge), donde el reducido consumo de VRAM de las cuantizaciones IQ2/IQ3 es critico.
- Prototipado e investigacion: evaluacion rapida de un VLM especializado en video en entornos de desarrollo con una sola GPU, usando llama.cpp u Ollama para iterar sin infraestructura dedicada.
- Asistentes conversacionales con entrada visual: integracion en chatbots que reciben capturas de pantalla o clips cortos y responden en ingles, aprovechando la naturaleza conversacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (IQ1_S) y 4,5 GB (Q6_K) aproximadamente, incluyendo overhead de contexto y el fichero mmproj de vision (que reside en el repositorio estatico).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones altas; las cuantizaciones IQ2/IQ3 caben en GPUs de 4 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) e incluso RTX 3050 (8 GB) con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; para vision es necesario el fichero mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mage-VL-i1-GGUF (este) | 4,4 B | No disponible | Apache 2.0 | GGUF | Especializado en video y streaming |
| microsoft/Mage-VL (base) | 4,4 B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Mage-VL-GGUF (estatico) | 4,4 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas y mmproj |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Idiomas distintos del ingles: no se declaran capacidades multilingues, por lo que su uso en produccion con otros idiomas es arriesgado.
- Cuantizaciones de muy baja calidad: las variantes IQ1_S, IQ1_M y Q2_K_S degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Vision requiere mmproj: los ficheros mmproj no estan en este repositorio sino en el estatico (mradermacher/Mage-VL-GGUF); sin ellos el modelo no procesa imagenes ni video.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion en el modelo base ni en las cuantizaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original en microsoft/Mage-VL.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-10, lo que puede indicar metadatos inconsistentes; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- Sin descargas ni likes: el repositorio no tiene traccion, por lo que no hay validacion comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mage-VL-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Repositorio de cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/Mage-VL-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mage-VL-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
