# chinayin/sherpa-onnx-qwen3-asr-1.7B-int8

## Resumen

sherpa-onnx-qwen3-asr-1.7B-int8 es una exportación a ONNX del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-1.7B, empaquetada específicamente para su uso con la clase `OfflineQwen3ASRModel` de la librería k2-fsa/sherpa-onnx. El autor de la conversión es el usuario chinayin, que mantiene un repositorio de recetas de exportación (chinayin/sherpa-onnx-models) con compilaciones reproducibles mediante GitHub Actions. El modelo resuelve el problema de ejecutar un ASR de 1.700 millones de parámetros en entornos sin GPU, ya que la cuantización int8 dinámica reduce el peso del decoder a poco más de 1,9 GB y permite inferencia en CPU.

El interés de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: toma los pesos originales de Qwen3-ASR-1.7B (commit 7278e1e) y los convierte a un grafo ONNX de tres etapas (frontend convolucional, encoder y decoder) con cuantización int8 dinámica, opset 17 y datos externos. El resultado es un paquete de 2,4 GB en el repositorio que incluye también el tokenizer y ficheros de checksums para verificar la integridad de la descarga.

La relevancia actual es práctica: sherpa-onnx es una de las librerías de inferencia de voz más extendidas para despliegue en producción sin dependencias pesadas, y disponer de un ASR de la familia Qwen3 en formato ONNX int8 amplía las opciones para transcripción offline en dispositivos de borde, servidores sin GPU y pipelines embebidos. La licencia Apache-2.0 del modelo base se mantiene en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportación ONNX de Qwen3-ASR-1.7B: frontend convolucional + encoder + decoder (grafo de tres etapas) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | no disponible; `max_total_len=1024` como parámetro de decodificación en sherpa-onnx |
| Tipos de cuantizacion | int8 dinámica (`int8_dynamic`), opset 17, datos externos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx` + `.data`), tokenizer en JSON/BPE |
| Tamano del repositorio | 2,4 GB |
| Version de release | v26.12.5 |
| Fecha de compilacion | 2026-12-05T08:57:13Z |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original Qwen3-ASR-1.7B más allá de su naturaleza de ASR y su tamaño (1.700 millones de parámetros). Lo que sí está documentado es la topología del artefacto exportado: un grafo ONNX dividido en tres componentes. El primero es `conv_frontend.onnx` (45,9 MiB), un frontend convolucional que procesa la señal de audio. El segundo es `encoder.int8.onnx` (299,7 MiB), el codificador acústico cuantizado. El tercero es `decoder.int8.onnx` (5,2 MiB) junto con su fichero de datos externos `decoder.int8.onnx.data` (1.937,9 MiB), que concentra la mayor parte de los pesos.

La conversión se realizó con cuantización int8 dinámica, opset 17 y almacenamiento de datos externos, una configuración habitual para reducir el tamaño del decoder sin requerir calibración estática. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens procesados, ni si hubo etapas de RLHF o DPO, ya que la model card únicamente documenta el proceso de exportación y no el entrenamiento del modelo base. La build es reproducible: se referencia el commit exacto de los pesos upstream (7278e1e70fe206f11671096ffdd38061171dd6e5), el commit de la receta de exportación (d8efbe1e379e62829c330b696f1dc4a6c832cf4e) y el log de la acción de GitHub que generó el artefacto.

## Capacidades

- Reconocimiento automático de voz (ASR) offline: transcripción de audio a texto mediante la clase `OfflineRecognizer.from_qwen3_asr` de sherpa-onnx.
- Inferencia en CPU: el paquete está diseñado para ejecutarse con `provider="cpu"`, sin necesidad de GPU.
- Procesamiento por lotes offline: la modalidad "offline" implica que el reconocimiento se realiza sobre segmentos de audio completos, no en streaming.
- Control de longitud de decodificación mediante `max_total_len=1024`.
- Tokenizer BPE incluido en el paquete (`vocab.json`, `merges.txt`, `tokenizer_config.json`, `generation_config.json`).
- Verificación de integridad mediante `checksums.sha256` y metadatos de build en `meta.json`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generation ni modo thinking.

## Casos de uso

- Transcripción offline en servidores sin GPU: el modelo se ejecuta con `provider="cpu"` en sherpa-onnx, de modo que permite transcribir audio en máquinas virtuales o contenedores sin acelerador hardware, usando los 1,9 GB del decoder int8 como principal consumo de memoria.
- Subtitulado y postproducción de vídeo: al ser un modelo offline, se puede procesar un fichero de audio completo y generar la transcripción para sincronizar subtítulos, integrándolo en un pipeline de ffmpeg + sherpa-onnx.
- Despliegue en dispositivos de borde: el tamaño contenido del encoder (299,7 MiB) y el frontend convolucional (45,9 MiB) permiten distribuir el modelo en equipos con recursos limitados, siempre que se acepte el coste de memoria del decoder.
- Transcripción de reuniones y notas de voz: integrado en una aplicación de escritorio o servicio interno, el modelo convierte grabaciones en texto sin enviar audio a servicios en la nube, lo que simplifica el cumplimiento de privacidad.
- Automatización de pipelines de datos de voz: para equipos que necesitan transcribir grandes volúmenes de audio de forma reproducible, la build versionada (v26.12.5) y los checksums permiten fijar una versión exacta del modelo en producción.
- Investigación en ASR y evaluación comparativa: al ser una exportación ONNX con pesos verificables, sirve como referencia para comparar latencia y calidad frente a otros modelos ASR integrados en sherpa-onnx.
- Integración en aplicaciones Python y C++ mediante la API de sherpa-onnx, que expone el reconocedor con rutas explícitas a cada componente ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta el proceso de exportación, los tamaños de fichero y los checksums, sin métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (`provider="cpu"`); en CPU, el consumo de RAM vendrá dominado por el decoder int8 de aproximadamente 1,9 GB más el encoder de 299,7 MiB y el frontend de 45,9 MiB.
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte de CUDA ni de otros proveedores en esta exportación.
- Opciones de despliegue: sherpa-onnx (API Python y C++), mediante `sherpa_onnx.OfflineRecognizer.from_qwen3_asr` con rutas a `conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx` y el directorio `tokenizer`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la exportación; al tratarse de un ASR, los sesgos dependerán del dataset de entrenamiento original de Qwen3-ASR-1.7B, sobre el que no hay información en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos ASR pueden generar texto plausible en segmentos de audio ruidosos o silenciosos, pero no se aportan métricas al respecto.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud máxima de audio procesable; el único parámetro documentado es `max_total_len=1024` en la decodificación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3-ASR-1.7B para confirmar condiciones adicionales del proyecto Qwen.
- El artefacto es una exportación de un tercero (chinayin), no una publicación oficial de Qwen; la calidad de la conversión y de la cuantización int8 dinámica no está validada con métricas en la model card.
- La cuantización int8 dinámica puede degradar la precisión respecto a los pesos originales en fp16/bf16; no se aportan datos de la magnitud de esa degradación.
- El modelo es "offline": no está pensado para streaming en tiempo real ni para reconocimiento incremental.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chinayin/sherpa-onnx-qwen3-asr-1.7B-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Commit de los pesos upstream: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Receta de exportación: https://github.com/chinayin/sherpa-onnx-models
- Log de la build: https://github.com/chinayin/sherpa-onnx-models/actions/runs/47500525719
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
