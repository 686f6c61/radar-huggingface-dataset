# Lucasgitguy-co/Kev-Improved-0.8B

## Resumen

Kev-Improved-0.8B es un adaptador LoRA (PEFT) publicado por el usuario Lucasgitguy-co sobre el modelo base jaredpalmer/kev-0.8b, un modelo de decisión de aproximadamente 0,8 mil millones de parámetros. El proyecto consiste en un ajuste fino supervisado sobre un conjunto equilibrado de preguntas de decisión y su correspondiente evaluación contra el checkpoint original en un panel de test bloqueado. El adaptador se distribuye junto con una cabeza de puntero (pointer head) entrenada y los resultados completos de la evaluación.

El resultado principal es negativo: el candidato no superó la puerta de liberación definida por el autor. La precisión macro cayó 2,17 puntos porcentuales respecto al modelo base, con un intervalo de confianza del 95% emparejado de −4,99 a +0,29 puntos. El Brier score empeoró de 0,3497 a 0,3592 y la cobertura al 5% de error observado apenas mejoró de 44,6% a 44,8%. El autor concluye explícitamente que el Kev original sigue siendo el checkpoint preferido.

El interés de esta ficha es, por tanto, metodológico más que de rendimiento: documenta un flujo completo de ajuste fino con evaluación bloqueada, criterios de aceptación predefinidos y reproducibilidad mediante hashes SHA-256, lo que lo convierte en un caso de estudio sobre cómo reportar un resultado fallido de forma rigurosa. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base jaredpalmer/kev-0.8b; arquitectura del base no disponible |
| Parametros totales | Adaptador: no disponible (el repo pesa 0,1 GB); modelo base: aproximadamente 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona diagnosticos de 8k y 16k con 24 casos de lookup, sin establecer una calificacion general de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; 372 tensores de adaptador esperados) |

## Arquitectura y entrenamiento

El modelo publicado es un adaptador LoRA más una cabeza de puntero entrenada sobre jaredpalmer/kev-0.8b, un modelo de decisión de aproximadamente 0,8B parámetros. La arquitectura interna del modelo base no se detalla en la información disponible. El adaptador contiene 372 tensores, todos ellos verificados mediante carga en CPU a través del punto de entrada de entrenamiento.

El entrenamiento se ejecutó en Modal sobre una GPU H100 con dos núcleos físicos de CPU y hasta 32 GiB de RAM, con un coste máximo estimado de 23,47 dólares dentro de un presupuesto piloto de 30 dólares. Se realizó una época con learning rate 2e-5, mezclando 960 ejemplos nuevos con 960 registros de replay del modelo original. El código de entrenamiento permuta las opciones de elección y preserva el orden de las valoraciones. El workflow ajusta la temperatura sobre 300 preguntas separadas y guarda la selección de desarrollo antes de abrir los resultados del test bloqueado. Los 1.920 registros de entrenamiento caben en el tokenizador y encoder fijados, y los conjuntos de entrenamiento, calibración, desarrollo y test tienen estados normalizados, IDs de registro y grupos disjuntos.

El primer intento en H100 falló al importar los kernels de serving: Triton 3.9.0 rechazó una clave de autotune en FLA 0.5.2, tras 183,91 segundos y un coste estimado de 0,24 dólares. El reintento fija Triton 3.7.1 y FLA 0.5.2, verifica la importación de serving en la H100 al arrancar y usa una reclamación separada para un único reintento. Los criterios de aceptación exigían mejorar la precisión macro en desarrollo, ganar al menos tres puntos en el macro bloqueado, tener un límite inferior positivo en el IC del 95% emparejado, mantener la regresión en documentos dentro de dos puntos y la regresión de Brier dentro de 0,01, y superar la comprobación de aislamiento de la API. El candidato no cumplió estos criterios.

## Capacidades

