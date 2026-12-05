# mpapucci/simple-score-large

## Resumen

SIMPLE-large (SImplicity Metric via Preference LEarning) es una metrica aprendida, sin referencia, para evaluar la simplificacion de textos en ingles. Lo desarrolla Michele Papucci y se distribuye bajo licencia MIT. El modelo resuelve un problema concreto: dada una frase original y una posible simplificacion, devuelve una puntuacion de exito (mu, en el rango -1 a 1) y una medida de incertidumbre (sigma), sin necesidad de una simplificacion de referencia. Esto lo hace util para evaluar sistemas de simplificacion automatica en produccion, donde no siempre se dispone de anotaciones humanas.

Tecnicamente es un cross-encoder construido sobre microsoft/deberta-v3-large, con 434 millones de parametros, dos cabezas lineales sobre la representacion del token [CLS] y una longitud maxima de 512 tokens. La salida mu se obtiene con tanh y sigma con softplus, de modo que mu queda acotado en (-1, 1) y sigma siempre es positivo. La relevancia actual radica en que ofrece una alternativa automatica y barata a la evaluacion humana para tareas de simplificacion, con correlaciones razonables y una tasa de acierto muy alta frente a candidatos adversariales.

El modelo se publica en tres tamanos (small, base y large) y se integra con la libreria simple-score, con Hugging Face evaluate y con una interfaz de linea de comandos. Su uso esta orientado a ingles y a dominios predominantemente periodisticos y de Wikipedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (DeBERTa-v3-large) con dos cabezas lineales (mu y sigma) |
| Parametros totales | 434.014.210 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-large |
| Tamano del repositorio | 1,7 GB |
| Pipeline | text-ranking |
| Libreria | simple-score |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que recibe la concatenacion `[CLS] source [SEP] candidate [SEP]` y produce dos salidas a partir de la representacion del token [CLS]: `mu = tanh(W h)` y `sigma = softplus(W' h) + 0.05`. La primera acota la puntuacion de simplificacion en el intervalo (-1, 1); la segunda garantiza una incertidumbre estrictamente positiva con un suelo de 0,05. La longitud maxima de entrada es de 512 tokens.

El entrenamiento combina dos objetivos. Por un lado, una perdida pairwise de Thurstone (Case III), `-log Phi((mu_pos - mu_neg - m) / sqrt(sigma_pos^2 + sigma_neg^2))`, sobre 507.940 pares de preferencia construidos a partir de ASSET, OneStopEnglish, Newsela y SimpEval PAST (original frente a simplificacion, mas frente a menos simplificado, preferido frente a no preferido con margen de valoracion `m`, y simplificacion frente a frase no relacionada). Por otro, una log-verosimilitud gaussiana negativa (peso 0,7) sobre 2.400 valoraciones humanas de SimpEval PAST mas anclas sinteticas (copias = 0, reescrituras degeneradas < 0, texto no relacionado = -1). Se uso AdamW con tasa de aprendizaje 1e-5, batch de 8, 5 epocas sobre un cuarto aleatorio de los pares por epoca, warmup lineal sobre el 6% de los pasos y longitud maxima 512. El codigo de entrenamiento y la receta para reconstruir los datos estan en el repositorio simple-score.

## Capacidades

