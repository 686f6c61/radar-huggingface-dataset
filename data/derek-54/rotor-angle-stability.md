# Derek-54/rotor-angle-stability

## Resumen

`Derek-54/rotor-angle-stability` es un modelo de clasificación tabular publicado en Hugging Face que predice la estabilidad transitoria del ángulo del rotor en un sistema electrico tras un fallo. El autor, Derek-54, lo ha entrenado con `HistGradientBoostingClassifier` de scikit-learn 1.6.1 a partir de simulaciones del sistema de prueba IEEE New England de 39 nudos generadas por Sarajcev et al. (CC BY 4.0, Zenodo).

El modelo recibe 354 medidas de generadores y nudos y devuelve una etiqueta binaria: 0 para sistema estable y 1 para sistema inestable. Sobre un conjunto de prueba de 611 casos (120 inestables) alcanza un recall de 0.992, una precision de 0.930 y un F1 de 0.960 para la clase inestable, lo que lo hace interesante como ejemplo reproducible de clasificación tabular aplicada a estabilidad de sistemas de potencia.

Es relevante ahora por su valor didactico y como referencia de pipeline `sklearn` en Hugging Face para datos tabulares de ingenieria electrica, aunque el propio autor advierte de que solo se ha entrenado con simulaciones de un unico sistema de prueba y no debe usarse en una red electrica real. El repositorio ocupa 0.0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de histogramas (scikit-learn 1.6.1, `HistGradientBoostingClassifier`) |
| Parametros totales | No disponible (modelo de arboles, no redes neuronales; no se publica el numero de nodos ni de arboles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: entrada tabular fija de 354 caracteristicas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefacto serializado de scikit-learn; el repositorio no detalla el fichero) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de gradient boosting sobre histogramas implementado en scikit-learn 1.6.1 (`HistGradientBoostingClassifier`). La entrada son 354 medidas de generadores y nudos obtenidas de simulaciones del sistema IEEE New England de 39 nudos. No se publican hiperparametros, numero de arboles, profundidad maxima, tasa de aprendizaje ni proceso de validacion.

Los datos proceden de simulaciones de Sarajcev et al. distribuidas en Zenodo bajo licencia CC BY 4.0 (DOI 10.5281/zenodo.7350829). El conjunto de prueba consta de 611 casos, de los cuales 120 son inestables. No se menciona RLHF, DPO ni ninguna tecnica de ajuste adicional, algo coherente con un modelo tabular de arboles. Tampoco se describe ninguna innovacion tecnica destacable más alla del uso del boosting de histogramas de scikit-learn.

## Capacidades

- Clasificacion binaria tabular: predice estabilidad (0) o inestabilidad (1) transitoria del angulo del rotor tras un fallo.
- Procesamiento de vectores de 354 caracteristicas de generadores y nudos.
- Integracion directa con pipelines de scikit-learn (`predict`, `predict_proba` si el autor lo expone).
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es multilingue: no maneja lenguaje natural.

## Casos de uso

- Docencia en sistemas electricos: usar el modelo para ilustrar un flujo completo de clasificacion supervisada con datos de simulacion IEEE de 39 nudos, comparando metricas de precision y recall en la clase inestable.
- Prototipado de evaluacion de estabilidad transitoria: integrar el clasificador en un notebook que reciba las 354 medidas de un caso simulado y devuelva una prediccion binaria como filtro preliminar.
- Reproduccion de experimentos: partir del repositorio y del dataset de Zenodo (DOI 10.5281/zenodo.7350829) para reentrenar y comparar con otros clasificadores tabulares como random forest o regresion logistica.
- Baseline en investigacion sobre estabilidad de angulo del rotor: usar las metricas publicadas (recall 0.992, precision 0.930, F1 0.960) como referencia al evaluar modelos más complejos sobre el mismo conjunto de prueba de 611 casos.
- Analisis de sensibilidad de caracteristicas: al tratarse de un modelo de arboles, permite estudiar que medidas de generadores y nudos contribuyen más a la prediccion de inestabilidad, siempre dentro del sistema IEEE de 39 nudos.
- Pruebas de integracion de modelos `sklearn` en Hugging Face: sirve como ejemplo minimo de publicacion de un clasificador tabular con `library_name: sklearn` y pipeline `tabular-classification` para validar flujos internos de despliegue.

## Benchmarks y rendimiento

El autor publica unicamente metricas de la clase inestable sobre el conjunto de prueba de 611 casos (120 inestables):

| Metrica (clase inestable) | Valor |
|---|---|
| Recall | 0.992 |
| Precision | 0.930 |
| F1 | 0.960 |
| Tamano del conjunto de prueba | 611 casos (120 inestables) |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible. Tampoco se reportan metricas para la clase estable ni exactitud global.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de arboles de scikit-learn se ejecuta en CPU y no requiere GPU, aunque el consumo de memoria depende del numero de arboles, que no se publica.
- GPU recomendadas: no aplica; el modelo no usa aceleracion por GPU.
- Cabe en cualquier equipo convencional con CPU; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: carga directa con scikit-learn en Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. El autor no publica un `joblib` o `pickle` concreto en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. No se dispone de datos de otros clasificadores tabulares de estabilidad de angulo del rotor publicados en Hugging Face para contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo solo se ha entrenado con simulaciones de un unico sistema de prueba (IEEE New England de 39 nudos) y no debe usarse en una red electrica real.
- La generalizacion a otros sistemas, topologias o niveles de tension no esta validada.
- No se declara licencia, lo que impide determinar las condiciones de uso comercial y de redistribucion.
- El repositorio no incluye informacion sobre sesgos, calibracion de probabilidades ni comportamiento ante datos fuera de distribucion.
- Las metricas publicadas se refieren solo a la clase inestable; no se informa de exactitud global, especificidad ni matriz de confusion completa en texto (solo una imagen `confusion_matrix.png`).
- Riesgo de alucinacion no aplica al tratarse de un clasificador tabular, pero si existe riesgo de falsos positivos y falsos negativos en la prediccion de inestabilidad, con impacto potencial en decisiones de operacion si se usara fuera del ambito de simulacion.
- No se documentan los hiperparametros ni la version exacta del modelo serializado mas alla de scikit-learn 1.6.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Derek-54/rotor-angle-stability
- Dataset de simulaciones (Sarajcev et al., CC BY 4.0): https://doi.org/10.5281/zenodo.7350829
