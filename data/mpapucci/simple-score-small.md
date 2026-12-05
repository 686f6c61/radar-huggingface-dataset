# mpapucci/simple-score-small

## Resumen

SIMPLE-small es un modelo de evaluacion de simplificacion de texto desarrollado por Michele Papucci. No es un modelo generativo, sino una metrica aprendida sin referencia (reference-free) que puntua pares de frase original y candidata a simplificacion. Devuelve una puntuacion `mu` en el rango (-1, 1) y una incertidumbre `sigma`, lo que permite ordenar candidatos y filtrar simplificaciones poco fiables sin disponer de una referencia humana.

El modelo se construye como un cross-encoder sobre `microsoft/deberta-v3-small`, con 141 millones de parametros, y se entrena con aprendizaje de preferencias (Thurstone Case III) sobre 507.940 pares y con verosimilitud gaussiana negativa sobre 2.400 valoraciones humanas. Resuelve el problema de evaluar sistemas de simplificacion automatica sin depender de referencias, algo relevante para el desarrollo y la comparacion de sistemas de simplificacion en ingles.

Su relevancia actual radica en que ofrece una metrica ligera (repo de 0,6 GB), con licencia MIT y con senal de confianza explicita, integrable en pipelines de evaluacion mediante la libreria `simple-score` o `evaluate`. Esta disponible en tres tamanos (small, base, large); esta ficha cubre la variante small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (DeBERTa-v3-small) con dos cabezas lineales |
| Parametros totales | 141.305.858 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que recibe la concatenacion `[CLS] source [SEP] candidate [SEP]` y aplica dos cabezas lineales sobre la representacion: `mu = tanh(W h)` para la puntuacion y `sigma = softplus(W' h) + 0.05` para la incertidumbre. Se entrena con dos objetivos: una perdida de preferencias por pares de tipo Thurstone (Case III), `-log Phi((mu_pos - mu_neg - m) / sqrt(sigma_pos^2 + sigma_neg^2))`, sobre 507.940 pares construidos a partir de ASSET, OneStopEnglish, Newsela y SimpEval PAST (original frente a simplificacion, mas frente a menos simplificado, preferido frente a no preferido con margen de valoracion `m`, y simplificacion frente a frase no relacionada); y una verosimilitud gaussiana negativa (peso 0,7) sobre 2.400 valoraciones humanas de SimpEval PAST mas anclas sinteticas (copias = 0, reescrituras degeneradas < 0, texto no relacionado = -1).

Los hiperparametros son AdamW, tasa de aprendizaje 2e-5, tamano de lote 32, 5 epocas sobre todos los pares por epoca, calentamiento lineal sobre el 6% de los pasos y longitud maxima de 512. La innovacion principal es el tratamiento explicito de la incertidumbre: `sigma` actua como senal de confianza (menor valor, mayor fiabilidad), no como estimacion del desacuerdo humano. El checkpoint se selecciono por exactitud por pares en SimpEval 2022, por lo que las metricas de ese conjunto son optimistas.

## Capacidades

- Puntuacion de simplificacion: dado un par (frase original, candidato), devuelve `mu` en (-1, 1), donde +1 indica simplificacion muy exitosa, 0 copia literal y -1 texto no relacionado o degenerado.
- Deteccion de complejificacion: las complejificaciones (intercambio de original y simplificacion) obtienen puntuaciones negativas.
- Estimacion de incertidumbre: devuelve `sigma` (> 0,05) como senal de confianza por par evaluado.
- Evaluacion sin referencia: no requiere una simplificacion de referencia humana para puntuar.
- Ranking de candidatos: al ser un modelo de `text-ranking`, permite ordenar multiples simplificaciones de una misma fuente.
- Deteccion de casos adversarios: puntua por encima de copias, truncamientos, barajados, frases aleatorias y sobre-eliminacion (beat-rate de 0,994 en SimpEval 2022).
- Integracion como metrica: disponible via libreria `simple-score`, CLI y `evaluate` de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente una metrica de evaluacion.

## Casos de uso

