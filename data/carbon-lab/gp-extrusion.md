# carbon-lab/gp-extrusion

## Resumen

`gp-extrusion` es un modelo de proceso gaussiano (Gaussian process, GP) desarrollado por carbon-lab para el diseño experimental activo de un proceso de extrusión. No es un modelo de lenguaje: es un modelo de regresión bayesiana que mapea tres ajustes de proceso (CD.T., RPM y B.T.) a 12 salidas estructurales medidas mediante SAXS (radio de nanopartículas, dimensión fractal, orden nemático) y un indicador de corte, cada una en tres posiciones del extruido (Mid, Side, Top). El modelo incorpora incertidumbre calibrada y propone los siguientes ajustes donde conoce menos, con el objetivo de comprender el espacio de parámetros en lugar de maximizar una propiedad concreta.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de nicho (80 descargas, 0 likes), no de un modelo fundacional. Su interés reside en la metodología: combina BoTorch, un GP por salida con kernel RBF y lengthscales ARD, y una regla de adquisición voraz por lotes que pondera cada candidato por su probabilidad de extrusión exitosa. En un benchmark simulado, tras 24 ejecuciones exitosas adicionales, el GP alcanza un error de 0,16 σ frente a 0,25 σ del muestreo aleatorio y 0,30 σ del barrido un-factor-a-la-vez, con solo 10,6 extrusiones fallidas de media frente a 279 si se ignora el riesgo de fallo.

El modelo está pensado para integrarse en un bucle experimental real: predecir, extruir, añadir filas, reajustar y volver a proponer. Su utilidad práctica está limitada por el hecho de que la verdad de referencia del benchmark es un marcador de posición y la mitad de los datos de entrenamiento son sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proceso gaussiano por salida (12 GPs independientes), kernel RBF con lengthscales ARD, ruido fijo 1e-6, salidas z-scoreadas |
| Parametros totales | No disponible (modelo no paramétrico; los hiperparámetros se ajustan por verosimilitud marginal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 3 dimensiones) |
| Tipos de cuantizacion | No disponible (no aplica a GP) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`model.pt`), librería pytorch |

## Arquitectura y entrenamiento

El modelo implementa 12 procesos gaussianos independientes, uno por cada salida (cuatro medidas estructurales en tres posiciones). Las entradas (CD.T., RPM, B.T.) se escalan al cubo unitario usando los límites de `config.json`; las salidas se estandarizan (z-score). Cada GP usa un kernel RBF con lengthscales ARD (una por dimensión de entrada), lo que permite distinta sensibilidad a cada ajuste de proceso, y un ruido fijo de 1e-6. El checkpoint distribuido está ajustado a los 8 ajustes del dataset `carbon-lab/extrusion-saxs`.

La innovación principal no está en el modelo sino en el bucle de adquisición. La varianza posterior no depende de los valores medidos, de modo que un lote de q ajustes puede elegirse de forma exacta sin ejecutar nada intermedio: se toma el ajuste no medido de la rejilla con mayor varianza posterior media, se condiciona sobre él y se repite. Además, cada candidato se pondera por su probabilidad de extrusión exitosa, que es 0 para CD.T. ≥ 60 y B.T. ≤ 140 y crece linealmente hasta 1 en CD.T. = 40 y B.T. = 150. No se reporta entrenamiento con RLHF ni DPO (no aplica). El benchmark de evaluación usa 8 ajustes iniciales (4 reales, 4 sintéticos) y 6 rondas de 4 ejecuciones, reajustando el mismo GP tras cada ronda.

## Capacidades

- Predicción de 12 salidas estructurales con incertidumbre calibrada a partir de tres ajustes de proceso (CD.T., RPM, B.T.).
- Cuantificación de incertidumbre en unidades de varianza previa: 0 significa totalmente conocido, 1 significa nada conocido.
- Selección activa del siguiente experimento mediante máxima varianza posterior (regla de adquisición voraz por lotes).
- Ponderación por probabilidad de éxito: evita proponer ajustes en las zonas de riesgo de fallo (bordes del espacio).
- Propuesta de lotes de q ajustes sin necesidad de ejecuciones intermedias.
- Reajuste incremental del GP al añadir nuevas mediciones al dataset.
- Exploración interactiva en navegador mediante el Space asociado (ajuste de kernel y priors, mezcla de reglas de siguiente ejecución, comparación de estrategias).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Optimización del diseño experimental en extrusión: dado un conjunto pequeño de extrusiones realizadas, el modelo propone los siguientes ajustes que maximizan la información ganada sobre el espacio CD.T. × RPM × B.T., reduciendo el número de experimentos necesarios frente a un barrido sistemático.
- Planificación de campañas con presupuesto limitado: con 24 ejecuciones exitosas adicionales, el GP reduce el error global a 0,16 σ, lo que permite decidir cuántas extrusiones merece la pena financiar para alcanzar un umbral de conocimiento dado.
- Evitación de experimentos fallidos: la ponderación por probabilidad de extrusión reduce las extrusiones desperdiciadas de 279 a 10,6 de media en el benchmark, lo que se traduce en ahorro de material y tiempo de máquina.
- Caracterización de superficies de respuesta: el modelo permite reconstruir el mapa completo de las 12 salidas (radio SAXS, dimensión fractal, orden nemático, corte) en las tres posiciones del extruido, útil para identificar regiones de comportamiento estructural diferenciado.
- Docencia y formación en diseño bayesiano de experimentos: el playground interactivo permite comparar visualmente estrategias (un-factor-a-la-vez, aleatoria, GP guiado) y entender el valor de la incertidumbre en la planificación experimental.
- Integración en pipelines de laboratorio automatizado: el comando `python -m gp_extrusion.propose -q 4` puede ejecutarse tras cada ronda de extrusión para generar el siguiente lote de ajustes, encajando en un bucle cerrado de experimentación autónoma.
- Validación de metodología de adquisición: sirve como referencia para evaluar reglas de adquisición alternativas (máxima varianza frente a varianza ponderada por éxito) en problemas con restricciones de factibilidad.

