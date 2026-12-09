# KC-OverdoseModels2025/Seattle-CARE-EBM-2026

## Resumen

Seattle-CARE-EBM-2026 es un modelo de regresion tabular interpretable publicado en Hugging Face por el usuario KC-OverdoseModels2025 bajo el pipeline `tabular-regression`. Se distribuye como artefacto serializado con la libreria `interpret` (Microsoft InterpretML), lo que indica que se trata de un Explainable Boosting Machine (EBM), un modelo de conjunto de arboles potenciados con interacciones de pares cuyo diseno prioriza la interpretabilidad aditiva sobre el rendimiento bruto. El nombre sugiere un caso de uso vinculado a salud publica y prevencion de sobredosis en la region de Seattle (CARE como posible acronimo de un programa de respuesta), aunque la model card no esta disponible en la informacion proporcionada.

El repositorio esta marcado como acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos. El tamano del repo figura como 0.0 GB, lo que es coherente con un modelo tabular de arboles serializado en joblib y no con una red neuronal de gran tamano. No se dispone de informacion sobre el dataset de entrenamiento, las variables de entrada, la variable objetivo ni las metricas de evaluacion.

La relevancia de este artefacto es limitada fuera de su contexto original: no es un modelo de lenguaje ni un modelo generativo, sino un predictor tabular de proposito especifico. Resulta util para investigadores de salud publica que necesiten reproducir o auditar un modelo interpretable de riesgo, pero no es adecuado como componente general de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Explainable Boosting Machine (EBM), conjunto de arboles potenciados con interacciones de pares, via libreria `interpret` |
| Parametros totales | no disponible (modelo tabular; el concepto de parametros no aplica de forma directa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se distribuyen pesos en formatos cuantizables) |
| Idiomas soportados | no disponible (modelo tabular; los idiomas no aplican salvo en etiquetas de variables) |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion Python de la libreria `interpret`) |

## Arquitectura y entrenamiento

La arquitectura es un Explainable Boosting Machine, un modelo de aprendizaje supervisado que combina boosting de arboles poco profundos con una estructura aditiva generalizada (GA2M). Cada caracteristica aporta una funcion de contribucion univariante y, opcionalmente, terminos de interaccion por pares, de modo que la prediccion final es la suma de estas contribuciones mas un sesgo. Esta estructura permite inspeccionar exactamente cuanto aporta cada variable a cada prediccion, lo que lo hace atractivo en dominios regulados o sensibles como la salud publica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de caracteristicas, el numero de interacciones configuradas, la tasa de aprendizaje del boosting ni si se aplico validacion cruzada o calibracion. Tampoco hay constancia de que se hayan usado tecnicas de RLHF, DPO ni similares, algo que no aplica a este tipo de modelo. La unica innovacion tecnica implicita es la propia interpretabilidad nativa del EBM frente a alternativas de caja negra como XGBoost o redes neuronales tabulares.

## Capacidades

