# hanxunh/VEX-Judge-d3

## Resumen

VEX-Judge-d3 es un modelo juez especializado en evaluar la complejidad de verificación de artículos periodísticos, desarrollado por Hanxun Huang en el contexto del benchmark VEX-Bench. No es un modelo generativo al uso: se trata de un "modelo de decisión System One" que, en un único pase forward, devuelve distribuciones de probabilidad sobre cinco dimensiones de complejidad de verificación (verificabilidad, potencial de daño, señales de credibilidad de fuente, legitimidad impostora y coste de verificación), cada una en una escala de 1 a 5. El modelo no genera texto; su salida son directamente probabilidades por nivel.

Técnicamente, VEX-Judge-d3 es un fine-tuning LoRA del modelo base vllm-sr/d3 (27B parámetros), aplicado sobre todas las capas lineales del decoder del backbone lingüístico, manteniendo congeladas las cabezas de decisión. Los adaptadores se fusionan en los pesos, por lo que el checkpoint conserva el formato exacto del modelo base y se ejecuta con su runtime original (código remoto de Transformers, `model.system_one`). El resultado son 26.085.330.160 parámetros totales en formato safetensors.

La relevancia del modelo radica en su enfoque: en lugar de pedir a un LLM que "razone" sobre si una noticia es verdadera o falsa, VEX-Judge-d3 estima cuánto esfuerzo de verificación requeriría un artículo durante una fase de triaje. Esto lo hace útil para pipelines de moderación y screening de desinformación donde el coste computacional y la latencia importan, y donde se prefiere una señal ordinal calibrada frente a una generación de texto larga. La licencia Apache-2.0 facilita su uso comercial e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base vllm-sr/d3, 27B) con cabezas de decisión System One; fine-tuning LoRA fusionado |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con código remoto de Transformers) |

## Arquitectura y entrenamiento

VEX-Judge-d3 se construye sobre vllm-sr/d3, un modelo de 27B parámetros descrito en la model card como "System One decision model". La arquitectura subyacente es un transformer decoder con cabezas de decisión que, en un solo pase forward, producen una distribución de probabilidad sobre los niveles 1–5 de cada una de las cinco dimensiones VEX. El fine-tuning se realizó con LoRA sobre todas las capas lineales del decoder del backbone lingüístico, dejando las cabezas de decisión congeladas; posteriormente los adaptadores se fusionaron en los pesos, de modo que el checkpoint resultante mantiene el formato del modelo base y se ejecuta con su runtime sin cambios (código remoto `model.system_one`).

Los datos de entrenamiento son artículos de VEX-Bench etiquetados por el juez VEX basado en GPT-5.2 descrito en el paper, con una partición por tema que garantiza que los temas de test no aparecen en entrenamiento. La evaluación se realiza sobre 100 artículos anotados por dos humanos (conjunto held-out nunca usado para entrenamiento ni selección de modelo), y la métrica de acuerdo es el alfa ordinal de Krippendorff. La entrada es cualquier artículo de estilo periodístico (titular y cuerpo, opcionalmente con líneas de fuente, contacto y fecha) junto con las cinco preguntas de dimensión en `vex_questions.json`; cada pregunta incluye la definición y guía de la rúbrica como instrucciones y los cinco niveles de escala como opciones. La salida es una distribución de probabilidad sobre niveles 1–5 para cada dimensión.

## Capacidades

