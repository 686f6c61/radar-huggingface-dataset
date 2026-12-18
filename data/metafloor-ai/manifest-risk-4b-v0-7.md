# metafloor-ai/manifest-risk-4b-v0.7

## Resumen

`manifest-risk-4b-v0.7` es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por MetaFloor como parte de su familia Manifest v0.7. Se trata de un especialista vertical en un unico dominio: gestion de riesgos y resiliencia en cadenas de suministro. El adaptador anade conocimiento especifico de ese area mediante ajuste supervisado (SFT) sobre 4.405 filas de preguntas y respuestas sinteticas, sin modificar los pesos del modelo base.

El modelo resuelve un problema concreto: mejorar la precision de respuestas en preguntas de escenario sobre riesgos de cadena de suministro respecto al modelo base Qwen3.5-4B. Segun la model card, logra una mejora de +8,6 puntos (de 42,2 a 50,8 sobre 100) en un conjunto de 50 preguntas reservadas de su area, lo que supone un +20% relativo, y supera en +10,4 puntos a la version anterior de la familia (Manifest v0.6 4B).

Es relevante para desarrolladores que necesiten un asistente especializado en analisis de riesgos logisticos con un coste de entrenamiento muy bajo (0,6 horas-GPU) y distribuible como adaptador ligero de 122 MB sobre un modelo base de 4B parametros. No obstante, el alcance es estrictamente limitado: solo ingles, solo su area de especialidad y evaluado unicamente con conjuntos de prueba propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B con atencion lineal (flash-linear-attention) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 122 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer con atencion lineal (los modulos `in_proj_qkv`, `in_proj_z` y `out_proj` corresponden a las capas de atencion lineal que se adaptan). La configuracion LoRA usa rango 16, alpha 16, dropout 0,05, y se aplica a los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y MLP (`gate_proj`, `up_proj`, `down_proj`).

El entrenamiento consistio en una etapa de SFT sobre 4.405 filas (mas 79 de desarrollo) de preguntas y respuestas de cadena de suministro, restringidas al area de riesgos y resiliencia. Se realizaron 2 epocas con 2,9 millones de tokens por epoca, tasa de aprendizaje 2e-4 y 276 pasos, con un tiempo total de 0,6 horas-GPU en una GPU alquilada de 24 GB o mas. La perdida de entrenamiento final fue 1,509 (media de la ejecucion) y la de desarrollo 1,440. El stack fue transformers 5.5.0, peft 0.20.0 y kernels de flash-linear-attention en bf16.

Los datos de entrenamiento son sinteticos: escenarios generados por codigo con cifras hipoteticas, y las respuestas fueron escritas por Claude (Anthropic). Las preguntas de test fueron escritas por DeepSeek, de una familia distinta, para reducir el sesgo de estilo.

## Capacidades

- Generacion de texto y respuesta a preguntas de escenario en el dominio de riesgos y resiliencia de cadena de suministro.
- Razonamiento sobre escenarios con cifras explicitas: el modelo espera que todos los numeros relevantes se incluyan en la pregunta.
- Conversacion multi-turno mediante plantilla de chat (pipeline `text-generation`, tag `conversational`).
- Funciona con el modo de razonamiento (thinking) desactivado, tal como se entreno; la model card indica explicitamente ejecutarlo con thinking off.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni codigo en la informacion disponible.

## Casos de uso

- Evaluacion de riesgos de proveedores: el modelo responde preguntas de escenario sobre interrupciones de suministro, concentracion de proveedores o dependencias criticas, usando las cifras que se le proporcionan en la pregunta para estimar impacto y prioridad.
- Analisis de resiliencia logistica: dado un escenario con datos de inventario, plazos y capacidades, el modelo puede ayudar a identificar puntos de fallo y proponer mitigaciones, siempre como analisis a verificar.
- Formacion y simulacion interna: generar respuestas de referencia para ejercicios de gestion de crisis en equipos de operaciones, aprovechando el ajuste en preguntas de escenario.
- Asistente de consulta para equipos de compras: integrado en un chatbot interno que responde dudas sobre riesgo de suministro con el system prompt de especialista senior entrenado.
- Prototipado rapido de asistentes verticales: al ser un adaptador LoRA de 122 MB sobre Qwen3.5-4B, permite desplegar un especialista de dominio con coste de almacenamiento minimo y sin reentrenar el modelo base.
- Comparacion de escenarios de riesgo: el modelo puede responder variantes de una misma pregunta cambiando las cifras del escenario, util para explorar sensibilidad de riesgos en talleres o analisis preliminares.
- Filtrado y triaje de consultas: como primera capa en un pipeline donde las preguntas de riesgo de suministro se enrutan a este especialista y el resto a un modelo general.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre el conjunto de prueba propio de MetaFloor (50 preguntas reservadas de su area, puntuadas de 0 a 100 por Claude Sonnet con un juez validado con canarios):

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Preguntas de su area (50 de QA-SC-400): riesgos y resiliencia de cadena de suministro | Qwen3.5-4B | 50 | 42,2 | 50,8 | +8,6 (+4,6 a +12,6) | +20% | 60% / 22% / 18% |

