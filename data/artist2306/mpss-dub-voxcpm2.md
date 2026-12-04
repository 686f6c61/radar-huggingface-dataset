# artist2306/mpss-dub-voxcpm2

## Resumen

`artist2306/mpss-dub-voxcpm2` es un paquete de redistribucion (runtime pack) que empaqueta el modelo de sintesis de voz `openbmb/VoxCPM2` junto con un entorno Python embebido, dependencias fijadas y utilidades de diarizacion para su uso completamente offline en Windows x64 con CUDA. No se trata de un modelo nuevo ni de un fine-tune con pesos modificados: es un bundle autocontenido pensado para el flujo de doblaje de la aplicacion MicroProduct Subtitle Studio, que lo descarga bajo demanda desde su gestor de modelos con el identificador `voxcpm2-gpu`.

El modelo subyacente, VoxCPM2, es un sistema de text-to-speech con clonacion de voz que cubre 30 idiomas (entre ellos zh, en, ja, ko, es, fr, de, ru) y genera audio nativo a 48 kHz. El pack anade el motor de inferencia por lotes `voxcpm2_infer.py`, que consume un JSONL con `id`, `text`, `reference_audio` y `reference_text`, y produce ficheros WAV junto con un manifiesto y un registro de fallos con reanudacion por omision de elementos ya procesados.

Su relevancia practica es la reproducibilidad: fija `voxcpm==2.0.3`, `speechbrain==1.0.2`, `torch==2.8.0+cu126`, `torchaudio==2.8.0+cu126`, `huggingface-hub==0.36.2` y `transformers==4.57.6`, incluye el snapshot completo del modelo como ficheros reales (sin symlinks ni CAS de Xet) y se valida con `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1` antes de publicarse. El repositorio ocupa 7,6 GB y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el pack no documenta la arquitectura interna de VoxCPM2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el pack distribuye pesos sin especificar formato de cuantizacion) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, ru, it, pt (la model card del pack menciona 30 idiomas en VoxCPM2) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (snapshot de `openbmb/VoxCPM2` como ficheros reales, sin symlinks ni Xet CAS) |
| Modelo base | openbmb/VoxCPM2 |
| Tipo de pipeline | text-to-speech |
| Tamano del repositorio | 7,6 GB (zip de 7.639.159.026 bytes) |
| SHA-256 del zip | 882173e67086fdb1699b4b0aac957676ab748b1d2c93077033c91e2d2cbb836e |
| Plataforma | Windows x64, NVIDIA CUDA |
| Stack fijado | voxcpm 2.0.3, speechbrain 1.0.2, torch 2.8.0+cu126, torchaudio 2.8.0+cu126, huggingface-hub 0.36.2, transformers 4.57.6 |
| Python embebido | CPython 3.11.9 (embeddable) |
| Frecuencia de muestreo de salida | 48 kHz nativo |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de VoxCPM2 (tipo de transformer, atencion, tokenizador acustico o estrategia de decodificacion). El pack se limita a redistribuir los pesos del modelo base `openbmb/VoxCPM2` sin modificarlos, por lo que cualquier detalle arquitectonico o de entrenamiento debe consultarse en la model card del repositorio original.

Lo que si documenta el pack es la capa de inferencia que lo envuelve. El motor `VoxCPM/voxcpm2_infer.py` implementa clonacion por lotes en modo "ultimate": recibe un WAV de prompt, su transcripcion exacta y una referencia de presentador, fija la semilla con `torch.manual_seed(42)` para reproducibilidad y genera audio a 48 kHz. El componente `VoxCPM/embed_segs.py` calcula embeddings de segmento con `speechbrain/spkrec-ecapa-voxceleb` para la diarizacion previa a la clonacion, de modo que cada intervencion se asigna a una voz de presentador antes de sintetizarse. El pipeline de publicacion incluye una compuerta obligatoria: una clonacion completa en chino y una ejecucion de embeddings ECAPA deben funcionar con la cache de blobs de Hugging Face eliminada y con las variables de modo offline activas.

## Capacidades

