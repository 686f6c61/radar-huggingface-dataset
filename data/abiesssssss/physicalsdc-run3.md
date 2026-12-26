# abiesssssss/PhysicalSDC-run3

## Resumen

PhysicalSDC-run3 es un modelo de retrogresión física para lidar atmosférico desarrollado por abiesssssss (Tianchi Xu y coautores), publicado en el repositorio de Hugging Face `abiesssssss/PhysicalSDC-run3`. Estima el coeficiente de retrodispersión no atenuado a partir de una cortina lidar de 355 o 532 nm y está entrenado sobre el conjunto AtmosBench. El modelo se describe en el artículo *The Floor Is Not the Limit: Representing Physics-Aligned Weak LiDAR Returns* (KDD 2027, arXiv:2507.11085).

Se corresponde con una de las tres ejecuciones emparejadas de PhysicalSDC reportadas en la Tabla 1 del artículo, con semilla de entrenamiento 20260718 y época 7 seleccionada sobre validación. Su relevancia radica en que conserva retornos positivos débiles por debajo del umbral nominal de detección mediante un canal de entrada sin parámetros, y utiliza como backbone de recuperación una adaptación de AdaIR entrenada desde cero en AtmosBench.

El repositorio pesa 0,1 GB y contiene pesos en formato PyTorch (`physicalsdc_run3.pt`) bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone de recuperación adaptado de AdaIR, entrenado desde cero) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de rejilla fija de 200 × 200 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no textual) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`physicalsdc_run3.pt`) |
| Entrada | 200 × 200 de retrodispersión total atenuada, orden ascendente, m⁻¹ sr⁻¹ |
| Salida | Coeficiente de retrodispersión en la misma rejilla y unidades |
| Semilla de entrenamiento | 20260718 |
| Epoca seleccionada en validacion | 7 |

## Arquitectura y entrenamiento

El modelo adapta un backbone de recuperación derivado de AdaIR, entrenado desde cero sobre AtmosBench. Su tarea es física: a partir de una cortina lidar de 355 o 532 nm de 200 × 200 píxeles, estima la retrodispersión no atenuada con la misma rejilla y unidades. La innovación principal es un canal de entrada sin parámetros que preserva retornos positivos débiles que caen por debajo del umbral nominal de detección, evitando que el modelo los descarte como ruido.

El conjunto de entrenamiento es AtmosBench (dataset `abiesssssss/AtmosBench`), de perfiles simulados. El split de test completo contiene 3.024 pares procedentes de cuatro eventos de simulación retenidos. El artículo reporta medias y desviaciones estándar muestrales sobre tres semillas emparejadas; cada checkpoint usa su propia época seleccionada sobre validación. No se detalla en la información disponible el número de tokens o muestras de entrenamiento, la composición completa del dataset ni si hubo etapas de ajuste por refuerzo.

## Capacidades

- Estimación de retrodispersión no atenuada a partir de una cortina lidar de 200 × 200, en 355 o 532 nm.
- Preservación de retornos positivos débiles por debajo del umbral nominal mediante el canal de entrada sin parámetros.
- Inferencia sobre rejillas de retrodispersión total atenuada en m⁻¹ sr⁻¹ con salida en la misma rejilla y unidades.
- Ejecución en CPU o GPU mediante el script `evaluate.py` del repositorio AtmosBench.
- Incluye constantes de normalización entrenadas para la inferencia.
- No dispone de capacidades de generación de texto, tool calling, razonamiento conversacional ni multilingüismo.

## Casos de uso