- Regresion tabular supervisada: predice una variable objetivo continua a partir de un vector de caracteristicas, segun el pipeline declarado `tabular-regression`.
- Interpretabilidad global y local: permite extraer funciones de contribucion por caracteristica y descomponer predicciones individuales.
- Deteccion de interacciones por pares: el EBM puede modelar relaciones no lineales y efectos conjuntos entre dos variables.
- Inspeccion de forma de las funciones aprendidas: util para validar monotonia, umbrales y rangos de riesgo.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de factores de riesgo en salud publica: el modelo puede descomponer la prediccion de riesgo en contribuciones por variable (edad, historial, acceso a servicios), lo que permite a epidemiologos identificar los factores con mayor peso y disenar intervenciones dirigidas.
- Auditoria de modelos en entornos regulados: al ser un EBM, un comite de revision puede inspeccionar las funciones de contribucion y verificar que no se apoyan en variables protegidas, algo inviable con un gradient boosting convencional.
- Reproduccion de estudios academicos: investigadores pueden cargar el artefacto joblib con la libreria `interpret` y replicar los resultados de un analisis previo sobre datos de Seattle, siempre que dispongan de acceso al repositorio gated.
- Prototipado rapido de puntuacion de riesgo: equipos de salud publica pueden integrar el modelo en un script Python para generar puntuaciones sobre nuevos registros tabulares sin infraestructura de GPU.
- Educacion y formacion: el modelo sirve como ejemplo didactico de ML interpretable en cursos de ciencia de datos aplicada a salud, mostrando la diferencia entre un modelo aditivo inspeccionable y una caja negra.
- Validacion de hipotesis sobre interacciones: el analista puede examinar los terminos de interaccion por pares aprendidos para generar hipotesis sobre combinaciones de factores que elevan el riesgo, que luego se contrastan con estudios epidemiologicos.
- Integracion en pipelines de investigacion: al ser un artefacto joblib, se puede versionar y ejecutar en entornos de CI para comprobar que las predicciones no cambian tras actualizaciones de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU, ya que es un EBM serializado en joblib.
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier equipo consumer: el tamano del repo es 0.0 GB y el artefacto joblib es de pequeno tamano, por lo que se ejecuta en portatiles convencionales.
- Opciones de despliegue: scripts Python con la libreria `interpret` de Microsoft; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; en un EBM tipico la inferencia es del orden de microsegundos a milisegundos por registro en CPU, pero no se ha publicado una medicion concreta para este artefacto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Interpretabilidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seattle-CARE-EBM-2026 | EBM (arboles potenciados) | no disponible | no aplica | Alta (aditiva e inspeccionable) | no disponible | Gated en Hugging Face |
| XGBoost / LightGBM (genericos) | Gradient boosting | no disponible | no aplica | Baja (requiere SHAP o similar) | Apache 2.0 / MIT | Publicos |
| Regresion logistica (baseline) | Modelo lineal | no disponible | no aplica | Alta (coeficientes) | no aplica | Implementacion libre |
| Red neuronal tabular (MLP) | MLP | no disponible | no aplica | Baja | variable | variable |

La comparativa es estructural, ya que no se dispone de datos de rendimiento del modelo. Frente a XGBoost o LightGBM, el EBM sacrifica habitualmente algo de precision a cambio de interpretabilidad nativa; frente a una regresion logistica, captura no linealidades e interacciones sin perder inspeccionabilidad. No se dispone de informacion sobre modelos comparables especificos del mismo dominio (sobredosis en Seattle).

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; sin ese paso no se puede descargar el artefacto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Model card ausente en la informacion proporcionada: se desconocen las variables de entrada, la variable objetivo, el periodo temporal y la poblacion de entrenamiento, lo que impide evaluar su validez externa.
- Riesgo de sesgo: al tratarse de un modelo de salud publica entrenado sobre datos de una region concreta (Seattle), puede no generalizar a otras ciudades o paises y puede reflejar sesgos de notificacion o de acceso a servicios sanitarios.
- Riesgo de alucinacion: no aplica en el sentido de un modelo de lenguaje, pero si existe riesgo de predicciones erroneas fuera del dominio de entrenamiento (extrapolacion tabular).
- Limitacion de idioma: no aplica como modelo de lenguaje; las etiquetas de variables pueden estar solo en ingles.
- Sin garantias de calibracion: no se ha publicado informacion sobre calibracion de probabilidades ni sobre umbrales de decision.
- No apto como componente general de IA: no genera texto, no razona y no soporta herramientas; usarlo fuera de su proposito tabular produciria resultados sin sentido.
- Fecha de creacion futura (2026-12-09) en los metadatos: conviene verificar la autenticidad y el mantenimiento del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/KC-OverdoseModels2025/Seattle-CARE-EBM-2026
- Documentacion de la libreria `interpret` (Microsoft InterpretML): no disponible en la informacion proporcionada
- Paper del EBM (InterpretML): no disponible en la informacion proporcionada
- Repositorio del autor: no disponible en la informacion proporcionada
- Demo o blog asociado: no disponible en la informacion proporcionada
