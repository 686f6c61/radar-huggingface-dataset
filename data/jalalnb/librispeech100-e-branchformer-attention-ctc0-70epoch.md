# jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch

## Resumen

El modelo `jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch` es un checkpoint de investigacion de reconocimiento automatico del habla (ASR) entrenado desde cero con la libreria ESPnet. Se compone de un encoder E-Branchformer seguido de un decoder de atencion, y se ha entrenado durante 70 epocas sobre el subconjunto `train-clean-100` de LibriSpeech (aproximadamente 100 horas de audio en ingles). El peso CTC auxiliar empleado durante el entrenamiento fue 0.0, es decir, un modelo puramente basado en atencion sin objetivo CTC.

Se trata de una de dos ejecuciones de entrenamiento independientes realizadas por el autor con la misma semilla (2022) y configuracion prevista, tomando como referencia el modelo publicado `pyf98/librispeech_100_e_branchformer`, que si emplea un peso CTC auxiliar de 0.3. El checkpoint final (`epoch_70.pth`) coincide con el mejor por precision de validacion. El repositorio ocupa 0.1 GB e incluye pesos completos de ESPnet (encoder y decoder), no un modelo compatible con Transformers.

El modelo esta orientado a investigacion: no se ha establecido un WER independiente tras decodificacion, y las metricas reportadas (86.8 % de precision de tokens en validacion y 9.4 % de CER de entrenamiento) son teacher-forced, no evaluaciones ASR independientes. Su interes actual reside en servir como encoder congelado de 256 dimensiones para tareas posteriores (downstream probing) y como punto de comparacion frente al modelo hibrido de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder) + decoder de atencion, ESPnet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio mono 16 kHz; tamano de lote en bins de 8,000,000 durante entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pth` en precision mixta durante entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`, serializacion de ESPnet); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea un encoder E-Branchformer, una variante de Branchformer que combina ramas de atencion global y convolucion local con fusion mediante concatenacion, junto con un decoder de atencion estandar de ESPnet. El entrenamiento se realizo desde cero sobre LibriSpeech `train-clean-100` durante 70 epocas, con perturbacion de velocidad y manifiestos FLAC pre-tokenizados. La funcion de perdida fue puramente de atencion (peso CTC = 0.0), a diferencia del modelo de referencia `pyf98/librispeech_100_e_branchformer`, que usa 0.3.

Los hiperparametros de optimizacion fueron: Adam con learning rate 0.0005, betas [0.9, 0.98], epsilon 1e-9, weight decay 1e-6, warmup de 10,000 pasos, acumulacion de gradiente 8, batch de 8,000,000 bins y maximo de 70 epocas. El entrenamiento se ejecuto en una unica RTX 5090 con precision mixta. La validacion aplico un filtro por duracion y batch size 1. Dado que varios ajustes cambiaron respecto al modelo de referencia, las comparaciones con el hibrido no aislan el efecto del peso CTC. El encoder produce caracteristicas de 256 dimensiones por frame mediante `model.encode`, que incluye frontend y normalizacion.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio mono a 16 kHz).
- Extraccion de caracteristicas de audio congeladas: `model.encode` devuelve features de 256 dimensiones por frame y sus longitudes validas, aptas para probing o clasificacion downstream.
- Decodificacion basada en atencion (sin rama CTC activa en el entrenamiento).
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No es un modelo multimodal: no procesa texto ni vision como entrada; es un encoder/decoder de audio a texto.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Investigacion en arquitecturas ASR: comparar el efecto de eliminar el peso CTC (0.0 frente a 0.3) en un E-Branchformer entrenado con la misma semilla y configuracion, controlando el resto de variables.
- Extraccion de embeddings de audio para probing: usar el encoder congelado para generar features de 256 dimensiones y entrenar clasificadores ligeros de tareas como deteccion de emocion o identificacion de hablante sobre LibriSpeech u otros corpus en ingles.
- Reproduccion de experimentos: el repositorio incluye `training_config.yaml`, `config_changes.json`, `duration_filter_report.json` y `checkpoint_sha256.json`, lo que permite auditar y replicar el entrenamiento con la revision fijada de ESPnet (`26f432bc859e5e40cac1a86042d498ba7baffbb0`).
- Punto de partida para fine-tuning en dominios concretos: al ser un checkpoint de 70 epocas sobre 100 horas, puede servir como inicializacion para ASR en ingles con vocabulario o dominio especifico, aunque requiere validacion previa del WER.
- Benchmark interno de pipelines ESPnet: validar la carga del modelo con `load_frozen_encoder` y `encode_audio` en CPU (probado con Python 3.12, PyTorch 2.11.0+cpu y la revision de ESPnet indicada) antes de desplegar en GPU.
- Estudio de calibracion de metricas: comparar metricas teacher-forced (86.8 % de precision de tokens, 9.4 % de CER de entrenamiento) frente a WER decodificado real, dado que la model card advierte que el WER del log de entrenamiento no es fiable para este esquema BPE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la informacion disponible. Las unicas metricas reportadas por el autor son teacher-forced y no constituyen evaluacion ASR independiente:

