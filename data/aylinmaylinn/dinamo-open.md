# AylinMaylinn/Dinamo-Open

## Resumen

Dinamo Open es un paquete de modelos tabulares orientados a la evaluacion temprana de riesgo financiero, publicado por AylinMaylinn con licencia Apache 2.0. No es un modelo generativo de lenguaje: el repositorio combina un encoder multilingue (intfloat/multilingual-e5-small, usado como base para el analisis de titulares) con ensamblados de XGBoost entrenados sobre datos financieros estructurados para cuatro tareas de prediccion distintas: estres en el proximo informe trimestral, cambio de tono y frecuencia de titulares, coincidencia de resultados debiles con caidas de precio, y riesgo de caida en pares cripto.

El objetivo practico es separar dos preguntas que suelen confundirse en analisis financiero: por un lado, estimar la probabilidad de deterioro de ingresos o margen operativo a partir de cifras reportadas; por otro, medir cuanto ha cambiado la narrativa publica desde la ultima semana. El paquete se disena para inferencia en CPU sin acceso a internet, e incluye scripts de verificacion, un notebook ejecutado y un protocolo de evaluacion publico.

Es relevante porque oferta un pipeline reproducible y auditable (con datos de referencia, comandos concretos y resultados historicos publicados) para un caso de uso sensible donde la trazabilidad importa tanto como la metrica. El repositorio ocupa 0,5 GB e incluye ejemplos simulados de precios y un ejemplo de 13 trimestres de filings de AAPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete hibrido: ensamblados XGBoost (estandar y estacional) para datos tabulares + encoder Transformer multilingue intfloat/multilingual-e5-small para analisis de titulares |
| Parametros totales | No disponible (no se detalla el numero de arboles ni la dimension total; el encoder base es multilingual-e5-small, de ~118 M de parametros segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el pipeline de titulares acepta hasta 48 titulares de un emisor en 112 dias; no se especifica ventana del encoder) |
| Tipos de cuantizacion | No disponible (pesos safetensors; inferencia en CPU, sin cuantizacion documentada) |
| Idiomas soportados | Multilingue: el ejemplo de titulares combina turco, ingles y aleman; no se publica lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

La componente tabular emplea ensamblados XGBoost en dos variantes, estandar y estacional, entrenados con cifras financieras de SEC company facts junto con las fechas de publicacion de los comunicados. La componente de lenguaje reutiliza el encoder intfloat/multilingual-e5-small, afinado ("finetune") sobre el modelo base, para transformar titulares fechados en medidas de tono (−1 a +1), recuento de noticias distintas y dias con cobertura, comparando periodos "prior" y "week".

El pipeline tiene cuatro predictores expuestos mediante comandos: `stock` (probabilidad de estres en el proximo informe), `chain` (evolucion de la historia en titulares), `raw` (coincidencia de resultados debiles con drawdown a partir de cifras y precios) y `crypto` (riesgo de caida en pares cripto). Se documenta un protocolo de evaluacion propio en `evaluation/PROTOCOL.md` y resultados detallados en CSV. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO (no aplica a modelos tabulares). Tampoco se detallan innovaciones tecnicas como decodificacion especulativa, al no ser un modelo autoregresivo.

## Capacidades

- Prediccion de riesgo financiero tabular: probabilidad de caida de ingresos y de caida de margen operativo de al menos 2 puntos en el siguiente trimestre, con puntuacion combinada.
- Analisis de la narrativa en titulares: calculo de tono en rango −1 a +1, recuento de titulares distintos y dias con cobertura, comparando periodos.
- Deteccion de coincidencia entre resultados debiles y drawdown de precio (requiere al menos 127 cierres).
- Riesgo de caida en pares cripto: probabilidad de drawdown del 5% en 7 dias a partir de al menos 181 cierres diarios.
- Comparacion de varios instrumentos en cartera (`portfolio.py`, salida CSV).
- Soporte multilingue de titulares (ejemplo con turco, ingles y aleman).
- Inferencia en CPU sin internet (notebook verificado en Kaggle con acceso a internet deshabilitado).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento deliberativo (no es un modelo de lenguaje general).

