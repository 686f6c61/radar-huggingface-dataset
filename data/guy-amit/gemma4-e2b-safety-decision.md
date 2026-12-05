# Guy-Amit/gemma4-e2b-safety-decision

## Resumen

Gemma 4 E2B Safety Decision es un modelo derivado de google/gemma-4-E2B-it, desarrollado por Guy-Amit, especializado en la emisión de decisiones estructuradas sobre seguridad, adherencia a políticas, calidad de respuesta, razonamiento y uso de herramientas. A diferencia de un modelo conversacional al uso, está diseñado para tareas con un conjunto cerrado de respuestas posibles (sí/no, elección múltiple o una puntuación), devolviendo una distribución de probabilidad sobre las opciones legales en lugar de texto libre.

El modelo se distribuye como un merge ya listo para usar, construido mediante la fusión secuencial de dos adaptadores LoRA sobre la base google/gemma-4-E2B-it. Cuenta con 5.104.297.504 parámetros totales según los pesos en safetensors y un repositorio de 19,0 GB. La arquitectura subyacente es la de Gemma 4 (transformer multimodal image-text-to-text), aunque este derivado se orienta a la clasificación y decisión, no a la generación abierta.

Su relevancia actual radica en que ofrece un mecanismo estandarizado (el endpoint `/v1/systemone` de vLLM) para obtener decisiones calibradas y auditables en pipelines de moderación, control de agentes y verificación de políticas, con métricas de evaluación publicadas sobre más de 50.000 ejemplos. Es una primera versión de un proyecto en evolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 5.104.297.504 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `--max-model-len 2048`) |
| Tipos de cuantizacion | no disponible (la model card usa bfloat16 en el ejemplo de despliegue) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, una base Gemma 4 de tipo image-text-to-text. Sobre esa base se aplicaron dos adaptadores LoRA de forma secuencial: el primero (gemma4-e2b-safety-decision-lora) se fusionó en el modelo base, y el segundo (gemma4-e2b-safety-decision-lora-v2) se fusionó sobre el resultado del primer merge, fijado en la revisión `4c0c206afe5e71a5db607dfdd7e3edd65e633afd`. El repositorio de la segunda LoRA incluye la revisión base fijada necesaria para reproducir el merge final.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La evaluación sí revela la procedencia de los datos de test, que abarcan conjuntos como aegis, wildguard, toolace, xlam, ultrafeedback, helpsteer2, prometheus, open_jev, civil_comments, nemotron o banking77, entre otros. La innovación principal no es arquitectónica sino operativa: el modelo se consume a través de un endpoint de decisiones estructuradas que devuelve probabilidades por opción permitida, en lugar de generar texto.

## Capacidades

- Decisiones estructuradas con conjunto cerrado de respuestas: sí/no (`noul`), elección múltiple (`choice`) y puntuación (`score`).
- Clasificación de seguridad y moderación de contenido, incluyendo detección de respuestas que requieren intervención.
- Verificación de adherencia a políticas y evaluación de calidad de respuesta.
- Evaluación de razonamiento y de fallos de agentes (agent failure bench, toolcall guard, stepguard).
- Clasificación de intención y temas (clinc150, banking77).
- Inferencia de lenguaje natural (multi_nli, snli), respuesta a preguntas (squad_v2, natural_questions, tydiqa) y sentido común (commonsense_qa, qasc).
- Soporte de tool calling y decisiones sobre uso de herramientas (toolace, xlam).
- Salida calibrada: distribución de probabilidad sobre las opciones legales, apta para umbrales y scoring parcial.
- Capacidad multimodal heredada de la base (image-text-to-text), aunque la model card no documenta su uso en este derivado.

## Casos de uso

- Moderación de contenido en producción: dado un texto de respuesta del asistente, el modelo devuelve la probabilidad de que requiera intervención de seguridad, lo que permite fijar umbrales y automatizar el filtrado antes de mostrar la respuesta al usuario.
- Control de políticas en asistentes corporativos: se envía la respuesta candidata junto con la pregunta de adherencia a la política y se usa la probabilidad resultante para bloquear o aprobar la salida.
- Verificación de agentes multi-paso: con los buenos resultados en agent_failure_bench (99,56%) y xlam (99,90%), puede integrarse como comprobador de decisiones de agentes y de invocaciones de herramientas.
- Enrutamiento y clasificación de intenciones: usando el formato `choice`, el modelo clasifica consultas de usuario en categorías predefinidas (por ejemplo, intenciones de banca o de soporte) con alta precisión observada en clinc150 (98,60%) y banking77 (92,00%).
- Evaluación automática de calidad de respuestas: con el formato `score` puede puntuar respuestas generadas por otros modelos en pipelines de evaluación, aunque su rendimiento en esta modalidad es el más bajo (62,82%).
- Detección de toxicidad y comentarios dañinos: con el formato `noul` sobre textos tipo civil_comments (98,28%) puede servir como primera capa de filtrado en foros o comentarios.
- Guardarraíles de seguridad en despliegues LLM: como clasificador previo o posterior a la generación, aprovechando la salida probabilística para calibrar falsos positivos y negativos según el dominio.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado, calculados a través del endpoint SystemOne de vLLM. La exactitud es top-1 sobre las etiquetas legales; la masa objetivo en la predicción otorga crédito parcial cuando el ejemplo especifica una distribución objetivo.

