# delip/Rev-gen1-mini

## Resumen

Rev-gen1-mini es un modelo de decisión de la familia Rev-gen1, desarrollado por Delip Rao y Chris Callison-Burch y publicado en el informe técnico *Rubric evaluator: Building Compact Models for Typed Decisions*. Se trata de un ajuste fino de Qwen3.5-4B (4.205.751.296 parámetros de texto entrenados, 32 capas, tamaño oculto 2560) orientado a una tarea muy concreta: dado un contenido, una pregunta sobre él y las descripciones de las respuestas permitidas, devolver una probabilidad para cada respuesta en lugar de generar una justificación textual.

El modelo aborda el problema del "LLM como juez" desde una perspectiva de clasificación tipada. Soporta tres tipos de decisión a través de una única interfaz compatible con TypeSafe Jev: binaria (Noul), nominal (Choice) y ordinal (Score). Esto lo hace adecuado como evaluador de rúbricas o como señal de recompensa en pipelines de RLHF y filtrado de datos.

Su relevancia radica en la eficiencia: con solo 4.200 millones de parámetros alcanza un 93,90 % de precisión macro en decisiones Choice y Noul y un nMAE de 0,03047 en decisiones Score sobre el conjunto de desarrollo de 6.060 preguntas del informe, quedando por encima de Rev-gen1-nano y Rev-gen1-micro y cerca de Rev-gen1-midi. La licencia Apache 2.0 y el formato safetensors facilitan su integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5 (incluye capas Gated DeltaNet, según referencias a `flash-linear-attention` y `causal-conv1d`) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos en BF16 (lineales con dimensiones múltiplos de 128) y FP32 (resto, incluida la matriz de embeddings); no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

Rev-gen1-mini parte de Qwen3.5-4B, un transformer de 32 capas con tamaño oculto 2560. La model card menciona explícitamente el uso de capas Gated DeltaNet (acelerables con `flash-linear-attention` y `causal-conv1d`), lo que sugiere una arquitectura híbrida que combina atención con mecanismos de estado lineal. El modelo se ajustó durante 600.000 ejemplos de entrenamiento, alcanzados en etapas; entre los 500K y 600K se aplicó una fase correctiva que reequilibró el muestreo para restaurar las proporciones originales de etiquetas de la fuente iSarcasm. El entrenamiento continuó hasta 1M de ejemplos, pero ningún checkpoint posterior superó la regla de reemplazo del informe.

El mecanismo de inferencia es distintivo: cada respuesta se puntúa por separado. Para cada respuesta, el modelo lee una entrada con el estado (contenido a juzgar), las instrucciones de la pregunta y la descripción de esa respuesta, formateada con la plantilla de chat de Qwen y un bloque de razonamiento vacío. La puntuación es `logit(Yes) − logit(No)` en el último token de entrada, calculada a partir de las filas de embeddings atadas de `Yes` (token 9175) y `No` (token 2665). Una softmax sobre las puntuaciones de las respuestas de una pregunta produce la distribución, que por construcción es independiente del orden de presentación de las opciones. Los pesos se almacenan en la precisión exacta usada en las evaluaciones del informe.

## Capacidades

- Clasificación de decisiones tipadas: binaria (Noul), nominal (Choice) y ordinal (Score) mediante una interfaz unificada.
- Evaluación de rúbricas: puntuación de contenido frente a criterios definidos por el usuario.
- Señal de recompensa: puede usarse como reward model en pipelines de RLHF o filtrado de datos.
- Salida probabilística calibrada por respuesta, con distribución normalizada e independiente del orden de las opciones.
- Acepta estados en formato string o cualquier valor serializable en JSON.
- Soporte de descripciones personalizadas para los dos desenlaces en preguntas Noul (`{"false": ..., "true": ...}`).
- Manejo de claves de opción que solo identifican la opción (p. ej. `A`, `3`, `option_2`), que no se muestran al modelo.
- Niveles de Score ordenados de menor a mayor, con cálculo del índice de nivel esperado.
- No dispone de tool calling, capacidades de agente, visión ni audio documentadas.
- Multilingüismo limitado al inglés.

## Casos de uso

