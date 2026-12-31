# braindecode/singlem-pretrained

## Resumen

SingLEM (Single-Channel Large EEG Model) es un modelo fundacional preentrenado para el análisis de señales electroencefalográficas (EEG) de un solo canal, desarrollado por el grupo ttlabtuat (Sukhbaatar et al., Universidad de Tecnología de Toyama, publicado en IEEE Journal of Biomedical and Health Informatics en 2026). El checkpoint disponible en Hugging Face (`braindecode/singlem-pretrained`) es un espejo del repositorio upstream con licencia MIT, preparado para su integración en la librería Braindecode mediante el PR `braindecode/braindecode#1998`.

El modelo aborda un problema recurrente en neurotecnología: la escasez de datos etiquetados y la heterogeneidad de montajes de EEG entre distintos dispositivos y estudios. Al ser un modelo fundacional preentrenado sobre señales de un solo canal, permite transferir representaciones a tareas downstream (clasificación de estados mentales, detección de artefactos, decodificación de intención) con conjuntos de datos pequeños y montajes reducidos, algo habitual en wearables EEG y dispositivos portátiles de bajo coste.

El checkpoint ocupa 12,55 MB (`singlem_downstream_excluded.pt`), lo que sugiere un encoder compacto con del orden de pocos millones de parámetros, aunque el número exacto de parámetros no está disponible en la información proporcionada. La relevancia actual reside en que se trata de un modelo fundacional de EEG de canal único, una categoría emergente que compite con enfoques como EEGPT, LaBraM o BIOT, y que ahora está disponible con una integración verificada en Braindecode.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (encoder para señales EEG de un solo canal; arquitectura interna no detallada en la model card) |
| Parámetros totales | no disponible (checkpoint de 12,55 MB; número exacto no indicado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de entrada configurable vía `n_times`; ejemplo de uso con `n_times=1000` a `sfreq=250` Hz, es decir, 4 segundos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de señales, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), archivo `singlem_downstream_excluded.pt` (SHA256 `cb4c1b4f4a6fae99a984b883177e09b8c2fe44ed0d4c9a0ded3928dc425584bb`) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de SingLEM. Se conoce que es un modelo fundacional para EEG de un solo canal, con un encoder preentrenado cuya nomenclatura de claves (`project.*`, `position.weight`, `final_layer.weight`) indica un pipeline típico de transformer con proyección de entrada, embedding posicional y capa final de clasificación. El chequeo de conversión con `neuraltrain` reporta 210 de 221 claves del modelo emparejadas con 219 claves del checkpoint; las claves ausentes corresponden a la cabeza de tarea (`project.*`, `final_layer.*`) y a un buffer de posición no preentrenado (`position.weight`), lo que es coherente con un checkpoint de encoder preentrenado sin cabeza de tarea.

El nombre del archivo (`singlem_downstream_excluded.pt`) sugiere que el preentrenamiento excluyó los datos de conjuntos downstream para evitar fugas de información entre preentrenamiento y evaluación. No se dispone de información sobre el número de tokens, la composición del dataset de preentrenamiento, la duración total de las señales EEG utilizadas, ni sobre el uso de técnicas de alineación como RLHF o DPO (no aplicables habitualmente a modelos de señal). Tampoco se documentan innovaciones técnicas concretas como atención lineal o decodificación especulativa.

## Capacidades

