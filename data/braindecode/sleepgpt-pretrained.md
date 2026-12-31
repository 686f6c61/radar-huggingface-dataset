# braindecode/sleepgpt-pretrained

## Resumen

SleepGPT es un modelo fundacional preentrenado para la decodificación automática de sueño a partir de señales de electroencefalografía (EEG) y polisomnografía (PSG). Lo desarrolla el grupo de investigación liderado por Jia-Hong Gao y Qihong Zou, y el checkpoint publicado en Hugging Face corresponde al preset Large (época 79) de un modelo descrito en un artículo de *Nature Communications* (2026) como "modelo fundacional tiempo-frecuencia unificado para decodificación de sueño".

El modelo se distribuye a través de la librería `braindecode` y está pensado como base preentrenada reutilizable: no incluye una cabeza de tarea entrenada (las capas `head_norm` y `final_layer` faltan en el checkpoint), por lo que el usuario debe añadir y ajustar su propia cabeza para la tarea concreta (por ejemplo, clasificación de fases de sueño en 5 clases). El repositorio ocupa 1,6 GB y el archivo de checkpoint pesa 1571,04 MB.

Es relevante ahora porque propone un enfoque fundacional para el análisis de sueño con EEG/PSG, una tarea tradicionalmente resuelta con modelos ad hoc por conjunto de datos, y facilita la integración en el ecosistema `braindecode` mediante un conversor de pesos verificado (`neuraltrain`, 252 de 256 claves del modelo emparejadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo fundacional tiempo-frecuencia para EEG/PSG; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el checkpoint pesa 1571,04 MB; el número exacto de parámetros no se indica) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la ventana de entrada de ejemplo es n_times=3000 muestras a 100 Hz, es decir, 30 s) |
| Tipos de cuantizacion | No disponible (checkpoint en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | No aplica / no disponible (modelo de señales, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch Lightning `.ckpt` (`ModelCheckpoint-epoch=79-val_acc=0.0000-val_score=4.2305.ckpt`) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Se trata de un modelo fundacional de tipo tiempo-frecuencia para decodificación de sueño, con un preset Large y un checkpoint correspondiente a la época 79 de preentrenamiento. El checkpoint contiene 257 claves, de las que 252 coinciden con las 256 claves del modelo definido en `braindecode.models.SleepGPT`; las cuatro claves ausentes (`head_norm.weight`, `head_norm.bias`, `final_layer.weight`, `final_layer.bias`) corresponden a la cabeza de tarea y a buffers no preentrenados, lo que confirma que el checkpoint es únicamente el cuerpo preentrenado.

No se dispone de información sobre el número de tokens, la composición del dataset de preentrenamiento, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El artículo asociado, *A unified time-frequency foundation model for sleep decoding* (Huang et al., *Nature Communications*, 2026), es la referencia para consultar esos detalles.

## Capacidades

- Procesamiento de señales EEG/PSG multicanal: el ejemplo de uso define `n_chans=2`, `n_times=3000`, `sfreq=100` (2 canales, 30 segundos a 100 Hz).
- Decodificación de sueño: el modelo está orientado a tareas de clasificación de sueño (el ejemplo define `n_outputs=5`, típico de las cinco fases de sueño).
- Modelo fundacional preentrenado: sirve como base para ajuste fino con cabeza de tarea propia.
- Integración con `braindecode`: se carga mediante `braindecode.models.SleepGPT` y el conversor `sleepgpt` de `neuraltrain`.
- No se documentan capacidades de tool calling, agentes, generación de texto, visión ni audio.
- Capacidades multilingües: no aplica (modelo de señales).

## Casos de uso

- Clasificación automática de fases de sueño: cargar el checkpoint en `SleepGPT(n_chans=2, n_outputs=5, n_times=3000, sfreq=100)`, añadir una cabeza de clasificación y ajustar con datos etiquetados de PSG para predecir las cinco fases de sueño en ventanas de 30 s.
- Investigación clínica en trastornos del sueño: usar el modelo como extractor de representaciones preentrenadas para estudiar apnea, insomnio o narcolepsia con conjuntos de datos pequeños, reduciendo la necesidad de entrenar desde cero.
- Análisis de estudios de PSG a gran escala: procesar registros con ventanas de 30 s a 100 Hz en pipelines por lotes, aprovechando la naturaleza fundacional del modelo para transferir entre cohortes.
- Desarrollo de software de monitorización de sueño: integrar el modelo en un backend de análisis que reciba señales EEG/PSG y devuelva la hipnograma estimado.
- Prototipado en `braindecode`: usar el checkpoint como punto de partida para experimentos de transferencia en nuevos montajes de electrodos (el ejemplo usa 2 canales, pero la clase admite distintos `n_chans`).
- Evaluación comparativa de modelos de sueño: servir como referencia fundacional frente a clasificadores entrenados por conjunto de datos.
- Educación y reproducción de resultados: reproducir el artículo de *Nature Communications* con el checkpoint exacto de la época 79 y el hash SHA256 documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el checkpoint corresponde a la época 79 con `val_acc=0.0000` y `val_score=4.2305` registrados en el nombre del archivo; no se proporcionan métricas de MMLU, HumanEval, GSM8K ni de tareas de sueño (accuracy, F1, kappa).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el checkpoint pesa 1571,04 MB, por lo que en precisión completa (fp32) se puede estimar aproximadamente entre 3 y 5 GB de VRAM considerando pesos y activaciones; en fp16/bf16 aproximadamente 1,5 a 2,5 GB. Esta estimación es orientativa y no está confirmada en la model card.
- GPU recomendadas: no especificadas. Una RTX 4090 (24 GB) o una A100/H100 permiten holgadamente la inferencia en fp32 dado el tamaño del checkpoint.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16/bf16; no confirmado por el autor.
- Opciones de despliegue: carga vía `braindecode.models.SleepGPT` + `neuraltrain.models.pretrained_converters.load_pretrained_with_converter`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de señales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información proporcionada sobre modelos comparables de la misma categoría (modelos fundacionales para EEG/PSG de sueño) en esta ficha. Todos los campos de comparación se marcan como no disponibles.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepGPT (braindecode) | No disponible | No disponible | No disponible | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint no incluye la cabeza de tarea (`head_norm`, `final_layer`): no está listo para inferencia zero-shot; requiere ajuste fino.
- Las métricas registradas en el nombre del archivo indican `val_acc=0.0000`, lo que sugiere una posible anomalía en el registro de validación; conviene verificar el comportamiento del modelo antes de usarlo en producción.
- No se documentan sesgos ni la composición del dataset de entrenamiento, por lo que no puede evaluarse la generalización a poblaciones no representadas.
- Riesgo de alucinación: no aplica directamente (modelo de clasificación de señales), pero sí existe riesgo de predicciones erróneas sobre señales fuera de distribución.
- Se recomienda validar contra datos locales antes de uso clínico; no se declara uso clínico aprobado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar a los autores (Huang et al., 2026) y la fuente del checkpoint.
- El ejemplo de uso tiene `sfreq=100` y `n_times=3000`; el modelo puede requerir resampleo si los datos de entrada tienen otra frecuencia de muestreo.
- Versión de la librería: requiere la rama/PR `braindecode/braindecode#2172` y `neuraltrain`, lo que puede implicar dependencias no estables.
- Estado temprano del repositorio: 0 descargas y 0 likes en el momento de la consulta; sin pipeline asignado ni idiomas definidos.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/sleepgpt-pretrained
- Repositorio upstream: https://github.com/LordXX505/SleepGPT
- Checkpoint en Figshare (DOI): https://doi.org/10.6084/m9.figshare.30626870.v1
- PR de braindecode: https://github.com/braindecode/braindecode/pull/2172
- Artículo asociado (DOI): https://doi.org/10.1038/s41467-025-67970-4
