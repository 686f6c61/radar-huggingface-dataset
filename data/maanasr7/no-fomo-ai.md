# MaanasR7/no-fomo-ai

## Resumen

No-FOMO AI es un clasificador tabular basado en Random Forest, publicado por MaanasR7 en Hugging Face, que estima la fase actual del ciclo de vida de una tendencia en redes sociales (Emerging, Trending, Peaking o Declining) a partir de metricas de interaccion. Lo desarrolla un autor individual, MaanasR7, y el modelo alimenta una web de demostracion en Vercel.

El problema que aborda es la deteccion temprana de tendencias: en lugar de perseguir tendencias ya consolidadas, clasifica su estadio actual para ayudar a decidir cuando conviene actuar. Tecnicamente no es un modelo de lenguaje, sino un pipeline de scikit-learn (Random Forest serializado en joblib) con extraccion de caracteristicas en `features.py`. No dispone de contexto en tokens ni de parametros neuronales publicados.

Su relevancia actual es limitada pero ilustrativa: muestra un caso de clasificacion tabular ligero, con datos reales de YouTube y datos sinteticos de Instagram y Reddit, y con un aviso explicito del autor de que no predice viralidad futura. La evaluacion reportada esta dominada por etiquetas heuristicas derivadas de una regla de crecimiento, lo que conviene tener muy presente al interpretar sus resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) |
| Parametros totales | no disponible (no es un modelo neuronal; no se publish tamano del bosque) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion joblib) |
| Idiomas soportados | no disponible (las entradas son variables numericas y categoricas de plataforma) |
| Licencia | MIT |
| Formato de pesos | joblib (`combined_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Random Forest de scikit-learn para clasificacion tabular multiclase. Las variables de entrada son la plataforma (Instagram, YouTube, Reddit), la interaccion actual y previa, el porcentaje de crecimiento, las menciones y el periodo de observacion; el codigo de ingenieria de caracteristicas reside en `features.py`. No hay red neuronal, atencion ni mecanismo de contexto: la inferencia se hace con `predict_proba` sobre un `DataFrame` transformado.

El entrenamiento combina dos fuentes. Por un lado, 1.000 ejemplos sinteticos generados con Adaption Labs para Instagram, YouTube y Reddit, de los que se usaron 799 para entrenar. Por otro, datos reales del dataset de Kaggle "YouTube Trending Video Dataset" (CC0): 211.921 observaciones dia a dia de 47.000 videos, de las que se emplearon 20.000 filas. Las etiquetas de los datos reales no las asignaron personas, sino una regla de crecimiento: Emerging si el crecimiento dia a dia g >= 30% y g >= crecimiento previo; Trending si g >= 10%; Peaking si 3% <= g < 10%; Declining si g < 3%. Dado que las visualizaciones de YouTube solo aumentan, "Declining" indica desaceleracion del crecimiento, no caida de visualizaciones. No se reporta uso de RLHF, DPO ni tecnicas de refinamiento por preferencias.

## Capacidades

- Clasificacion de la fase actual de una tendencia en cuatro clases: Emerging, Trending, Peaking y Declining.
- Entrada tabular con plataforma, interaccion actual y previa, crecimiento porcentual, menciones y periodo de observacion.
- Salida de probabilidades por clase mediante `predict_proba`.
- Soporte para tres plataformas declaradas: Instagram, YouTube y Reddit (aunque solo YouTube tiene datos reales).
- No predice viralidad futura ni realiza pronostico temporal; el propio autor lo advierte.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.
- Existe un adaptador LoRA de un modelo de lenguaje, publicado como modelo separado (`MaanasR7/no-fomo-ai-qwen-lora`), fuera del alcance de esta ficha.

## Casos de uso

- Monitorizacion de tendencias en marketing: alimentar el modelo con metricas de interaccion cada pocas horas para clasificar si un tema esta emergiendo o ya ha pasado su pico, y priorizar acciones creativas.
- Panel de analitica social interna: integrar el clasificador en un pipeline que procesa exportaciones de YouTube o Reddit y etiqueta cada tema con su estadio actual.
- Filtrado de contenidos para equipos de community management: descartar temas en fase Peaking o Declining y centrar recursos en los clasificados como Emerging, reduciendo el trabajo manual de triaje.
- Prototipado educativo de machine learning tabular: servir como ejemplo reproducible de extremo a extremo (ingenieria de caracteristicas, entrenamiento con datos sinteticos y reales, serializacion joblib, despliegue en Vercel).
- Demo interactiva en web: la aplicacion publica en Vercel expone la inferencia del modelo, util como muestra de producto o prueba de concepto para clientes.
- Analisis retrospectivo de tendencias de YouTube: aplicar la regla de crecimiento y el clasificador sobre videos historicos para estudiar que patrones de interaccion precedieron a fases de crecimiento alto.
- Servicio de bajo coste en produccion ligera: al ser un modelo de scikit-learn sin GPU, puede desplegarse en contenedores pequenos o funciones serverless para consultas puntuales.

## Benchmarks y rendimiento

Resultados publicados por el autor en datos de validacion (macro F1):

| Conjunto de prueba | Macro F1 |
|---|---|
| YouTube real, 5.000 filas de videos no vistos en entrenamiento | 0.96 |
| Sintetico, 200 filas | 0.68 |
| Modelo entrenado solo con sintetico sobre las mismas filas reales | 0.47 |

El autor advierte que el 0,96 es alto porque las etiquetas reales provienen de una regla de crecimiento y el modelo aprende esa regla; no mide precision de pronostico en el mundo real. En datos sinteticos, la clase Emerging es la mas debil. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular de scikit-learn sin inferencia en GPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en cualquier CPU y en entornos consumer, incluso en Raspberry Pi o funciones serverless, siempre que el tamano del bosque y la version de scikit-learn sean compatibles.
- Despliegue: carga directa con `joblib.load` y `predict_proba` en Python; la demo publica se sirve desde Vercel. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica dependen del numero de arboles y de las filas por lote.
- Requisito operativo importante: usar la misma version de scikit-learn que aparece en `requirements.txt` para poder deserializar el archivo joblib.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| No-FOMO AI | Random Forest tabular | no disponible | no aplica | Macro F1 0.96 en YouTube real (etiquetas por regla), 0.68 en sintetico | MIT | Hugging Face, joblib |
| Modelos de regresion logistica o XGBoost para clasificacion de tendencias | Tabular clasico | no disponible | no aplica | no disponible | variable | diversas |
| Adaptadores LoRA sobre modelos de lenguaje para analisis de tendencias | LLM ajustado | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face (modelo separado del autor) |

No se dispone de alternativas equivalentes con datos publicados comparables en la informacion proporcionada; los modelos comparables orientados a deteccion de tendencias en tabulares no tienen cifras verificables en esta ficha.

## Limitaciones y advertencias

- Los datos reales son exclusivamente de YouTube y ademas corresponden a videos que ya estaban en la lista de tendencias, lo que introduce sesgo de seleccion.
- Instagram y Reddit solo cuentan con datos sinteticos, que reflejan las suposiciones del generador y no el comportamiento real de esas plataformas.
- Las etiquetas no son verdad de referencia humana: se derivan de una regla heuristica de crecimiento porcentual.
- La metrica de 0,96 en YouTube real mide la capacidad de reproducir esa regla, no la precision de pronostico de tendencias reales.
- El modelo clasifica la fase actual; no predice la viralidad futura. Usarlo para anticipar tendencias seria un error de interpretacion.
- En YouTube las visualizaciones no decrecen, por lo que "Declining" significa desaceleracion del crecimiento y no caida del volumen.
- La clase Emerging es la de peor rendimiento en datos sinteticos (F1 global 0,68).
- Sensibilidad a la version de scikit-learn al cargar el archivo joblib; un desajuste puede romper la deserializacion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- No tiene capacidades de lenguaje, vision ni agentes; cualquier tarea fuera de la clasificacion tabular descrita no esta soportada.
- El repositorio figura con 0 GB de tamano reportado y 0 descargas en el momento de la consulta; conviene verificar la integridad y disponibilidad de los artefactos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaanasR7/no-fomo-ai
- Demo en vivo: https://no-fomo-trend-ai.vercel.app
- Codigo en GitHub: https://github.com/maanasruchandani/no-fomo-ai
- Dataset y cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/datasets/maanasruchandani77/n0-fomo-ai-social-trend-lifecycle
- Adaptador LoRA separado: https://huggingface.co/MaanasR7/no-fomo-ai-qwen-lora