- Procesamiento de señales EEG de un solo canal para tareas de clasificación y representación.
- Extracción de features de señales EEG mediante el encoder preentrenado para su uso en modelos downstream.
- Transferencia a tareas con montajes reducidos (canal único), adecuada para wearables y dispositivos EEG portátiles.
- Integración nativa con la librería Braindecode (`braindecode.models.SingLEM`) y carga verificada mediante `load_pretrained_with_converter` con el convertidor `singlem`.
- Configuración flexible de número de canales (`n_chans`), número de salidas (`n_outputs`), longitud de ventana (`n_times`) y frecuencia de muestreo (`sfreq`) en la interfaz Braindecode.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Clasificación de estados cognitivos en wearables EEG: el modelo puede usarse como encoder preentrenado para clasificar atención, relajación o sueño a partir de un único canal, escenario habitual en auriculares y bandas EEG de bajo coste donde no hay montaje multical.
- Detección de artefactos en señales EEG: al preentrenarse sobre señales de un solo canal, el encoder puede adaptarse con pocos datos etiquetados para discriminar segmentos con artefactos musculares, oculares o de movimiento en pipelines de adquisición.
- Monitorización de sueño en dispositivos domésticos: un clasificador downstream sobre el encoder puede asignar etapas de sueño (vigilia, NREM, REM) a partir de un solo canal frontal o de cuero cabelludo, con ventanas de unos segundos (por ejemplo, 1000 muestras a 250 Hz).
- Interfaces cerebro-computador (BCI) de bajo coste: el modelo sirve como backbone para decodificar intención motora o tareas de imaginación motora en sistemas con un canal, reduciendo la necesidad de datos de calibración por usuario.
- Investigación con datasets pequeños y heterogéneos: al ser un modelo fundacional de canal único, permite transferir a estudios nuevos con montajes no estándar sin necesitar preentrenamiento desde cero.
- Integración en aplicaciones clínicas de cribado: como encoder preentrenado en Braindecode, puede incorporarse a pipelines de detección temprana de anomalías neurológicas (por ejemplo, patrones epilépticos) con datos limitados, aprovechando el preentrenamiento masivo.
- Prototipado rápido en neurociencia computacional: la API de Braindecode permite cargar el checkpoint y entrenar cabezas de clasificación en pocas líneas, útil para evaluar hipótesis en experimentos con pocos sujetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de resultados (por ejemplo, accuracy en TUAB, TUEV, BCI Competition o Sleep-EDF) ni comparaciones numéricas con otros modelos fundacionales de EEG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un checkpoint de 12,55 MB, la inferencia en FP32 requiere del orden de decenas de megabytes de memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 o superior) es suficiente; también es viable la ejecución en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (estimación conservadora basada en el tamaño del checkpoint).
- Opciones de despliegue: carga nativa mediante Braindecode (`braindecode.models.SingLEM` y `neuraltrain.models.pretrained_converters.load_pretrained_with_converter`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingLEM (este modelo) | Fundacional EEG, canal único | no disponible (checkpoint 12,55 MB) | ventana configurable (`n_times`); ejemplo 1000 muestras a 250 Hz | MIT | Hugging Face (`braindecode/singlem-pretrained`) y GitHub upstream |
| EEGPT | Fundacional EEG, multicanal | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |
| LaBraM | Fundacional EEG, multicanal | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |
| BIOT | Fundacional EEG, multicanal | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

Nota: los datos de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a la categoría y a la característica diferencial de SingLEM (canal único).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo de señales EEG, los sesgos potenciales provendrían de la composición del dataset de preentrenamiento (población, dispositivos, patologías), que no se detalla.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de sobreajuste o de predicciones erróneas en señales fuera de la distribución de preentrenamiento.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la ventana de entrada debe respetar la configuración de `n_times` y `sfreq` esperada por el encoder. No se documentan límites máximos de ventana.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligación de incluir el aviso de copyright y la licencia.
- El checkpoint es un encoder preentrenado sin cabeza de tarea (`singlem_downstream_excluded.pt`); es necesario añadir y entrenar una cabeza de clasificación para cada tarea downstream.
- La verificación de conversión reporta 11 claves ausentes (cabeza de tarea y `position.weight`), por lo que la carga estricta (`strict=True`) fallará; debe usarse el flujo `load_pretrained_with_converter` documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un espejo recién creado, sin validación comunitaria extensa.
- No se documentan resultados de benchmarks ni evaluación en conjuntos estándar, lo que limita la comparación objetiva con otros modelos fundacionales de EEG.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/singlem-pretrained
- Repositorio upstream (GitHub): https://github.com/ttlabtuat/SingLEM
- Checkpoint upstream: https://github.com/ttlabtuat/SingLEM/raw/main/SingLEM/checkpoints/singlem_downstream_excluded.pt
- PR de integración en Braindecode: `braindecode/braindecode#1998`
- Publicación: Sukhbaatar, J.; Imamura, S.; Inoue, I.; Murakami, S.; Hassan, K. M.; Han, S.; Chanpornpakdi, I.; Tanaka, T. "SingLEM: Single-Channel Large EEG Model". IEEE Journal of Biomedical and Health Informatics, 2026. DOI: 10.1109/JBHI.2026.3732223
