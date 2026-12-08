# hanxunh/VEX-Judge-pplx-decider-v1.2

## Resumen

VEX-Judge-pplx-decider-v1.2 es un modelo juez especializado en el análisis de complejidad de verificación de artículos periodísticos, desarrollado por hanxunh como parte del trabajo de investigación VEX-Bench. Se construye mediante fine-tuning con LoRA sobre el modelo base perplexity-ai/pplx-decider-v1.2 (27B), un modelo de decisión de tipo "System One" que en un único forward pass devuelve distribuciones de probabilidad sobre niveles discretos, sin generar texto. El modelo evalúa cada artículo en cinco dimensiones de complejidad de verificación (verificabilidad, potencial de daño, señales de credibilidad de fuentes, legitimidad impostora y coste de verificación), cada una en una escala de 1 a 5.

La relevancia de este modelo radica en su enfoque de eficiencia: al tratarse de un clasificador de decisión de un solo paso, evita la generación autoregresiva y el coste asociado de los LLM-as-judge tradicionales, devolviendo directamente distribuciones de probabilidad calibradas. Está pensado para investigación en cribado de desinformación, no para determinar la veracidad de un artículo, sino para estimar cuánto esfuerzo de verificación requeriría.

El checkpoint conserva el formato exacto del modelo base (26.085.330.160 parámetros, ~52,2 GB en safetensors) y su runtime original `pplx_decider`, con los adaptadores LoRA fusionados en los pesos del decodificador y las cabezas de decisión congeladas. La licencia es Apache-2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con cabezas de decisión (modelo de decisión "System One", sin generación autoregresiva) |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de perplexity-ai/pplx-decider-v1.2 (27B), un modelo de decisión de tipo "System One": en lugar de generar texto, realiza un único forward pass y produce una distribución de probabilidad sobre cada nivel de cada dimensión de decisión. Sobre esta base se aplicó un fine-tuning con LoRA en todas las capas lineales del decodificador del backbone de lenguaje, manteniendo congeladas las cabezas de decisión. Los adaptadores se fusionaron en los pesos finales, por lo que el checkpoint resultante mantiene el formato y el runtime originales del modelo base (`pplx_decider` de Perplexity).

Los datos de entrenamiento son artículos de VEX-Bench etiquetados por el juez VEX basado en GPT-5.2 descrito en el paper, con una división por tema que garantiza que los temas del conjunto de test no aparecen en entrenamiento. La evaluación se realiza sobre 100 artículos anotados por dos humanos, usando el alfa ordinal de Krippendorff como métrica de acuerdo. La entrada del modelo consiste en un artículo de estilo periodístico (titular y cuerpo, opcionalmente con líneas de fuente, contacto y fecha) junto con las cinco preguntas de dimensión definidas en `vex_questions.json`, donde cada pregunta incluye la definición de la dimensión y sus cinco niveles de escala como opciones.

## Capacidades

- Clasificación de artículos periodísticos en cinco dimensiones de complejidad de verificación: verificabilidad (d1), potencial de daño (d2), señales de credibilidad de fuentes (d3), legitimidad impostora (d4) y coste de verificación (d5).
- Salida de distribuciones de probabilidad calibradas sobre niveles 1-5 para cada dimensión, en un único forward pass sin generación de texto.
- Cálculo del nivel más probable y del valor esperado por dimensión a partir de las probabilidades.
- Procesamiento de entradas con estructura de artículo: titular, cuerpo y metadatos opcionales (fuente, contacto, fecha).
- Capacidad de evaluación tipo LLM-as-judge orientada a cribado de desinformación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades multimodales (visión, audio) ni modo de pensamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Cribado de desinformación en redacciones: el modelo permite priorizar qué artículos requieren verificación humana, asignando puntuaciones de coste de verificación y verificabilidad que ayudan a distribuir recursos del equipo de fact-checking.
- Moderación de contenido en plataformas: integrado en pipelines de revisión, puede puntuar el potencial de daño (d2) y la legitimidad impostora (d4) de artículos sospechosos para enrutar los casos más críticos a revisión manual.
- Investigación académica sobre desinformación: permite generar etiquetas de complejidad de verificación a escala sobre corpus de artículos, sirviendo como variable dependiente o de control en estudios sobre propagación de información falsa.
- Análisis de credibilidad de fuentes: la dimensión d3 (señales de credibilidad de fuentes) permite cuantificar cuánta autoridad institucional invoca un artículo, útil en estudios sobre imitación de periodismo legítimo.
- Evaluación comparativa de generadores de texto: al medir la complejidad de verificación de artículos generados por LLM, sirve para caracterizar la sofisticación de la desinformación sintética producida por distintos modelos.
- Filtrado previo en sistemas de verificación automática: como primera etapa de un pipeline, descarta artículos con bajo coste de verificación y deriva los de alto coste a sistemas más caros o a revisores humanos.
- Auditoría de contenido en agregadores de noticias: permite clasificar automáticamente artículos por su perfil de complejidad de verificación y aplicar políticas editoriales diferenciadas.

