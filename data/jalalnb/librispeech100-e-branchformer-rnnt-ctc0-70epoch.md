# jalalnb/librispeech100-e-branchformer-rnnt-ctc0-70epoch

## Resumen

`jalalnb/librispeech100-e-branchformer-rnnt-ctc0-70epoch` es un checkpoint de investigacion de reconocimiento automatico del habla (ASR) entrenado desde cero con ESPnet sobre el subconjunto `train-clean-100` de LibriSpeech (100 horas de audio en ingles). El modelo combina un encoder E-Branchformer con un decoder RNN-T (transducer) puro: el peso de la funcion auxiliar CTC se fijo en 0.0, a diferencia de la referencia hibrida de la que parte.

El modelo se publica como pesos completos de ESPnet (encoder, decoder y tokenizer), no como pesos de Hugging Face Transformers, y esta pensado para reproducibilidad y experimentacion en investigacion, no como un ASR listo para produccion. Su relevancia es metodologica: documenta de forma transparente las diferencias de configuracion respecto a la referencia (batch_bins reducido de 8.000.000 a 2.000.000 por un error de memoria CUDA en una RTX 5090, acumulacion de gradiente de 8, semilla 2022) y advierte explicitamente de que el WER y el CER independientes no se han medido todavia.

El repositorio ocupa 0.3 GB e incluye tres checkpoints: el mejor por perdida de validacion (epoca 65, perdida 14.723), el final (epoca 70, perdida 15.150) y la media de los 10 mejores. La licencia es CC-BY-4.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder E-Branchformer + decoder RNN-T (transducer), entrenado con ESPnet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada mono a 16 kHz) |
| Tipos de cuantizacion | no disponible (solo checkpoints PyTorch `.pth` en float32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints ESPnet), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo usa un encoder E-Branchformer (arquitectura que combina atencion global con bloques de convolucion ramificada, sucesora del Branchformer) y un decoder RNN-T con prediccion conjunta. El entrenamiento se realizo desde cero sin cargar pesos preentrenados, sobre LibriSpeech `train-clean-100` (100 horas, con perturbacion de velocidad), con filtrado por duracion que elimino 16 entradas de validacion y ninguna de entrenamiento. El peso CTC se fijo en 0.0, por lo que la perdida es puramente RNN-T.

La configuracion de entrenamiento uso semilla 2022, optimizador Adam con learning rate 0.002, weight decay 1e-6, warmup de 15.000 pasos, precision float32 y una unica RTX 5090. Se partio de un run inicial de una epoca que se reanudo con estado de optimizador y scheduler hasta la epoca 70. El `batch_bins` se redujo de 8.000.000 a 2.000.000 tras un error de memoria CUDA, manteniendo la acumulacion de gradiente en 8; el autor advierte que esto implica que no se trata de un cambio controlado unicamente del peso CTC. La revision historica de ESPnet usada es `8fa6361886c246afbd90c6e2ef98596628bdeaa8` y el repositorio incluye el tokenizer y las estadisticas de normalizacion del modelo de referencia `pyf98/librispeech_100_transducer_e_branchformer`.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio mono a 16 kHz).
- Extraccion de representaciones del encoder mediante `model.encode` (el helper `load_encoder.py` permite congelar el modelo y obtener features y longitudes).
- Decodificacion RNN-T pura, sin rama CTC auxiliar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo acustico de ASR.
- No dispone de capacidades de vision, audio generativo ni traduccion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Experimentacion academica en ASR: sirve como punto de partida reproducible para estudiar el efecto de eliminar la rama CTC en un E-Branchformer sobre LibriSpeech-100, comparando contra la referencia hibrida con peso CTC 0.3.
- Probing de representaciones del encoder: el helper `load_encoder.py` permite congelar el modelo y extraer features de audio para tareas downstream (clasificacion de hablante, deteccion de emociones, etc.), aunque el autor indica que este probing no se ha evaluado.
- Reproduccion de resultados de investigacion: los checkpoints, hashes SHA-256, configuracion y logs permiten replicar el entrenamiento en otra maquina ajustando las rutas locales.
- Baseline para fine-tuning en dominios acotados: al estar entrenado en 100 horas de ingles limpio, puede servir como inicializacion para adaptar a vocabularios o acentos especificos en investigacion.
- Estudio de estabilidad de entrenamiento: los logs de perdida por epoca (CSV y PNG) y el informe de filtrado por duracion permiten analizar convergencia y efectos del cambio de `batch_bins`.
- Comparativa de configuraciones de decoder: util para medir diferencias entre RNN-T puro e hibrido RNN-T+CTC bajo el mismo encoder E-Branchformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el WER y el CER decodificados de forma independiente no se han medido para estos checkpoints y que las metricas de CER/WER en tiempo de entrenamiento estaban desactivadas (`nan` en los logs significa que no se calcularon). Los unicos datos numericos son las perdidas de validacion: 14.723 en la epoca 65 (mejor) y 15.150 en la epoca 70.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.3 GB en disco, por lo que la inferencia en CPU es viable para audio corto.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090 con una extension parcheada para esa GPU; para inferencia no se especifican requisitos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no hay cifras publicadas.
- Opciones de despliegue: ESPnet (revision `8fa6361886c246afbd90c6e2ef98596628bdeaa8`), con dependencias compatibles de PyTorch/CUDA y la extension de perdida RNN-T correspondiente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jalalnb/librispeech100-e-branchformer-rnnt-ctc0-70epoch` | no disponible | no disponible | WER/CER no medidos; perdida val. 14.723 | CC-BY-4.0 | Hugging Face (ESPnet) |
| `pyf98/librispeech_100_transducer_e_branchformer` | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (ESPnet) |
| Otros modelos ASR en ingles de LibriSpeech-100 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con la referencia `pyf98/librispeech_100_transducer_e_branchformer`, que usa el mismo encoder y tokenizer pero con peso CTC auxiliar de 0.3; este repositorio fija ese peso en 0.0 y cambia el `batch_bins`, por lo que la comparacion no es controlada.

## Limitaciones y advertencias

- WER y CER independientes no medidos: una perdida decreciente no garantiza calidad de reconocimiento; no usar en produccion sin evaluacion previa.
- Entrenado solo con 100 horas de LibriSpeech `train-clean-100` en ingles limpio; el rendimiento en audio ruidoso, acentos no nativos u otros idiomas no esta caracterizado.
- El helper `load_encoder.py` no se ha probado en un entorno limpio con estos checkpoints RNN-T.
- Requiere la revision historica de ESPnet y la extension de perdida RNN-T compatible; el entrenamiento en RTX 5090 uso una extension parcheada, lo que puede complicar la reproduccion.
- Los checkpoints son archivos PyTorch `.pth`: deben cargarse solo desde fuentes de confianza.
- Las rutas locales de la configuracion de entrenamiento deben adaptarse en otra maquina.
- El cambio de `batch_bins` respecto a la referencia altera el tamano de batch efectivo y el numero de pasos del optimizador, por lo que las comparaciones con el modelo hibrido no son estrictamente controladas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el proposito declarado es investigacion y no hay garantias de calidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jalalnb/librispeech100-e-branchformer-rnnt-ctc0-70epoch
- Modelo de referencia: https://huggingface.co/pyf98/librispeech_100_transducer_e_branchformer
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
- Revision de ESPnet usada: https://github.com/espnet/espnet/tree/8fa6361886c246afbd90c6e2ef98596628bdeaa8
