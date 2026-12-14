# BuilderHelm/Cadence-Masubi-V3-LARM-CoreML

## Resumen

Cadence Masubi V3-LARM es un modelo experimental de reconocimiento automático del habla (ASR) multilingüe desarrollado por BuilderHelm, orientado a inferencia en dispositivo («on-device») sobre Apple Silicon. Se construye como un fine-tuning sobre Cadence Masubi V2 y sobre los modelos Parakeet de NVIDIA y moondream, e incorpora una arquitectura FastConformer con «looping» de profundidad recurrente (LARM) que eleva la profundidad efectiva a 32 capas manteniendo 24 capas físicas, junto con un decodificador TDT (Token-and-Duration Transducer). Cubre 25 idiomas europeos.

La relevancia de esta versión radica en que investiga el «recurrent-depth CTC prediction-feedback looping» dentro de un encoder TDT empaquetado en Core ML, manteniendo compatibilidad total con el runtime Swift `BuilderHelmAudio` (ventanas de encoder `w15`/`w30` y predictor/joint sin cambios). El autor reporta mejoras marginales frente a Masubi V2 (-0,10 pp de WER) y Parakeet Ultra (-0,03 pp) en su benchmark de 25 idiomas sobre FLEURS-2.500 en Apple M5 ANE, a costa de una inferencia entre un 18 % y un 25 % más lenta por las 8 ejecuciones adicionales de capas en bucle.

Se distribuye en formato Core ML (FP16 e INT8) para Apple Neural Engine y en safetensors de PyTorch (FP16 y FP8 E4M3FN) para inferencia en GPU. Es una release de investigación, no un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con bucle de profundidad recurrente (LARM) + decodificador TDT |
| Parametros totales | no disponible (el encoder base de Masubi V2 se cita con 608,9 M; el total del modelo no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventanas de encoder `w15`/`w30`) |
| Tipos de cuantizacion | FP16, INT8 (Core ML); FP16, FP8 E4M3FN (safetensors) |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML `.mlpackage` (FP16, INT8) y safetensors de PyTorch (FP16, FP8 E4M3FN) |

## Arquitectura y entrenamiento

El modelo parte de Cadence Masubi V2 Multilingual CoreML y de `moondream/parakeet-ultra` (`nvidia/parakeet-tdt-0.6b-v3`). La innovación central es el bucle de profundidad recurrente de estilo LARM: se reutilizan capas del encoder para ejecutar 32 capas efectivas con 24 capas físicas, retroalimentando la predicción CTC. El autor documenta un análisis de fallo en fase 0 donde el peso compartido sin entrenamiento sobre las capas 20..23 (reemplazadas por una segunda ejecución de 16..19) degradaba el WER macro de 13,96 % a 217,26 % (bucle superior) y 100,01 % (bucle medio), atribuido a tres causas: cambio de distribución entre capas, desajuste de estadísticas de BatchNorm en las convoluciones depthwise y desajuste de características esperadas por el decodificador TDT.

Los datos de entrenamiento citados en la model card son `google/fleurs`, `mozilla-foundation/common_voice_17_0`, `facebook/voxpopuli`, `facebook/multilingual_librispeech` y `openslr/librispeech_asr`. No se detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica habitualmente a ASR). Tampoco se especifica el esquema de cuantización por capa más allá de que en FP8 se cuantizan 346 tensores Linear/Conv por tensor con escalas FP32 y 518 tensores de normas, embeddings y gates permanecen en FP16.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos.
- Decodificación TDT (Token-and-Duration Transducer), que predice tanto tokens como duraciones.
- Inferencia en dispositivo sobre Apple Silicon mediante Apple Neural Engine.
- Compatibilidad directa («drop-in») con el runtime Swift `BuilderHelmAudio`.
- Soporte de ventanas de encoder `w15` y `w30`.
- Ejecución con pesos cuantizados a FP16 e INT8 en Core ML, y FP16/FP8 en PyTorch.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en dispositivo en aplicaciones de macOS/iOS: el modelo se ejecuta en el Apple Neural Engine con ventanas `w15`/`w30`, lo que permite transcribir audio localmente sin enviar datos a la nube y con la privacidad como argumento principal.
- Dictado multilingüe en tiempo real: al cubrir 25 idiomas europeos y ofrecer variantes INT8 de 764,3 MB, es adecuado para dictado en aplicaciones de escritorio donde el usuario cambia de idioma con frecuencia.
- Subtitulado y transcripción de reuniones: el decodificador TDT con predicción de duraciones facilita la alineación temporal de segmentos, útil para generar subtítulos sincronizados.
- Procesamiento por lotes de audio en servidores con GPU: la variante FP8 E4M3FN (745 MB) permite desplegar inferencia en GPU para pipelines de transcripción masiva con menor huella de memoria.
- Integración en pipelines de accesibilidad: transcripción de voz a texto para usuarios con discapacidad auditiva en aplicaciones nativas de Apple, aprovechando la ejecución local y la baja latencia del ANE.
- Evaluación e investigación en ASR multilingüe: la release incluye `benchmark.csv` con resultados por idioma e intervalos de confianza del 95 %, lo que la convierte en una referencia reproducible para comparar técnicas de profundidad recurrente en ASR.

