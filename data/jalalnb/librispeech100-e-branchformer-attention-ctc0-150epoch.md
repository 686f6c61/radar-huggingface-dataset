# jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch

## Resumen

El modelo `jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch` es un checkpoint de investigación de reconocimiento automático del habla (ASR) entrenado desde cero con ESPnet sobre el subconjunto `train-clean-100` de LibriSpeech. Lo desarrolla el usuario de Hugging Face `jalalnb` y emplea un encoder E-Branchformer junto con un decoder de atención, sin peso CTC auxiliar (CTC weight = 0.0), a diferencia del modelo de referencia `pyf98/librispeech_100_e_branchformer`, que utiliza un peso CTC de 0.3.

El objetivo del checkpoint es servir como encoder congelado para tareas posteriores de investigación (downstream probing) y para comparar el efecto de eliminar la rama CTC frente al modelo híbrido de referencia. El entrenamiento se realizó durante 150 épocas con una única RTX 5090 en precisión mixta, y el checkpoint final (`epoch_150.pth`) alcanzó un 87.4 % de precisión de token en validación (métrica teacher-forced). No es un modelo de Transformers ni está pensado para uso en producción: el WER decodificado de forma independiente no ha sido establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder) + decoder de atención, framework ESPnet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio mono a 16 kHz; features de 256 dimensiones por frame) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`, sin versiones GGUF ni safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (el autor remite a la licencia del modelo de referencia `pyf98/librispeech_100_e_branchformer`) |
| Formato de pesos | PyTorch serialization (`.pth`); tamano del repo 0.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura E-Branchformer de ESPnet, un encoder híbrido que combina atención global con convoluciones locales y branching, acoplado a un decoder de atención. A diferencia del modelo de referencia, el peso de la pérdida CTC es 0.0, por lo que el entrenamiento es puramente seq2seq con atención. Se entrenó desde cero sobre LibriSpeech `train-clean-100` durante 150 épocas con semilla 2022, optimizador Adam (lr 0.0005, betas [0.9, 0.98], epsilon 1e-9, weight decay 1e-6), warmup de 10.000 pasos, acumulación de gradiente de 8, batch bins de 8.000.000, precisión mixta y una sola RTX 5090. Los datos se pre-tokenizaron en manifiestos FLAC con speed perturbation.

El autor advierte explícitamente que, al haberse modificado varios hiperparámetros respecto al híbrido de referencia (objetivo, optimizador, filtros de duración, batch), las comparaciones entre ambos modelos no aíslan el efecto de eliminar CTC. El checkpoint final (`epoch_150.pth`) reporta 87.4 % de precisión de token en validación y 8.9 % de CER en entrenamiento, ambas métricas teacher-forced y no equivalentes a una evaluación ASR independiente. El mejor checkpoint por precisión de token en validación fue `best_epoch_142.pth`.

## Capacidades

- Codificación de audio de habla (speech encoder): extrae features de 256 dimensiones por frame con sus longitudes válidas mediante `model.encode`, que incluye frontend y normalización.
- Reconocimiento automático del habla en inglés (pipeline `automatic-speech-recognition`), con decoder de atención para transcripción.
- Entrada restringida a audio mono a 16 kHz.
- Uso como encoder congelado para downstream probing (no evaluado todavía según el autor).
- No soporta tool calling, agentes, visión, audio multimodal ni modo de razonamiento extendido.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Investigación en arquitecturas E-Branchformer: comparar el efecto de eliminar la pérdida CTC frente al modelo híbrido de referencia `pyf98/librispeech_100_e_branchformer`, usando el mismo dataset y semilla.
- Downstream probing de representaciones de habla: cargar el encoder congelado con `load_frozen_encoder` y extraer features de 256 dimensiones para entrenar clasificadores de tareas auxiliares (por ejemplo, identificación de hablante o emoción), aunque el autor indica que esta evaluación aún no se ha realizado.
- Reproducción de experimentos ASR: reentrenar o continuar el entrenamiento con los ficheros `training_config.yaml`, `config_changes.json` y `duration_filter_report.json` incluidos en el repo.
- Estudio de métricas teacher-forced frente a WER decodificado: el checkpoint es útil para analizar la brecha entre precisión de token y CER de entrenamiento (87.4 % y 8.9 %) y el WER real, que no está establecido.
- Benchmarking interno de decodificación: probar distintos decodificadores (greedy, beam search) sobre el checkpoint para medir WER independiente en LibriSpeech `dev-clean`/`test-clean`.
- Docencia y formación: ejemplo práctico de pipeline ESPnet completo con manifests FLAC pre-tokenizados y speed perturbation en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento y validación teacher-forced:

| Metrica | Valor | Nota |
|---|---|---|
| Precisión de token en validación (epoch 150) | 87.4 % | Teacher-forced, no es evaluación ASR independiente |
| CER en entrenamiento | 8.9 % | Teacher-forced |
| WER decodificado independiente | no disponible | El autor indica que no está establecido |
| Downstream probing | no disponible | No evaluado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0.3 GB, por lo que la inferencia en CPU es viable (el helper fue probado en CPU con Python 3.12 y PyTorch 2.11.0+cpu).
- GPU recomendadas: no especificadas para inferencia; el entrenamiento se realizó en una RTX 5090 con precisión mixta.
- Cabe en GPU consumer: sí, por el tamaño del repo (0.3 GB); cualquier GPU con unos pocos GB de VRAM es suficiente.
- Opciones de despliegue: ESPnet (revisión fijada `26f432bc859e5e40cac1a86042d498ba7baffbb0`), con PyTorch y dependencias compatibles; no hay soporte para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dataset | Peso CTC | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch` | E-Branchformer + atención | LibriSpeech train-clean-100, 150 épocas | 0.0 | Audio mono 16 kHz, features 256-dim | no disponible | Hugging Face (ESPnet) |
| `pyf98/librispeech_100_e_branchformer` | E-Branchformer + atención | LibriSpeech train-clean-100 | 0.3 | Audio mono 16 kHz | según su model card | Hugging Face (ESPnet) |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de producción: el WER decodificado de forma independiente no está establecido y el WER del log de entrenamiento no es fiable para esta configuración BPE.
- Las métricas reportadas (87.4 % de precisión de token, 8.9 % de CER) son teacher-forced y no equivalen a una evaluación ASR real.
- Solo soporta inglés y audio mono a 16 kHz.
- Licencia no disponible en la model card; el autor remite a la licencia del modelo de referencia, por lo que el uso comercial queda sin definir.
- Los pesos usan serialización PyTorch (`.pth`): solo deben cargarse ficheros de confianza.
- La compatibilidad de dependencias solo se probó en CPU con Python 3.12, PyTorch 2.11.0+cpu y una revisión concreta de ESPnet; en otros entornos no está garantizada.
- Las comparaciones con el modelo de referencia no aíslan el efecto de eliminar CTC, porque se cambiaron varios hiperparámetros (optimizador, filtros de duración, batch).
- El downstream probing no ha sido evaluado.
- Sesgos conocidos: no disponibles; el modelo se entrenó únicamente con LibriSpeech `train-clean-100`, un corpus de habla inglesa leída y relativamente limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch
- Modelo de referencia: https://huggingface.co/pyf98/librispeech_100_e_branchformer
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