- Recuperación de perfiles atmosféricos en simulaciones: estimar la retrodispersión no atenuada de cortinas lidar simuladas a 355/532 nm para analizar extinción y atenuación en estudios de atmósfera.
- Análisis de retornos débiles: aprovechar el canal de entrada sin parámetros para recuperar señales positivas que caen por debajo del umbral de detección en eventos de baja intensidad.
- Validación de pipelines lidar: usar el conjunto de ocho pares de muestra y el script de evaluación para comprobar la instalación y reproducir el resultado de referencia (log MAE de aproximadamente 0,02300 dex).
- Investigación en teledetección: integrar el modelo como referencia de línea base en trabajos de宣傳 especialización sobre lidar atmosférico, enmarcados en el benchmark AtmosBench.
- Evaluación comparativa: servir como uno de los tres checkpoints emparejados de PhysicalSDC para analizar la variabilidad entre semillas en la tarea de retrogresión física.
- Preparación de datos para modelos posteriores: generar mapas de retrodispersión no atenuada que alimenten etapas de análisis o modelos de recuperación atmosférica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Log MAE en la muestra de ocho pares | Aproximadamente 0,02300 dex |
| Resultados en benchmarks generales (MMLU, HumanEval, GSM8K) | No aplica: modelo numérico, no lingüístico |

No se han publicado resultados de benchmarks adicionales en la información disponible. El artículo reporta la media y la desviación estándar muestral sobre tres semillas emparejadas en la Tabla 1, pero los valores concretos no aparecen en la ficha del repositorio.

## Requisitos de hardware

- El artículo y el flujo de reproducción permiten ejecución en CPU con el modo `--smoke` del script `evaluate.py`.
- El tamaño del repositorio es de 0,1 GB, por lo que el checkpoint cabe en memoria de cualquier GPU consumer y en CPU.
- El número de parámetros no está disponible, de modo que no se puede estimar con precisión el uso de VRAM; por el tamaño del archivo, es inferior a 0,1 GB en disco.
- GPU recomendadas: no disponibles en la información proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: cargando el checkpoint `physicalsdc_run3.pt` con PyTorch; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhysicalSDC-run3 | Modelo de retrogresión lidar | 200 × 200, 355/532 nm | CC BY 4.0 | Hugging Face y repositorio AtmosBench |
| PhysicalSDC (otras ejecuciones emparejadas) | Miembro del mismo trío de semillas | Idéntica a PhysicalSDC-run3 | CC BY 4.0 | Mismo repositorio y código de referencia |
| AdaIR (upstream) | Backbone de recuperación de imágenes | Depende del ajuste | Depende del proyecto original | Repositorio THIRD_PARTY del proyecto |

No disponible información sobre modelos comparables de terceros en la misma tarea a partir de la fuente consultada.

## Limitaciones y advertencias

- Entrenado sobre perfiles simulados: la aplicación sobre datos lidar medidos requiere registro específico por producto y máscaras de validez.
- Diseñado para una tarea numérica concreta (retrogresión de cortina lidar de 200 × 200 a 355/532 nm); no es un modelo de lenguaje ni un modelo multimodal.
- Riesgo de alucinación en el sentido habitual no aplica, pero sí existe el riesgo de extrapolación fuera del dominio de simulación contemplado en AtmosBench.
- Licencia de los pesos: CC BY 4.0, con obligación de atribución a Tianchi Xu y coautores, enlace al artículo e identificación del checkpoint. El código de inferencia y los componentes upstream conservan sus licencias propias.
- No se documentan sesgos específicos ni cobertura multilingüe, dado que el modelo no procesa texto.
- Para producción: verificar la versión del checkpoint (PhysicalSDC v1.1.3) y reproducir el resultado de referencia en la muestra antes de integrarlo en pipelines propios.

## Enlaces

- Hugging Face: https://huggingface.co/abiesssssss/PhysicalSDC-run3
- Artículo: https://arxiv.org/abs/2507.11085
- Código fuente: https://github.com/TianchiXu1/AtmosBench
- Guía de evaluación: https://github.com/TianchiXu1/AtmosBench/blob/main/code/REPRODUCIBILITY.md
- Componentes de terceros: https://github.com/TianchiXu1/AtmosBench/blob/main/code/THIRD_PARTY.md
- Lanzamiento v1.1.3: https://github.com/TianchiXu1/AtmosBench/releases/tag/v1.1.3
- Licencia de datos y pesos: https://github.com/TianchiXu1/AtmosBench/blob/main/atmosbench/LICENSE-DATA.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset AtmosBench: https://huggingface.co/datasets/abiesssssss/AtmosBench