## Benchmarks y rendimiento

El autor reporta resultados en su benchmark de 25 idiomas FLEURS-2.500 sobre Apple M5 ANE:

| Modelo | WER macro (25 idiomas FLEURS-2.500) | Notas |
|---|---|---|
| Cadence Masubi V3-LARM | Mejor que V2 en 0,10 pp y que Parakeet Ultra en 0,03 pp | ~18–25 % más lento en ANE que Ultra |
| Cadence Masubi V2 | 0,10 pp peor que V3-LARM | Baseline de la comparación |
| Parakeet Ultra | 0,03 pp peor que V3-LARM | Referencia de NVIDIA/moondream |

Resultado adicional citado: en alemán con ruido MUSAN a 0 dB, V3-LARM obtiene 15,23 % frente al 15,50 % de Parakeet Ultra. Los valores absolutos de WER macro no se reproducen en el extracto disponible; el detalle por idioma está en `benchmark.csv`.

En el análisis de fallo de fase 0 se reporta un WER macro de 13,96 % para Masubi V2 INT8 sobre un piloto de 100 clips en 25 idiomas, frente a 217,26 % y 100,01 % para los prototipos de bucle sin entrenar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Core ML FP16 ocupa 1.479,9 MB y Core ML INT8 764,3 MB; los safetensors FP16 pesan 1.460,0 MB y FP8 745,0 MB.
- GPU recomendadas: Apple Silicon (ANE) para las variantes Core ML; GPU con soporte FP8 para la variante FP8 E4M3FN en PyTorch.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con Neural Engine; en GPU dedicada, la variante FP8 de 745 MB es apta para GPUs con soporte FP8.
- Opciones de despliegue: Core ML / Apple Neural Engine mediante el runtime Swift `BuilderHelmAudio`; PyTorch / NeMo para los safetensors.
- Latencia y throughput: no se publican valores absolutos; se indica que V3-LARM es entre un 18 % y un 25 % más lento en ANE que Parakeet Ultra debido a las 8 ejecuciones adicionales de capas en bucle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (WER macro FLEURS-2.500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence Masubi V3-LARM | no disponible (encoder base 608,9 M) | ventanas `w15`/`w30` | Mejor que V2 (-0,10 pp) y Ultra (-0,03 pp) | CC BY 4.0 | Core ML + safetensors |
| Cadence Masubi V2 | 608,9 M (encoder) | ventanas `w15`/`w30` | 0,10 pp peor que V3-LARM | no disponible en el extracto | Core ML |
| Parakeet Ultra (`nvidia/parakeet-tdt-0.6b-v3`) | ~0,6 B | no disponible | 0,03 pp peor que V3-LARM | no disponible en el extracto | modelo base de NVIDIA/moondream |

## Limitaciones y advertencias

- Es una release de investigación experimental, no un modelo de producción consolidado.
- El bucle de profundidad recurrente añade entre un 18 % y un 25 % de latencia en ANE frente a Parakeet Ultra.
- El entrenamiento de bucles sin ajuste previo provoca fallos catastróficos (WER de hasta 217,26 %), por lo que cualquier modificación de la estructura de capas requiere reentrenamiento.
- Riesgo de alucinación y de inserciones repetidas de palabras en condiciones de audio adversas; el autor documenta explosión de inserciones en prototipos no entrenados.
- Cobertura limitada a 25 idiomas europeos; no se declara soporte para otras lenguas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales del modelo base de NVIDIA.
- No se publican métricas absolutas de WER macro en el extracto; los datos completos dependen de `benchmark.csv`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter reciente y experimental.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Masubi-V3-LARM-CoreML
- Modelo base V2: https://huggingface.co/BuilderHelm/Cadence-Masubi-V2-Multilingual-CoreML
- Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GitHub BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice: https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper arXiv 1807.03819: https://arxiv.org/abs/1807.03819
- Paper arXiv 2502.05171: https://arxiv.org/abs/2502.05171
- Paper arXiv 2606.04678: https://arxiv.org/abs/2606.04678
