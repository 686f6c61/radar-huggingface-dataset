# kammakamma/KammaBolide

## Resumen

KammaBolide (identificador `KAMMA-MET-01`) es un modelo de clasificación tabular desarrollado por kammakamma que procesa trayectorias de meteoros ya calculadas y predice tres aspectos simultáneos: la magnitud del pico de brillo, si el evento es o no un bólido (magnitud -3 o más brillante) y el tipo según la clasificación de Ceplecha-McCrosky. Se trata de una red neuronal multicabeza de tan solo 7.973 parámetros con 51 entradas y 11 salidas, implementada únicamente con NumPy, entrenada sobre 29.357 meteoros de la red Global Meteor Network en Baviera y alrededores.

Su interés para la comunidad astronómica radica en que demuestra que un modelo minúsculo, sin GPU y sin dependencias de aprendizaje profundo pesadas, alcanza un AUC de 0,995 en detección de bólidos y un 98,6 % de acierto en tipificación. La versión 1.1 corrige el problema de la versión 1.0, que fallaba al recibir coordenadas fuera de Europa central (AUC de 0,54 a 0,69): ahora sustituye las localizaciones extranjeras por el centro de la región de entrenamiento. Como reconoce el propio autor, el problema de detección de bólidos es relativamente sencillo porque la masa de entrada ya se deriva de la medición de luz, por lo que el modelo funciona mejor como herramienta de tipificación que como sistema de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multicabeza (perceptrón multicapa, capas 72-40-24, 11 salidas) |
| Parametros totales | 7.973 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificación tabular sobre vectores de 51 características) |
| Tipos de cuantizacion | No disponible (pesos en precisión numérica estándar, sin cuantización publicada) |
| Idiomas soportados | No aplica (entrada tabular); la documentación está en inglés |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | Formato propio cargable por `kamma_models.load`, sin ficheros pickle; requiere `numpy` y `huggingface_hub` |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa con capas de 72, 40 y 24 neuronas y 11 salidas, lo que da un total de 7.973 parámetros. Las 51 características de entrada incluyen datos de trayectoria (`lat_beg`, `lon_beg`, `h_beg`, `lat_end`, `lon_end`, `h_end`, `peak_h`, `azim`, `elev`), parámetros orbitales y cinemáticos (`vinit`, `vavg`, `vgeo`, `a_au`, `e`, `q_au`, `tisserand`, `i_deg`, `ra_geo`, `dec_geo`, `sol_lon`), metadatos (`utc`, `shower` con código IAU, `n_stat`, `qc`, `duration`, `mass_kg`) y derivados como `h_end`, `vinit`, `dauer`, `log_masse` y `log_rest_g`. Los valores faltantes se sustituyen por la mediana del conjunto de entrenamiento.

El entrenamiento se realizó con 29.357 meteoros registrados por la Global Meteor Network en Baviera y alrededores entre octubre de 2019 y noviembre de 2026. El conjunto de prueba principal son los 3.443 meteoros desde el 1 de septiembre de 2026, que nunca se usaron para entrenar. Existe además una segunda prueba con 24.395 meteoros desde septiembre de 2026, en su mayoría fuera de Baviera, que valida la generalización tras el ajuste de localización de la versión 1.1. No se documentan datos sobre procesos de RLHF, DPO ni composición detallada del dataset más allá del registro GMN (Vida et al., 2020, 2021).

## Capacidades

- Predicción de la magnitud del pico de brillo con un error medio de 0,185 mag en el test principal y 0,20 mag en la prueba fuera de Baviera.
- Clasificación binaria de bólido (magnitud -3 o más brillante): AUC 0,995, precisión media 0,895 y F1 0,80.
- Clasificación del tipo Ceplecha-McCrosky con un 98,6 % de acierto.
- Inferencia sobre CPU sin GPU y sin ficheros pickle, con solo dos dependencias (`numpy`, `huggingface_hub`).
- Manejo de valores faltantes en las 51 características mediante imputación con la mediana de entrenamiento.
- Modo `location="keep"` para conservar el comportamiento de la versión 1.0 al recibir coordenadas extranjeras.
- No incluye generación de texto, visión, tool calling, agentes ni capacidades multilingües: es un clasificador tabular especializado.

## Casos de uso

