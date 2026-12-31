# braindecode/cambrain-pretrained

## Resumen

CaMBRAIN es un modelo fundacional preentrenado para señales EEG desarrollado en el marco del proyecto Braindecode, con el checkpoint publicado por el autor original (Anyon99/CaMBRAIN) y replicado en el repositorio `braindecode/cambrain-pretrained`. Emplea una arquitectura de espacio de estados causal (Mamba) combinada con entrenamiento auto-supervisado tipo JEPA (Joint Embedding Predictive Architecture, en su variante EMA) y bloques SwiGLU, orientada a la inferencia continua y en tiempo real sobre electroencefalografía multicanal.

El modelo resuelve el problema de la falta de representaciones generalizables para EEG: en lugar de entrenar una red específica por tarea y sujeto, se preentrena un backbone sobre señales EEG y se reutiliza para tareas posteriores (clasificación de eventos, detección de patologías, interfaces cerebro-máquina). Su relevancia radica en que el diseño causal permite procesar flujos continuos de EEG con latencia acotada, algo que los transformers estándar con atención completa no ofrecen de forma nativa.

El checkpoint publicado ocupa 166,67 MB en un único archivo safetensors y corresponde a la variante `ema_jepa_swiglu_full`. No se dispone de información pública sobre el número exacto de parámetros, la ventana de contexto en muestras ni la lista de idiomas (no aplica, al no ser un modelo de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Espacio de estados causal (Mamba) con entrenamiento JEPA con EMA y bloques SwiGLU |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de `n_times` y `sfreq` en la instanciación; en el ejemplo de uso, `n_times=1000`, `sfreq=250`) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`ema_jepa_swiglu_full.safetensors`, 166,67 MB, SHA256 `51a984432d89aae06603991a8245468733c5b7338f6f0cd577824cd84a77573c`) |

## Arquitectura y entrenamiento

CaMBRAIN emplea una arquitectura de espacio de estados causal basada en Mamba, con bloques SwiGLU en las capas feed-forward. El entrenamiento es auto-supervisado mediante JEPA (Joint Embedding Predictive Architecture) con un teacher actualizado por media móvil exponencial (EMA), de ahí la denominación `ema_jepa_swiglu_full` del checkpoint. Este esquema predice representaciones latentes de vistas enmascaradas de la señal EEG en lugar de reconstruir la señal cruda, lo que reduce el sesgo hacia detalles de alta frecuencia y ruido.

El diseño causal es la innovación técnica central: cada paso de la secuencia solo atiende al pasado, lo que habilita la inferencia incremental y continua sobre flujos EEG sin recálculo de ventanas completas. Este es el argumento que recoge el título del artículo asociado ("Real-time, Continuous EEG Inference with Causal State Space Models"). No se dispone de información pública sobre el volumen de tokens EEG, la composición del corpus de preentrenamiento ni si hubo fases de ajuste con datos etiquetados.

La conversión al ecosistema Braindecode se verificó con el conversor `cambrain` de `neuraltrain`: se mapearon 84 de las 86 claves del modelo (98 claves en el checkpoint). Las dos claves ausentes, `final_layer.weight` y `final_layer.bias`, corresponden a la cabeza de tarea, que no se preentrena y se inicializa al instanciar el modelo para una tarea concreta. No hubo claves inesperadas.

## Capacidades

- Extracción de representaciones latentes de señales EEG multicanal para tareas posteriores (downstream).
- Clasificación de tareas EEG al instanciar el modelo con `n_outputs` (por ejemplo, 4 clases en el ejemplo de uso).
- Procesamiento causal e incremental de flujos continuos de EEG, apto para inferencia en tiempo real.
- Manejo configurable de número de canales (`n_chans`, ejemplo: 22), duración de ventana (`n_times`, ejemplo: 1000) y frecuencia de muestreo (`sfreq`, ejemplo: 250 Hz).
- Compatible con la API de modelos de Braindecode (`braindecode.models.CaMBRAIN`).
- Entrenamiento auto-supervisado que permite fine-tuning supervisado sobre datos etiquetados de menor tamaño.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es un modelo de dominio EEG.

## Casos de uso

