# leochl/areals-drivaerml

## Resumen

AREALS DrivAerML es un modelo de aprendizaje automático para la predicción del coeficiente de presión superficial medio temporal (CpMeanTrim) sobre carrocerías de automóviles tipo DrivAer. Lo desarrolla Hassana Labs y se distribuye a través de Hugging Face bajo el identificador `leochl/areals-drivaerml`. El modelo parte del prior geométrico AREALS Geometry y se ha ajustado finamente (fine-tuning) sobre las 400 geometrías del split oficial de entrenamiento del dataset DrivAerML, un conjunto de simulaciones CFD de alta fidelidad de variantes paramétricas del DrivAer notchback.

La relevancia del modelo radica en su planteamiento: predice el campo de presión a partir únicamente de la geometría de la carrocería, o bien combinando la geometría con unas pocas mediciones de presión en superficie (sensores). Esto permite estimar cargas de presión —y por tanto resistencia aerodinámica— sin necesidad de ejecutar una simulación CFD completa, lo que resulta útil en fases tempranas de diseño automovilístico.

Se trata de un transformer encoder-decoder con una cabeza de presión, de 3.215.504 parámetros entrenables por semilla. El repositorio contiene tres ajustes independientes (semillas 0, 1 y 2) de la misma receta. El modelo forma parte del método descrito en el artículo "Large Geometry Models Are Priors For Fast Physics Pretraining" (arXiv:2611.02066).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder sobre muestras de superficie, con cabeza de presión lineal sobre las features de query del decoder |
| Parametros totales | 3.215.504 parámetros entrenables por semilla (3.215.856 elementos en el state dict, incluyendo 352 buffers fijos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre conjuntos de muestras de superficie: 16.384 puntos de geometría y 2.048 queries en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de física, no lingüístico) |
| Licencia | CC BY-SA 4.0 (el código es MIT) |
| Formato de pesos | Safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo envuelve el prior geométrico AREALS Geometry: reutiliza su encoder y decoder y añade dos columnas de entrada a la primera capa del encoder (un valor de Cp estandarizado y un flag de presencia por muestra de superficie). Ambas columnas se inicializan a cero, de modo que antes del fine-tuning el modelo es idéntico al prior geométrico. Una cabeza lineal sobre las features de query del decoder predice el Cp estandarizado en cualquier punto de consulta. Las cabezas de distancia y normal del prior, así como sus readouts, no intervienen en la predicción de Cp.

El entrenamiento se realizó sobre el split oficial `full` de DrivAerML (400 coches de entrenamiento, 34 de validación y 50 de test), con 7,3 a 10,2 millones de celdas por coche. La entrada de geometría usa 16.384 celdas muestreadas con reemplazo proporcional al área; las queries son 2.048 celdas por ejemplo. En cada ejemplo, con probabilidad 0,1 no hay sensores; en caso contrario se usan entre 5 y 500 sensores (conteo log-uniforme) muestreados proporcionalmente al área. Se realizaron 8.000 actualizaciones con batch de 8 coches (160 pasadas sobre los 400 coches). La pérdida es error cuadrático, ponderado 1 en celdas de query sin sensor y 0,2 en el resto. La normalización usa media −0,2035 y desviación estándar 0,2544.

## Capacidades

- Predicción del coeficiente de presión superficial medio temporal (CpMeanTrim) sobre carrocerías DrivAer a partir de la geometría sola.
- Predicción condicionada a sensores: incorpora mediciones de Cp en un conjunto arbitrario de puntos de superficie (5 a 500 en entrenamiento) para refinar la predicción.
- Integración de la Cp predicha en fuerzas de presión, como la resistencia de presión (pressure drag).
- Punto de partida para fine-tuning sobre datos de presión de automóviles relacionados.
- Manejo de geometrías representadas como muestras de superficie con puntos, normales unitarias salientes y pesos de área.
- No dispone de entrada para condiciones de flujo: todas las simulaciones de DrivAerML corresponden a una única condición de flujo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Predicción rápida de presión superficial en diseño conceptual: dado el modelo CAD de una variante del DrivAer, el modelo estima el campo de Cp sin ejecutar CFD, acelerando la exploración de formas.
- Cálculo de resistencia de presión: integrando la Cp predicha sobre la superficie se obtiene una estimación de la componente de presión de la resistencia aerodinámica, útil para comparar variantes de carrocería.
- Asimilación de datos con sensores: si se dispone de unas pocas mediciones de presión en superficie (por ejemplo, de un ensayo en túnel de viento o de sensores embarcados), el modelo las incorpora para corregir la predicción basada solo en geometría.
- Optimización de forma asistida por ordenador: el modelo puede actuar como surrogate rápido dentro de bucles de optimización geométrica, sustituyendo simulaciones costosas en las iteraciones intermedias.
- Generación de datasets aumentados: las predicciones pueden emplearse para prefiltrar geometrías candidatas antes de lanzar CFD de alta fidelidad sobre un subconjunto reducido.
- Fine-tuning sobre nuevos datos de presión: al ser un prior geométrico ajustado, sirve como inicialización para adaptar el modelo a otras familias de vehículos o condiciones, reduciendo el coste de entrenamiento.
- Docencia y experimentación en ML para física: su tamaño reducido (3,2 M de parámetros) permite reproducir el pipeline completo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,2 M de parámetros, los pesos en fp32 ocupan aproximadamente 13 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para entrenamiento o fine-tuning, una RTX 4090 o A100 acelera las pasadas, aunque el modelo es pequeño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (el paquete `areal_tokens` 0.6.0 del repositorio de código); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (surrogates de presión superficial sobre geometrías automovilísticas) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo es válido para variantes paramétricas del DrivAer notchback y para la única condición de flujo de DrivAerML; no dispone de entrada para condiciones de flujo.
- No normaliza la orientación: las entradas deben usar los ejes de DrivAerML (metros, flujo a lo largo de +x). El fine-tuning no utilizó rotaciones.
- La predicción se limita a la presión superficial media temporal; no modela otras magnitudes de flujo ni fenómenos transitorios.
- Riesgo de extrapolación fuera de la distribución de formas de DrivAerML; no hay garantías de comportamiento en geometrías muy distintas.
- Licencia CC BY-SA 4.0: impone compartir bajo la misma licencia las obras derivadas; debe revisarse su compatibilidad con uso comercial propietario.
- El repositorio contiene tres semillas independientes; la variabilidad entre ellas no se cuantifica en la información disponible.
- No se documentan sesgos en el sentido lingüístico, pero sí un sesgo de dominio claro hacia la familia DrivAer y una única condición de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leochl/areals-drivaerml
- Modelo base (prior geométrico): https://huggingface.co/leochl/areals-geometry
- Dataset DrivAerML: https://huggingface.co/datasets/neashton/drivaerml
- Artículo del método: https://arxiv.org/abs/2611.02066
- Artículo de DrivAerML: https://arxiv.org/abs/2408.11969
- Repositorio de código: https://github.com/leochlon/areals_model_experiments
- Issues: https://github.com/leochlon/areals_model_experiments/issues