## Casos de uso

- Alerta temprana de estres en informes trimestrales: a partir de cifras comparables de ventas, ingreso operativo y fechas de divulgacion, el modelo estima la probabilidad de caida de ingresos o de margen antes de la publicacion. Apropiado porque separa la evidencia reportada de la senal de titulares.
- Monitorizacion de cambios de narrativa en un emisor: ingiriendo hasta 48 titulares en 112 dias se mide si el tono y la frecuencia han cambiado respecto a la semana anterior, util para equipos de relacion con inversores o research.
- Analisis de riesgo en cartera: ejecutando `portfolio.py portfolio.jsonl --csv` sobre varios instrumentos se comparan probabilidades de drawdown y se ordenan exposiciones para priorizacion interna.
- Investigacion academica reproducible sobre riesgo financiero: el repositorio incluye protocolo de evaluacion, CSV de resultados y notebook ejecutado, lo que permite recomputar metricas y auditar decisiones sobre 19.485 decisiones resueltas.
- Vigilancia de riesgo cripto en entorno de despliegue ligero: con al menos 181 cierres diarios se estima la probabilidad de caida del 5% en 7 dias, ejecutable en CPU donde no hay GPU disponible.
- Analisis sectorial o por emisor con datos mixtos de idiomas: los titulares multilingues permiten consolidar cobertura informativa de emisores que comunican en distintos idiomas sin traducir a mano.
- Como linea base para validar modelos propios: los resultados publicados (exactitud trimestral de 77,43% frente a 71,31% del reenviado del ultimo informe y 77,30% de un gradient boosting separado) sirven como referencia comparativa.

## Benchmarks y rendimiento

Resultados publicados para el predictor de estres en informes trimestrales (19.485 decisiones resueltas; tiempo mediano hasta el siguiente informe: 91 dias):

| Metrica | Dinamo | Gradient boosting separado | Persistencia (ultimo informe) |
|---|---|---|---|
| Exactitud trimestral | 77,43% | 77,30% | 71,31% |
| Verdaderos positivos (trimestres debiles detectados) | 7.079 de 9.088 | No disponible | No disponible |
| Falsas alarmas | 2.388 | No disponible | No disponible |
| Eventos no detectados | 2.009 | No disponible | No disponible |
| Diferencia frente a persistencia | +6,13 puntos porcentuales | No disponible | — |

El intervalo de confianza al 95% para la diferencia entre Dinamo y el gradient boosting separado abarca de −0,12 a +0,38 puntos, por lo que ambos modelos de arboles son practicamente equivalentes. La curva de fiabilidad indica que el modelo tiende a sobreestimar el riesgo en los tramos altos de puntuacion.

Ejemplo de prediccion sobre 13 trimestres de filings de AAPL (corte de informacion fijo, 5 de noviembre de 2026):

| Metrica estimada | Valor |
|---|---|
| Crecimiento de ingresos | +7,34% |
| Cambio de margen operativo | −0,61 puntos porcentuales |
| Probabilidad de caida de ingresos | 10,30% |
| Probabilidad de caida de margen de al menos 2 puntos | 13,99% |
| Probabilidad de cualquiera de los dos sucesos | 19,43% |