Comparacion con versiones anteriores de la familia:

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de riesgos y resiliencia (50 de QA-SC-400) | Manifest v0.6 4B (`manifest-orchestrator-4b`) | 50 | 40,4 | 50,8 | +10,4 (+7,0 a +14,0) | 68% / 26% / 6% |
| Preguntas de riesgos y resiliencia (50 de QA-SC-400) | Manifest v0.6 2B especialista (`manifest-specialist-risk-and-resilience`) | 50 | 39,8 | 50,8 | +11,0 (+7,2 a +14,8) | 72% / 24% / 4% |

No se han publicado resultados en benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade solo 122 MB. Con cuantizacion a 4 bits del modelo base podria caber en torno a 3-4 GB, aunque no se documentan cuantizaciones probadas.
- GPU recomendadas: el entrenamiento se realizo en una GPU alquilada de 24 GB o mas; para inferencia son suficientes GPUs consumer de gama alta.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 o similares con 24 GB en bf16; en GPUs de 8-12 GB requeriria cuantizar el modelo base (no verificado por el autor).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, requeriria fusionar el adaptador con el modelo base para usarlo en motores que no soporten LoRA en tiempo de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-risk-4b-v0.7 (este) | 4B (base) + LoRA r16 | No disponible | 50,8 / 100 en su area (50 items) | Apache-2.0 | Hugging Face |
| Manifest v0.6 4B (`manifest-orchestrator-4b`) | 4B (base) + LoRA | No disponible | 40,4 / 100 en el mismo test | No disponible | Hugging Face |
| Manifest v0.6 2B especialista (`manifest-specialist-risk-and-resilience`) | 2B (base) + LoRA | No disponible | 39,8 / 100 en el mismo test | No disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 42,2 / 100 en el mismo test | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia familia Manifest y al modelo base, ya que no hay datos publicos de benchmarks estandar que permitan comparar con especialistas de otros autores.

## Limitaciones y advertencias

- Sesgo de evaluacion: las respuestas de entrenamiento y la puntuacion del juez fueron producidas por Claude Sonnet, por lo que el juez podria favorecer el estilo del modelo. Las preguntas de test si provienen de otra familia (DeepSeek).
- Solo evaluado en 50 preguntas de su propia area; para preguntas que cubren las ocho areas existe otro modelo de la familia (`manifest-supply-chain-4b-v0.7`).
- Evaluado unicamente en conjuntos de prueba propios construidos con los mismos motores que los datos de entrenamiento; no hay resultados en benchmarks publicos.
- Las habilidades generales (chat, codigo, matematicas, otros dominios) no se probaron tras el ajuste y pueden ser inferiores a las del modelo base.
- Los escenarios de entrenamiento son sinteticos y las cifras son hipoteticas; las respuestas deben tratarse como analisis a verificar, nunca como asesoria financiera, legal u operativa.
- Solo ingles.
- Requiere ejecutarse con thinking desactivado y con el system prompt de especialista con el que fue entrenado; desviarse de esa configuracion puede degradar el rendimiento.
- Requiere que la pregunta incluya explicitamente todas las cifras de las que depende la respuesta.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones habituales de la licencia (atribucion y aviso de cambios).
- El repositorio tiene muy poca traccion (4 descargas, 0 likes en el momento de la consulta), lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-risk-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de la familia con cobertura de las ocho areas (mencionado en la model card): `manifest-supply-chain-4b-v0.7` (no se proporciona URL en la informacion disponible)
- Versiones anteriores mencionadas: `manifest-orchestrator-4b` y `manifest-specialist-risk-and-resilience` (sin URL en la informacion disponible)
