# jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch

## Resumen

`jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch` es un checkpoint de investigación de reconocimiento automático del habla (ASR) entrenado desde cero con ESPnet sobre el subconjunto `train-clean-100` de LibriSpeech durante 70 épocas. El modelo combina un encoder E-Branchformer (variante mejorada de Branchformer que fusiona ramas convolucionales y de self-attention) con un decoder de atención pura: el peso del objetivo CTC auxiliar se fijó a 0.0, a diferencia del modelo de referencia `pyf98/librispeech_100_e_branchformer`, que usa un peso CTC de 0.3.

El checkpoint se publica como pesos completos de ESPnet (`epoch_70.pth`, encoder incluido), no como modelo de Transformers, e incluye el tokenizador y las estadísticas de normalización global del modelo original. Su interés es experimental: permite estudiar el efecto de eliminar la rama CTC en una arquitectura híbrida E-Branchformer, aunque el propio autor advierte de que varias configuraciones de entrenamiento cambiaron respecto al híbrido de referencia, por lo que las comparaciones no aíslan el efecto del CTC.

Es un modelo de nicho, con 29 descargas y sin likes, orientado a investigación y a la extracción de características con el encoder congelado (features de 256 dimensiones a partir de audio mono de 16 kHz), más que a un uso listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder) + decoder de atencion, ESPnet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (utterance-level ASR, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en fp32/mixta de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (el autor remite a la licencia del modelo original y de LibriSpeech) |
| Formato de pesos | PyTorch `.pth` (serializacion de ESPnet), repo de 0.1 GB |

## Arquitectura y entrenamiento

El encoder es un E-Branchformer de ESPnet, que procesa audio mono a 16 kHz a traves de un frontend y normalizacion global, y produce features de dimension 256 con sus longitudes validas. El decoder es un decoder de atencion pura entrenado con un peso CTC de 0.0 (sin rama CTC auxiliar). El entrenamiento se hizo desde cero sobre LibriSpeech `train-clean-100` durante 70 epocas, con semilla 2022, Adam (lr 0.0005, betas [0.9, 0.98], epsilon 1e-9, weight decay 1e-6), warmup de 10.000 pasos, acumulacion de gradiente 8, `batch bins` de 8.000.000, precision mixta y una unica RTX 5090. Se usaron manifiestos FLAC pre-tokenizados y speed perturbation; la validacion aplico filtro por duracion y batch size 1.

El checkpoint final `epoch_70.pth` es a la vez el mejor por accuracy de validacion. En la ultima epoca se reportan 86.8% de accuracy de tokens en validacion y 9.4% de CER durante entrenamiento, pero ambas son metricas teacher-forced (el decoder recibe los tokens correctos previos) y no equivalen a WER decodificado de forma independiente, que el autor declara no establecido. El WER del log de entrenamiento no es fiable para este esquema BPE. Existe un segundo run de 150 epocas (`best_epoch_142.pth`) entrenado por separado, no extraido de este.

## Capacidades

- Reconocimiento automatico del habla en ingles (ASR) a nivel de utterance con decoder de atencion.
- Extraccion de caracteristicas con el encoder congelado via `model.encode`: audio mono 16 kHz, salida de features de 256 dimensiones y longitudes validas.
- Uso como speech encoder para probing downstream (aunque el autor indica que el probing aun no se ha evaluado).
- No soporta tool calling, function calling ni agentes.
- No tiene modo thinking, vision ni audio generativo.
- Multilingue: no, solo ingles (LibriSpeech).

## Casos de uso

- Investigacion sobre arquitecturas hibridas ASR: comparar un E-Branchformer con peso CTC 0.0 frente al hibrido de referencia con peso 0.3 para estudiar el papel de la rama CTC, teniendo en cuenta que otras configuraciones tambien cambiaron.
- Extraccion de embeddings de voz: usar el encoder congelado (`load_frozen_encoder` + `encode_audio`) para obtener features de 256 dimensiones y entrenar clasificadores downstream (genero, emocion, palabra clave) sobre audio de 16 kHz.
- Reproduccion de experimentos ESPnet: el repo incluye `training_config.yaml`, `config_changes.json`, `duration_filter_report.json`, `loss_by_epoch.csv`, `token_accuracy_by_epoch.csv` y `checkpoint_sha256.json`, utiles para replicar el pipeline en una GPU consumer.
- Benchmark academico de LibriSpeech clean-100: servir como punto de partida para medir WER decodificado independiente, que el autor deja pendiente.
- Estudio de curvas de aprendizaje: las graficas de perdida y accuracy por epoca permiten analizar convergencia con precision mixta y acumulacion de gradiente.
- Docencia y formacion en ASR: ejemplo de modelo ESPnet completo (encoder + decoder) cargable en CPU con PyTorch y revision fijada de ESPnet (`26f432bc859e5e40cac1a86042d498ba7baffbb0`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas teacher-forced de la ultima epoca: 86.8% de accuracy de tokens en validacion y 9.4% de CER de entrenamiento. El WER decodificado independiente no esta establecido y el WER del log de entrenamiento no es fiable para este setup BPE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0.1 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer, aunque el modelo se probo en CPU.
- GPU recomendadas: no hay requisitos publicados; el entrenamiento uso una RTX 5090 con precision mixta.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM (no se especifica cifra).
- Opciones de despliegue: ESPnet (libreria nativa), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles. El helper `load_frozen_encoder` se probo en CPU con Python 3.12, PyTorch 2.11.0+cpu y la revision de ESPnet indicada; la compatibilidad en otros entornos no esta garantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch` | no disponible | no disponible | 86.8% token acc (teacher-forced), WER no establecido | no disponible | HF, ESPnet, 29 descargas |
| `pyf98/librispeech_100_e_branchformer` | no disponible | no disponible | no disponible en esta ficha (hibrido con CTC 0.3) | no disponible (referencia del autor) | HF |
| Run de 150 epocas del mismo autor (`best_epoch_142.pth`) | no disponible | no disponible | no disponible | no disponible | mismo repo |

## Limitaciones y advertencias

- WER decodificado independiente no establecido: las metricas reportadas son teacher-forced y no se pueden convertir directamente en WER.
- El WER del log de entrenamiento no es fiable para este esquema BPE.
- Comparaciones con el hibrido de referencia no aislar el efecto del CTC, porque cambiaron varias configuraciones de entrenamiento y optimizador.
- Solo ingles (LibriSpeech); sin soporte multilingue.
- Licencia no disponible: el autor remite a la licencia del modelo original `pyf98/librispeech_100_e_branchformer` y a las licencias de LibriSpeech en OpenSLR; verificar antes de uso comercial.
- Pesos en serializacion PyTorch (`.pth`): cargar solo archivos de confianza.
- Compatibilidad de dependencias limitada al entorno probado (Python 3.12, PyTorch 2.11.0+cpu, revision ESPnet `26f432bc859e5e40cac1a86042d498ba7baffbb0`).
- No es un modelo de Transformers; requiere ESPnet para cargar el modelo completo.
- Sin evaluacion de probing downstream.
- Repositorio de investigacion con muy poca adopcion (29 descargas, 0 likes); no apto como base de produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch
- Modelo de referencia: https://huggingface.co/pyf98/librispeech_100_e_branchformer
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
- Revision ESPnet usada: `26f432bc859e5e40cac1a86042d498ba7baffbb0` (repositorio ESPnet, no se proporciona URL directa)
