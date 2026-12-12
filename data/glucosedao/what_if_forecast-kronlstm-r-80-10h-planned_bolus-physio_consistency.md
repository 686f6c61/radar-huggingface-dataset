# GlucoseDao/WHAT_IF_FORECAST-KronLSTM-R.80-10h-planned_bolus-physio_consistency

## Resumen

KronLSTM what-if es un modelo de series temporales para la previsión de glucosa en pacientes con diabetes, desarrollado por GlucoseDao. Predice el nivel de glucosa de las próximas diez horas en intervalos de cinco minutos a partir del historial de monitorización continua de glucosa (CGM), insulina basal, bolos de insulina y carbohidratos. Su rasgo diferencial es que responde de forma fisiológicamente coherente a preguntas contrafactuales: una comida anunciada eleva la previsión y una dosis extra de insulina planificada la reduce, algo que los modelos entrenados solo para ajustar la glucosa tienden a hacer mal.

La arquitectura es una KronLSTM, una red recurrente que procesa el registro del paciente de principio a fin y mantiene una memoria, de modo que cada previsión parte de todo lo ocurrido desde el último hueco de un día en el registro. Se distribuye como un paquete ONNX con dos grafos (`history.onnx` y `decode.onnx`) pensado para ejecutarse en un teléfono, y se entrena sobre MetaboNet, AI-READI y la parte del cohorte iLet excluida de la evaluación.

El modelo es relevante para investigación en sistemas de apoyo a la decisión en diabetes, simulación de escenarios y desarrollo de herramientas educativas o de planificación, pero no es un dispositivo médico y no debe usarse para decidir dosis de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KronLSTM (red recurrente con memoria de estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | historial desde el último hueco de un día; horizonte de previsión de 10 horas a pasos de 5 minutos |
| Tipos de cuantizacion | no disponible (los grafos ONNX calculan en float32) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`history.onnx`, `decode.onnx`) |

## Arquitectura y entrenamiento

KronLSTM es una red recurrente que lee el registro de un paciente una sola vez, de principio a fin, y conserva una memoria interna. El paquete ONNX separa esa lectura en `history.onnx`, que procesa una hora de registro y actualiza la memoria, y `decode.onnx`, que genera la previsión a partir de la memoria. Los grafos operan en float32, mientras que la ruta de GPU usada para puntuar corre en bfloat16, con diferencias de pocos mg/dL entre ambas.

El modelo parte de R.66, la variante KronLSTM de 10 horas, y añade dos mecanismos. Primero, un canal de plan que acepta una dosis que el paciente planea administrarse, dato que los registros reales nunca rellenan. Segundo, una pérdida de consistencia de intervención: en una cuarta parte de los orígenes de entrenamiento se repite la previsión añadiendo una comida o una dosis planificada, y la diferencia debe seguir una pauta fisiológica (una comida no debe cambiar nada antes de ingerirse ni bajar la glucosa; una dosis planificada debe quedar dentro de un factor de dos respecto a la curva de acción de la insulina de referencia para esa persona). Los datos de entrenamiento provienen de MetaboNet, AI-READI y la porción del cohorte iLet excluida de la evaluación.

## Capacidades

- Previsión de glucosa a 10 horas en pasos de 5 minutos a partir de CGM, insulina basal, bolos y carbohidratos.
- Respuesta contrafactual a comidas anunciadas: una comida de 60 g eleva la previsión a dos horas en unos 45 mg/dL.
- Respuesta contrafactual a dosis planificadas: una dosis de 6 U reduce la previsión a dos horas en unos 63 mg/dL.
- Coherencia temporal de la intervención: una comida anunciada con una hora de antelación no altera la previsión antes de su ingesta.
- Inferencia en dispositivo mediante ONNX, orientada a ejecución en teléfono.
- No dispone de tool calling, capacidades de agente, multimodalidad ni soporte multilingüe; es un modelo numérico de series temporales.

## Casos de uso

