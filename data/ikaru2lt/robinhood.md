# Ikaru2lt/RobinHood

## Resumen

RobinHood es un framework hibrido de codigo abierto publicado por el usuario Ikaru2lt en Hugging Face, orientado al analisis de series temporales multi-activo y a la generacion de informes financieros automatizados sin alucinaciones. No se trata de un unico modelo de pesos, sino de un pipeline que combina una arquitectura de aprendizaje profundo (TCN + LSTM + Attention) para la prediccion de series temporales con una capa de atribucion matematica de caracteristicas basada en Captum Integrated Gradients. El objetivo declarado es sustituir la aritmetica poco fiable de los LLM autoregresivos por atribuciones deterministas calculadas en local.

La propuesta tecnica invierte el flujo habitual: en lugar de pedir a un LLM que interprete tablas numericas y arriesgarse a que invente tendencias, el framework calcula primero las predicciones y sus atribuciones de forma determinista en el dispositivo, y solo despues envia esos pesos numericos anonimizados a un LLM open source alojado en Hugging Face para que redacte el informe en lenguaje natural. Los datos crudos nunca salen de la maquina del usuario, lo que constituye su principal argumento de privacidad.

El modelo se publico en octubre de 2026 y, a fecha de la informacion disponible, acumula 15 descargas y 1 like. La model card reporta un MAE de 2,2757 y un MSE de 15,6271 sobre el split de test (20%), metricas no verificadas por un tercero. Es relevante ahora como ejemplo de patron hibrido local-nube para analitica financiera con trazabilidad matematica, aunque su madurez y adopcion son todavia muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: TCN + LSTM + Attention, con capa de atribucion Captum Integrated Gradients |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona ventanas de contexto N y horizontes de prediccion K configurables, sin valores concretos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio se distribuye como codigo Python, no como checkpoint de pesos) |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes secuenciales: una red convolucional temporal (TCN) que extrae patrones locales en la serie, una LSTM que modela dependencias de largo plazo y un mecanismo de atencion que pondera los estados relevantes para el horizonte de prediccion. Sobre ese predictor se aplica Captum Integrated Gradients para obtener atribuciones de caracteristicas deterministas, que actuan como capa de explicabilidad matematica. El entrenamiento se ejecuta en local sobre datos del usuario; la model card indica que las metricas se calcularon en Google Colab durante el bucle de evaluacion sobre el 20% de test.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable dado que el componente de lenguaje no se entrena aqui sino que se invoca via API. La innovacion destacable es el diseno de privacidad: el computo pesado y las atribuciones corren en el dispositivo y solo los pesos numericos finales, anonimizados, se envian a LLM open source de Hugging Face para la sintesis textual. El repositorio incluye un dataset de ejemplo (`gld_price_data.csv`) para pruebas inmediatas.

## Capacidades

- Prediccion de series temporales financieras multi-activo con horizontes configurables.
- Atribucion de caracteristicas determinista mediante Integrated Gradients, orientada a explicar cada prediccion.
- Generacion de informes financieros en lenguaje natural a partir de pesos numericos, delegando la redaccion en LLM externos via Hugging Face Serverless Inference.
- Ejecucion 100% local del entrenamiento y de la inferencia del predictor de series.
- Integracion con Captum y PyTorch como stack de explicabilidad.
- Procesamiento exclusivo de ficheros CSV con una unica columna de fecha y columnas numericas continuas.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento extendido.

## Casos de uso