- Triaje automático de eventos de la Global Meteor Network: el modelo puede puntuar cada trayectoria entrante en busca de bólidos con un AUC de 0,995, reduciendo la revisión manual a las detecciones más dudosas.
- Tipificación rápida de meteoros: con un 98,6 % de acierto en la clasificación Ceplecha-McCrosky, permite etiquetar nuevas observaciones antes de que un astrónomo las analice en detalle.
- Estimación preliminar de brillo para calendarios de observación: la predicción de magnitud con un error de 0,185 mag sirve para priorizar eventos destacados en informes de campaña.
- Validación de catálogos históricos: se puede aplicar sobre conjuntos de trayectorias ya calculados para marcar bólidos candidatos y contrastar con las etiquetas existentes.
- Integración en cápsulas de proceso ligeras (contenedores sin GPU): al requerir solo NumPy, el modelo se puede empaquetar junto a un pipeline de lectura de datos GMN y ejecutarse en entornos con recursos muy limitados.
- Educación y demostración de aprendizaje automático: por su tamaño (menos de 8.000 parámetros) y la mitad de transparencia de la model card, sirve para ilustrar en talleres cómo una red pequeña sobre datos astronómicos reales se compara con una regresión lineal o un árbol boosting.
- Investigación comparativa de métodos sencillos: el autor documenta que un árbol boosting mejora el error de magnitud (0,165 mag), por lo que el modelo puede actuar como línea base en estudios sobre clasificación de meteoros.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Magnitud pico (test Baviera, 3.443 meteoros) | Error medio | 0,185 mag |
| Magnitud pico (test fuera de Baviera, 24.395 meteoros) | Error medio | 0,20 mag |
| Bólido (test Baviera) | AUC | 0,995 |
| Bólido (test Baviera) | Precisión media | 0,895 |
| Bólido (test Baviera) | F1 | 0,80 |
| Bólido (test fuera de Baviera) | AUC | 0,997 |
| Bólido (test fuera de Baviera) | Precisión media | 0,89 |
| Tipo Ceplecha-McCrosky | Exactitud | 98,6 % |
| Comparación: regresión lineal sobre magnitud | Error medio | 0,192 mag |
| Comparación: árbol boosting sobre magnitud | Error medio | 0,165 mag |
| Comparación: regresión logística para bólidos | Precisión media | 0,92 |
| Comparación: ordenar por la salida de magnitud del propio modelo | Precisión media | 0,93 |
| Comparación: ordenar por la salida de bólido del propio modelo | Precisión media | 0,89 |

## Requisitos de hardware

- VRAM: no aplica ni requiere GPU; el modelo son 7.973 parámetros, por lo que ocupa una fracción de megabyte en memoria.
- GPU recomendadas: ninguna; el autor indica explícitamente que se ejecuta en CPU.
- Cabe en cualquier hardware, incluida una Raspberry Pi o un contenedor mínimo, siempre que haya Python con NumPy.
- Opciones de despliegue: carga directa mediante `huggingface_hub.snapshot_download` y `kamma_models.load`, o bien reimplementación del grafo usando únicamente NumPy. No hay ficheros GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de una red de 51 entradas y 7.973 parámetros, la inferencia por vector debería estar en el orden de microsegundos a milisegundos en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de la misma categoría (clasificadores tabulares orientados a meteoros) en la información disponible. El autor sí compara contra métodos sencillos de aprendizaje automático sobre el mismo dataset:

| Modelo / metodo | Error de magnitud (mag) | Precision media para bolidos | Notas |
|---|---|---|---|
| KammaBolide (KAMMA-MET-01) | 0,185 | 0,89 (su salida) / 0,92 si se ordena por magnitud | Red neuronal multicabeza |
| Regresion lineal | 0,192 | No disponible | Metodo de referencia sencillo |
| Arboles boosting | 0,165 | No disponible | Mejor que la red en magnitud |
| Regresion logistica | No disponible | 0,92 | Buena para bolidos |

## Limitaciones y advertencias

- Entrenado únicamente en Europa central (Baviera y alrededores); la versión 1.0 fallaba fuera de esa región (AUC 0,54-0,69). La 1.1 corrige el problema sustituyendo coordenadas extranjeras por el centro de la región de entrenamiento, pero los pesos no cambiaron, por lo que la extrapolación geográfica sigue siendo una suposición.
- Un método simple compite con el modelo: la regresión lineal logra 0,192 mag frente a 0,186 del modelo (aunque el autor cita 0,185 en el test), y los árboles boosting lo superan en magnitud (0,165 mag). La regresión logística obtiene una precisión media de 0,92 para bólidos, superior al 0,89 de la salida directa del modelo.
- La masa de entrada ya proviene de la medición de luz, por lo que detectar bólidos es una tarea fácil en este dataset y no una predicción de brillo real.
- Las características `h_end`, `vinit`, `dauer`, `log_masse` y `log_rest_g` repiten información de las entradas y se mantienen solo por completitud.
- `log_rest_g` y `meteorit` siguen una regla física aproximada (al menos 1 g residual y altura final de 45 km o menos), no piedras recuperadas; el test contiene un único caso positivo y el autor advierte explícitamente de no usar `meteorit` para afirmar una caída.
- `typ` se calcula a partir de entradas que la red puede ver, lo que puede inflar la métrica de tipificación.
- Licencia CC BY 4.0 para pesos y textos, MIT para el código; el uso comercial está permitido con atribución, que debe incluir el crédito indicado por el autor.
- El modelo fue desarrollado con ayuda de IA (Claude), lo que conviene tener en cuenta en revisiones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kammakamma/KammaBolide
- Repositorio GitHub (modelos, tests y lista de exclusiones): https://github.com/KammaKamma/kamma-models
- Datos de la Global Meteor Network: https://globalmeteornetwork.org/data/
- Referencias de datos indicadas por el autor: Vida et al. (2020, 2021)
