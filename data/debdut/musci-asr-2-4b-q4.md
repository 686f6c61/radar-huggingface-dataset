# debdut/musci-asr-2.4b-q4

## Resumen

Musci-ASR-2.4B (MLX `q4`) es una conversion cuantizada a 4 bits del modelo de reconocimiento automatico del habla `Musci-research/Musci-ASR-2.4B`, publicada por el usuario debdut en Hugging Face. El modelo original ha sido desarrollado por Musci Research y esta disenado para transcripcion de audio en ingles, con una arquitectura de tipo encoder-decoder con atencion por ventanas (windowed audio attention) y un frontend log-mel compatible con Whisper de 128 bins a 16 kHz.

Esta version concreta esta optimizada para Apple Silicon mediante el framework MLX, empleando cuantizacion de 4 bits con `group_size=64` en pesos lineales y de embedding, mientras que las capas de normalizacion, convoluciones y sesgos se mantienen en `bfloat16`. El resultado es un modelo de 1.4 GB en disco que cabe en memoria unificada de equipos Mac y que, segun la model card, alcanza un RTFx de 20.9x con un WER del 7.69 % sobre un conjunto de evaluacion de 8 muestras en ingles.

Su relevancia radica en que permite ejecutar un modelo ASR de 2.4B parametros en hardware de consumo Apple (Mac con chip M-series) sin necesidad de GPU dedicada, manteniendo caracteristicas del modelo original como marcas temporales opcionales cada 2 segundos y el formato de prompt basado en plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atencion por ventanas (windowed audio attention, `n_window=50`, `n_window_infer=800`) y frontend log-mel de 128 bins (Whisper-compatible, 16 kHz) |
| Parametros totales | 382.005.632 (segun metadatos del Hub; el sufijo "2.4B" del nombre no coincide con el recuento de pesos reportado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio procesada por ventanas de 50 frames; `n_window_infer=800`) |
| Tipos de cuantizacion | MLX `q4` (4.02 bits medios / 4.52 bits efectivos), `group_size=64`; normas, convoluciones y sesgos en `bfloat16` |
| Idiomas soportados | Ingles (`en`, alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder orientado a reconocimiento automatico del habla. El encoder de audio procesa la señal mediante atencion por ventanas, con `n_window=50` y `n_window_infer=800`, lo que permite segmentar audios largos sin requerir atencion completa sobre toda la secuencia. El frontend de caracteristicas es un extractor log-mel de 128 bins a 16 kHz compatible con Whisper, almacenado en `feature_extractor.safetensors`. La decodificacion utiliza un formato de prompt basado en plantilla de chat (`chat_template_default.py`), lo que facilita la integracion con pipelines conversacionales.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion `q4` se aplica unicamente a pesos lineales y de embedding, preservando en `bfloat16` las capas sensibles (normas, convoluciones y sesgos), una practica habitual para minimizar la degradacion de calidad en modelos ASR. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de audio en ingles a texto con marcas temporales opcionales cada 2 segundos (`--time-markers`).
- Control del numero maximo de tokens generados (`--max-tokens`).
- Procesamiento por ventanas que permite manejar audios de duracion superior a la ventana de inferencia.
- Inferencia en Apple Silicon mediante MLX, con carga rapida (0.25 s segun la model card).
- Interfaz CLI (`infer_mlx.py`) y API Python (`musci_mlx_infer.transcribe`).
- Soporte de prompt mediante plantilla de chat.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni razonamiento multi-paso.

## Casos de uso

- **Transcripcion local en Mac para reuniones y notas de voz**: el modelo cabe en memoria unificada de Apple Silicon (pico de 1806.2 MB en Metal segun la model card) y permite transcribir grabaciones en ingles sin enviar audio a servicios externos, con marcas temporales para alinear con notas.
- **Subtitulado y post-produccion de video**: el soporte de `--time-markers` cada 2 segundos facilita generar archivos de subtitulos con referencias temporales aproximadas para contenido en ingles.
- **Pipelines de accesibilidad en aplicaciones nativas de macOS**: la API Python `transcribe()` permite integrar la transcripcion en herramientas de escritorio que convierten voz a texto en tiempo casi real (RTFx de 20.9x reportado).
- **Procesamiento por lotes de archivos de audio en servidores Apple**: con un modelo de 1.4 GB en disco y carga en 0.25 s, es viable mantener el modelo residente y procesar colas de audios de 16 kHz en entornos con chips M-series.
- **Prototipado de asistentes de voz para desarrolladores**: la combinacion de plantilla de chat y control de tokens permite experimentar con formatos de prompt y longitudes de salida antes de escalar a modelos mayores.
- **Evaluacion comparativa de cuantizacion en ASR**: al ser una conversion `q4` de un modelo base publico, sirve como referencia para medir el impacto de la cuantizacion (WER 7.69 % / CER 3.38 % en el conjunto de evaluacion de 8 muestras) frente al modelo original.

## Benchmarks y rendimiento

Datos reportados en la model card sobre `eval_data/manifest.json` (ingles, 8 muestras):

| Metrica | Valor |
|---|---|
| Formato / precision | MLX `q4` (4.02 bits medios / 4.52 bits efectivos) |
| Tamano en disco | 1367.7 MB |
| Pico de memoria Metal | 1806.2 MB |
| Tiempo de carga | 0.25 s |
| RTFx global | 20.9x |
| WER % / CER % global | 7.69 % / 3.38 % |
| WER % / CER % en `en` | 7.7 % / 3.4 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El conjunto de evaluacion es muy pequeno (8 muestras), por lo que las cifras deben interpretarse como indicativas y no como una estimacion robusta del rendimiento general.

## Requisitos de hardware

- **VRAM / memoria estimada**: pico de 1806.2 MB de memoria Metal segun la model card; tamano en disco de 1367.7 MB.
- **GPU recomendadas**: Apple Silicon (chips M-series con Metal), entorno para el que esta compilado el formato MLX. No se documenta soporte para GPU NVIDIA o AMD en esta conversion.
- **Cabe en GPU de consumo**: si, en equipos Apple con memoria unificada suficiente (el pico reportado es inferior a 2 GB).
- **Opciones de despliegue**: MLX (libreria nativa de Apple); CLI `infer_mlx.py` y modulo Python `musci_mlx_infer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- **Latencia y throughput**: RTFx de 20.9x y tiempo de carga de 0.25 s reportados en la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la informacion proporcionada. Como referencia estructural, la conversion `q4` deriva de `Musci-research/Musci-ASR-2.4B`, pero no se han publicado en la model card cifras del modelo base sin cuantizar ni de alternativas como Whisper large-v3, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| debdut/musci-asr-2.4b-q4 | 382.005.632 (metadatos Hub) | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Musci-research/Musci-ASR-2.4B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo ingles**: el modelo esta entrenado y evaluado unicamente para `en` con alfabeto latino; no se garantiza rendimiento en otros idiomas.
- **Conjunto de evaluacion minimo**: las metricas de WER/CER provienen de 8 muestras, insuficientes para estimar el rendimiento en dominios reales (acentos, ruido, audio telefonico).
- **Discrepancia en el nombre**: el sufijo "2.4B" del nombre no coincide con los 382.005.632 parametros reportados en los metadatos del Hub; conviene verificar el recuento real antes de planificar recursos.
- **Dependencia de Apple Silicon**: al estar en formato MLX, no es portable directamente a entornos CUDA; requeriria reconversion para GPUs NVIDIA.
- **Riesgo de alucinacion en ASR**: como todo modelo generativo de transcripcion, puede producir texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos; no se documentan mecanismos de mitigacion.
- **Sin datos de entrenamiento**: no se especifican dataset, tokens ni proceso de alineacion, lo que dificulta evaluar sesgos y cobertura.
- **Licencia Apache 2.0**: permite uso comercial, pero debe verificarse la licencia del modelo base `Musci-research/Musci-ASR-2.4B`, no disponible en la informacion proporcionada.
- **Cuantizacion agresiva**: `q4` con 4.02 bits medios puede degradar la precision en comparacion con el modelo original; no se reporta la diferencia de WER frente a la version sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/musci-asr-2.4b-q4
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-2.4B
