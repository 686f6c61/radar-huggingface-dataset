# Nanite-Labs/nanites-kogumo-atto-tabular-classification

## Resumen

Kogumo atto (clasificación) es un modelo fundacional tabular de escala nano, con 333.450 parámetros (aproximadamente 0,33M), desarrollado por Nanite-Labs. Resuelve el problema de la clasificación multiclase sobre datos tabulares sin entrenamiento por conjunto de datos: un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice las probabilidades de clase de las filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada hacia delante.

Es el contrapunto de clasificación de `nanites-kogumo-atto-tabular` (regresión) y se ha obtenido por destilación desde `nanites-kogumo-nano-tabular-classification` (2,19M parámetros), a su vez reducido del modelo KumoTabular de NVIDIA (arXiv:2611.23001). Su relevancia radica en que demuestra que un modelo de 0,33M parámetros, entrenado únicamente con tablas sintéticas y ejecutable en CPU o en una GPU de portátil, puede igualar o superar en algunos conjuntos de datos a un Random Forest ajustado con AutoGluon, con tiempos de ajuste e inferencia del orden de décimas de segundo por división.

La arquitectura combina un codificador de celdas de dimensión 32 con tres etapas intercaladas (atención de columna inducida y atención de fila), embeddings de celda de Fourier agrupados en grupos de tres columnas y un transformer ICL de 96 de ancho, 3 capas y 4 cabezas. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con 3 etapas intercaladas (atención de columna inducida con 32 inducing, F8, lectura K3) y transformer ICL de 96 de ancho x 3 capas x 4 cabezas; embeddings de celda de Fourier agrupados (grupos de 3 columnas), escalado de atención dependiente de longitud (LogScale) y cabeza clasificadora de dos capas con 10 logits |
| Parametros totales | 333.450 (≈0,33M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto en el protocolo de evaluación; límite de columnas de 32 en preentrenamiento y de 100 columnas por estimador en la receta de inferencia |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2), `model.safetensors` (espejo exacto en float32 con todas las claves y metadatos) y `stage1.pt` (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo es un transformer de aprendizaje en contexto para tablas. Cada fila se codifica mediante embeddings de celda de Fourier agrupados de tres en tres columnas; el codificador aplica tres etapas intercaladas de atención de columna inducida (con 32 vectores inducidos, F8 y lectura K3) y atención de fila, con escalado de atención LogScale dependiente de la longitud. La salida pasa por una cabeza clasificadora de dos capas con 10 logits. Por encima de la cabeza existe un envoltorio ECOC que cubre K > 10 clases en inferencia; no se activa en TabArena, donde todos los conjuntos tienen K <= 10, y se incluye por paridad con el modelo upstream.

El preentrenamiento se realizó por destilación sobre un estudiante fresco (sin inicialización desde el backbone de regresión), con el mismo esquema de dos etapas que su profesor: etapa 1 con 512 filas, 40.000 pasos x 64 tablas y lr 3e-4 con decaimiento coseno; etapa 2 con 256-4096 filas, 10.000 pasos, lr 4e-5 y aumentos de realismo activados. La función de pérdida es entropía cruzada con enmascarado de clases presentes del upstream más 1,0 * KL(profesor || estudiante) sobre las clases presentes, con el profesor `kogumo-nano-cls` (2,19M) congelado. Se usaron los optimizadores Muon y AdamW. El preentrenamiento se hizo únicamente con tablas sintéticas generadas a partir de un prior de modelo causal estructural reducido y adaptado a clasificación (número de clases por tabla K ~ Uniforme{2..10}; 2-32 columnas; aumentos de realismo y valores ausentes en la etapa 2).

## Capacidades

- Clasificación multiclase tabular en contexto (ICL): predice probabilidades de clase para filas sin etiquetar a partir de filas de contexto etiquetadas en una sola pasada, sin ajuste por conjunto de datos.
- Soporte nativo de K <= 10 clases; para K > 10 existe un envoltorio ECOC en inferencia, no evaluado en benchmarks.
- Inferencia con múltiples estimadores (`num_estimators=4` en el ejemplo de uso) para agregar predicciones.
- Manejo de valores ausentes y aumentos de realismo incorporados durante el preentrenamiento (etapa 2).
- Entrada de hasta 4096 filas de contexto y hasta 100 columnas por estimador según la receta de inferencia.
- Capacidad de aprendizaje en contexto con etiquetas arbitrarias: las columnas de salida siguen el orden de las clases en el contexto.
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso; es un modelo exclusivamente tabular.

## Casos de uso

- Clasificación de riesgo en banca y seguros: el modelo puede puntuar solicitudes nuevas usando una muestra etiquetada de contexto de hasta 4096 filas, sin reentrenar, lo que permite desplegar un único artefacto de 0,33M parámetros para múltiples carteras con distinta definición de clases.
- Triaje clínico tabular: para conjuntos como datos de transfusión sanguínea (K=2, ROC AUC ≈0,746 en el piloto), el modelo ofrece un rendimiento cercano a su profesor de 2,19M con un coste de inferencia de 0,01-0,05 s por división, adecuado para entornos con recursos limitados.
- Detección de anomalías y fraude en flujos de eventos: la inferencia en una sola pasada y el escalado LogScale permiten procesar tablas anchas (hasta 100 columnas por estimador) con latencias de milisegundos en GPU de portátil.
- Prototipado rápido en ciencia de datos: al no requerir ajuste por conjunto de datos, un analista puede evaluar un problema de clasificación multiclase (K entre 2 y 10) en décimas de segundo y comparar con una línea base de Random Forest antes de invertir en modelos específicos.
- Clasificación de calidad o defectos en manufactura: con tablas de hasta 4096 filas y 32 columnas, el modelo puede usarse como clasificador embebido en líneas de inspección donde el coste de reentrenamiento periódico es prohibitivo.
- Segmentación de clientes en marketing: el soporte de K variable por contexto (Uniforme{2..10} en entrenamiento) permite reutilizar el mismo modelo para segmentaciones de 2 a 10 grupos sin cambiar los pesos.
- Evaluación comparativa de modelos tabulares: por su tamaño reducido y su licencia Apache-2.0, es útil como línea base reproducible en experimentos de ICL tabular y en estudios de destilación.

## Benchmarks y rendimiento

Piloto de TabArena (3 conjuntos de datos, 30 divisiones cada uno). Protocolo: contexto limitado a 4096 filas, <=100 columnas por estimador, 4 estimadores; RF con valores por defecto de AutoGluon RandomForest y las mismas divisiones. La ejecución completa de 38 conjuntos de TabArena está pendiente.

| Conjunto | Metrica | kogumo-atto-cls | kogumo-nano-cls (profesor) | RF (defaults) |
|---|---|---:|---:|---:|
| anneal (K=5) | log loss | **0,0283 ± 0,0130** | 0,0307 ± 0,0160 | 0,0461 ± 0,0095 |
| MIC (K=8) | log loss | 0,4543 ± 0,0170 | **0,4390 ± 0,0183** | 0,5121 ± 0,0321 |
| blood-transfusion (K=2) | ROC AUC | ≈0,746 (1−AUC 0,2545) | **≈0,751** (0,2490) | ≈0,682 (0,3180) |

Resultados: 89 de 90 divisiones emparejadas frente a RF (anneal 29/30, MIC 30/30, blood 30/30). El profesor, 6,6 veces más grande, mantiene una ligera ventaja en MIC y blood-transfusion (1 de 30 divisiones en cada caso) y empata en anneal. Velocidad en GPU limpia: ajuste de 0,06-0,20 s e inferencia de 0,01-0,05 s por división en los tres conjuntos del piloto (≈10,7 s de ajuste y ≈2,5 s de inferencia totales sobre 90 divisiones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 333.450 parámetros en float32, los pesos ocupan aproximadamente 1,3 MB, por lo que el modelo cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: cualquier GPU con CUDA, incluida una RTX 4090 o una GPU integrada de portátil; el modelo es lo bastante pequeño para ejecutarse en CPU con `torch` sin CUDA (el ejemplo de uso selecciona `cuda` si está disponible y `cpu` en caso contrario).
- Cabe en GPU de consumo: sí, sin restricciones relevantes de memoria.
- Opciones de despliegue: la librería `kogumo` (`NanoKumoTabular.from_pretrained`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI al tratarse de un modelo tabular y no de lenguaje.
- Latencia y throughput: ajuste de 0,06-0,20 s e inferencia de 0,01-0,05 s por división en los tres conjuntos del piloto, medidos en una GPU de portátil sin recursos compartidos; no se publican medidas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limites | Rendimiento en el piloto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kogumo-atto-cls (este) | 333.450 (≈0,33M) | 4096 filas de contexto; 32 columnas en preentrenamiento, 100 en inferencia; K <= 10 nativo | anneal: 0,0283; MIC: 0,4543; blood AUC: ≈0,746 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| kogumo-nano-cls (profesor) | 2,19M | Mismos límites de entrada que el estudiante | anneal: 0,0307; MIC: 0,4390; blood AUC: ≈0,751 | no disponible | Hugging Face (Nanite-Labs) |
| Random Forest (AutoGluon, defaults) | No aplica (modelo de árboles por conjunto) | Sin límite de contexto; requiere ajuste por conjunto | anneal: 0,0461; MIC: 0,5121; blood AUC: ≈0,682 | No aplica | AutoGluon |
| KumoTabular de NVIDIA (upstream) | No disponible | No disponible | No disponible | OpenMDW-1.1 | No redistribuido en este repositorio |

## Limitaciones y advertencias

- Solo clasificación: soporte nativo para K <= 10 clases; el envoltorio ECOC para K > 10 no está evaluado en benchmarks. Para regresión debe usarse el repositorio hermano `nanites-kogumo-atto-tabular`.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y 32 columnas, con K <= 10; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales están fuera de alcance.
- Evaluado únicamente en el piloto de 3 conjuntos de TabArena; los resultados completos de los 38 conjuntos están pendientes.
- Un solo semilla de preentrenamiento, lo que limita la estimación de la varianza entre ejecuciones.
- Las cifras de velocidad son medidas de reloj de pared en una GPU de portátil individual, no en un entorno de producción dedicado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las predicciones sobre distribuciones alejadas del prior sintético de entrenamiento pueden ser poco fiables.
- Licencia Apache-2.0 para código y pesos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen y el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos. No hay restricciones comerciales adicionales conocidas para el uso de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular-classification
- Modelo hermano de regresión: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular
- Modelo profesor: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular-classification
- Repositorio de código: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
