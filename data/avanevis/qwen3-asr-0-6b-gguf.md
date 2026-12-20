# avanevis/qwen3-asr-0.6b-gguf

## Resumen

`avanevis/qwen3-asr-0.6b-gguf` es una copia sin modificaciones del modelo de reconocimiento automático del habla Qwen3-ASR 0.6B de Alibaba Cloud (Qwen Team), convertido a formato GGUF y cuantizado en `Q8_0`. El repositorio lo mantiene AvaNevis para garantizar que la configuración inicial de su software siga funcionando aunque los ficheros originales se muevan. La conversión a GGUF procede de `cstr/qwen3-asr-0.6b-GGUF`, publicada para el proyecto CrispASR, y todos los ficheros del modelo son idénticos byte a byte a los del repositorio original.

El modelo base tiene 938.034.704 parámetros según los metadatos del Hub, está orientado a transcripción multilingüe y cubre 32 idiomas (entre ellos español, inglés, árabe, chino, persa, hindi, ruso y cantonés). Su relevancia práctica radica en que permite ejecutar transcripción de voz en Windows, macOS y Linux con un único fichero GGUF de aproximadamente 1 GB, sin necesidad de GPU de gama alta ni de infraestructura de servidor.

Esta ficha describe la copia GGUF; para detalles de entrenamiento, evaluación y versiones nuevas, la referencia autorizada es el repositorio original de Qwen. La licencia Apache 2.0 se mantiene íntegra en el fichero `LICENSE` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-ASR-0.6B; el repositorio solo documenta el formato GGUF/GGML) |
| Parametros totales | 938.034.704 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (versión actual); `Q4_K` disponible en la revisión `avanevis-r1` |
| Idiomas soportados | 32: ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `ggml`) |
| Tamano del repositorio | 1,7 GB |
| Fichero principal | `qwen3-asr-0.6b-q8_0.gguf` (1.006.809.760 bytes) |
| SHA-256 del fichero Q8_0 | `f547589d5ca582e093b2d3312ad9ff13b609b43d413f972c0e92b823dde70a00` |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-0.6B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de encoder de audio, decoder, mecanismo de atención ni longitud de contexto). Lo único documentado en este repositorio es el proceso de conversión y cuantización: el modelo Qwen3-ASR 0.6B se convirtió a GGUF mediante el trabajo de `cstr` para CrispASR y se publica en cuantización `Q8_0`, con una versión previa en `Q4_K` conservada bajo la etiqueta `avanevis-r1`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset de audio, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras). Para cualquier detalle de arquitectura o entrenamiento debe consultarse la model card del repositorio original `Qwen/Qwen3-ASR-0.6B`.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 32 idiomas, incluidos español, inglés, árabe, chino mandarín, persa, hindi, ruso, turco, vietnamita y cantonés.
- Transcripción de audio en entornos de escritorio Windows, macOS y Linux mediante el formato GGUF, sin dependencias de servidor.
- Ejecución local con cuantización `Q8_0` (mayor fidelidad) o `Q4_K` (menor huella de memoria).
- Soporte de idiomas con escrituras no latinas (árabe, persa, hindi, chino, cantonés, griego, coreano, japonés, tailandés, macedonio).
- No se documentan en la información disponible capacidades de traducción, diarización de hablantes, marcas de tiempo, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el fichero GGUF `Q8_0` de ~1 GB puede cargarse en un portátil convencional y transcribir audio en español o inglés sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeos y pódcasts: al cubrir 32 idiomas, un mismo pipeline puede generar transcripciones para contenido multilingüe y después pasarlas por un traductor externo.
- Accesibilidad y dictado por voz en aplicaciones de escritorio: la integración mediante `ggml`/GGUF permite incrustar el modelo en herramientas nativas de Windows, macOS y Linux sin servicio remoto.
- Procesamiento por lotes de archivos de audio en servidores modestos: con cuantización `Q4_K` la huella de memoria baja respecto a `Q8_0`, lo que facilita ejecutar transcripciones en CPU en máquinas sin GPU dedicada.
- Anonimización previa de grabaciones: transcribir localmente llamadas o entrevistas antes de aplicar redacción de datos personales, evitando exponer el audio original a terceros.
- Integración en pipelines de análisis de contenido: alimentar un índice de búsqueda o un sistema RAG con transcripciones de audio en varios idiomas, usando el modelo como primer eslabón del pipeline.
- Verificación de integridad en despliegues: el repositorio publica el SHA-256 del fichero `Q8_0`, lo que permite validar la descarga en entornos de producción antes de desplegar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero `Q8_0` ocupa 1.006.809.760 bytes (~0,94 GiB) en disco; en inferencia hay que sumar el estado del runtime y los búferes de audio, por lo que conviene reservar del orden de 1,5-2 GB de memoria. La versión `Q4_K` reduce esta cifra, aunque no se publica su tamaño exacto.
- GPU recomendadas: no disponible. Al ser un modelo de 0,6 B en GGUF, es ejecutable en CPU y en GPU consumer; no se especifican modelos concretos (RTX 4090, A100, H100) en la documentación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM, y también en CPU, aunque no se aportan mediciones.
- Opciones de despliegue: el repositorio está etiquetado con la librería `ggml` y asociado a CrispASR; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo base Qwen3-ASR 0.6B compite en la categoría de ASR multilingüe de menos de 1.000 millones de parámetros, pero no se aportan cifras de otros modelos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Este repositorio es una copia de terceros (AvaNevis) y no está respaldado por los autores originales del modelo; para versiones nuevas, preguntas o soporte debe acudirse a `Qwen/Qwen3-ASR-0.6B`.
- La model card no documenta sesgos conocidos, tasas de alucinación ni errores por idioma; deben evaluarse con datos propios antes de usarlo en producción.
- No se especifica la longitud de contexto ni la duración máxima de audio procesable por segmento, lo que limita planificar el troceado de grabaciones largas.
- El rendimiento en idiomas con menos recursos (por ejemplo, macedonio, filipino o cantonés) no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el fichero `LICENSE` y las atribuciones a Qwen Team y a `cstr` en redistribuciones.
- Al ser una cuantización `Q8_0`, puede existir una degradación menor de precisión frente a los pesos originales en punto flotante; no se publican métricas que la cuantifiquen.
- La integración práctica depende de CrispASR o de runtimes compatibles con GGUF; no se garantiza compatibilidad con otras herramientas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/qwen3-asr-0.6b-gguf
- Revisión con cuantización Q4_K: https://huggingface.co/avanevis/qwen3-asr-0.6b-gguf/tree/avanevis-r1
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversión GGUF de referencia: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF
- Commit exacto de la conversión copiada: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF/tree/9583ae4cc0f74c1d1fa0e82f85657dbf876deb30
- Proyecto CrispASR: https://github.com/CrispStrobe/CrispASR
- Sitio del mantenedor: https://avanevis.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