- Detección de eventos epilépticos: fine-tuning de la cabeza de clasificación sobre ventanas EEG para identificar crisis o descargas interictales, aprovechando que el backbone captura patrones temporales largos sin atención cuadrática.
- Interfaces cerebro-máquina (BCI) en tiempo real: el carácter causal del SSM permite producir predicciones con cada nueva muestra EEG, sin esperar a completar una ventana, lo que encaja en bucles de control de baja latencia.
- Monitorización continua en UCI o unidades de sueño: el modelo consume flujos de EEG sin recálculo de ventanas completas y puede ejecutarse sobre ventanas de 4 s a 250 Hz (`n_times=1000`, `sfreq=250`).
- Clasificación de estados cognitivos o sueño: ajuste de la cabeza para discriminar fases de sueño o niveles de carga cognitiva a partir de 22 canales, el número usado en el ejemplo de la model card.
- Preentrenamiento y transferencia a datasets pequeños: como backbone con representaciones generales, se usa para reducir el coste de anotación en estudios con pocos sujetos etiquetados.
- Investigación reproducible en Braindecode: integración en la librería (`braindecode.models.CaMBRAIN`) para comparar frente a otros modelos EEG del catálogo en pipelines de benchmarking estandarizados.
- Detección de artefactos o rechazo de épocas: clasificación binaria por ventana para filtrar segmentos corruptos antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el checkpoint ocupa 166,67 MB en disco, por lo que en fp32 ocupa en torno a 167 MB en memoria y en fp16/bf16 unos 83 MB, sin contar activaciones ni la cabeza de tarea. Con `n_chans=22`, `n_times=1000` y `sfreq=250`, las activaciones son acotadas.
- GPU recomendadas: no hay datos específicos publicados; por tamaño del checkpoint, cualquier GPU con al menos ~1-2 GB de VRAM libre debería alojar el modelo en inferencia.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas GPUs de gama media y posiblemente CPU para inferencia puntual, aunque no hay cifras publicadas de latencia.
- Opciones de despliegue: Braindecode con PyTorch y el conversor `neuraltrain` (`load_pretrained_with_converter`). No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a un modelo de este tipo.
- Latencia y throughput: no disponibles. El diseño causal sugiere inferencia incremental por paso, pero no hay mediciones públicas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaMBRAIN (este) | Mamba + JEPA/SwiGLU | no disponible | configurable vía `n_times`/`sfreq` | MIT | Hugging Face (braindecode/cambrain-pretrained, Anyon99/CaMBRAIN) |
| Otros modelos de Braindecode (p. ej. EEGNet, ShallowFBCSPNet, Conformer) | Conv / CNN / Transformer | no disponible | por ventana | habitualmente MIT/BSD en Braindecode | Integrados en Braindecode |
| CBraMod | Transformer con atención bidireccional | no disponible | por ventana | no disponible en esta búsqueda | Habitualmente en Hugging Face |

La ventaja diferencial de CaMBRAIN frente a enfoques basados en atención completa es el diseño causal, orientado a streaming continuo. La comparativa cuantitativa con modelos del catálogo de Braindecode no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay datos públicos sobre sesgos del modelo; como cualquier modelo EEG, puede heredar sesgos de los datasets de preentrenamiento (población, equipamiento, montaje de electrodos).
- Riesgo de sobreajuste a la configuración usada en el preentrenamiento: `n_chans=22`, `n_times=1000`, `sfreq=250`. Cambiar la tasa de muestreo o el número de canales requiere adaptaciones y reduce la fiabilidad esperada.
- La cabeza de tarea (`final_layer.weight`, `final_layer.bias`) no está preentrenada y debe entrenarse: sin fine-tuning, las salidas del clasificador no son utilizables.
- Licencia MIT: permite uso comercial y modificación. Hay que mantener el aviso de copyright y la atribución.
- No hay garantía de rendimiento en tareas clínicas sin validación regulatoria; no debe usarse como dispositivo médico sin los ensayos y certificaciones correspondientes.
- No hay métricas de benchmarks publicadas que permitan comparar su rendimiento empírico con modelos existentes.
- El repositorio de Braindecode mencionado (PR `braindecode/braindecode#2115`) puede no estar fusionado en el momento de la lectura; verificar la disponibilidad de `braindecode.models.CaMBRAIN` en la versión instalada.
- El paquete `neuraltrain`, necesario para cargar el checkpoint con el conversor `cambrain`, requiere una instalación aparte de Braindecode.

## Enlaces

- Hugging Face (repositorio de Braindecode): https://huggingface.co/braindecode/cambrain-pretrained
- Repositorio upstream del autor: https://huggingface.co/Anyon99/CaMBRAIN
- Checkpoint upstream: https://huggingface.co/Anyon99/CaMBRAIN/blob/main/ema_jepa_swiglu_full.safetensors
- Artículo asociado: arXiv:2605.28792 — "CaMBRAIN: Real-time, Continuous EEG Inference with Causal State Space Models" (Autores: Abhilash Durgam, Nyle Siddiqui, Jeffrey A. Chan-Santiago, Qiushi Fu, Elakkat D. Gireesh, Mubarak Shah; 2026)
- Pull request en Braindecode: `braindecode/braindecode#2115` (`braindecode.models.CaMBRAIN`)
