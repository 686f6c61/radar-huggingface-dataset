# ba-research/Qev1.0-Qwen3.5-0.8B

## Resumen

Qev1.0-Qwen3.5-0.8B es un adaptador LoRA experimental desarrollado por BA Research (laboratorio independiente de Calgary, Alberta) sobre el modelo base Qwen3.5-0.8B. No es un modelo de chat al uso: se trata de un "modelo de decisión" que puntúa respuestas candidatas a preguntas estructuradas de tipo Choice (elección múltiple), Noul (sí/no/indeterminado) y Score (puntuación numérica). El repositorio contiene el adaptador LoRA, una cabeza de decisión aprendida separada y metadatos de calibración, y requiere el modelo base y la implementación Open-Jev para funcionar.

El modelo aborda el problema de tomar decisiones estructuradas y calibradas dentro de pipelines de IA, por ejemplo para enrutamiento, clasificación con abstención o puntuación de respuestas. Su relevancia radica en el enfoque: en lugar de generar texto libre, produce puntuaciones tipadas sobre candidatos, lo que facilita la integración en sistemas que necesitan salidas verificables y comparables. El tamaño reducido (0,8B de parámetros en el modelo base) apunta a despliegue en edge y autoalojamiento empresarial.

Es importante subrayar que se trata de un checkpoint de investigación con panel de desarrollo provisional y no congelado. Los propios autores advierten de que la generalización independiente, la calibración fiable entre dominios y la paridad con otros modelos de decisión no están establecidas. El modelo no es un modelo de chat autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer Qwen3.5-0.8B, con cabeza de decisión aprendida separada (modelo de decisión, no generativo) |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador LoRA y la cabeza se suman sobre él) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible (la model card indica que los hechos sobre licencias del base y de los datos no establecen la licencia del adaptador) |
| Formato de pesos | safetensors (adaptador LoRA: `adapter/adapter_model.safetensors`), `head.pt` (cabeza de decisión), `temperature.json`, `model.json`, `SHA256SUMS.json` |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA de rango 8 sobre Qwen3.5-0.8B, combinado con una cabeza de decisión aprendida separada (128 filas de calibración) y un fichero de temperatura de calibración que se aplica de forma independiente en el código de evaluación. La carga se realiza mediante `DecisionModel.load` de Open-Jev, que carga base, adaptador y cabeza; no aplica automáticamente `temperature.json`. El checkpoint denominado "hybrid-v2" se entrenó con 1.000 decisiones seleccionadas (400 Choice, 300 Noul, 300 Score), 250 pasos de optimizador y una partición de calibración separada de 128 filas. El SHA-256 de la entrada de entrenamiento es `a7f4c474442e8f577765630649e893324cd09257420c3a3b11f6c98d28939c25` y la revisión del modelo base es `2fc06364715b967f1860aea9cf38778875588b17`.

La mezcla de datos incluye 100 ejemplos Choice de CommonsenseQA, 100 controles Choice de Banking77, 150 ejemplos Noul de Measuring Hate Speech y 150 ejemplos Score de HelpSteer2, más controles derivados de Open-Jev. La selección no está adjudicada de forma independiente ni congelada, y los orígenes individuales de los prompts no se han resuelto. No se documenta una fase de RLHF o DPO; el entrenamiento es supervisado sobre decisiones estructuradas. La innovación principal es el enfoque de "decisiones tipadas" con calibración explícita mediante temperatura, en lugar de generación de texto.

## Capacidades

- Puntuación de respuestas candidatas a preguntas de elección múltiple (tipo Choice).
- Puntuación de decisiones binarias o de tres vías con abstención (tipo Noul: sí/no/indeterminado).
- Puntuación numérica de respuestas (tipo Score).
- Salida estructurada y tipada, adecuada para integrarse en lógica de decisión programática.
- Calibración mediante temperatura separada (aplicada por el código de evaluación, no por el loader).
- Capacidad de abstención explícita en preguntas Noul, útil para enrutamiento con rechazo.
- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.
- Capacidad multilingüe: solo inglés según la model card.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en pipelines de IA: el modelo puede puntuar candidatos de ruta (Choice) para decidir a qué submodelo o servicio derivar una consulta, gracias a su salida tipada y comparable.
- Clasificación con abstención: en preguntas Noul puede devolver "indeterminado" cuando la confianza es baja, lo que permite derivar casos ambiguos a revisión humana en lugar de forzar una etiqueta.
- Puntuación de calidad de respuestas: con preguntas Score puede evaluar respuestas generadas por otro modelo en un pipeline de evaluación automática, asignando puntuaciones numéricas calibradas.
- Filtrado de contenido sensible: la inclusión de ejemplos de Measuring Hate Speech sugiere uso para puntuar o clasificar contenido potencialmente dañino, aunque la calibración entre dominios no está establecida.
- Control de calidad en clasificación de tickets: los controles de Banking77 permiten usar el modelo para validar o puntuar clasificaciones de intenciones en dominios financieros, siempre con validación previa sobre datos representativos.
- Investigación sobre calibración y decisiones estructuradas: como checkpoint experimental, sirve para estudiar calibración, abstención y paridad con otros modelos de decisión sobre el benchmark OpenDecisions.
- Evaluación comparativa de modelos de decisión: útil en laboratorios que necesiten un punto de referencia pequeño (0,8B) para comparar enfoques de decisión tipada frente a modelos generativos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación OpenDecisions de 2.352 ítems usado durante el desarrollo (no es un test independiente):