Ejemplo simulado en cripto: la probabilidad de drawdown del 5% en 7 dias baja de 26,15% a 24,83% (diferencia de −1,32 puntos porcentuales). El resto de tareas (chain, raw, crypto) no tienen metricas publicadas en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU por diseno: el notebook se ejecuto en Kaggle con acceso a internet deshabilitado.
- Tamano del repositorio: 0,5 GB, lo que incluye pesos, ejemplos y figuras. La huella de memoria en ejecucion no esta documentada.
- GPU recomendadas: no disponibles. No se documenta aceleracion por GPU; el tag `cpu` sugiere despliegue en servidor sin acelerador.
- Compatibilidad con GPU de consumo: no aplica de forma especifica; al ser XGBoost mas un encoder pequeno, cabria en cualquier equipo doméstico, pero no se publican cifras de VRAM ni de RAM.
- Opciones de despliegue: scripts propios (`predict.py`, `portfolio.py`, `verify.py`) sobre Python 3.12 en entorno aislado; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos describen ejecuciones de segundos en CPU, sin cifras formales.
- Dependencias: instalacion mediante `requirements.txt`; descarga de pesos con `huggingface_hub` (`hf download`).

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad | Accesibilidad |
|---|---|---|---|---|---|
| Dinamo Open | Ensemble XGBoost + encoder multilingue | Riesgo financiero tabular, tono de titulares, drawdown | Apache 2.0 | Hugging Face (0,5 GB) | CPU |
| Gradient boosting separado (referencia interna del estudio) | Clasificador tabular | Estres en informes trimestrales | No disponible | No disponible | No disponible |
| Persistencia (baseline) | Regla trivial (ultimo informe) | Prediccion al alza | No aplica | En el propio protocolo | Inmediata |
| Regresion logistica (baseline) | Modelo lineal | Prediccion de deterioro | No disponible | En el propio protocolo | Baja |

No se han identificado en la informacion disponible modelos publicos comparables de la misma categoria (paquetes de riesgo financiero tabular con componente multilingue de titulares). Los unicos puntos de comparacion son las lineas base evaluadas en el propio protocolo y un gradient boosting separado, cuyos hiperparametros y licencia no se detallan.

## Limitaciones y advertencias

- El modelo tiende a sobreestimar el riesgo en los rangos altos de puntuacion, segun la curva de fiabilidad publicada. Las probabilidades no deben usarse como calibracion directa en umbrales altos sin recalibracion.
- Las predicciones dependen de que los datos de entrada fueran publicos en la fecha de decision. Introducir cifras posteriores produce fuga de informacion y estimaciones invalidas.
- Los ejemplos de precios (incluido el de cripto) son simulados; no constituyen una validacion sobre datos de mercado reales en la informacion disponible.
- Requiere volumen minimo de datos: al menos 127 cierres para la tarea `raw`, 181 cierres diarios para `crypto` (182 para comparacion) y hasta 48 titulares en 112 dias para `chain`.
- El conjunto de idiomas del encoder no esta enumerado; el soporte multilingue se demuestra en el ejemplo (turco, ingles, aleman), pero su cobertura completa es no disponible.
- No es un modelo generativo: no produce explicaciones en lenguaje natural ni razonamiento. Quien espere un asistente financiero conversacional no debe interpretar el nombre como tal.
- El paquete ocupa 0,5 GB y no documenta cuantizacion ni requisitos de RAM en ejecucion.
- No se documenta rendimiento fuera de la tarea de informes trimestrales, ni sobre mercados no estadounidenses (los datos de entrenamiento citados son SEC company facts).
- Licencia Apache 2.0: permisiva para uso comercial, pero sin garantias; el autor no ofrece Soporte ni interfaz estable documentada (version 20, nombre de ficheros y protocolo propios).
- Riesgo de alucinacion no aplicable en sentido generativo; el riesgo principal es sobreconfianza en las probabilidades y dependencia de la calidad de los datos de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AylinMaylinn/Dinamo-Open
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Space de demostracion: https://huggingface.co/spaces/AylinMaylinn/Dinamo-Open
- Comparativa de modelos: https://aylinmaylinn-dinamo-open.static.hf.space/Dinamo_Open_20_Karsilastirma.html?lang=en
- Notebook ejecutado: https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/Dinamo_Open_20.ipynb
- Guia de entrada (GUIDE.md): https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/GUIDE.md
- Protocolo de evaluacion: https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/evaluation/PROTOCOL.md
- Resultados detallados: https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/evaluation/filings.csv
- Datos de ejemplo de filings (AAPL): https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/fiscal.json
- Datos de ejemplo de titulares: https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/headlines.json
- Datos de ejemplo de precios (cripto): https://huggingface.co/AylinMaylinn/Dinamo-Open/blob/main/prices.json
- Figuras del repositorio: https://huggingface.co/AylinMaylinn/Dinamo-Open/resolve/main/figures/scenario.png
- API de SEC EDGAR (origen de datos): https://www.sec.gov/search-filings/edgar-application-programming-interfaces