- Analisis de precios de un unico activo: dado un CSV historico de un activo, el framework entrena el predictor TCN-LSTM-Attention y genera un informe con atribuciones por caracteristica, adecuado para research cuantitativo interno.
- Generacion de informes explicables para compliance: las atribuciones deterministas permiten justificar cada prediccion ante auditorias, evitando el riesgo de metricas inventadas por un LLM.
- Prototipado rapido de estrategias de forecasting: el dataset de ejemplo incluido y el flujo `pip install -r requirements.txt` + `python3 main.py` permiten validar la pipeline en minutos.
- Analitica con requisitos de privacidad: al ejecutarse el computo en local y enviarse solo pesos anonimizados, encaja en entornos donde los datos crudos no pueden salir de la infraestructura.
- Docencia y formacion en explicabilidad: sirve como ejemplo practico de Integrated Gradients aplicado a series temporales con sintesis textual posterior.
- Investigacion sobre reduccion de alucinaciones: permite comparar informes generados a partir de atribuciones deterministas frente a los producidos por LLM que leen tablas directamente.
- Monitorizacion de series univariantes o multi-columna de una sola entidad: util para seguimiento de indicadores financieros internos sin mezclar tickers.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (20%), no verificados por terceros:

| Metrica | Valor | Descripcion |
|---|---|---|
| MAE (Mean Absolute Error) | 2,2757 | Distancia vertical absoluta media entre prediccion y realidad |
| MSE (Mean Squared Error) | 15,6271 | Error cuadratico medio, penaliza con fuerza los errores grandes |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de forecasting (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de la TCN-LSTM y del horizonte configurado, no documentado.
- GPU recomendadas: no especificadas; el autor menciona Google Colab para la evaluacion, lo que sugiere que el entrenamiento cabe en GPUs de gama media tipo T4.
- Cabe en GPU consumer: probablemente si, dado el uso de Colab, aunque no hay cifras oficiales.
- Opciones de despliegue: ejecucion local via Python (`python3 main.py`), con dependencias en `requirements.txt`; la sintesis textual requiere conexion a Hugging Face Serverless Inference y la variable `HUGGINGFACE_API_KEY`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| RobinHood | Hibrido TCN+LSTM+Attention con atribucion Captum | no disponible | no disponible | AGPL-3.0 | Forecasting financiero con informes explicables |
| TimeGPT (Nixtla) | Transformer de series temporales | no disponible | no disponible | Comercial/API | Forecasting zero-shot |
| Chronos (Amazon) | Transformer de series temporales | hasta 710M (variantes) | no disponible | Apache-2.0 | Forecasting zero-shot sobre series |
| PatchTST | Transformer basado en parches | ~1M-45M segun variante | no disponible | Apache-2.0 | Forecasting supervisado |

La comparativa es orientativa: RobinHood no es un modelo de pesos publicados sino un framework, y no se dispone de datos que permitan una comparacion numerica directa con estas alternativas.

## Limitaciones y advertencias

- Solo procesa ficheros CSV con una unica columna de fecha y columnas numericas continuas; cualquier columna de ticker o mezcla de empresas detiene la ejecucion.
- Restringido a una sola entidad por ejecucion: no soporta analisis multi-empresa en el mismo pipeline.
- Idiomas: solo ingles documentado, tanto en la interfaz como en los informes generados.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir liberar el codigo derivado.
- Riesgo de alucinacion residual en la capa de sintesis textual, ya que el LLM que redacta el informe es externo y no esta bajo control del framework.
- Metricas no verificadas por terceros y calculadas por el autor en Colab; la fiabilidad fuera del dataset de ejemplo no esta demostrada.
- Dependencia de la API de Hugging Face para la generacion de texto, lo que introduce latencia, coste y un punto de fallo externo.
- Adopcion muy baja (15 descargas, 1 like) y documentacion escasa: sin detalles sobre tamano del modelo, hiperparametros ni reproducibilidad.
- No apto como asesoramiento financiero: las predicciones son experimentales y no constituyen recomendacion de inversion.

## Enlaces

- Hugging Face: https://huggingface.co/Ikaru2lt/RobinHood
- Repositorio GitHub (referenciado en la model card): https://github.com/ikaruz050309/RobinHood
- Captum (libreria de atribucion): https://captum.ai/
- Hugging Face Serverless Inference: https://huggingface.co/docs/api-inference