- Simulación de escenarios what-if para pacientes: el modelo permite comparar la previsión de glucosa con y sin una comida o una dosis planificada, útil en aplicaciones de educación diabetológica que muestran el efecto esperado sin administrar nada real.
- Herramientas de planificación de comidas: dado un anuncio de ingesta de carbohidratos, el modelo estima la elevación esperada de glucosa a dos horas, lo que permite explorar alternativas antes de comer.
- Investigación en control glucémico: la pérdida de consistencia de intervención y el canal de plan lo hacen adecuado para estudiar cómo los modelos de previsión responden a contrafactuales, comparando con variantes como R.66.
- Evaluación de políticas de dosificación en simulación: integrado en un simulador de bucle cerrado, puede generar previsiones ante dosis hipotéticas para analizar estrategias antes de validarlas clínicamente.
- Aplicaciones móviles de apoyo: al publicarse como ONNX y ejecutarse en float32 en un teléfono, encaja en prototipos de apps que ofrecen previsiones locales sin enviar datos del paciente a un servidor.
- Docencia y divulgación: sirve para ilustrar de forma cuantitativa el efecto de comidas e insulina sobre la glucosa en materiales formativos para profesionales sanitarios.
- Análisis retrospectivo de registros: al mantener memoria desde el último hueco de un día, permite recalcular previsiones sobre historiales largos de CGM para estudiar desviaciones y patrones.

## Benchmarks y rendimiento

Resultados sobre los 3.173 orígenes de previsión del conjunto de evaluación iLet corregido:

| Metrica | R.80 sin carbohidratos anunciados | R.80 con carbohidratos anunciados | R.66 sin carbohidratos anunciados | R.66 con carbohidratos anunciados |
|---|---|---|---|---|
| MARD (30-120 min) | 18,45 % | 18,48 % | 18,40 % | 18,12 % |
| Efecto de comida de 60 g a 2 h | +45 mg/dL aprox. | — | -11 mg/dL aprox. | — |
| Efecto de dosis planificada de 6 U a 2 h | -63 mg/dL aprox. | — | no disponible | — |

El coste acordado de obtener un modelo que responde correctamente a las intervenciones fue ceder hasta 1 punto de MARD frente a R.66.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU de teléfono mediante ONNX.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo pequeño empaquetado en ONNX, es plausible su ejecución en CPU, pero no hay datos publicados.
- Opciones de despliegue: ONNX Runtime (los dos grafos `history.onnx` y `decode.onnx`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Horizonte | MARD (30-120 min) | Respuesta a comida anunciada | Licencia | Formato |
|---|---|---|---|---|---|---|
| KronLSTM R.80 (este) | KronLSTM con canal de plan y pérdida de consistencia | 10 h a 5 min | 18,45 % / 18,48 % | +45 mg/dL a 2 h | no disponible | ONNX |
| KronLSTM R.66 | KronLSTM de 10 h | 10 h a 5 min | 18,40 % / 18,12 % | -11 mg/dL a 2 h | no disponible | no disponible |
| Otros modelos de previsión de glucosa | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico y no debe usarse para decidir dosis de insulina; así lo declara explícitamente el autor.
- Sesgos conocidos: no se documentan análisis de sesgo por subgrupo de población, aunque el entrenamiento se limita a MetaboNet, AI-READI e iLet.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de previsiones fisiológicamente implausibles fuera de la distribución de entrenamiento.
- Una comida o dosis ya registrada en el historial en el origen de la previsión apenas mueve la previsión; esa ruta no fue entrenada.
- El canal de plan recibe un dato que los registros reales nunca rellenan, por lo que su comportamiento en producción depende de que la aplicación lo alimente correctamente.
- Los grafos ONNX en float32 difieren en pocos mg/dL de las cifras de precisión reportadas, obtenidas en bfloat16 sobre GPU.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El conjunto de evaluación es el iLet corregido; no se reportan resultados en cohortes externas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/WHAT_IF_FORECAST-KronLSTM-R.80-10h-planned_bolus-physio_consistency
- Documentación de entradas y ejemplo de inferencia: ONNX.md (en el repositorio del modelo)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
