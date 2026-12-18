# livethatgoodlife/magicmirror

## Resumen

Magic Mirror es un repositorio de modelos ONNX empaquetados para la aplicación Android Magic Mirror, desarrollada por el usuario livethatgoodlife. No se trata de un modelo de lenguaje generativo único, sino de un conjunto de modelos especializados que la app descarga en su primer arranque: detección y reconocimiento facial (OpenCV YuNet y SFace), búsqueda de fotos por texto (SigLIP 2) y procesamiento de voz (Whisper small.en para transcripción, Kokoro-82M para síntesis de voz y el diccionario de misaki).

El repositorio está organizado en carpetas versionadas (`v<N>/`), donde cada versión contiene los ficheros esperados por la app, verificados mediante SHA-256. El tamaño total del repo es de 2,4 GB, lo que da una idea del conjunto de pesos empaquetados. La licencia declarada es `mit-and-apache-2.0`, manteniendo cada modelo subyacente la licencia de sus autores originales (MIT o Apache-2.0), según se detalla en `v1/NOTICE.txt`.

Su relevancia es acotada: no es un modelo para evaluar como LLM, sino un paquete de artefactos de inferencia listos para desplegar en dispositivo (edge) en el contexto de una aplicación concreta de tablet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos ONNX: CNN para detección/ reconocimiento facial (YuNet, SFace), modelo visión-lenguaje (SigLIP 2), modelo ASR (Whisper small.en) y modelo TTS (Kokoro-82M) |
| Parametros totales | No disponible (depende de cada submodelo; Kokoro-82M tiene 82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; cuantización interna no especificada) |
| Idiomas soportados | No disponibles (Whisper small.en está orientado a inglés) |
| Licencia | mit-and-apache-2.0 (cada submodelo conserva su licencia original, MIT o Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: agrupa modelos de terceros convertidos a ONNX para su ejecución en tablet. Las piezas identificadas en la model card son:

- **Detección facial**: OpenCV YuNet, un detector CNN ligero orientado a inferencia en tiempo real.
- **Reconocimiento facial**: OpenCV SFace, modelo de embeddings faciales para verificación e identificación.
- **Búsqueda de fotos**: SigLIP 2, modelo visión-lenguaje de emparejamiento imagen-texto, usado para búsqueda semántica sobre la galería.
- **Voz (ASR)**: Whisper small.en, transcripción de audio a texto en inglés.
- **Voz (TTS)**: Kokoro-82M, síntesis de voz con 82 millones de parámetros.
- **Voz (fonética)**: diccionario de misaki, empleado habitualmente en pipelines de TTS para conversión grafema-fonema.

No se dispone de información sobre datos de entrenamiento, número de tokens, procesos de alineación (RLHF/DPO) ni innovaciones técnicas específicas de esta conversión. La única información operativa es el versionado por carpetas y la verificación de integridad mediante SHA-256.

## Capacidades

- Detección de rostros en imagen (YuNet).
- Extracción de embeddings y reconocimiento/verificación facial (SFace).
- Búsqueda de fotografías mediante consultas en lenguaje natural (SigLIP 2).
- Transcripción de voz a texto en inglés (Whisper small.en).
- Síntesis de voz (Kokoro-82M) con soporte fonético vía diccionario de misaki.
- Ejecución en dispositivo (edge) en formato ONNX.
- Verificación de integridad de ficheros por SHA-256 en el arranque de la app.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo general.

## Casos de uso

- **Aplicación de espejo inteligente en tablet**: la app descarga estos modelos en el primer arranque para habilitar detección facial, búsqueda de fotos y voz sin depender de la nube; el versionado por carpetas permite actualizaciones controladas.
- **Búsqueda semántica en galería local**: SigLIP 2 permite consultas del tipo "fotos en la playa" sobre el almacenamiento del dispositivo, sin enviar imágenes a servidores externos.
- **Control por voz de la app**: Whisper small.en transcribe comandos de voz en inglés y Kokoro-82M genera respuestas habladas, todo en local.
- **Reconocimiento de personas en el hogar**: YuNet + SFace permiten detectar y verificar identidades de forma local, útil en escenarios de personalización de la interfaz.
- **Despliegue offline en dispositivos con recursos limitados**: al estar en ONNX, los modelos pueden ejecutarse con ONNX Runtime en CPU o aceleración ligera, sin GPU dedicada.
- **Integración en pipelines de verificación de integridad**: el esquema de SHA-256 por fichero sirve como referencia para distribuir modelos de forma reproducible en aplicaciones móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: no disponible de forma desglosada; el repo completo ocupa 2,4 GB, por lo que el almacenamiento necesario en el dispositivo es del orden de esa cifra.
- **GPU recomendadas**: no disponible; el formato ONNX sugiere ejecución en CPU o aceleradores móviles (NNAPI, GPU integrada) más que en GPU de datacenter.
- **Consumer GPU**: no aplica como requisito principal; está pensado para tablet.
- **Opciones de despliegue**: ONNX Runtime (incluida su variante móvil), con posible aceleración NNAPI/XNNPACK en Android.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único comparable con LLMs; agrupa varios modelos de terceros (YuNet, SFace, SigLIP 2, Whisper small.en, Kokoro-82M) cuyas comparativas individuales corresponden a sus respectivos proyectos originales.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no debe evaluarse como LLM ni usarse para generación de texto general.
- Whisper small.en está orientado a inglés; el multilingüismo no está garantizado.
- La licencia `mit-and-apache-2.0` es agregada; cada submodelo conserva su licencia original (MIT o Apache-2.0) y debe revisarse `v1/NOTICE.txt` antes de uso comercial.
- Los modelos de reconocimiento facial implican riesgos de privacidad y sesgo; su uso en producción requiere evaluación ética y legal (RGPD en la UE).
- No se documentan datos de entrenamiento ni evaluaciones de sesgo o alucinación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-18; no hay evidencia de adopción ni mantenimiento comunitario.
- Depende de la app Magic Mirror para su uso previsto; fuera de ese contexto, la utilidad de los artefactos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/livethatgoodlife/magicmirror
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