- Evaluacion de sistemas de simplificacion automatica: puntuar las salidas de un sistema de simplificacion frente a las frases originales para medir la calidad media y la tasa de fallos, sin necesidad de anotaciones de referencia.
- Seleccion de candidatos en inferencia: generar varias simplificaciones por frase y ordenarlas por `mu` para quedarse con la mejor, usando `sigma` para descartar las de baja confianza.
- Control de calidad en pipelines de accesibilidad: detectar simplificaciones que en realidad complejifican o degeneran el texto antes de publicarlas para lectores con dificultades de comprension.
- Filtrado de datos de entrenamiento: puntuar pares de corpus de simplificacion y eliminar ejemplos de baja calidad o no relacionados antes de usarlos para entrenar otros modelos.
- Comparacion de versiones de un sistema: usar la exactitud por pares y la correlacion con valoraciones humanas para decidir entre dos versiones de un simplificador en pruebas A/B.
- Investigacion en metricas: emplear la senal `sigma` para estudiar la calibracion de metricas aprendidas y el comportamiento en casos adversarios.
- Evaluacion en dominios concretos: aplicar la metrica a noticias o articulos de Wikipedia en ingles, que son los dominios dominantes en el entrenamiento.

## Benchmarks y rendimiento

Resultados en SimpEval 2022 (Maddela et al., 2023), sobre 484 pares de preferencia humana y 360 valoraciones humanas:

| Metrica | Valor |
|---|---|
| Exactitud por pares | 0,738 |
| Kendall tau | 0,475 |
| Pearson | 0,414 |
| Spearman | 0,407 |
| Beat-rate adversario | 0,994 |

Correlacion de Pearson con valoraciones humanas en Simplicity-DA (Alva-Manchego et al., 2021) y Structural Simplicity (Sulem et al., 2018):

| SDA fluency | SDA meaning | SDA simplicity | SS grammaticality | SS meaning | SS simplicity | SS structural |
|---|---|---|---|---|---|---|
| 0,576 | 0,501 | 0,606 | 0,296 | -0,142 | 0,537 | 0,467 |

Puntuacion media (desviacion tipica) en SimpEval 2022: simplificaciones genuinas +0,58 (0,21), complejificaciones -0,64 (0,20) y candidatos adversarios -0,56 (0,35). El checkpoint se selecciono con el mismo conjunto de SimpEval 2022 usado en la primera tabla, por lo que esas cifras son optimistas; el resto de benchmarks no se uso para la seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 141 millones de parametros; en FP32 ocupa aproximadamente 0,56 GB y en FP16 unos 0,28 GB, mas el overhead de activaciones y el lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100 y H100 no son necesarias salvo para lotes muy grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: libreria `simple-score`, CLI `simple-score`, integracion con `evaluate` de Hugging Face; al ser un transformer estandar tambien puede servirse con frameworks de inferencia habituales, aunque la model card no documenta configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un cross-encoder, el coste crece linealmente con el numero de pares a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIMPLE-small | 141.305.858 | 512 | Metrica aprendida reference-free | MIT | Hugging Face, libreria `simple-score` |
| SIMPLE-base | no disponible | 512 | Metrica aprendida reference-free | MIT (misma familia) | Hugging Face |
| SIMPLE-large | no disponible | 512 | Metrica aprendida reference-free | MIT (misma familia) | Hugging Face |

La model card menciona los tamanos small, base y large, pero no proporciona parametros ni resultados comparativos de las variantes base y large. No se dispone de datos de otras metricas de simplificacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito limitado: evalua a nivel de frase, solo en ingles y principalmente en dominios de noticias y Wikipedia; el comportamiento puede diferir en otros dominios o para otras poblaciones de lectores.
- Simplificaciones con insercion o elaboracion: son raras en los datos de entrenamiento, y tanto `mu` como `sigma` son menos fiables en esos casos.
- Calibracion de `sigma`: es razonable pero no perfecta; el escalado por temperatura ayuda, segun la model card.
- Optimismo en las metricas: el checkpoint se selecciono por exactitud por pares en SimpEval 2022, el mismo conjunto de la tabla principal, por lo que esas cifras estan sesgadas al alza.
- Correlacion negativa en SS meaning (-0,142): indica un comportamiento problematico en esa dimension concreta de Structural Simplicity.
- No es un modelo generativo: no puede simplificar texto, solo puntuar pares; no sustituye a un simplificador.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los corpus de entrenamiento subyacentes (ASSET, OneStopEnglish, Newsela, SimpEval) si se redistribuyen datos derivados.
- Adopcion muy baja: 50 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpapucci/simple-score-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mpapucci/simple-score
- Repositorio de codigo y receta de datos: https://github.com/michelepapucci/simple-score
- Pre-print en arXiv: https://arxiv.org/abs/2612.06254
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
