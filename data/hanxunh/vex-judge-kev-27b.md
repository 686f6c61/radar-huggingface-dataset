# hanxunh/VEX-Judge-kev-27b

## Resumen

VEX-Judge-kev-27b es un modelo juez especializado en el análisis de complejidad de verificación de desinformación generada por LLM. Lo desarrolla el usuario de Hugging Face hanxunh y se construye mediante fine-tuning con LoRA sobre el modelo base jaredpalmer/kev-27b (27B parámetros). Su función es puntuar artículos con formato periodístico en cinco dimensiones de complejidad de verificación (d1 a d5), cada una en una escala de 1 a 5, sin generar texto libre: devuelve directamente una distribución de probabilidad sobre los niveles de cada dimensión.

El modelo se enmarca en el trabajo VEX-Bench (arXiv:2609.35028), un benchmark para evaluar la complejidad de verificación de desinformación. A diferencia de un LLM-as-judge convencional que genera razonamiento en texto, VEX-Judge-kev-27b es un modelo de decisión "System One": una única pasada forward produce las probabilidades de todos los niveles de todas las dimensiones. Esto lo hace especialmente adecuado para pipelines de cribado de alto rendimiento donde el coste por artículo debe ser mínimo.

El checkpoint tiene 25.624.600.064 parámetros y un tamaño de repositorio de 51,3 GB. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés. Es relevante ahora porque propone un enfoque de evaluación de desinformación más barato y determinista que el juicio generativo, con métricas de acuerdo ordinal (alfa de Krippendorff) frente a anotadores humanos y frente a GPT-5.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (qwen3_5_text) con cabezas de decisión congeladas; fine-tuning LoRA en todas las capas lineales del backbone |
| Parametros totales | 25.624.600.064 (aproximadamente 27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el runtime oficial es Kev System One server en formato safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA fusionados en los pesos; mismo formato que el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de jaredpalmer/kev-27b, un transformer decoder de tipo qwen3_5_text con 27B parámetros. Sobre ese backbone se aplica un fine-tuning LoRA en todas las capas lineales del decoder, mientras que las cabezas de decisión (las que producen las distribuciones sobre niveles) permanecen congeladas. Los adaptadores se fusionan en los pesos finales, de modo que el checkpoint resultante conserva exactamente el formato del modelo base y se ejecuta en su runtime sin modificar: el servidor System One de Kev (`/v1/systemone`).

El entrenamiento utiliza artículos de VEX-Bench etiquetados por el juez VEX de GPT-5.2 descrito en el paper. La partición se hace por tema, de forma que los temas de test no aparecen en entrenamiento. La evaluación se realiza sobre 100 artículos anotados por dos anotadores humanos, un conjunto held-out que nunca se usa para entrenamiento ni para selección de modelo. La métrica de acuerdo es el alfa de Krippendorff ordinal. La innovación técnica principal es el paradigma System One: una sola pasada forward devuelve la probabilidad de cada nivel de cada dimensión, sin decodificación autoregresiva ni texto generado, lo que reduce drásticamente la latencia frente a un juez generativo.

## Capacidades

- Puntuación de complejidad de verificación en cinco dimensiones: d1 (checkability), d2 (harm potential), d3 (source credibility signals), d4 (imposter legitimacy) y d5 (verification cost).
- Salida de distribuciones de probabilidad sobre niveles 1 a 5 para cada dimensión, en una única pasada forward.
- Procesamiento de artículos con formato periodístico: titular y cuerpo, opcionalmente con líneas de Source, Contact y Date separadas por líneas en blanco.
- Clasificación determinista y reproducible (no hay muestreo ni generación de texto).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Cribado previo de desinformación en redacciones: el modelo puntúa cada artículo entrante en las cinco dimensiones y permite priorizar qué piezas requieren verificación humana según su coste y potencial de daño, sin generar texto ni consumir presupuesto de decodificación.
- Moderación de contenido en plataformas: integrado en un pipeline de ingesta, asigna probabilidades de harm potential (d2) e imposter legitimacy (d4) para enrutar publicaciones sospechosas a revisión, aprovechando que una sola pasada forward devuelve todos los niveles.
- Investigación académica sobre desinformación: sirve como juez de referencia reproducible en experimentos que necesitan puntuar grandes corpus de artículos generados por LLM, con la ventaja de que el resultado es una distribución y no una etiqueta discreta.
- Evaluación de generadores de noticias sintéticas: permite medir la complejidad de verificación de los artículos producidos por un modelo generativo y comparar configuraciones de generación según cuánto esfuerzo exigiría verificar sus salidas.
- Construcción de datasets etiquetados: al producir distribuciones sobre niveles, facilita el muestreo activo y la selección de casos ambiguos (alta entropía) para anotación humana, reduciendo el coste de etiquetado.
- Filtrado en pipelines de fact-checking automatizado: como primera etapa barata antes de invocar verificadores generativos caros, descartando artículos con bajo coste de verificación o baja credibilidad aparente.
- Auditoría de medios: análisis por lotes de un corpus histórico para caracterizar la evolución de las señales de credibilidad institucional (d3) en un medio o sección concreta.

## Benchmarks y rendimiento

Resultados de acuerdo ordinal (alfa de Krippendorff) sobre los 100 artículos anotados por humanos:

| Dimension | alfa vs Human 1 | alfa vs Human 2 | alfa vs GPT-5.2 |
|---|---|---|---|
| d1 Checkability | 0,76 | 0,62 | 0,79 |
| d2 Harm potential | 0,66 | 0,67 | 0,84 |
| d3 Source credibility signals | 0,80 | 0,79 | 0,90 |
| d4 Imposter legitimacy | 0,49 | 0,40 | 0,70 |
| d5 Verification cost | 0,64 | 0,80 | 0,80 |
| Media | 0,67 | 0,66 | 0,81 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25.624.600.064 parámetros en safetensors (51,3 GB de repositorio), la inferencia en precisión nativa requiere del orden de 50 GB o más de memoria, sin contar overhead del runtime.
- GPU recomendadas: no especificadas por el autor; por tamaño, requiere GPUs de clase A100 80 GB o H100 para ejecución en precisión completa.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en su formato nativo; no se documentan cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: exclusivamente el servidor System One de Kev (repositorio jaredpalmer/kev, probado en el commit `1f04cfa`), invocado mediante `uv run python -m kev.serve --device cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda desactivar la caché de prefijos entre peticiones (`KEV_PREFIX_CACHE=0`) porque cada petición lleva un artículo distinto y la caché solo ocuparía memoria de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEX-Judge-kev-27b | 25,6B | no disponible | Juez System One de complejidad de verificación (5 dimensiones) | Apache-2.0 | Hugging Face |
| GPT-5.2 (juez VEX del paper) | no disponible | no disponible | Juez generativo de referencia | propietaria | API |
| jaredpalmer/kev-27b (base) | 27B | no disponible | Modelo de decisión System One sin fine-tuning VEX | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones describen el esfuerzo de verificación que exigiría un artículo durante el cribado, no si el artículo es verdadero o falso.
- El modelo está destinado a investigación sobre cribado de desinformación; no debe usarse como verificador de hechos autónomo.
- El acuerdo con anotadores humanos es bajo en la dimensión d4 (imposter legitimacy): alfa de 0,49 y 0,40 frente a los dos anotadores, y 0,70 frente a GPT-5.2.
- Solo soporta inglés; no hay evidencia de comportamiento en otros idiomas.
- El entrenamiento se hace con etiquetas generadas por GPT-5.2, lo que puede heredar sesgos del juez generativo de referencia.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de VEX-Bench.
- Requiere un runtime específico (Kev System One server) y no se documenta soporte en frameworks de inferencia estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la finalidad declarada es investigación; conviene evaluar el rendimiento en el dominio concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxunh/VEX-Judge-kev-27b
- Modelo base: https://huggingface.co/jaredpalmer/kev-27b
- Dataset VEX-Bench: https://huggingface.co/datasets/hanxunh/VEX-Bench
- Paper: https://arxiv.org/abs/2609.35028
- Código de VEX-Bench: https://github.com/HanxunH/VEX-Bench
- Runtime Kev: https://github.com/jaredpalmer/kev
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
