# ck258/pi05-clean49-benchmark-cf-30k

## Resumen

π₀.₅ Clean49 + Benchmark CF es un checkpoint de simulación para robótica desarrollado por el usuario ck258, derivado del modelo base `pi05_base` (familia π₀.₅ de vision-language-action). Se trata de un modelo de política visuomotora que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras, orientado a tareas de manipulación sobre el benchmark LIBERO. El checkpoint incorpora un decodificador dual de máscaras (objeto y destino) bajo una política NoQuery, entrenado con la receta Clean49 más 513 anotaciones adicionales de máscara.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un release de referencia, sino un artefacto de investigación con solapamiento deliberado entre entrenamiento y benchmark (131 de 146 tareas comparten escena e instrucción), lo que lo invalida como baseline held-out. Su interés reside en documentar el estado del arte en políticas VLA con supervisión auxiliar de máscaras y en servir de referencia para reproducir experimentos concretos de la familia π₀.₅.

El repositorio ocupa 7,5 GB y contiene pesos de inferencia empaquetados en tres partes que deben fusionarse antes de su uso. No se proporcionan datos de licencia, idiomas soportados ni benchmarks formales más allá de las métricas internas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅), política NoQuery con decodificadores de máscara separados para objeto y destino |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 10 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (dividido en 3 partes consecutivas, requiere fusión) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y aplica la receta Clean49 con 513 anotaciones adicionales de máscara. La política es de tipo NoQuery, con dos decodificadores independientes: uno para máscara de objeto y otro para máscara de destino. La pérdida de acción se calcula sobre las demostraciones originales, mientras que los prompts contrafactuales aportan supervisión exclusivamente a las máscaras. El peso de la pérdida de máscara es 0,1 y, tras aumento de datos, se emplearon 64.559 etiquetas efectivas de máscara.

El entrenamiento utilizó 1.693 demostraciones Full40, 30.000 actualizaciones del optimizador sobre 4 GPU H100 con batch global 16, visitando 480.000 ventanas de acción. El horizonte de acción es de 10 pasos. La selección del checkpoint se hizo sobre los pesos finales sin promediado ni criterios de validación externa. No se documentan número total de tokens, composición del dataset, ni fases de RLHF o DPO.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural en entornos simulados LIBERO.
- Segmentación auxiliar mediante máscaras de objeto y de destino como señales internas de supervisión.
- Ejecución de tareas de manipulación con horizonte de acción corto (10 pasos).
- Integración con la implementación de referencia π₀.₅ NoQuery dual-decoder y con las estadísticas de normalización de LIBERO (`norm_stats.json`).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos Clean49: permite replicar la receta de entrenamiento con supervisión de máscaras sobre LIBERO usando los pesos publicados y el código del proyecto.
- Estudio de supervisión auxiliar por máscaras: sirve para analizar cómo los decodificadores de objeto y destino influyen en la política de acción cuando la pérdida de máscara tiene peso 0,1.
- Análisis de solapamiento benchmark-entrenamiento: útil para investigar el impacto del leakage controlado en la evaluación de políticas VLA, dado que 131 de 146 tareas comparten escena e instrucción.
- Desarrollo de pipelines de evaluación LIBERO: el checkpoint puede integrarse en scripts de rollout para validar la infraestructura de simulación antes de entrenar modelos propios.
- Investigación en políticas NoQuery: referencia para comparar arquitecturas que eliminan el query explícito en la generación de acciones.
- Docencia y experimentación en robótica simulada: permite a grupos con acceso a H100 o GPUs equivalentes estudiar el comportamiento de un VLA entrenado con 30.000 actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento (actualizaciones, ventanas visitadas, etiquetas de máscara) y advierte del solapamiento con el benchmark LIBERO, sin ofrecer tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 7,5 GB sugiere que los pesos en precisión original requieren al menos 8-10 GB solo para almacenamiento, más memoria para activaciones y el codificador visual.
- GPU recomendadas: el entrenamiento se realizó en 4× H100; para inferencia se recomienda al menos una GPU con 24 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB si se aplica cuantización, aunque no se documentan recetas de cuantización.
- Opciones de despliegue: requiere la implementación de referencia π₀.₅ NoQuery dual-decoder y el tokenizer del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅ Clean49 + Benchmark CF (este) | no disponible | no disponible | sin métricas publicadas | no disponible | Hugging Face, 7,5 GB |
| π₀.₅ base (`pi05_base`) | no disponible | no disponible | no disponible en esta ficha | no disponible | referencia de partida del checkpoint |
| Otros checkpoints Clean49 | no disponible | no disponible | no disponible | no disponible | no verificados en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solapamiento deliberado con el benchmark: 131 de 146 tareas evaluadas comparten escena e instrucción con el entrenamiento, por lo que el checkpoint no es válido como baseline held-out de Clean49. Cualquier resultado debe reportarse con esta advertencia.
- Selección de checkpoint sobre pesos finales sin validación externa, lo que puede favorecer sobreajuste.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; se desconoce el alcance multilingüe de las instrucciones.
- Requiere código y tokenizer externos al repositorio; los pesos por sí solos no son ejecutables.
- El proceso de restauración exige fusionar tres partes con `merge_weights.py`, un sistema de ficheros con hard links y 7,49 GB adicionales de espacio libre.
- Riesgo de alucinación en la interpretación de instrucciones y de fallos de generalización fuera de las distribuciones de LIBERO.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/ck258/pi05-clean49-benchmark-cf-30k
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
