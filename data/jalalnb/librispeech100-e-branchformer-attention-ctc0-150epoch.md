# jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch

## Resumen

`jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch` es un checkpoint de investigación de reconocimiento automático del habla (ASR) entrenado desde cero con la herramienta ESPnet. Lo desarrolla el usuario de Hugging Face jalalnb y emplea un encoder E-Branchformer junto con un decoder de atención pura sobre el subconjunto LibriSpeech train-clean-100, durante 150 épocas. La particularidad del experimento es que el peso de la pérdida CTC auxiliar se fijó en 0.0, de modo que el modelo se entrena únicamente con el objetivo de atención.

No es un modelo de lenguaje ni un modelo de pesos en formato Transformers: se trata de pesos completos de un sistema ASR de ESPnet (encoder, decoder y tokenizador), orientados a investigación y a la extracción de características de audio mediante el encoder congelado. El encoder produce representaciones de 256 dimensiones a partir de audio mono a 16 kHz. El repositorio ocupa 0.3 GB y tiene un uso muy reducido (30 descargas, 0 likes), lo que refleja su carácter experimental.

Su relevancia es acotada: sirve como referencia reproducible para estudiar el efecto de eliminar el término CTC en arquitecturas E-Branchformer con decoder de atención, y como encoder de características para tareas posteriores (downstream probing), que el autor indica que aún no se han evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder) + decoder de atencion (ESPnet ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del segmento de entrada) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision mixta durante entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth), serializacion de ESPnet |

## Arquitectura y entrenamiento

El modelo sigue el esquema de ESPnet para ASR: un encoder E-Branchformer, que combina bloques de atención con ramas convolucionales y de atención en paralelo, y un decoder autorregresivo basado en atención. La dimensión de las características de salida del encoder es 256, según el helper de carga incluido en el repositorio. El entrenamiento se realizó desde cero sobre LibriSpeech train-clean-100 durante 150 épocas, con semilla 2022, usando una única GPU RTX 5090, precisión mixta, manifiestos FLAC pre-tokenizados y speed perturbation como aumentación de datos.

Los hiperparámetros difieren del modelo de referencia `pyf98/librispeech_100_e_branchformer` (que usa un peso CTC auxiliar de 0.3): Adam con learning rate 0.0005, betas [0.9, 0.98], epsilon 1e-9, weight decay 1e-6, warmup de 10.000 pasos, acumulación de gradientes de 8, batch bins de 8.000.000 y máximo de 150 épocas. El peso CTC de este run es 0.0, por lo que el objetivo es puramente de atención. El autor advierte que, al haber cambiado varias configuraciones, las comparaciones con el modelo híbrido de referencia no aíslan el efecto de eliminar CTC. La validación usó filtro por duración y batch size 1. Se incluyen `training_config.yaml`, `config_changes.json` y `duration_filter_report.json` con los detalles.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono a 16 kHz.
- Extracción de características de audio con el encoder congelado mediante `model.encode`, que incluye frontend, normalización y encoder, devolviendo features de dimensión 256 y sus longitudes válidas.
- Decodificación autorregresiva con decoder de atención (sin rama CTC activa en el objetivo de entrenamiento).
- No soporta tool calling, function calling ni uso como agente: es un modelo ASR, no un modelo generativo de propósito general.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo de razonamiento, visión ni audio generativo.

## Casos de uso

- Investigación sobre objetivos de entrenamiento en ASR: comparar este run (CTC weight 0.0) con el híbrido de referencia para estudiar el papel de la pérdida CTC en E-Branchformer con decoder de atención.
- Extracción de embeddings de audio para downstream probing: usar el encoder congelado vía `load_frozen_encoder` y `encode_audio` para obtener representaciones de 256 dimensiones que alimenten clasificadores de tareas como identificación de hablante o emoción.
- Reproducción de experimentos: el repositorio incluye configuración, cambios, informe de filtro de duración, curvas de pérdida y precisión por época, lo que permite replicar el entrenamiento con la revisión fijada de ESPnet.
- Estudio de métricas teacher-forced frente a WER decodificado: el modelo sirve para ilustrar por qué la precisión de tokens con teacher forcing (87.4% en la época final) no equivale a WER independiente.
- Base para fine-tuning en dominios acotados en inglés: al ser un checkpoint LibriSpeech-100, puede partirse de él para adaptar a vocabulario o acento específicos con datos propios.
- Docencia y formación en ASR con ESPnet: ejemplo práctico de configuración completa de un sistema E-Branchformer con decoder de atención y peso CTC nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible. El autor indica explícitamente que el WER decodificado de forma independiente no se ha establecido y que el WER del log de entrenamiento no es fiable para esta configuración BPE.

Datos reportados por el autor (métricas teacher-forced, no equivalentes a WER):

| Metrica | Valor | Nota |
|---|---|---|
| Precision de tokens en validacion (epoca 150) | 87.4% | Teacher-forced |
| CER en entrenamiento (epoca 150) | 8.9% | Teacher-forced |
| Mejor epoca por precision de tokens en validacion | 142 (`best_epoch_142.pth`) | Teacher-forced |
| WER decodificado independiente | no disponible | No establecido por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 0.3 GB, por lo que la inferencia en CPU es viable para el encoder congelado (el autor hizo smoke test en CPU con Python 3.12 y PyTorch 2.11.0+cpu).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 5090 con precisión mixta.
- Cabe en GPU consumer: sí, dado el tamano del repositorio (0.3 GB); no se detallan requisitos exactos de VRAM.
- Opciones de despliegue: ESPnet (revisión fijada `26f432bc859e5e40cac1a86042d498ba7baffbb0`), con PyTorch y dependencias compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch | no disponible | no disponible | 87.4% precision de tokens teacher-forced; WER no establecido | no disponible | Hugging Face (ESPnet) |
| pyf98/librispeech_100_e_branchformer | no disponible | no disponible | no disponible en esta ficha (referencia con CTC weight 0.3) | consultar su card | Hugging Face (ESPnet) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (ASR inglés sobre LibriSpeech-100) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El WER decodificado de forma independiente no está establecido; las métricas reportadas (87.4% de precisión de tokens y 8.9% de CER) son teacher-forced y no se pueden convertir directamente en WER.
- El WER del log de entrenamiento no es fiable para esta configuración BPE, según el propio autor.
- El downsteam probing no se ha evaluado todavía.
- Solo inglés; no hay soporte multilingüe.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo de referencia `pyf98/librispeech_100_e_branchformer`, del que se heredan tokenizador y estadísticas de normalización global.
- Los pesos están en serialización PyTorch: solo deben cargarse archivos de confianza (riesgo de ejecución de código arbitrario con pickle).
- La compatibilidad de dependencias solo se verificó en un entorno concreto (Python 3.12, PyTorch 2.11.0+cpu, revisión fijada de ESPnet); en otros entornos no está garantizada.
- Al haberse cambiado varias configuraciones respecto al modelo de referencia, las comparaciones no aíslan el efecto de eliminar CTC.
- Es un checkpoint de investigación con 30 descargas y 0 likes; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jalalnb/librispeech100-e-branchformer-attention-ctc0-150epoch
- Modelo de referencia: https://huggingface.co/pyf98/librispeech_100_e_branchformer
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
- ESPnet (repositorio y documentación): no disponible como enlace en la información proporcionada; revisión citada `26f432bc859e5e40cac1a86042d498ba7baffbb0`.
