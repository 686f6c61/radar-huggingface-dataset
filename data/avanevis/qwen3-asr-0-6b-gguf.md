# avanevis/qwen3-asr-0.6b-gguf

## Resumen

`avanevis/qwen3-asr-0.6b-gguf` es una copia sin modificaciones del modelo de reconocimiento automático del habla (ASR) Qwen3-ASR 0.6B en formato GGUF, concretamente en cuantización `Q4_K`. El modelo original pertenece al Qwen Team de Alibaba Cloud y esta publicado bajo licencia Apache 2.0; la conversión a GGUF la realizó el usuario `cstr` para el proyecto CrispASR, y AvaNevis la redistribuye para garantizar que la configuración inicial de su software siga funcionando aunque los ficheros originales se muevan.

El interés practico de esta ficha radica en que ofrece transcripción multilingüe (52 idiomas y dialectos, incluido persa/farsi) en un único fichero de 669 MB, ejecutable en CPU o GPU modesta mediante el ecosistema GGML. Con 938 millones de parámetros totales según los metadatos del Hub, es una alternativa ligera a modelos ASR de mayor tamaño para despliegues locales en Windows, macOS y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Qwen3; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 938.034.704 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (unico fichero publicado en este repositorio) |
| Idiomas soportados | 52 idiomas y dialectos: ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ggml) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. El repositorio es una copia byte a byte de la conversion GGUF realizada por `cstr` a partir de `Qwen/Qwen3-ASR-0.6B`, por lo que cualquier detalle de arquitectura, datos de entrenamiento o tecnicas de alineacion debe consultarse en el repositorio del modelo base.

Lo unico verificable en esta copia es el empaquetado: un unico fichero `qwen3-asr-0.6b-q4_k.gguf` de 669.367.968 bytes con SHA-256 `968e5695eaa8a6cafa2da1e080869072fdba8f3509c4b8dc1f489d519629bc91`, pensado para su uso con el motor CrispASR.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 52 idiomas y dialectos, incluidos arabe, chino, hindi, persa/farsi, cantonés (`yue`) y filipino.
- Transcripcion ligera ejecutable en local sobre Windows, macOS y Linux mediante el ecosistema GGML.
- Ejecucion en CPU o en GPU de gama baja gracias a la cuantizacion Q4_K y al tamano reducido del fichero.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, timestamps, tool calling ni modo de razonamiento.

## Casos de uso

- Subtitulado de videos en local: el modelo transcribe audio a texto en 52 idiomas sin enviar datos a la nube, lo que resulta adecuado para creadores que procesan material sensible o con volumen alto y no quieren depender de APIs de pago.
- Dictado por voz en aplicaciones de escritorio: al ser un unico fichero GGUF de 669 MB, puede integrarse en herramientas de productividad para Windows, macOS y Linux que necesiten transcripcion sin conexion.
- Actas y notas de reuniones: transcripcion de grabaciones de reuniones en varios idiomas para generar borradores de actas, aprovechando el soporte multilingüe del modelo.
- Accesibilidad: generacion de subtitulos automaticos para contenido audiovisual dirigido a personas con discapacidad auditiva, en entornos donde no se permite el procesamiento en la nube.
- Procesamiento por lotes de archivos de audio: transcripcion masiva de entrevistas, podcasts o llamadas de atencion al cliente en un servidor sin GPU dedicada, usando el backend GGML en CPU.
- Investigacion en ASR multilingüe: punto de partida reproducible (con hash SHA-256 verificable) para experimentos de evaluacion o comparacion de motores GGML como CrispASR frente a otros backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero Q4_K ocupa 669 MB, por lo que la huella de memoria sera del orden de ese tamano mas las estructuras del runtime GGML.
- GPU recomendadas: no se especifican; al tratarse de un modelo de 0,6B en Q4_K, es razonable esperar que funcione en GPU consumer de gama baja, aunque no hay datos oficiales en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos ~1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: CrispASR (motor para el que se realizo la conversion); otros runtimes GGML/GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| avanevis/qwen3-asr-0.6b-gguf | 938 M | no disponible | Apache 2.0 | GGUF (Q4_K) | Copia de cstr/qwen3-asr-0.6b-GGUF |
| Qwen/Qwen3-ASR-0.6B | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base original |
| cstr/qwen3-asr-0.6b-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Conversion original para CrispASR |

## Limitaciones y advertencias

- Es una copia de terceros: el modelo pertenece al Qwen Team y la conversion a `cstr`; AvaNevis no es el autor y los autores originales no respaldan esta distribucion.
- Los ficheros son identicos byte a byte a la conversion original en el commit `9583ae4cc0f74c1d1fa0e82f85657dbf876deb30`; para versiones nuevas o soporte debe acudirse al repositorio original.
- Solo se publica una cuantizacion (Q4_K); no hay variantes de mayor o menor precision en este repositorio.
- No hay informacion sobre sesgos, tasas de error por idioma, calidad en audio ruidoso ni comportamiento con acentos, por lo que debe validarse antes de usarlo en produccion.
- No se documentan capacidades de puntuacion, timestamps ni diarizacion; si el caso de uso las requiere, habra que combinarlo con otras herramientas.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion del modelo base y de la conversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/qwen3-asr-0.6b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversion GGUF original: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF
- Commit exacto copiado: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF/tree/9583ae4cc0f74c1d1fa0e82f85657dbf876deb30
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Sitio del distribuidor: https://avanevis.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
