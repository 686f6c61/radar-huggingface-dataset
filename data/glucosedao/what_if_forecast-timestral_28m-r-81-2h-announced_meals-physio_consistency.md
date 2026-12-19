# GlucoseDao/WHAT_IF_FORECAST-Timestral_28M-R.81-2h-announced_meals-physio_consistency

## Resumen

El modelo `WHAT_IF_FORECAST-Timestral_28M-R.81-2h-announced_meals-physio_consistency` es un modelo de predicción de series temporales para glucosa, desarrollado por GlucoseDAO mediante fine-tuning de `mistralai/Timestral-28M`, un modelo fundacional de series temporales de 28 millones de parámetros. Su tarea es predecir la glucosa en las próximas dos horas, con resolución de cinco minutos, a partir de las últimas 72 horas de lecturas continuas de glucosa (CGM), insulina basal, bolos y carbohidratos de una persona.

La característica diferencial es su capacidad "what-if": responde a la pregunta de qué ocurre si se anuncia una comida. El modelo fue entrenado específicamente para que una comida anunciada eleve la predicción de forma fisiológicamente coherente: sin cambios antes de la comida, sin caídas después y con al menos una décima parte del ascenso fisiológico de referencia entre los 30 y los 120 minutos posteriores. Antes de este ajuste, el modelo base ignoraba las comidas anunciadas (una comida de 60 g apenas elevaba la predicción en 1 mg/dL).