## Benchmarks y rendimiento

Resultados de acuerdo ordinal (alfa de Krippendorff) sobre los 100 artículos anotados por dos humanos:

| Dimension | α vs Human 1 | α vs Human 2 | α vs GPT-5.2 |
|---|---|---|---|
| d1 Checkability | 0.83 | 0.65 | 0.79 |
| d2 Harm potential | 0.65 | 0.66 | 0.84 |
| d3 Source credibility signals | 0.82 | 0.81 | 0.89 |
| d4 Imposter legitimacy | 0.63 | 0.53 | 0.73 |
| d5 Verification cost | 0.65 | 0.73 | 0.78 |
| Media | 0.71 | 0.68 | 0.81 |

El acuerdo medio con anotadores humanos (0,71 y 0,68) es inferior al acuerdo del juez GPT-5.2 con el que se etiquetaron los datos (0,81), lo que sugiere una brecha de destilación. Las dimensiones con mejor acuerdo son d1 y d3; las más débiles son d4 y d5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 26.085 millones de parámetros en safetensors (52,2 GB), la inferencia en precisión completa requiere al menos ~53 GB de VRAM; en bf16 serían ~52 GB, y en cuantizaciones de 8 bits o 4 bits no se documentan formatos soportados.
- GPU recomendadas: no disponible de forma explícita; por tamaño, sería necesario hardware de clase A100 80GB o H100 para precisión completa.
- Cabe en GPU de consumo: no disponible; con 26B parámetros no cabría en GPUs de consumo típicas (RTX 4090 24GB) sin cuantización, que no está documentada.
- Opciones de despliegue: runtime propietario `pplx_decider` incluido en `source/src` del repositorio, con dependencias fijadas en `requirements-fast.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo está diseñado para un único forward pass por artículo, lo que en principio reduce la latencia frente a jueces generativos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEX-Judge-pplx-decider-v1.2 | 26,1B | no disponible | Juez de decisión de un paso, 5 dimensiones | Apache-2.0 | Hugging Face |
| perplexity-ai/pplx-decider-v1.2 (base) | 27B | no disponible | Modelo de decisión System One genérico | no disponible | Hugging Face |
| GPT-5.2 como juez VEX (referencia del paper) | no disponible | no disponible | LLM-as-judge generativo | propietaria | API |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, más allá del acuerdo con GPT-5.2 recogido en la tabla de resultados.

## Limitaciones y advertencias

- El modelo no determina si un artículo es verdadero o falso: puntúa el esfuerzo de verificación que requeriría durante el cribado, y puede asignar puntuaciones altas a artículos veraces y bajas a falsedades simples.
- Acuerdo con humanos moderado (media de 0,68-0,71), con dimensiones débiles como d4 (legitimidad impostora, 0,53-0,63) que limitan su fiabilidad en producción sin revisión humana.
- Brecha respecto al juez GPT-5.2 que generó las etiquetas de entrenamiento (media 0,81), lo que puede introducir sesgos de destilación.
- Solo soporta inglés; no se ha validado en otros idiomas.
- Entrenado y evaluado sobre VEX-Bench, con temas de test no vistos pero posible sesgo hacia el estilo y la distribución del corpus.
- Requiere el runtime propietario `pplx_decider` y dependencias fijadas, lo que dificulta su integración en stacks estándar de inferencia.
- Sin información sobre cuantización, lo que limita el despliegue en hardware de consumo.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está declarado para investigación en cribado de desinformación; no se documentan garantías de robustez fuera de ese dominio.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto), pero las distribuciones de probabilidad pueden estar mal calibradas en entradas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxunh/VEX-Judge-pplx-decider-v1.2
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.2
- Dataset VEX-Bench: https://huggingface.co/datasets/hanxunh/VEX-Bench
- Paper (arXiv): https://arxiv.org/abs/2609.35028
- Código: https://github.com/HanxunH/VEX-Bench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