| Metrica | Valor | Nota |
|---|---|---|
| Precision de tokens en validacion (epoca 70) | 86.8 % | Teacher-forced |
| CER de entrenamiento | 9.4 % | Teacher-forced |
| WER decodificado independiente | no establecido | El WER del log de entrenamiento no es fiable para BPE |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0.1 GB, lo que sugiere un modelo pequeno que cabe holgadamente en GPU consumer, pero no se publica el numero de parametros).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una RTX 5090 con precision mixta.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0.1 GB), aunque no se confirma en la model card.
- Opciones de despliegue: ESPnet (libreria nativa, con la revision fijada `26f432bc859e5e40cac1a86042d498ba7baffbb0`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La carga del encoder se probo en CPU con Python 3.12 y PyTorch 2.11.0+cpu, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrenamiento | Peso CTC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch` | E-Branchformer + atencion | LibriSpeech train-clean-100, 70 epocas, seed 2022 | 0.0 | no disponible | Hugging Face (0 descargas, 0 likes) |
| `pyf98/librispeech_100_e_branchformer` | E-Branchformer + atencion | LibriSpeech train-clean-100 (referencia original) | 0.3 | consultar su model card | Hugging Face |
| Segunda ejecucion del autor (150 epocas) | E-Branchformer + atencion | LibriSpeech train-clean-100, 150 epocas, seed 2022 | no disponible | no disponible | Mencionada en la model card (`best_epoch_142.pth`) |

La comparativa con el modelo de referencia no aisla el efecto del peso CTC porque, segun el autor, cambiaron varios hiperparametros de optimizacion y del objetivo de entrenamiento. No se dispone de datos de benchmarks para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- WER independiente no establecido: las metricas reportadas son teacher-forced y el WER del log de entrenamiento no es fiable para este esquema BPE.
- Downstream probing no evaluado: el autor indica explicitamente que no se ha probado el uso como encoder congelado en tareas posteriores.
- Comparaciones no controladas: al cambiar varios hiperparametros respecto al modelo de referencia, no es posible atribuir diferencias de rendimiento unicamente al peso CTC.
- Licencia no disponible: no se declara licencia en el repositorio; el autor remite a la model card del modelo original `pyf98/librispeech_100_e_branchformer` para atribucion y licencia. No se garantiza uso comercial.
- Cobertura linguistica limitada al ingles y a un unico dataset (LibriSpeech train-clean-100, audio limpio), por lo que el rendimiento en audio ruidoso o con acento no esta caracterizado.
- Serializacion PyTorch: el checkpoint `.pth` requiere cargar solo archivos de confianza; se recomienda verificar los hashes de `checkpoint_sha256.json`.
- Compatibilidad de dependencias: la carga se probo solo con una revision concreta de ESPnet y PyTorch 2.11.0+cpu; no se garantiza en otros entornos.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al ser un modelo de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en produccion.
- Entrada restringida: audio mono a 16 kHz; no acepta texto como entrada ni es un modelo de lenguaje generativo general.

## Enlaces

- Hugging Face: https://huggingface.co/jalalnb/librispeech100-e-branchformer-attention-ctc0-70epoch
- Modelo de referencia: https://huggingface.co/pyf98/librispeech_100_e_branchformer
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