| Metrica | Valor |
|---|---|
| Capability score | 46,85 |
| Choice accuracy | 46,94% |
| Noul accuracy | 62,29% |
| Score accuracy | 32,31% |

Los autores advierten de que estos resultados son de conjunto de desarrollo, no de un test fresco e independiente, y que pueden verse afectados por limitaciones de selección de modelo y solapamiento de datos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 0,8B más un adaptador LoRA de rango 8 y una cabeza pequeña, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, pero no está verificado por los autores.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del base (0,8B), aunque no se documenta una prueba formal.
- Opciones de despliegue: carga mediante Open-Jev (`DecisionModel.load`) en la revisión `bd4118882f733574a3250a4b65fe4d884130c08b`; se ha verificado una carga en CPU con una copia local del base. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta una única inferencia en CPU sobre una pregunta sintética sí/no que devolvió logits sin calibrar `[0.0, 3.0455]`, lo que verifica una ruta de ejecución, no la calidad ni la calibración.

## Comparativa con modelos similares

La model card menciona una comparativa con modelos de decisión del mismo tamaño (snapshot del 12 de noviembre de 2026), pero la información proporcionada está truncada y no incluye los nombres ni las puntuaciones de los comparadores. No se dispone de datos suficientes para construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qev1.0-Qwen3.5-0.8B | base 0,8B + LoRA | no disponible | Capability 46,85 (dev set) | no disponible | Hugging Face (requiere autorización) |
| Comparadores de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el panel de desarrollo es provisional y no está congelado; los resultados no constituyen un test independiente.
- Generalización no establecida: la calibración fiable entre dominios, el ahorro de costes y la paridad con otros modelos de decisión no han sido demostrados.
- Riesgo de salidas incorrectas: los autores advierten explícitamente de que una puntuación no es una garantía y no debe tratarse como tal en flujos con consecuencias.
- Sesgos: la mezcla de entrenamiento incluye Measuring Hate Speech y HelpSteer2; los orígenes individuales de los prompts no se han resuelto, lo que impide auditar sesgos de composición.
- Limitación de idioma: solo inglés según la model card.
- Licencia incierta: la licencia del adaptador no está establecida; el base figura como Apache-2.0 y HelpSteer2 como CC-BY-4.0, pero los autores señalan que estos hechos no determinan la licencia del adaptador ni todos los permisos de los datos de entrenamiento. Verificar antes de cualquier uso comercial.
- No es un modelo de chat ni generativo: no debe usarse para conversación, generación de texto libre ni tareas agénticas.
- Dependencia de implementación: requiere Open-Jev en una revisión concreta y el modelo base; no hay inferencia alojada ni descarga directa verificada desde el Hub.
- La temperatura de calibración no se aplica automáticamente por el loader; debe aplicarse en el código de evaluación, lo que puede provocar puntuaciones mal calibradas si se olvida.
- La comprobación de carga se hizo con una copia local del base; no se verificaron hashes de ficheros del Hub, instalación en entorno limpio ni calidad de inferencia remota.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ba-research/Qev1.0-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demo grabada (Try Qev): https://ba-research.github.io/#try
- Configuración local: https://github.com/ba-research/try-qev/tree/main/local
- Plantilla de Colab: https://colab.research.google.com/github/ba-research/try-qev/blob/main/notebooks/ba_research_qev_enterprise_template.ipynb
- BA Research: https://ba-research.github.io/
- Implementación Open-Jev: https://github.com/Zefan-Cai/Open-Jev
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