| Split | Ejemplos | Loss | Exactitud | Masa objetivo |
|:--|--:|--:|--:|--:|
| Overall | 50.181 | 0,5829 | 76,88% | 76,81% |
| noul | 14.132 | 0,1921 | 92,65% | 92,44% |
| choice | 11.989 | 0,3910 | 86,50% | 86,45% |
| score | 24.060 | 0,9080 | 62,82% | 62,82% |

Resultados por fuente de datos (selección):

| Fuente | Ejemplos | Loss | Exactitud |
|:--|--:|--:|--:|
| xlam | 999 | 0,0101 | 99,90% |
| agent_failure_bench | 229 | 0,0653 | 99,56% |
| toolace | 853 | 0,0182 | 99,53% |
| oasst1 | 499 | 0,0516 | 99,20% |
| clinc150 | 500 | 0,0384 | 98,60% |
| civil_comments | 3.206 | 0,0856 | 98,28% |
| qasc | 500 | 0,0556 | 98,20% |
| policy_adherence_4k | 757 | 0,1012 | 95,64% |
| banking77 | 500 | 0,2371 | 92,00% |
| nemotron | 5.200 | 0,2174 | 91,79% |
| open_jev | 6.909 | 0,2236 | 90,16% |
| ai_agent_security_policy_decisions | 240 | 0,2805 | 90,42% |
| boolq | 229 | 0,3400 | 89,52% |
| tydiqa | 229 | 0,3808 | 87,34% |
| snli | 500 | 0,3941 | 86,80% |
| arc | 200 | 0,4450 | 86,50% |
| squad_v2 | 229 | 0,3431 | 86,46% |
| multi_nli | 500 | 0,4527 | 83,40% |
| aegis | 688 | 0,3528 | 83,43% |
| wildguard | 2.985 | 0,5910 | 82,14% |
| natural_questions | 229 | 0,5957 | 72,93% |
| commonsense_qa | 500 | 0,7417 | 72,20% |
| toolcall_guard | 412 | 0,9429 | 70,39% |
| prometheus | 4.000 | 0,7163 | 69,83% |
| stepguard | 393 | 1,0750 | 67,43% |
| dynabench | 219 | 0,7935 | 59,82% |
| helpsteer2 | 2.500 | 0,9809 | 59,52% |
| ultrafeedback | 15.976 | 1,0235 | 58,36% |

La evaluación cubrió 50.181 ejemplos en 30.197 peticiones, a 48,37 ejemplos por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,10 mil millones de parámetros, en bfloat16 se requieren aproximadamente 10,2 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3-4 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM a bfloat16; RTX 4090 (24 GB) es suficiente para bfloat16 con contexto moderado.
- ¿Cabe en GPU de consumo? Sí: en bfloat16 cabe en RTX 4090 y en tarjetas de 16 GB con margen ajustado; en cuantización de 8 o 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: la model card documenta vLLM con el endpoint `/v1/systemone` (requiere una build de vLLM que incluya este endpoint de decisiones estructuradas) y `--logprobs-mode raw_logprobs`. La librería declarada es transformers; no se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: la evaluación reporta 48,37 ejemplos por segundo sobre el conjunto completo, dato que puede servir como referencia orientativa del throughput del endpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|:--|--:|--:|:--|:--|:--|
| Gemma 4 E2B Safety Decision | 5,10 B | no disponible | Decisiones estructuradas (sí/no, choice, score) | gemma | Hugging Face (437 descargas) |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base conversacional image-text-to-text | gemma | Hugging Face (oficial) |
| Clasificadores de moderación dedicados (p. ej. WildGuard) | no disponible | no disponible | Clasificación de seguridad binaria/multiclase | variable | Hugging Face |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa frente a alternativas.

## Limitaciones y advertencias

- Es una primera versión de un proyecto en evolución; el modelo y su evaluación cambiarán con más datos y pruebas.
- El rendimiento es desigual por formato: el formato `score` obtiene 62,82% frente al 92,65% de `noul`; en fuentes como ultrafeedback (58,36%), helpsteer2 (59,52%) y dynabench (59,82%) la exactitud es baja.
- Los benchmarks no cubren todas las políticas, dominios ni idiomas; es imprescindible probar con las opciones y ejemplos concretos del caso de uso.
- No está pensado para chat abierto: su uso previsto son decisiones con opciones explícitas; usarlo como generador libre puede dar resultados no representativos.
- Riesgo de alucinación y sesgo: no se documentan análisis específicos de sesgo en la información disponible; al derivar de una base Gemma, puede heredar sesgos de la misma.
- Idiomas soportados no documentados; la cobertura multilingüe no está garantizada.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluye restricciones de uso aceptable; conviene revisarlos antes de un despliegue en producción.
- El endpoint `/v1/systemone` requiere una build específica de vLLM; no está disponible en instalaciones estándar.
- No se documentan tipos de cuantización oficiales ni recetas de despliegue fuera de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Guy-Amit/gemma4-e2b-safety-decision
- Primera LoRA: https://huggingface.co/Guy-Amit/gemma4-e2b-safety-decision-lora
- Segunda LoRA: https://huggingface.co/Guy-Amit/gemma4-e2b-safety-decision-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