- Toma de decisiones sobre preguntas de elección múltiple, con salidas de tipo choice, score y noul a través de la ruta System One.
- Clasificación y enrutamiento (familia routing), con un 18,0% de acierto en el test bloqueado frente al 13,3% del base.
- Resolución de preguntas sobre fechas (familia dates), con un 35,0% frente al 40,0% del base.
- Aplicación de políticas (familia policy), con un 47,9% frente al 54,2% del base.
- Decisiones sobre documentos (familia documents), con un 84,6% frente al 85,1% del base.
- Manejo de paráfrasis (familia paraphrase), con un 63,7% frente al 67,5% del base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de metodología de ajuste fino: el repositorio sirve como referencia reproducible de un pipeline completo con splits disjuntos, hashes SHA-256 y criterios de aceptación predefinidos, útil para equipos que quieran auditar cómo se valida un adaptador antes de publicarlo.
- Estudio de resultados negativos en ML: permite analizar por qué un ajuste fino equilibrado degrada la precisión macro en familias concretas (policy cae 6,3 puntos), lo que resulta útil para investigar olvido catastrófico en modelos pequeños.
- Enrutamiento de consultas en sistemas de decisión: la familia routing mejora 4,7 puntos (13,3% a 18,0%), por lo que el adaptador podría explorarse como clasificador de intenciones en un pipeline interno, aunque con precisión absoluta baja.
- Clasificación de documentos: con un 84,6% de acierto en la familia documents, el modelo es adecuado para tareas de triaje documental donde la decisión binaria o de categoría sea sencilla, siempre con validación adicional.
- Reproducción de experimentos en infraestructura cloud: el script run.sh y el manifiesto de datos permiten replicar el entrenamiento en Modal con una H100 y un presupuesto acotado, útil como plantilla para pilotos de bajo coste.
- Benchmarking de modelos de decisión de 0,8B: el panel bloqueado de cinco familias con pesos iguales (48,35% macro en desarrollo) puede reutilizarse para comparar otros adaptadores sobre el mismo modelo base.
- Docencia y formación en evaluación de modelos: el contraste entre mejora en desarrollo y caída en test ilustra la importancia de las puertas de liberación y de los intervalos de confianza emparejados.

## Benchmarks y rendimiento

| Familia de test bloqueado | Kev publicado | Candidato |
|---|---:|---:|
| Routing | 13,3% | 18,0% |
| Dates | 40,0% | 35,0% |
| Policy | 54,2% | 47,9% |
| Documents | 85,1% | 84,6% |
| Paraphrase | 67,5% | 63,7% |

| Métrica agregada | Kev publicado | Candidato |
|---|---:|---:|
| Cambio macro | — | −2,17 pp (IC 95% emparejado: −4,99 a +0,29) |
| Brier score | 0,3497 | 0,3592 |
| Cobertura al 5% de error observado | 44,6% | 44,8% |

En el panel de desarrollo con pesos iguales por familia, el baseline obtuvo un 48,35% macro, calculado alineando 1.286 predicciones publicadas a nivel de pregunta con los 934 registros congelados para el piloto. El desglose fue: routing 16,67%, dates 35,00%, políticas emparejadas 45,83%, decisiones sobre documentos 84,24% y paráfrasis 60,00%. Ambos hermanos de política deben ser correctos para obtener crédito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,1 GB y el modelo base es de aproximadamente 0,8B, por lo que en FP16 requeriría del orden de 1,6 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se ejecutó en una H100 con dos núcleos físicos de CPU y hasta 32 GiB de RAM; para inferencia no se especifican GPU recomendadas.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible, pero por tamaño (0,8B) es plausible en GPUs consumer con suficiente VRAM; el autor no lo verifica.
- Opciones de despliegue: el proyecto menciona una ruta System One con endpoints HTTP locales para choice, score y noul; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el primer intento en H100 registró 183,91 segundos antes de fallar en la importación de kernels, sin datos de serving útiles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-Improved-0.8B (candidato) | ~0,8B + adaptador LoRA | No disponible | Macro −2,17 pp vs base | Apache 2.0 | Hugging Face |
| jaredpalmer/kev-0.8b (base) | ~0,8B | No disponible | Macro de referencia (48,35% en desarrollo) | No disponible en la información | Hugging Face |
| Otros modelos de decisión de ~0,8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El candidato no supera la puerta de liberación: la precisión macro cae 2,17 puntos y el límite inferior del IC del 95% es negativo (−4,99 pp), por lo que el autor recomienda usar el Kev original.
- Regresión notable en la familia policy (−6,3 puntos) y en paráfrasis (−3,8 puntos), lo que sugiere olvido de capacidades previas tras el ajuste fino.
- El Brier score empeora (0,3497 a 0,3592), indicando peor calibración probabilística.
- La cobertura al 5% de error observado apenas mejora (44,6% a 44,8%), sin relevancia práctica.
- Los datos de preentrenamiento del modelo base son desconocidos, lo que impide evaluar sesgos heredados.
- El panel de test es personalizado, con su propia composición y ponderación; los resultados no son directamente comparables con benchmarks estándar como MMLU o GSM8K.
- Los diagnósticos de 8k y 16k usan solo 24 casos de lookup plantados en tres posiciones de evidencia y miden recuperación, no una calificación general de contexto.
- Las comprobaciones de solapamiento solo verifican ausencia de solapamiento exacto dentro del piloto; no cubren posibles filtraciones semánticas.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no documentadas aquí.
- El primer intento de entrenamiento falló por incompatibilidad de versiones (Triton 3.9.0 con FLA 0.5.2), lo que indica fragilidad del entorno de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Resultados completos (referenciados en la model card): directorio `results/balanced-08b-v1-retry1/`
- Resultados del primer intento: directorio `results/balanced-08b-v1/`
- Manifiesto de datos: `data/manifest.json`
- Script de ejecución en Modal: `run.sh`
- Script de obtención del código upstream: `fetch-upstream.sh`
