# manikondaadwith/neurosentinel-v4

## Resumen

NeuroSentinel V4 es una red de fusión multimodal para detección de crisis epilépticas a partir de señales EEG, desarrollada por el autor de Hugging Face manikondaadwith como componente de inferencia del proyecto NeuroSentinel AI. El modelo combina tres representaciones paralelas de la misma ventana de EEG: la señal cruda procesada por una CNN inspirada en EEGNet seguida de un encoder Transformer, espectrogramas tiempo-frecuencia procesados por una CNN 2D y características de potencia por banda procesadas por un MLP.

Con 409.154 parámetros entrenables, es un modelo muy compacto orientado a inferencia en tiempo casi real sobre ventanas de 4 segundos con stride de 1 segundo, a 256 Hz y 22 canales bipolares. Su relevancia radica en que ejemplifica un enfoque de fusión de representaciones para una tarea clínica concreta, con checkpoint verificado por SHA-256 y licencia MIT, aunque se trata de un artefacto de investigación sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de tres ramas: CNN tipo EEGNet + encoder Transformer (EEG crudo), CNN 2D (espectrogramas) y MLP (potencia por banda) |
| Parametros totales | 409.154 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 4 segundos (stride de 1 segundo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo sobre señales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`epoch_006_checkpoint.pt`) |
| Framework | PyTorch |
| Canales de entrada | 22 canales EEG bipolares |
| Frecuencia de muestreo | 256 Hz |
| Forma de entrada | (B, 22, 1024) |
| Checkpoint seleccionado | Época 6 |

## Arquitectura y entrenamiento

El modelo es una red de fusión multi-representación. La rama de EEG crudo aplica una CNN inspirada en EEGNet y un encoder Transformer sobre la señal temporal; la rama de tiempo-frecuencia procesa espectrogramas con una CNN 2D; y la rama de características de banda usa un MLP. Las tres ramas se combinan para producir la predicción de crisis epiléptica sobre ventanas de 4 segundos con solapamiento de 1 segundo (stride), lo que permite un análisis deslizante casi continuo de la señal.

El entrenamiento se realizó en PyTorch y el checkpoint final seleccionado por validación corresponde a la época 6 (`epoch_006_checkpoint.pt`), con SHA-256 `e4c64e935446b5353f65eb736b3f0e5f19e3636e18c96a52481f8066d669cbda`, verificado antes de la carga. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, la composición del dataset ni sobre el uso de técnicas de ajuste como RLHF o DPO (no aplicables a este dominio). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Detección de crisis epilépticas sobre ventanas de EEG de 4 segundos a 256 Hz con 22 canales bipolares.
- Procesamiento de tres representaciones simultáneas: señal cruda, espectrogramas tiempo-frecuencia y potencia por banda.
- Análisis deslizante con stride de 1 segundo para seguimiento casi continuo.
- Inferencia en PyTorch con checkpoint verificado por hash.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades fuera del EEG.

## Casos de uso

- Monitorización experimental de EEG en laboratorio: el modelo puede procesar flujos de 22 canales a 256 Hz con ventanas deslizantes de 4 segundos y stride de 1 segundo para generar alertas de posible actividad ictal en entornos de investigación.
- Apoyo a la decisión clínica en fase de estudio: como componente de un sistema de soporte (no diagnóstico) que señale segmentos candidatos para revisión por un neurólogo.
- Investigación en fusión de representaciones: sirve como referencia reproducible (checkpoint con SHA-256 y código en GitHub) para comparar estrategias de fusión entre señal cruda, tiempo-frecuencia y características de banda.
- Desarrollo de pipelines de preprocesado EEG: el modelo define una interfaz concreta (22 canales, 256 Hz, ventana de 1024 muestras) que puede usarse para validar etapas de filtrado, montaje bipolar y segmentación.
- Integración en backend de demostración: el proyecto incluye un Space de Hugging Face (`neurosentinel-backend`) que ilustra cómo desplegar el checkpoint como servicio de inferencia.
- Evaluación comparativa de modelos ligeros: con 409.154 parámetros, es adecuado como línea base de bajo coste computacional frente a arquitecturas más grandes en tareas de detección de eventos en EEG.
- Docencia y formación: por su tamaño reducido y su arquitectura de tres ramas, resulta útil para explicar conceptos de fusión multimodal y procesamiento de bioseñales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 409.154 parámetros en FP32 el peso ocupa aproximadamente 1,6 MB, por lo que la memoria dominante será la de las activaciones y el tamaño de batch.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo puede ejecutarse en CPU sin problema para inferencia por lotes o en tiempo casi real.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo; exportación a TorchScript u ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, la arquitectura se inspira en EEGNet y en encoders Transformer aplicados a EEG, pero no se han aportado métricas ni especificaciones de alternativas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuroSentinel V4 | 409.154 | Ventana de 4 s, stride 1 s, 22 canales, 256 Hz | MIT | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un dispositivo diagnóstico validado clínicamente; el propio autor indica que su uso previsto es investigación y soporte experimental a la decisión clínica.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset no descrito, no puede evaluarse su generalización entre pacientes, montajes o equipos.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de crisis, sin métricas publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: la entrada está restringida a 22 canales bipolares a 256 Hz y ventanas de 4 segundos; no admite otras configuraciones sin reentrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de validación clínica desaconseja cualquier aplicación médica directa sin estudios adicionales.
- Caveats para producción: el repositorio de Hugging Face indica un tamaño de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar alojados o que el artefacto es meramente de referencia; conviene verificar la disponibilidad real del checkpoint antes de integrarlo.
- El checkpoint seleccionado es de la época 6; no se documenta la curva de validación ni el criterio exacto de selección.

## Enlaces

- Hugging Face: https://huggingface.co/manikondaadwith/neurosentinel-v4
- Repositorio GitHub: https://github.com/Manikondaadwith/kmec-ps-G1108
- Implementación de investigación: https://github.com/Manikondaadwith/kmec-ps-G1108/tree/main/research
- Backend en Hugging Face Spaces: https://huggingface.co/spaces/manikondaadwith/neurosentinel-backend
