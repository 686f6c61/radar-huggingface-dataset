# mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT

## Resumen

`mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT` es una conversión a LiteRT-LM del modelo de reconocimiento automático de voz en polaco `shefowl/parakeet-tdt-0.6b-pl`, un fine-tune de FluidVoice-Labs/fluid-speech-pro sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra. El artefacto principal es `parakeet-tdt-0.6b-pl_int8_8s.litertlm`, un fichero único de 615.506.288 bytes con pesos cuantizados a int8 listo para ejecutarse en CPU con LiteRT-LM v0.19.0, incluido en dispositivos Android como el Pixel 8a.

El modelo resuelve transcripción de voz a texto en polaco con 0,6 B de parámetros y una arquitectura Parakeet TDT (Token-and-Duration Transducer). La conversión busca llevar ASR en polaco a entornos de borde sin GPU: la variante `_int8_8s` reduce el WER de 8,40 % a 6,79 % en FLEURS Polish (758 grabaciones) frente al fichero anterior de ventana de 5 s, acercándose al 6,15 % del modelo original en float32.

Resulta relevante ahora porque demuestra una vía práctica de desplegar Parakeet TDT en móviles y CPUs con LiteRT-LM mediante el conversor `hf-to-litertlm`, manteniendo licencia CC BY 4.0 y un único fichero autocontenido con ventana de audio de 8 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 B (600 M, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 8 s en la variante `_int8_8s`) |
| Tipos de cuantizacion | int8 (receta `int8` de hf-to-litertlm) |
| Idiomas soportados | pl (polaco); el modelo base es multilingue pero esta ficha solo declara pl |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en Hugging Face en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo es un Parakeet TDT (Token-and-Duration Transducer), una arquitectura de ASR que combina un encoder acustico con un predictor y un decoder conjunto que emite tokens y duraciones de forma conjunta. Procede de `nvidia/parakeet-tdt-0.6b-v3` y `moondream/parakeet-ultra` a traves de `FluidVoice-Labs/fluid-speech-pro`, y del fine-tune en polaco `shefowl/parakeet-tdt-0.6b-pl`.

Esta ficha concreta no ha entrenado el modelo: es una cuantizacion y conversion a LiteRT-LM realizada con `hf-to-litertlm` desde la revision `7c18d10a360b` de `shefowl/parakeet-tdt-0.6b-pl`. La variante `_int8_8s` usa ventana de 8 s y manejo de padding del conversor (commit 5276047), con litert-torch 0.11.1, litert-lm-builder 0.20.1 y torch 2.13.0. La variante anterior usaba ventana de 5 s (litert-torch 0.9.4, litert-lm-builder 0.18.0). No se dispone de datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico de voz en polaco (transcripcion de audio a texto).
- Transcripcion de audio de 16 kHz mono WAV; la variante `_int8_8s` trabaja con ventana de 8 segundos.
- Ejecucion en CPU con LiteRT-LM v0.19.0, incluida en Android (Pixel 8a).
- Uso mediante `omni_runner` (arm64 Android) con `--backend=cpu --model_name=parakeet-tdt`.
- Capacidad multilingue no disponible en esta ficha: solo se declara polaco, aunque el modelo base Parakeet TDT v3 es multilingue.
- No se documentan tool calling, agentes, vision, audio bidireccional u otras capacidades adicionales.

## Casos de uso

- Transcripcion offline en Android: empaquetar `omni_runner`, `libwebgpu_dawn.so` y el `.litertlm` en el dispositivo y transcribir notas de voz directamente en CPU, sin conexion a internet ni GPU.
- Dictado en movil para hablantes de polaco: usar el fichero int8 de 615 MB con ventana de 8 s para convertir grabaciones cortas en texto con WER aproximado del 6,79 % en FLEURS Polish.
- Procesado por lotes en servidor Linux con CPU: invocar el `.litertlm` mediante MediaPipe AudioTranscriber para transcribir archivos de 16 kHz mono WAV a escala en entornos sin GPU.
- Integracion en pipelines de transcripcion en polaco: sustituir el modelo float32 en Transformers por el fichero LiteRT-LM cuando importe el tamano (615 MB frente a pesos completos) y la simplicidad de un unico artefacto.
- Prototipado de ASR en polaco en Android mediante `adb`: replicar el flujo del README (`adb push` y `adb shell ./omni_runner ...`) para validar transcripciones antes de integrar en una app.
- Evaluacion comparativa de cuantizacion: usar los resultados de WER publicados (FLEURS Polish pl_pl y LibriSpeech dev-clean) como referencia para decidir entre la variante `_int8_8s` y el modelo original.
- Aplicaciones de accesibilidad en Polonia: transcripcion en dispositivo de grabaciones cortas sin enviar audio a la nube, dado que el fichero se ejecuta localmente en CPU.

