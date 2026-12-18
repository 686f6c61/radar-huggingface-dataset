# itsalissonsilva/JPX-GraphRank

## Resumen

JPX-GraphRank es un modelo de ranking de acciones desarrollado por el usuario itsalissonsilva para la competicion de Kaggle JPX Tokyo Stock Exchange Prediction. Su objetivo es ordenar las acciones del universo primario dentro de cada jornada bursatil y medir el diferencial de retorno diario entre los grupos mejor y peor clasificados. El autor lo publica como resultado negativo: el modelo basado en grafo no supero de forma consistente a los controles lineales y de LightGBM en las dos ventanas cronologicas evaluadas.

El repositorio incluye checkpoints del grafo, del modelo local y del grafo aleatorizado, junto con modelos de referencia ridge, LightGBM y lineal, codigo de entrenamiento y resumenes de evaluacion a nivel de cartera diaria. No se trata de un modelo de lenguaje: es un artefacto de investigacion de series temporales financieras, con evaluacion walk-forward y purgas de cinco sesiones entre particiones.

Su relevancia actual es metodologica: documenta de forma reproducible un caso en el que un enfoque de aprendizaje sobre grafos no aporta ventaja frente a lineas base mas simples en prediccion de retornos bursatiles, incluyendo hashes de origen, auditoria de metricas y estimaciones de incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo sobre grafo con variantes de grafo, local y grafo aleatorizado; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | competition-research-terms (licencia "other") |
| Formato de pesos | no disponible (el repositorio incluye checkpoints en `walk_forward_pilot/`) |

## Arquitectura y entrenamiento

El modelo se plantea como un sistema de scoring sobre grafos aplicado a series temporales financieras del mercado japones. El autor menciona tres variantes guardadas: grafo, local y grafo aleatorizado, esta ultima como control. No se especifica en la informacion disponible el tipo concreto de capa de grafo, el numero de capas, la dimensionalidad de los nodos ni la funcion de perdida empleada.

El entrenamiento sigue un esquema walk-forward con dos particiones cronologicas. La primera entrena hasta 2019, valida en 2020 y evalua en 2021; la segunda entrena hasta 2020, valida en 2021 y evalua en 2022. Las particiones estan separadas por purgas de cinco sesiones y las caracteristicas se construyen a partir de precios primarios y secundarios disponibles en el momento de la prediccion. El autor incluye un informe de evaluacion con hashes de origen y resultados por particion, y una auditoria de metricas con las puntuaciones corregidas de retorno diario. No se indica el numero de tokens, el volumen de datos de entrenamiento ni si hubo tecnicas de regularizacion o ajuste fino adicionales.

## Capacidades

- Scoring de acciones: asigna puntuaciones que ordenan las acciones del universo primario dentro de cada jornada bursatil.
- Evaluacion de cartera: permite medir el diferencial de retorno diario entre los grupos mejor y peor clasificados.
- Comparacion con lineas base: incluye modelos ridge, LightGBM y lineal para contraste.
- Control experimental: incorpora una variante de grafo aleatorizado para aislar el efecto de la estructura de grafo.
- Reproducibilidad: el repositorio contiene codigo de entrenamiento, checkpoints y resumenes de evaluacion.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigacion sobre aprendizaje en grafos para finanzas: el modelo sirve como referencia reproducible para estudiar si la estructura de grafo aporta senal en el ranking de acciones, gracias a la evaluacion walk-forward con purgas.
- Analisis de resultados negativos: util para documentar y auditar por que un enfoque de grafo no supera a lineas base tabulares en un problema concreto, con hashes y auditoria de metricas incluidos.
- Validacion de pipelines de evaluacion financiera: el esquema de particiones cronologicas con purga de cinco sesiones puede reutilizarse como plantilla para evaluar otros modelos de ranking bursatil.
- Comparacion de lineas base: los modelos ridge, LightGBM y lineal incluidos permiten contrastar rapidamente nuevos enfoques contra referencias conocidas.
- Reproduccion de notebooks de competicion: la referencia lineal reproduce un componente del notebook ganador de J-Quants, lo que facilita validar entornos y datos.
- Estudio de incertidumbre en predicciones financieras: las estimaciones de incertidumbre guardadas permiten analizar la variabilidad de las puntuaciones en los dos anos de test.
- Docencia y formacion: como ejemplo practico de diseno experimental con resultados negativos y controles aleatorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo de grafo no supero de forma consistente a los controles lineales y de LightGBM en las dos particiones cronologicas, pero no se proporcionan cifras concretas de retorno, correlacion ni metricas de ranking en la informacion disponible. El repositorio incluye `walk_forward_pilot/evaluation.json` y `walk_forward_audit/metric_audit.json` con los resultados detallados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y no se especifica el tamano de los checkpoints.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JPX-GraphRank | Scoring de acciones sobre grafo | no disponible | no disponible | No supera a lineas base lineales y LightGBM en dos particiones | competition-research-terms | Hugging Face |
| Referencia lineal (incluida en el repo) | Modelo lineal | no disponible | no disponible | Reproduce un componente del notebook ganador de J-Quants | competition-research-terms | Incluida en el repositorio |
| Referencia LightGBM (incluida en el repo) | Gradient boosting | no disponible | no disponible | Control tabular del estudio | competition-research-terms | Incluida en el repositorio |
| Referencia ridge (incluida en el repo) | Regresion regularizada | no disponible | no disponible | Control lineal del estudio | competition-research-terms | Incluida en el repositorio |

No se dispone de datos de otros modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado: el modelo de grafo no supero de forma consistente a los controles lineales y LightGBM, por lo que no debe asumirse una ventaja de rendimiento.
- Sesgo de evaluacion: los dos anos de test (2021 y 2022) ya han sido inspeccionados, lo que limita su valor como evaluacion ciega.
- Restricciones de licencia: la licencia competition-research-terms remite a las reglas de la competicion de Kaggle; el uso comercial no esta permitido sin revisar dichas reglas.
- Dependencia de datos externos: los precios de entrada no se incluyen en el repositorio y deben obtenerse siguiendo las reglas de la competicion.
- Ambito limitado: el modelo solo produce puntuaciones de ranking de acciones; no es un modelo generativo ni multilingue.
- Riesgo de sobreajuste financiero: como en cualquier modelo de prediccion de retornos, el rendimiento fuera de muestra puede degradarse por cambios de regimen de mercado.
- Documentacion incompleta: no se detallan la arquitectura interna, los hiperparametros ni las metricas numericas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/itsalissonsilva/JPX-GraphRank
- Reglas de la competicion JPX Tokyo Stock Exchange Prediction: https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction/rules
- Notebook ganador de J-Quants: https://github.com/J-Quants/JPXTokyoStockExchangePrediction/tree/7f88951692364be603be5cd042ff42b8a64697f8
- Informe de evaluacion: `walk_forward_pilot/evaluation.json` (en el repositorio)
- Auditoria de metricas: `walk_forward_audit/metric_audit.json` (en el repositorio)