- Sintesis de voz (text-to-speech) con salida nativa a 48 kHz.
- Clonacion de voz a partir de un WAV de referencia y su transcripcion exacta.
- Doblaje por lotes: entrada JSONL con `id`, `text`, `reference_audio` y `reference_text`; salida `id.wav` mas `manifest.jsonl` y `failures.jsonl`.
- Reanudacion con omision de elementos ya procesados y salida con codigo 0 aunque haya fallos por intervencion.
- Diarizacion de hablantes mediante embeddings ECAPA (`speechbrain/spkrec-ecapa-voxceleb`) para seleccionar la voz del presentador antes de clonar.
- Cobertura multilingue: la model card del pack cita 30 idiomas en VoxCPM2; los declarados en metadatos son en, zh, ja, ko, fr, de, es, ru, it y pt.
- Funcionamiento completamente offline: `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1` resuelven el modelo desde el snapshot local.
- Aislamiento del entorno: Python embebido propio, sin tocar el sistema anfitrion.
- Reproducibilidad por semilla fija (`torch.manual_seed(42)`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Doblaje de subtitulos en produccion audiovisual: el motor por lotes convierte un JSONL de intervenciones en WAV clonados con la voz de cada presentador, con manifiesto y registro de fallos para auditoria; el caso E2E documentado cubre un episodio completo con 72 de 72 intervenciones clonadas, 0 fallbacks y 4 voces diarizadas.
- Integracion en aplicaciones de escritorio Windows: el pack se extrae en el directorio de modelos de la app y se usa como entorno Python privado, de modo que el instalador no necesita dependencias en tiempo de instalacion.
- Entornos sin conectividad o con red restringida: al incluir el snapshot completo como ficheros reales y validarse con modo offline, sirve para estudios de doblaje con estaciones aisladas de internet.
- Postproduccion con multiples presentadores: la diarizacion ECAPA asigna segmentos a hablantes antes de clonar, lo que permite mantener voces consistentes en entrevistas, mesas redondas o podcasts.
- Localizacion multilingue de contenido: con cobertura declarada de en, zh, ja, ko, fr, de, es, ru, it y pt, se puede reutilizar la misma referencia de voz para versiones en distintos idiomas.
- Generacion reproducible de audio para pruebas de regresion: la semilla fija y el stack pinneado permiten comparar salidas entre ejecuciones y detectar cambios en el pipeline.
- Prototipado de asistentes de voz offline: la salida a 48 kHz y la clonacion permiten construir demos de locucion sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento medidos que aporta la model card son de inferencia, no de calidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Carga en caliente | ~20 s | RTX A5000 |
| RTF (real-time factor) | ~1,8 | modo ultimate |
| Pico de VRAM | ~5,6 GiB | RTX A5000 |
| Episodio E2E | 72/72 intervenciones clonadas, 0 fallbacks, 4 voces diarizadas | pipeline de publicacion |

## Requisitos de hardware

- VRAM estimada: ~5,6 GiB de pico en modo ultimate segun la medicion del autor en una RTX A5000.
- GPU recomendadas: NVIDIA con CUDA; el pack fija `torch==2.8.0+cu126`, por lo que requiere un driver compatible con CUDA 12.6.
- GPU de consumo: con ~5,6 GiB de pico, el modelo cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, 3070, 4060 Ti, 4070); no se documenta comportamiento en GPUs de 6 GB o menos.
- Plataforma: exclusivamente Windows x64; no se menciona soporte para Linux ni macOS.
- Despliegue: el pack no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta mediante su propio Python embebido y el script `VoxCPM/voxcpm2_infer.py`.
- Latencia y throughput: RTF ~1,8 en modo ultimate sobre RTX A5000, es decir, aproximadamente 1,8 segundos de computo por segundo de audio generado; la carga en caliente ronda los 20 s.
- Almacenamiento: 7,6 GB para el zip y espacio adicional para el snapshot extraido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros sistemas de clonacion de voz (parametros, contexto, benchmarks ni licencias) que permitan una comparacion rigurosa. Como referencia interna, el unico punto de comparacion documentado es el modelo base `openbmb/VoxCPM2`, del que este pack es una redistribucion sin cambios en los pesos.

## Limitaciones y advertencias

- No es un modelo nuevo: es un bundle de redistribucion; cualquier mejora o correccion debe venir del modelo base `openbmb/VoxCPM2`.
- La licencia Apache-2.0 se hereda del modelo base, pero la model card advierte de que el snapshot original lleva la licencia en la model card y metadatos, no en un fichero LICENSE dentro del snapshot; conviene verificar los terminos upstream antes de un uso comercial.
- El pack incluye DLLs del runtime de NVIDIA CUDA redistribuidas bajo los terminos de la EULA de NVIDIA para redistribucion en aplicaciones; su uso comercial debe cumplir esa EULA.
- Dependencia estricta de Windows x64 y CUDA 12.6: no hay soporte documentado para otras plataformas ni para ejecucion en CPU.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (29 de noviembre de 2026): no hay evidencia de uso comunitario ni de validacion independiente.
- No se documentan sesgos conocidos, tasas de alucinacion ni limites de contexto; al tratarse de un sistema TTS, el riesgo principal es la fidelidad de la clonacion y la pronunciacion en idiomas distintos de los validados en la compuerta de publicacion (la validacion E2E citada es en chino).
- La clonacion de voz plantea riesgos de suplantacion y requiere consentimiento explicito de la persona cuya voz se clona y cumplimiento de la normativa aplicable sobre sintesis de voz.
- El modelo se distribuye sin garantia ("as-is").
- El SHA-256 del zip debe verificarse tras la descarga para garantizar la integridad del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artist2306/mpss-dub-voxcpm2
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Perfil del autor: https://huggingface.co/artist2306
- Checkpoints de diarizacion: `speechbrain/spkrec-ecapa-voxceleb` (referenciado en la model card; no se incluye URL directa en la informacion disponible)