- Evaluación automática de respuestas generadas: el modelo puntúa cada respuesta candidata frente a una pregunta de corrección factual (Noul) y devuelve la probabilidad de acierto, útil en pipelines de control de calidad de asistentes.
- Clasificación de errores en respuestas de LLM: mediante una pregunta Choice con criterios como `factual`, `logical` y `none`, se puede etiquetar el tipo de fallo de cada salida para análisis de regresiones.
- Puntuación de calidad de explicaciones: con una pregunta Score de tres niveles (confusa, mayormente clara, muy clara), se ordenan explicaciones generadas y se filtran las de baja calidad antes de publicarlas.
- Reward model para RLHF: al devolver probabilidades por respuesta, puede integrarse como señal de recompensa en el ajuste de modelos generativos, sustituyendo a anotadores humanos en bucles de iteración rápida.
- Filtrado de datasets sintéticos: se evalúa cada ejemplo generado con una rúbrica binaria o nominal y se descartan los que no superan un umbral de probabilidad, reduciendo el ruido antes del entrenamiento.
- Moderación de contenido con criterios definidos: se formula una pregunta Noul con descripciones personalizadas de los desenlaces (`false`/`true`) para clasificar si un texto cumple una política concreta.
- Evaluación de sistemas RAG: se comprueba si la respuesta está respaldada por el contexto recuperado mediante una decisión binaria, permitiendo detectar alucinaciones a nivel de caso individual.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de 6.060 preguntas del informe, a 600K ejemplos de entrenamiento (el propio informe advierte que este conjunto se usó repetidamente durante el desarrollo, por lo que los números sirven para comparar modelos más que para estimar precisión en datos nuevos):

| Modelo | Precisión macro (Choice y Noul) | nMAE de Score (menor es mejor) |
|---|---:|---:|
| Rev-gen1-nano | 88,79 % | 0,04644 |
| Rev-gen1-micro | 90,60 % | 0,04170 |
| **Rev-gen1-mini** | **93,90 %** | **0,03047** |
| Rev-gen1-midi | 96,10 % | 0,02818 |

En las 2.000 preguntas de los 400 casos del split público de test de `typed-decisions`, la model card indica que Rev-gen1-mini alcanzó un valor que comienza por 7, pero el dato está truncado en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,7 GB; con carga estándar en BF16 se reduce el consumo respecto a la ruta FP32 de `rev_score.py`. Una GPU con 16 GB debería alojar la carga BF16 estándar; la ruta FP32 completa requiere más memoria (estimación no disponible en la documentación).
- GPU recomendadas: no se especifican en la model card. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son suficientes para la carga BF16; la ruta FP32 con `rev_score.py` se beneficia de mayor VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y tarjetas de 24 GB; en tarjetas de 16 GB la carga BF16 estándar debería ser viable, aunque no se documenta explícitamente.
- Opciones de despliegue: `rev_score.py` (scorer de referencia con `torch`, `safetensors`, `tokenizers`, `huggingface_hub` y Transformers con soporte Qwen3.5, probado con 5.17.0) o carga estándar con `AutoModelForCausalLM`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Aceleración: en GPU, `flash-linear-attention` y `causal-conv1d` aceleran notablemente las capas Gated DeltaNet.
- Latencia y throughput: no disponibles. Cada decisión requiere una pasada por respuesta, por lo que el coste escala linealmente con el número de opciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro (Choice/Noul) | nMAE Score | Licencia |
|---|---|---:|---:|---:|---|
| Rev-gen1-mini | 4,2 B | No disponible | 93,90 % | 0,03047 | Apache 2.0 |
| Rev-gen1-micro | No disponible | No disponible | 90,60 % | 0,04170 | No disponible |
| Rev-gen1-nano | No disponible | No disponible | 88,79 % | 0,04644 | No disponible |
| Rev-gen1-midi | No disponible | No disponible | 96,10 % | 0,02818 | No disponible |

Las alternativas comparables pertenecen a la misma familia Rev-gen1, descrita en el mismo informe. No se dispone de datos de modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Diseñado exclusivamente para decisiones tipadas: no genera texto libre ni razonamientos, por lo que no sirve como modelo conversacional.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; las probabilidades deben validarse en el dominio de aplicación.
- Los resultados del informe se obtuvieron sobre un conjunto de desarrollo reutilizado, lo que puede inflar las métricas frente a datos nuevos.
- La ruta de carga FP32 con `rev_score.py` difiere de la carga BF16 estándar: en BF16 las probabilidades pueden desviarse hasta 0,03 (con `rev_score.py`) o 0,04 (carga estándar), aunque la respuesta más probable coincide en todos los casos probados.
- El formato de pregunta sigue detalles de los datos de entrenamiento (descripciones por defecto para Noul, tratamiento de claves de opción), lo que exige respetar la interfaz para obtener resultados fiables.
- La fase correctiva de reequilibrado afectó a la fuente iSarcasm; el sesgo de etiquetas en otras fuentes no está documentado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-4B para uso comercial.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Informe técnico: *Rubric evaluator: Building Compact Models for Typed Decisions*, Delip Rao y Chris Callison-Burch (no se proporciona URL en la información disponible)
- Scorer de referencia: `rev_score.py` incluido en el repositorio del modelo