- Puntuacion de simplificacion de frases: devuelve mu en (-1, 1), donde +1 indica simplificacion exitosa, 0 copia literal del original y valores negativos simplificaciones fallidas o complejizaciones.
- Estimacion de incertidumbre: devuelve sigma (> 0,05) como senal de confianza; valores mas bajos indican mayor fiabilidad.
- Evaluacion sin referencia: no requiere una simplificacion de referencia para puntuar candidatos.
- Deteccion de candidatos degenerados: puntua por debajo de una copia las truncaciones, mezclas aleatorias, frases no relacionadas y eliminaciones excesivas.
- Ranking de candidatos: al ser un pipeline de text-ranking, permite ordenar varias simplificaciones de una misma fuente por calidad.
- Integracion con herramientas: disponible via libreria simple-score, Hugging Face evaluate y CLI (`simple-score score`).
- Capacidades multilingues: limitadas al ingles.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Evaluacion de sistemas de simplificacion automatica: en un pipeline de investigacion o produccion, el modelo puntua cada par (frase original, simplificacion generada) y permite comparar variantes de un sistema sin anotacion humana, usando mu como metrica principal y sigma para filtrar predicciones poco fiables.
- Control de calidad en generacion de textos adaptados: en la produccion de versiones simplificadas de noticias o articulos, se puede usar como filtro automatico que descarte candidatos con mu bajo o sigma alto antes de la revision humana.
- Seleccion de la mejor salida entre varias: dado un modelo generativo que produce varias simplificaciones por frase, SIMPLE-large permite ordenarlas y elegir la de mayor mu, reduciendo el coste de revision manual.
- Deteccion de copias y salidas degeneradas: al puntuar con 0 las copias literales y con valores negativos las truncaciones o textos no relacionados, sirve como validador en pipelines que deben garantizar que la salida es realmente una simplificacion.
- Investigacion en metricas de evaluation: al ser una metrica aprendida sin referencia, es un punto de comparacion para estudiar correlaciones con valoraciones humanas en tareas de simplificacion.
- Monitorizacion de deriva en sistemas desplegados: ejecutando la metrica de forma periodica sobre muestras de salida se puede detectar un deterioro en la calidad de las simplificaciones producidas por un sistema en produccion.
- Analisis de corpus: la CLI permite puntuar ficheros completos de pares origen/candidato, util para auditar corpus de simplificacion existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SimpEval 2022 (Maddela et al., 2023), con 484 pares de preferencia humanos y 360 valoraciones humanas:

| Metrica | Valor |
|---|---|
| Precision pairwise | 0,814 |
| Kendall tau | 0,628 |
| Pearson | 0,391 |
| Spearman | 0,454 |
| Beat-rate adversarial | 0,989 |

Correlacion de Pearson con valoraciones humanas en Simplicity-DA (Alva-Manchego et al., 2021) y Structural Simplicity (Sulem et al., 2018):

| SDA fluency | SDA meaning | SDA simplicity | SS grammaticality | SS meaning | SS simplicity | SS structural |
|---|---|---|---|---|---|---|
| 0,665 | 0,588 | 0,695 | 0,374 | -0,069 | 0,531 | 0,461 |

Puntuacion media (desviacion tipica) en SimpEval 2022: simplificaciones genuinas +0,66 (0,25), complejizaciones (origen y simplificacion intercambiados) -0,68 (0,19) y candidatos adversariales -0,56 (0,34).

Advertencia del autor: el checkpoint se selecciono por precision pairwise en SimpEval 2022, los mismos datos de la primera tabla, por lo que esas cifras son optimistas; el resto de benchmarks no se usaron para la seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 434 millones de parametros; en precision completa (fp32) requiere aproximadamente 1,7 GB de pesos mas memoria para activaciones, y en fp16 alrededor de 0,9 GB. No se publican cifras oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; una RTX 4090 o una A100 permiten procesar lotes grandes con mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) en fp16.
- Opciones de despliegue: libreria simple-score (Python y CLI), Hugging Face evaluate y transformers (al ser un modelo safetensors sobre DeBERTa-v3-large). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIMPLE-large | 434 M | 512 tokens | Metrica aprendida sin referencia para simplificacion | MIT | Hugging Face |
| SIMPLE-base | no disponible | 512 tokens | Igual, tamano base | MIT | Hugging Face |
| SIMPLE-small | no disponible | 512 tokens | Igual, tamano small | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de otros modelos comparables de la misma categoria (metricas aprendidas de simplificacion) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Ambito limitado a nivel de frase y a ingles; el comportamiento puede diferir en otros dominios o para otras poblaciones de lectores (los datos son mayoritariamente periodisticos y de Wikipedia).
- Las simplificaciones con mucha insercion o elaboracion son raras en los datos de entrenamiento, por lo que tanto mu como sigma son menos fiables en esos casos.
- sigma esta razonablemente calibrado pero no de forma perfecta; el autor indica que el temperature scaling ayuda.
- Las cifras de SimpEval 2022 son optimistas porque el checkpoint se selecciono con esos mismos datos.
- Riesgo de alucinacion: no aplica en el sentido generativo, ya que el modelo no genera texto, pero puede asignar puntuaciones poco fiables a entradas fuera de distribucion.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base DeBERTa-v3-large para despliegues derivados.
- No se documentan sesgos especificos; al entrenarse con corpus de noticias y Wikipedia puede heredar sesgos de esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpapucci/simple-score-large
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mpapucci/simple-score
- Repositorio de codigo: https://github.com/michelepapucci/simple-score
- Pre-print en arXiv: https://arxiv.org/abs/2612.06254
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
