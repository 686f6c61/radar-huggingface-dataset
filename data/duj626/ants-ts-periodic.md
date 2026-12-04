# duj626/ants-ts-periodic

## Resumen

Ants TS Periodic es una colección de configuraciones de forecasting periódico publicada por el usuario duj626 bajo el paraguas del proyecto de investigación Ants. No es una red neuronal preentrenada única, sino un conjunto de 144 checkpoints específicos por tarea (tres configuraciones de 48 checkpoints cada una) que incluyen preprocesado guardado e inferencia offline implementada en NumPy puro. El modelo aborda el problema de la predicción de series temporales con estacionalidad, evaluando el compromiso entre error de predicción, tamaño del estado ajustado y tiempo de ajuste/puntuación medido.

Cada configuración (Ants-TS-0001, Ants-TS-0002, Ants-TS-0003) se corresponde con una rol representativo distinto: precisión, compacto y equilibrado. Los checkpoints cubren cuatro conjuntos de desarrollo (ETTh1, ETTm1, Weather, Exchange), cuatro horizontes (96, 192, 336 y 720 pasos) y tres particiones cronológicas. La configuración de precisión registra un MSE relativo de 0,805901 frente al pronóstico seasonal-naive específico de cada conjunto, agregado geométricamente con peso equitativo por familia de origen.