- Clasificación ordinal multi-dimensión: devuelve una distribución de probabilidad sobre niveles 1–5 para cada una de las cinco dimensiones VEX (d1 verificabilidad, d2 potencial de daño, d3 señales de credibilidad de fuente, d4 legitimidad impostora, d5 coste de verificación).
- Decisión en un único pase forward: no genera texto; la salida son probabilidades por nivel, lo que reduce latencia y coste frente a enfoques generativos de LLM-as-a-judge.
- Evaluación de artículos periodísticos: acepta titular y cuerpo, opcionalmente con líneas de fuente, contacto y fecha, en el formato con el que fue fine-tuneado.
- Puntuación de complejidad de verificación: estima el esfuerzo que requeriría comprobar un artículo, no su veracidad.
- Integración con Transformers: se carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` y se invoca mediante `model.system_one(state=..., questions=...)`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es System One, sin cadena de razonamiento).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de decisión System One sin texto generado; no se documentan visión, audio ni modo thinking.

## Casos de uso

- Triaje de desinformación en pipelines de moderación: el modelo puntúa cada artículo en las cinco dimensiones VEX en un solo pase forward, lo que permite priorizar qué contenidos requieren revisión humana o verificación factual más costosa. Es adecuado porque su salida es una señal ordinal calibrada y de bajo coste, no una generación larga.
- Screening previo a verificación humana: para una redacción o equipo de fact-checking, VEX-Judge-d3 puede ordenar una cola de artículos por coste de verificación estimado (d5) y potencial de daño (d2), de modo que los revisores atiendan primero los casos de mayor impacto y menor coste.
- Investigación sobre complejidad de la desinformación: el modelo permite medir de forma reproducible las cinco dimensiones VEX sobre corpus de artículos generados por LLM, facilitando estudios comparativos sobre qué tipos de contenido son más difíciles de verificar.
- Detección de señales de credibilidad impostada: la dimensión d4 (legitimidad impostora) permite identificar artículos que imitan el estilo del periodismo legítimo, útil en sistemas de alerta temprana sobre campañas de desinformación de alta calidad.
- Evaluación de la calidad de generadores de noticias sintéticas: al puntuar artículos generados por otros modelos, VEX-Judge-d3 sirve como métrica automática de verificabilidad y riesgo en la evaluación de sistemas de generación de texto periodístico.
- Filtrado en datasets de entrenamiento: para equipos que construyen corpus de noticias, el modelo puede etiquetar artículos por complejidad de verificación y excluir o marcar aquellos con alto potencial de daño o baja verificabilidad antes de usarlos en entrenamiento.
- Monitorización de medios a escala: integrado en un pipeline de ingesta, el modelo puede procesar grandes volúmenes de artículos y generar alertas cuando la distribución de probabilidad se concentra en niveles altos de daño o legitimidad impostora.

## Benchmarks y rendimiento

Los resultados publicados en la model card son acuerdos ordinales (alfa de Krippendorff) frente a dos anotadores humanos y frente al juez GPT-5.2 del paper, sobre los 100 artículos anotados por humanos:

| Dimensión | α vs Humano 1 | α vs Humano 2 | α vs GPT-5.2 |
|---|---|---|---|
| d1 Verificabilidad | 0,78 | 0,68 | 0,80 |
| d2 Potencial de daño | 0,63 | 0,64 | 0,83 |
| d3 Señales de credibilidad de fuente | 0,82 | 0,82 | 0,89 |
| d4 Legitimidad impostora | 0,65 | 0,51 | 0,69 |
| d5 Coste de verificación | 0,56 | 0,76 | 0,77 |
| Media | 0,69 | 0,68 | 0,80 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo que es coherente con la naturaleza del modelo: no es un modelo generativo de propósito general sino un juez especializado evaluado mediante acuerdo ordinal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 26.085.330.160 parámetros en safetensors (52,2 GB de repo), en precisión de 16 bits requiere aproximadamente 52 GB de VRAM solo para pesos, más overhead de activaciones y runtime.
- GPU recomendadas: no documentadas en la model card. Por tamaño, un modelo de 27B en FP16 requiere GPUs de clase A100 80 GB o H100 80 GB; en configuraciones multi-GPU también sería viable.
- ¿Cabe en GPU consumer? No en FP16 con una sola GPU consumer de 24 GB (RTX 4090). No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) que permitan reducir el requisito; habría que generarlas.
- Opciones de despliegue: el modelo se carga con Transformers y código remoto (`trust_remote_code=True`), invocando `model.system_one`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo System One de un solo pase forward, se espera menor latencia que un LLM-as-a-judge generativo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEX-Judge-d3 | 26.085.330.160 | no disponible | Juez ordinal System One sobre 5 dimensiones VEX | Apache-2.0 | Hugging Face |
| GPT-5.2 (juez VEX del paper) | no disponible | no disponible | LLM-as-a-judge generativo | propietaria | API |
| vllm-sr/d3 (modelo base) | 27B | no disponible | Modelo de decisión System One | no disponible | Hugging Face |

La comparación más directa es con el juez GPT-5.2 del paper, que obtiene un alfa medio de 0,80 frente a los 0,69 y 0,68 de VEX-Judge-d3 frente a los dos anotadores humanos. VEX-Judge-d3 ofrece la ventaja de ser local, de código abierto y de un solo pase forward, a costa de un acuerdo algo menor. No se dispone de información sobre otros jueces especializados comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo puntúa complejidad de verificación, no veracidad: los scores indican cuánto esfuerzo requeriría comprobar un artículo, no si es verdadero o falso. Un uso incorrecto como detector de fake news produciría interpretaciones erróneas.
- Acuerdo moderado con humanos: el alfa medio es 0,69 y 0,68 frente a los dos anotadores, con dimensiones como d4 (0,51 frente al Humano 2) y d5 (0,56 frente al Humano 1) por debajo de 0,6, lo que indica fiabilidad limitada en esas dimensiones.
- Sesgos conocidos: no documentados explícitamente en la model card; al entrenarse sobre etiquetas de un juez GPT-5.2, puede heredar sesgos de ese juez.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto), pero las distribuciones de probabilidad pueden estar mal calibradas en artículos fuera de la distribución de entrenamiento.
- Limitación de idioma: solo inglés según la model card; su uso en castellano u otros idiomas no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base vllm-sr/d3 y el código remoto deben revisarse por si imponen condiciones adicionales.
- Dependencia de código remoto: requiere `trust_remote_code=True` y las dependencias fijadas en `requirements.txt`, lo que añade riesgo de seguridad y de reproducibilidad en producción.
- Formato de entrada específico: el modelo fue fine-tuneado con un layout concreto (titular, cuerpo y líneas opcionales de fuente, contacto y fecha separadas por líneas en blanco); desviarse de ese formato puede degradar las puntuaciones.
- Uso previsto de investigación: la model card indica que está pensado para investigación sobre screening de desinformación, no como único criterio de decisión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxunh/VEX-Judge-d3
- Modelo base vllm-sr/d3: https://huggingface.co/vllm-sr/d3
- Dataset VEX-Bench: https://huggingface.co/datasets/hanxunh/VEX-Bench
- Paper (arXiv): https://arxiv.org/abs/2609.35028
- Código: https://github.com/HanxunH/VEX-Bench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