## Benchmarks y rendimiento

Resultados del benchmark simulado (mediana sobre 10 semillas; error RMSE sobre la rejilla, ponderado por probabilidad de extrusión, en desviaciones estándar de la verdad de referencia; menor es mejor):

| Ejecuciones exitosas añadidas | Un factor a la vez | Aleatorio | GP guiado | GP ignorando riesgo de fallo |
|---|---|---|---|---|
| 0 | 0,73 | 0,73 | 0,73 | 0,73 |
| 4 | 0,65 | 0,63 | 0,49 | 0,49 |
| 8 | 0,59 | 0,46 | 0,35 | 0,34 |
| 12 | 0,53 | 0,38 | 0,29 | 0,25 |
| 16 | 0,50 | 0,26 | 0,24 | 0,22 |
| 20 | 0,36 | 0,26 | 0,18 | 0,19 |
| 24 | 0,30 | 0,25 | 0,16 | 0,16 |

Extrusiones fallidas mientras se añaden 24 ejecuciones exitosas (media sobre semillas):

| Estrategia | Fallos |
|---|---|
| Un factor a la vez | 0,0 |
| Aleatorio | 13,7 |
| GP guiado | 10,6 |
| GP ignorando riesgo de fallo | 279,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. El checkpoint es un GP con 8 puntos de entrenamiento y 12 salidas; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090 o incluso una GPU integrada es suficiente. Para lotes grandes o reajustes frecuentes, cualquier GPU con soporte CUDA acelera el álgebra lineal.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1060 en adelante); también funciona en CPU.
- Opciones de despliegue: ejecución directa con PyTorch y BoTorch (`python -m gp_extrusion.propose`), o carga del checkpoint con `GPModel.load("model.pt")` desde Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (12 GPs con 8 puntos y kernel RBF), la predicción es del orden de milisegundos en CPU y el coste dominante es el reajuste tras cada ronda.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, el propio benchmark interno compara la estrategia GP guiada con dos alternativas de muestreo (aleatorio y un-factor-a-la-vez) y con una variante del mismo GP sin ponderación por riesgo de fallo, pero no se comparan modelos de terceros.

| Criterio | gp-extrusion | Muestreo aleatorio | Un factor a la vez |
|---|---|---|---|
| Tipo | GP bayesiano con adquisición activa | Estrategia de muestreo | Barrido sistemático |
| Error tras 24 ejecuciones | 0,16 σ | 0,25 σ | 0,30 σ |
| Fallos medios | 10,6 | 13,7 | 0,0 |
| Licencia | No disponible | No aplica | No aplica |

## Limitaciones y advertencias

- La verdad de referencia del benchmark es un marcador de posición: está anclada a la hoja de cálculo en B.T. = 130 y diseñada a mano en el resto. Los resultados muestran la eficiencia de la estrategia, no el comportamiento real del material.
- La mitad de los datos de entrenamiento son sintéticos (RPM = 300). El checkpoint distribuido es para validar el pipeline, no para afirmaciones científicas.
- Con solo 8 ajustes, las lengthscales están apenas identificadas; B.T. no está identificada. Las predicciones en regiones sin datos (por ejemplo, B.T. = 150 °C) son esencialmente extrapolación de la prior.
- La varianza posterior no depende de los valores medidos, lo que simplifica la selección por lotes pero limita la adaptación a información observada durante la campaña.
- La licencia no está especificada, por lo que no puede confirmarse el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- El modelo está especializado en un único proceso de extrusión con rangos de entrada fijos (CD.T. 40-90, RPM 150-500, B.T. 120-150 °C); fuera de esos rangos no hay garantía de validez.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones confiadas en zonas sin cobertura experimental, atenuado por la incertidumbre calibrada que reporta el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carbon-lab/gp-extrusion
- Dataset asociado: https://huggingface.co/datasets/carbon-lab/extrusion-saxs
- Playground interactivo: https://huggingface.co/spaces/carbon-lab/gp-extrusion-explorer
- Repositorio BoTorch (dependencia): https://github.com/pytorch/botorch