## Benchmarks y rendimiento

WER (menor es mejor; mayusculas y puntuacion no cuentan), segun la model card. Todas las filas ejecutadas en CPU Linux; los ficheros con MediaPipe AudioTranscriber y el original en Transformers (float32) con SentencePiece.

| Conjunto de prueba | `_int8_8s` | `_int8` anterior | Modelo original (shefowl) |
|---|---|---|---|
| FLEURS Polish (pl_pl) test, 758 grabaciones, 14.388 palabras de referencia | 6,79 % | 8,40 % | 6,15 % |
| Primeras 50 clips FLEURS Polish (pl_pl) validation, 894 palabras de referencia | no ejecutado | 8,05 % | 6,04 % |
| 73 clips LibriSpeech dev-clean (ingles), 1.150 palabras de referencia | 3,48 % | 4,00 % | 3,39 % |

En el Pixel 8a, tres clips en ingles produjeron la misma transcripcion en CPU que en Linux. En un intento con GPU (`--backend=gpu`, fichero anterior) el runner termino sin error pero devolvio transcripcion vacia; se recomienda CPU.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero int8 ocupa 615.506.288 bytes y el despliegue documentado usa CPU.
- GPU recomendadas: no disponibles; no se recomienda GPU con LiteRT-LM (`--backend=gpu` dio transcripcion vacia en el Pixel 8a).
- Cabe en consumer: si, en dispositivos Android como Pixel 8a (CPU) y en CPUs Linux, con LiteRT-LM v0.19.0.
- Opciones de despliegue: LiteRT-LM v0.19.0 con `omni_runner` (arm64 Android, requiere `libwebgpu_dawn.so`) y MediaPipe AudioTranscriber en Linux CPU.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT` | 0,6 B | ventana de audio de 8 s | WER 6,79 % FLEURS Polish test; 3,48 % LibriSpeech dev-clean | CC BY 4.0 | Hugging Face, formato `.litertlm` |
| `shefowl/parakeet-tdt-0.6b-pl` (original float32) | 0,6 B | no disponible | WER 6,15 % FLEURS Polish test; 6,04 % FLEURS Polish validation; 3,39 % LibriSpeech dev-clean | CC BY 4.0 | Hugging Face, Transformers |
| Variante `_int8` anterior de este repo | 0,6 B | ventana de audio de 5 s | WER 8,40 % FLEURS Polish test; 8,05 % FLEURS Polish validation; 4,00 % LibriSpeech dev-clean | CC BY 4.0 | Historial del repositorio |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | no disponible | no disponible en la informacion proporcionada | CC BY 4.0 | Hugging Face, base de la cadena |

## Limitaciones y advertencias

- Solo se declara soporte de polaco en esta ficha; no se garantiza rendimiento en otros idiomas aunque el modelo base sea multilingue.
- Los WER de polaco del fichero int8 (6,79 %) son superiores a los del original float32 (6,15 %): hay una perdida de precision por cuantizacion int8.
- El backend GPU (`--backend=gpu`) devolvio transcripcion vacia sin error en el Pixel 8a con el fichero anterior; usar CPU.
- Ventana de audio limitada a 8 s en la variante `_int8_8s`; audios mas largos requieren segmentacion o chunking externo.
- La velocidad de inferencia sigue en ajuste y no hay cifras publicadas de latencia/throughput.
- Riesgo de alucinacion/sesgos: no se documentan sesgos conocidos ni comportamiento especifico en audio ruidoso o con acentos no evaluados; los benchmarks solo cubren FLEURS Polish y 73 clips de LibriSpeech dev-clean.
- La licencia es CC BY 4.0, que permite uso comercial con atribucion; hay que atribuir a FluidVoice, NVIDIA y Moondream segun la cadena de modelos base.
- El despliegue depende de una version concreta de LiteRT-LM (v0.19.0) y de `libwebgpu_dawn.so` junto a `omni_runner` en Android; conviene fijar versiones en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT
- Modelo base: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl
- Modelo previo en la cadena: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Parakeet TDT 0.6B v3 de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Commit del conversor con ventana de 8 s: https://github.com/john-rocky/hf-to-litertlm/commit/5276047c9d6db6252436f77f9801a3106a4aa7c8
- LiteRT-LM v0.19.0: https://github.com/google-ai-edge/LiteRT-LM/tree/v0.19.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT/blob/main/LICENSE
- Historial del fichero anterior: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-pl-LiteRT/tree/2ecc10b06148fc818b0319d902d806a516a34d4d