Se distribuye en formato ONNX (tamaño de repositorio de 0,1 GB) para permitir ejecución en dispositivos móviles. Es un modelo de investigación, no un dispositivo médico, y no debe usarse para decisiones de dosificación de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (Timestral-28M), fine-tuneado |
| Parametros totales | 28 millones (heredados de Timestral-28M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 72 horas de historial CGM; horizonte de predicción de 2 horas a resolución de 5 minutos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales); no disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Timestral-28M`, un modelo fundacional de series temporales de 28 millones de parámetros. Sobre esa base, GlucoseDAO realizó un fine-tuning en tres conjuntos de datos: MetaboNet, AI-READI y la parte del cohorte iLet excluida de evaluación (denominada R.52e). Posteriormente, en la etapa R.81, se entrenó al modelo para responder a comidas anunciadas: en una cuarta parte de las ventanas de entrenamiento se regeneraba la predicción añadiendo una comida, y la diferencia debía seguir restricciones fisiológicas (sin cambio antes de la comida, sin caída posterior y un ascenso mínimo equivalente a una décima parte del ascenso fisiológico de referencia entre 30 y 120 minutos).

La entrada del grafo ONNX es el historial de 72 horas junto con un bloque de dos horas de carbohidratos anunciados, y la salida es la predicción mediana de glucosa en mg/dL. El modo de imputación de huecos desde ambos lados que ejecuta el pipeline completo no está incluido en este grafo. La conversión ONNX se verificó frente al modelo PyTorch con y sin carbohidratos anunciados y con huecos de sensor en el historial; esas comprobaciones miden la conversión, no la precisión de predicción.

## Capacidades

- Predicción de glucosa a 2 horas vista, con pasos de 5 minutos, a partir de 72 horas de historial CGM.
- Integración de múltiples señales de entrada: lecturas de glucosa continua, insulina basal, bolos de insulina y carbohidratos.
- Respuesta "what-if" a comidas anunciadas: una comida de 60 g eleva la predicción a dos horas en aproximadamente 53 mg/dL, y una comida anunciada con una hora de antelación no altera la predicción antes de ese momento.
- Procesamiento de huecos de sensor en el historial (verificado en la conversión ONNX).
- Ejecución en dispositivo móvil gracias al formato ONNX y al tamaño reducido (28 M de parámetros).
- No dispone de entrada para dosis de insulina planificadas; esa pregunta la responde el modelo KronLSTM (R.80) del mismo ecosistema.
- Un bolo ya registrado en el origen del pronóstico mueve la predicción menos de lo que indica la fisiología.

## Casos de uso

- Investigación en páncreas artificial y sistemas de lazo cerrado: el modelo puede integrarse en simulaciones de control glucémico para evaluar cómo responde la predicción ante comidas anunciadas antes de administrar insulina, gracias a su ventana de 72 horas de historial y su horizonte de 2 horas.
- Aplicaciones móviles de apoyo a la diabetes tipo 1: al ejecutarse en ONNX con 28 M de parámetros, cabe en un teléfono y puede ofrecer pronósticos de glucosa a 2 horas actualizados cada 5 minutos a partir de los datos del CGM y los registros de insulina y carbohidratos.
- Análisis retrospectivo de cohortes clínicas: con los conjuntos MetaboNet, AI-READI e iLet, el modelo permite estudiar el efecto de comidas anunciadas sobre la trayectoria glucémica y comparar escenarios "what-if" en datos históricos.
- Evaluación de estrategias de anuncio de comidas: permite cuantificar cuánto cambia el pronóstico según el momento en que se anuncia la comida (por ejemplo, una hora antes no altera la predicción previa), útil para diseñar interfaces de registro de carbohidratos.
- Investigación sobre modelos fundacionales de series temporales: sirve como caso de estudio de fine-tuning de Timestral-28M para una tarea fisiológica con restricciones de consistencia, con métricas MARD publicadas (18,20 % sin carbohidratos anunciados y 18,56 % con ellos).
- Validación de pipelines de conversión ONNX en el dominio sanitario: el bundle incluye comprobaciones de equivalencia frente a PyTorch con y sin carbohidratos anunciados y con huecos de sensor, útil como referencia para desplegar modelos de series temporales en dispositivos con recursos limitados.
- Simulación de escenarios educativos para pacientes: el modelo puede mostrar cómo una comida de 60 g anunciada eleva la predicción en torno a 53 mg/dL a dos horas, siempre como herramienta de investigación y nunca para decidir dosis.

## Benchmarks y rendimiento

Evaluación sobre los 3.173 orígenes de pronóstico del conjunto de evaluación iLet corregido:

| Metrica | Sin carbohidratos anunciados | Con carbohidratos anunciados |
|---|---|---|
| MARD (30-120 min), R.81 (este modelo) | 18,20 % | 18,56 % |
| MARD (30-120 min), R.52e (modelo padre) | 18,22 % | 18,06 % |
| Efecto de una comida anunciada de 60 g en la predicción a 2 h | — | Aproximadamente +53 mg/dL |

El modelo padre R.52e ignoraba una comida anunciada de 60 g (elevaba la predicción a dos horas en 1 mg/dL). El acuerdo de desarrollo aceptaba ceder hasta 1 punto de MARD a cambio de un modelo que respondiera correctamente a las comidas anunciadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 28 M de parámetros y un repositorio ONNX de 0,1 GB, el modelo es apto para ejecución en CPU y dispositivos móviles.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer es sobrada y el despliegue previsto es en teléfono mediante ONNX Runtime.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 28 M de parámetros.
- Opciones de despliegue: ONNX Runtime (formato publicado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WHAT_IF_FORECAST-Timestral_28M-R.81-2h (este modelo) | 28 M | 72 h de historial; predicción a 2 h cada 5 min | MARD 18,20 % sin carbohidratos anunciados; 18,56 % con ellos | No disponible | ONNX en Hugging Face |
| Timestral-28M (modelo base) | 28 M | Modelo fundacional de series temporales | No disponible | No disponible | Hugging Face (mistralai/Timestral-28M) |
| R.52e (modelo padre de GlucoseDAO) | No disponible | Predicción a 2 h | MARD 18,22 % sin carbohidratos anunciados; 18,06 % con ellos | No disponible | No disponible |
| KronLSTM R.80 (GlucoseDAO) | No disponible | Responde a dosis de insulina planificadas | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de investigación: no es un dispositivo médico y no debe usarse para decidir dosis de insulina.
- No tiene entrada para dosis de insulina planificadas; esa pregunta corresponde al modelo KronLSTM (R.80).
- Un bolo ya registrado en el origen del pronóstico mueve la predicción menos de lo que indica la fisiología.
- El grafo ONNX no incluye el modo de imputación de huecos desde ambos lados que sí ejecuta el pipeline completo.
- Las comprobaciones de conversión ONNX miden la equivalencia con PyTorch, no la precisión de predicción.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- El modelo se ha evaluado en un conjunto concreto (iLet corregido, 3.173 orígenes); no hay datos publicados de generalización a otras poblaciones o dispositivos CGM.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al tratarse de un modelo numérico de series temporales, el riesgo relevante es de predicción inexacta ante distribuciones de datos distintas de las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/WHAT_IF_FORECAST-Timestral_28M-R.81-2h-announced_meals-physio_consistency
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Documentación de entradas e inferencia: `ONNX.md` (incluido en el repositorio del modelo)
