# Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3

## Resumen

Surt v3 es un modelo de reconocimiento automático del habla (ASR) especializado en Gurbani en escritura gurmukhi, desarrollado por Gurbani-AI-sevadaar. Se trata de un ajuste fino de `openai/whisper-small` (241,7 millones de parámetros) entrenado desde cero sobre aproximadamente 660 horas de audio canónico de Gurbani, cubriendo tanto la recitación pausada (sehaj path) como el canto musical (kirtan). El modelo resuelve un problema específico: la transcripción fiable de textos religiosos sij con alineación estricta respecto al Sri Guru Granth Sahib Ji, algo que los modelos Whisper genéricos no cubren con precisión.

La relevancia actual del modelo radica en su especialización vertical y en su tamaño reducido, que permite despliegue en hardware modesto. El autor ha publicado además un modelo sucesor, `sttm-asr-conformer-v5`, más ligero (120 M de parámetros) y con mejor rendimiento en kirtan, por lo que Surt v3 debe considerarse una versión consolidada pero no la punta de lanza del proyecto. El modelo se distribuye bajo licencia Apache 2.0 y está disponible en formato safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por chunk en Whisper) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | punjabi (`pa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 241,7 millones de parámetros, y se ha ajustado mediante un arranque en frío (cold start) desde el checkpoint base, sin warm-start ni herencia de sesgos de versiones anteriores (v1/v2). El entrenamiento se realizó sobre aproximadamente 660 horas de audio canónico de Gurbani, con una mezcla de ~220 horas de sehaj path (36 %) y ~420 horas de kirtan (64 %), aplicando un sobremuestreo del flujo auxiliar de kirtan con `AUX_TRAIN_PROBABILITY=0.64`. Las etiquetas se normalizaron a la columna `final_text` y se alinearon al Sri Guru Granth Sahib Ji; los marcadores de verso (॥) se eliminaron durante el entrenamiento.

El modelo final corresponde al paso 12000. El autor documenta que el mejor checkpoint en sehaj path fue el paso 11000 (WER 15,84 / CER 5,15), disponible en el repositorio de entrenamiento `surindersinghssj/surt-small-v3-training`. No se menciona el uso de RLHF ni DPO en la información disponible. La salida se genera en escritura gurmukhi (ਗੁਰਮੁਖੀ) con la etiqueta de idioma `pa` y `task=transcribe`.

## Capacidades

- Reconocimiento automático del habla en punjabi, con salida en escritura gurmukhi.
- Transcripción de recitación pausada de Gurbani (sehaj path) con WER del 16,31 % en el conjunto de evaluación canónico.
- Transcripción de canto musical (kirtan) con WER del 54,80 % y CER del 28,00 %.
- Alineación de etiquetas al Sri Guru Granth Sahib Ji, lo que permite comparar la transcripción con el texto canónico.
- Procesamiento por chunks de 30 segundos mediante la pipeline de transformers (`chunk_length_s=30`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Transcripción de sesiones de sehaj path: el modelo convierte grabaciones de recitación pausada en texto gurmukhi alineado con el SGGS, adecuado para archivos religiosos o aplicaciones de seguimiento de lectura.
- Generación de subtítulos para vídeos de kirtan: con un WER del 54,8 %, el modelo sirve como primera pasada de transcripción que luego requiere revisión humana, útil para canales de YouTube con contenido musical sij.
- Aplicaciones móviles de apoyo a la lectura: al ser un modelo de 242 M de parámetros, puede ejecutarse en dispositivos con recursos limitados para asistir a lectores que necesitan verificar la pronunciación de versos.
- Indexación y búsqueda de archivos de audio: la transcripción canónica permite buscar fragmentos concretos del SGGS dentro de grandes colecciones de grabaciones.
- Evaluación de pronunciación de estudiantes: comparando la transcripción del modelo con el texto canónico se pueden detectar desviaciones en la recitación.
- Investigación lingüística y religiosa: corpus transcritos y alineados para estudios de variantes de recitación y canto.
- Integración en pipelines de accesibilidad: subtitulado automático de retransmisiones de ceremonias sij en directo, con la salvedad del error en kirtan.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dominio | Conjunto de evaluación | WER | CER |
|---|---|---|---|
| Sehaj path (paso 12000, final) | `gurbani-sehajpath-yt-captions-eval-canonical` | 16,31 | 5,25 |
| Sehaj path (mejor, paso 11000) | `gurbani-sehajpath-yt-captions-eval-canonical` | 15,84 | 5,15 |
| Kirtan (paso 12000, final) | `gurbani-kirtan-yt-captions-eval-canonical` | 54,80 | 28,00 |

Evolución del WER en sehaj path por paso de entrenamiento:

| Paso | WER | CER |
|---|---|---|
| 500 | 27,57 | 8,30 |
| 2000 | 26,17 | 8,20 |
| 5000 | 24,13 | 7,57 |
| 7500 | 16,97 | 5,54 |
| 9000 | 16,17 | 5,17 |
| 11000 | 15,84 | 5,15 |
| 12000 (final) | 16,31 | 5,25 |

Evolución del WER en kirtan:

| Paso | WER | CER |
|---|---|---|
| 7500 | 57,36 | 29,66 |
| 9000 | 54,92 | 28,27 |
| 12000 (final) | 54,80 | 28,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 241,7 M de parámetros en precisión completa (fp32) el peso ronda los 1 GB, por lo que en fp16 o int8 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y presumiblemente llama.cpp/Ollama no aplican por ser un modelo de audio; vLLM y TGI no están documentados para Whisper en esta ficha.
- Latencia y throughput estimados: no disponibles.
- El autor indica que el sucesor `sttm-asr-conformer-v5` (120 M) corre en CPU de móvil mediante ONNX, lo que sugiere que Surt v3 es más pesado pero igualmente desplegable en entornos modestos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER sehaj | WER kirtan | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Surt v3 (este modelo) | 241,7 M | 30 s por chunk | 16,31 | 54,80 | Apache 2.0 | Hugging Face |
| sttm-asr-conformer-v5 | 120 M | no disponible | similar | 44,5 (CTC) / 34,0 (RNNT) | no disponible | Hugging Face |
| openai/whisper-small (base) | 241,7 M | 30 s por chunk | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo sucesor v5 es más ligero y con mejor WER en kirtan (44,5 % CTC / 34,0 % RNNT frente al 51,4 % de Surt v3 en el mismo conjunto de test), aunque el autor indica que en sehaj path el rendimiento es similar y que en uso en directo con ventanas cortas v5 rinde igual o ligeramente mejor.

## Limitaciones y advertencias

- El WER en kirtan es alto (54,80 %), lo que limita su uso en producción sin revisión humana para contenido musical.
- El modelo solo soporta punjabi (`pa`); no está entrenado para otros idiomas.
- Riesgo de alucinación en pasajes musicales o con ruido de fondo, típico de los modelos Whisper en dominios fuera de distribución.
- El modelo sucesor `sttm-asr-conformer-v5` está recomendado por el propio autor como reemplazo, por lo que Surt v3 puede considerarse obsoleto para nuevos despliegues.
- Los benchmarks declarados tienen `verified: false`; no han sido verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el contenido religioso transcrito puede estar sujeto a consideraciones culturales y de respeto que el usuario debe evaluar.
- No se documentan sesgos específicos ni limitaciones de contexto más allá de la ventana estándar de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3
- Modelo sucesor: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de entrenamiento (checkpoint paso 11000): https://huggingface.co/surindersinghssj/surt-small-v3-training
- Demo Gradio: https://huggingface.co/spaces/surindersinghssj/surt-v3-gurbani-asr
- Dataset sehaj path canónico: https://huggingface.co/datasets/surindersinghssj/gurbani-sehajpath-yt-captions-canonical
- Dataset sehaj path (estudio): https://huggingface.co/datasets/surindersinghssj/gurbani-sehajpath
- Dataset kirtan canónico: https://huggingface.co/datasets/surindersinghssj/gurbani-kirtan-yt-captions-300h-canonical
- Dataset de evaluación sehaj path: https://huggingface.co/datasets/surindersinghssj/gurbani-sehajpath-yt-captions-eval-canonical
- Dataset de evaluación kirtan: https://huggingface.co/datasets/surindersinghssj/gurbani-kirtan-yt-captions-eval-canonical