La relevancia de esta publicación es metodológica y de reproducibilidad: preserva artefactos de una búsqueda de desarrollo (rama E44c) con trazabilidad completa mediante `registry.jsonl` y hashes inmutables. No se realizó entrenamiento nuevo, reajuste ni evaluación sobre test para crear esta release, y los manifiestos conservan la marca `release_ready: false`. Es, por tanto, material de investigación descargable, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Forecasters periódicos con preprocesado guardado; inferencia en NumPy; no es una red transformer única |
| Parametros totales | No disponible (el autor indica que "stored numbers" no equivale a recuento de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de atención; cada checkpoint define su propio lookback por tarea |
| Tipos de cuantizacion | No disponible; el autor aclara que la opción `quant` de la especificación fuente no implica un formato int4 empaquetado |
| Idiomas soportados | en (la tarea es numérica; el etiquetado de idioma es administrativo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy); preprocesado guardado junto al estado ajustado |

## Arquitectura y entrenamiento

La familia Ants TS Periodic corresponde a la rama E44c de forecasting periódico dentro del sistema de investigación Ants. No se trata de un transformer ni de un modelo de lenguaje: son forecasters periódicos ajustados por tarea, con preprocesado archivado y una implementación de inferencia offline en NumPy que permite generar predicciones sin descargar los conjuntos de entrenamiento originales. Cada checkpoint almacena su estado ajustado y su normalización por canal, de modo que la inferencia requiere ventanas finitas en bruto con un canal por fila y un mapeo explícito de canales a la identidad de normalización guardada.

El entrenamiento se realizó en el marco de una comparación de búsqueda de desarrollo, no de una certificación sobre benchmark retenido. Cada ejecución seleccionada dispuso de un presupuesto de búsqueda de 7.200 segundos de CPU de evaluación. La selección de las tres configuraciones publicadas es una curaduría post-hoc: la representante de precisión tiene el menor error de desarrollo registrado entre los 24 endpoints congelados revisados; la compacta minimiza el máximo de valores físicamente almacenados entre los 14 endpoints totalmente recuperables; y la equilibrada tiene el menor error entre los endpoints completos cuyo tiempo de etapa registrado es de 30 segundos o menos. El autor advierte explícitamente que el umbral de 30 segundos no fue una hipótesis preregistrada. La decisión original del estudio se mantiene en `no_portfolio_adoption`: publicar un candidato individual fuerte no demuestra que la búsqueda de portafolio de Ants supere a Optuna o a la búsqueda aleatoria.

## Capacidades

- Forecasting de series temporales con estacionalidad periódica sobre los conjuntos ETTh1, ETTm1, Weather y Exchange.
- Predicción multi-horizonte: 96, 192, 336 y 720 pasos por checkpoint.
- Validación por particiones cronológicas: tres folds por tarea.
- Inferencia offline en NumPy sin dependencia de frameworks de deep learning.
- Preprocesado archivado que permite pronosticar ventanas compatibles sin descargar los datasets de entrenamiento.
- Mapeo explícito de canales de entrada a la identidad de normalización guardada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo multilingüe ni de propósito general: cada checkpoint está especializado en un dataset, horizonte y fold concretos.

## Casos de uso

- Estudio del compromiso error-tamaño-tiempo en forecasting: las tres configuraciones permiten comparar directamente el MSE relativo (0,805901, 0,817862 y 0,808320) frente al coste de estado almacenado y el tiempo de etapa registrado (61,93 s, 30,68 s y 27,72 s).
- Reproducción de resultados de investigación: `registry.jsonl` y los hashes de artefactos permiten reconstruir qué ejecución produjo cada checkpoint y verificar la procedencia.
- Baseline de referencia para nuevos métodos de forecasting periódico: el MSE relativo frente a seasonal-naive por dataset y horizonte sirve como punto de comparación controlado.
- Prototipado rápido de pipelines de predicción sin GPU: la inferencia en NumPy puro permite desplegar en entornos con solo CPU y sin stack de deep learning.
- Docencia y experimentación con preprocesado archivado: el ejemplo sintético de la model card permite validar la interfaz de entrada y salida antes de usar datos reales.
- Auditoría de decisiones de curaduría post-hoc: `SELECTION.json` documenta los 24 endpoints revisados, incluidos diez con preservación parcial de checkpoints, útil para estudiar sesgos de selección en búsquedas de hiperparámetros.
- Evaluación de transferencia (con cautela): el autor advierte que pasar series reales no relacionadas por estos pesos no establece rendimiento de transferencia, por lo que solo es adecuado como sonda experimental, no como validación.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de desarrollo internas, no resultados sobre benchmarks estándar de la comunidad.

| Configuracion | Rol | MSE relativo de desarrollo | Valores almacenados por tarea | Tiempo de etapa registrado |
|---|---|---:|---:|---:|
| Ants-TS-0001 | Precisión | 0,805901 | 40–237 | 61,93 s |
| Ants-TS-0002 | Compacto | 0,817862 | 30–162 | 30,68 s |
| Ants-TS-0003 | Equilibrado | 0,808320 | 40–237 | 27,72 s |

El MSE relativo se calcula frente al pronóstico seasonal-naive específico de cada dataset, agregado geométricamente con peso equitativo por familia de origen, donde ETT contribuye como una sola familia. El autor subraya que el MSE bruto entre datasets heterogéneos no constituye un ranking útil entre conjuntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y el autor indica que no se realizó ninguna evaluación sobre test, confirmación o sellado para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia es en NumPy sobre CPU, sin requisito de GPU documentado.
- GPU recomendadas: no disponible; el diseño no requiere GPU.
- Cabe en GPU consumer: sí, en la práctica cualquier equipo puede ejecutarlo al ser NumPy puro, aunque el requisito real es CPU y memoria del sistema.
- Opciones de despliegue: descarga vía Hugging Face CLI o cliente Python, instalación de `requirements.txt` y uso del módulo `inference` (`list_tasks`, `load_task`) con `model.predict`.
- Latencia y throughput estimados: no disponibles; el autor aclara que el temporizador `fit_s` histórico cubre el ajuste y puntuación de la etapa completa de 48 tareas y no es latencia de inferencia ni coste total de descubrimiento del modelo.
- Presupuesto de búsqueda documentado: 7.200 segundos de CPU de evaluación por ejecución seleccionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de forecasting de series temporales, y el propio autor advierte que la comparación frente a Optuna o búsqueda aleatoria no forma parte de esta release (la decisión del estudio fue `no_portfolio_adoption`). El único punto de referencia interno es el pronóstico seasonal-naive por dataset, usado como denominador del MSE relativo.

## Limitaciones y advertencias

- No es un modelo preentrenado universal: son 144 checkpoints específicos por dataset, horizonte y fold, sin capacidad de generalización demostrada a otras series.
- Los checkpoints conservan `origin: evaluation_checkpoint` y `release_ready: false`; el empaquetado no cambia su calificación científica ni afirma preparación para producción.
- No se realizó entrenamiento nuevo, reajuste, evaluación sobre test/confirmación/sellado ni pruebas de significación para crear esta release.
- Las puntuaciones de selección reutilizan métricas de desarrollo, por lo que no deben describirse como generalización sobre test no visto ni como estado del arte.
- La selección de las tres configuraciones es una curaduría post-hoc; el umbral de 30 segundos no fue una hipótesis preregistrada, lo que introduce un sesgo de selección documentado.
- El MSE relativo se agrega con peso equitativo por familia de origen (ETT cuenta como una sola familia), lo que condiciona la interpretación de las cifras.
- "Stored numbers" cuenta estado ajustado y preprocesado guardados; no es tamaño de fichero, recuento de parámetros entrenables aislado, anchura de bits comprimida ni RAM pico.
- La opción `quant` de la especificación fuente no es una afirmación de formato de despliegue int4 empaquetado.
- Pasar series reales no relacionadas por estos pesos no establece rendimiento de transferencia; la identidad de canal y la distribución de entrenamiento de cada checkpoint son determinantes.
- El MSE bruto entre datasets heterogéneos no es un ranking útil entre conjuntos.
- Licencia Apache 2.0: permite uso comercial, pero la falta de preparación para producción y la ausencia de evaluación sobre test desaconsejan su uso en sistemas reales sin validación propia.
- Idiomas: etiquetado como en, aunque la tarea es numérica; no hay soporte multilingüe relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/ants-ts-periodic
- Repositorio Ants: https://github.com/p-to-q/ants
- Resultados del experimento complementario: https://huggingface.co/datasets/duj626/ants-forecasting-experiment-results
- Ants TS Tiny AR (rama E45e, checkpoints ridge y MLP): https://huggingface.co/duj626/ants-ts-tiny-ar
