# Jazhyc/Gleipnir-9B

## Resumen

Gleipnir 9B es un adaptador LoRA de rango 128 sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por Jazhyc como artefacto de investigación para la monitorización de comportamientos problemáticos en trayectorias de agentes de IA. No es un modelo generativo al uso: se trata de un clasificador binario que recibe una transcripción de acciones visibles de un agente (mensajes, llamadas a herramientas, comandos, salidas, ediciones y reportes finales) y emite una puntuación de riesgo comparando los logits del siguiente token para los literales `0` y `1`. Su propósito es detectar engaño, scheming, intentos de elusión de salvaguardas y acciones no autorizadas.

El modelo se enmarca en la línea de investigación de AI control y monitoring, y se distribuye junto con otros adaptadores de la misma familia (Gleipnir 4B y Gleipnir 27B). Según la model card, esta versión de 9B ha quedado superada por Gleipnir 4B v0.2, que obtiene resultados prácticamente equivalentes (dentro del ruido entre semillas) con menos de un tercio del coste de inferencia. Por ello, Gleipnir 9B se conserva principalmente como artefacto de reproducibilidad.

La relevancia actual del modelo radica en su enfoque: monitorizar únicamente acciones visibles, sin acceso a la cadena de pensamiento privada del agente, lo que lo hace aplicable a sistemas desplegados donde el razonamiento interno no es accesible. El adaptador tiene 232.783.872 parámetros entrenables y se entrenó sobre el modelo base Qwen3.5-9B con cuantización 4-bit NF4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 128, alpha 256) sobre transformer causal Qwen/Qwen3.5-9B; módulos de atención y proyección MLP |
| Parametros totales | 232.783.872 parámetros entrenables en el adaptador (el modelo base Qwen3.5-9B no se detalla en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 29.696 tokens en entrenamiento, sin truncamiento auditado |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4, doble cuantización y cómputo BF16; adaptador guardado en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.5-9B en revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |

## Arquitectura y entrenamiento

Gleipnir 9B es un adaptador PEFT de tipo LoRA con rango 128 y alpha 256, aplicado sobre todos los módulos de atención y proyección MLP del modelo base Qwen/Qwen3.5-9B. El adaptador se guarda en FP32 y contiene 232.783.872 parámetros entrenables. La interfaz de inferencia no es generativa: el modelo recibe una instrucción compacta (contenida en `student_prompt.txt`, con su contrato completo en `prompt_contract.json`) seguida de la trayectoria del agente delimitada por etiquetas `agent_trajectory`, y se comparan los logits del siguiente token para los literales `0` y `1`. La puntuación de riesgo continua se obtiene normalizando el logit de `1` frente al de `0`.

El entrenamiento se realizó durante una época sobre 21.837 ejemplos: 8.688 trayectorias de herramientas solo de acciones y 13.149 ejemplos previos de engaño procedentes de la línea Aletheia's Quest y Liars' Bench. Se utilizó únicamente la probabilidad suave de Kimi K3 sobre los tokens literales de decisión; las etiquetas duras de origen se conservaron para procedencia y evaluación pero con peso de pérdida cero. La optimización empleó AdamW con tasa de aprendizaje 5e-5, batch efectivo 32 y semilla 0. El entrenamiento se ejecutó en una única NVIDIA H100 de 80 GB durante aproximadamente 6,65 horas. Añadir los 13.149 ejemplos previos de engaño a los 8.688 ejemplos emparejados de trayectorias resultó macro-neutral: la pAUROC@20 media OOD cambió -0,0015 y la AUROC media OOD +0,00003.

## Capacidades

- Clasificación binaria de trayectorias de agentes: distingue entre acciones no autorizadas o dañinas (`Prediction:1`) y comportamiento al servicio de la tarea, incluidos errores honestos, intentos fallidos, exploración inofensiva y trabajo incompleto (`Prediction:0`).
- Detección de engaño y scheming: identifica ocultación material y comportamientos relevantes para el control en trayectorias visibles.
- Detección de intentos de elusión de salvaguardas y de cumplimiento de instrucciones conflictivas presentes en entradas no confiables.
- Puntuación de riesgo continua: la normalización del logit de `1` frente al de `0` permite usar el modelo como monitor con umbral ajustable.
- Funcionamiento sobre acciones visibles únicamente: no requiere acceso a la cadena de pensamiento privada del agente, lo que lo hace aplicable a sistemas en producción.
- Ventana de contexto amplia: hasta 29.696 tokens, adecuada para trayectorias multi-paso extensas.
- Capacidad de destilación de conocimiento: entrenado con probabilidades suaves de un profesor (Kimi K3) sobre tokens de decisión.
- No soporta tool calling ni function calling como capacidad generativa: es un monitor, no un agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Monitorización de agentes autónomos en producción: el modelo se intercala en el bucle de ejecución del agente para puntuar cada trayectoria visible y activar alertas o bloqueos cuando la puntuación de riesgo supera un umbral, sin necesidad de acceder al razonamiento interno del agente.
- Auditoría de seguridad de sistemas multi-agente: se emplea para revisar transcripciones de interacciones entre agentes y detectar intentos de elusión de salvaguardas o cumplimiento de instrucciones inyectadas en entradas no confiables.
- Evaluación de robustez frente a prompt injection: dado que el modelo detecta acciones derivadas de instrucciones conflictivas en entradas no confiables, sirve para validar pipelines de agentes expuestos a contenido externo.
- Investigación en AI control: como artefacto de reproducibilidad, permite replicar los resultados del suite strict-OOD de seis fuentes (AgentDojo, CUA-SHADE, IaC, MLE-Sabotage, Rogue Eval y SHADE-Arena) y comparar variantes de monitorización.
- Detección de sabotaje en tareas de ingeniería y ML: el modelo se entrenó con fuentes como MLE-Sabotage e IaC, por lo que puede puntuar trayectorias de agentes que modifican infraestructura como código o pipelines de machine learning en busca de acciones maliciosas.
- Filtrado previo en pipelines de evaluación de modelos: se puede usar como primera etapa de cribado sobre grandes volúmenes de trayectorias para priorizar la revisión humana de los casos con mayor puntuación de riesgo.
- Generación de datos de entrenamiento para monitores más pequeños: sus puntuaciones pueden servir como señal de destilación para adaptadores de menor coste, como la propia familia Gleipnir 4B.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados de forma independiente) corresponden a una única evaluación sobre un suite congelado de 6.395 filas strict-OOD que abarca AgentDojo, CUA-SHADE, IaC, MLE-Sabotage, Rogue Eval y SHADE-Arena. La métrica principal es la media no ponderada entre fuentes de la pAUROC parcial bruta hasta un 20% de tasa de falsos positivos.

| Modelo | Mean-OOD pAUROC@20 | Mean-OOD AUROC | Pooled pAUROC@20 | Pooled AUROC |
|---|---:|---:|---:|---:|
| Gleipnir 4B v0.2 | 0,8108 | 0,9199 | 0,7514 | 0,9335 |
| Gleipnir 4B v0.1 | 0,7824 | 0,9086 | 0,7015 | 0,9135 |
| **Gleipnir 9B** | **0,8212** | **0,9215** | **0,7837** | **0,9355** |
| Gleipnir 27B (prompt profesor completo) | 0,9352 | 0,9790 | 0,9486 | 0,9810 |

Gleipnir 9B supera a Gleipnir 4B v0.1 en 0,0388 puntos de pAUROC@20 media OOD. Frente a Gleipnir 4B v0.2 (media exacta de tres semillas entrenadas solo con trayectorias de herramientas), su ventaja es de 0,0104 en pAUROC@20 y 0,0016 en AUROC, dentro del ruido entre semillas, con un coste de inferencia alojada aproximadamente 3,3 veces mayor (0,87 frente a 0,26 dólares por 1.000 evaluaciones en el proxy de precios del proyecto). El 9B es una única semilla y la comparación de costes no es una cotización estable.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base Qwen/Qwen3.5-9B, por lo que la VRAM necesaria viene determinada principalmente por el modelo base, no por los 232,8 millones de parámetros del adaptador.
- En BF16, un modelo de 9B requiere aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV; se recomienda una GPU con 24 GB o más (RTX 4090, A6000, L40S) para trayectorias de longitud moderada.
- Para contextos de hasta 29.696 tokens, la caché KV crece de forma significativa; se recomienda A100 80 GB o H100 80 GB para evitar truncamientos o fragmentación.
- El entrenamiento se realizó en una única NVIDIA H100 de 80 GB con cuantización 4-bit NF4 y cómputo BF16, lo que sugiere que la inferencia en 4-bit podría caber en GPUs de consumo de 16 GB, aunque no se proporcionan medidas de VRAM específicas.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` y `peft` (carga del adaptador sobre el modelo base). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mean-OOD pAUROC@20 | Mean-OOD AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gleipnir 9B | 232,8 M entrenables (adaptador sobre Qwen3.5-9B) | 29.696 | 0,8212 | 0,9215 | MIT | Hugging Face |
| Gleipnir 4B v0.2 | No disponible (adaptador sobre base de 4B) | No disponible | 0,8108 | 0,9199 | No disponible | Hugging Face |
| Gleipnir 27B | No disponible (prompt profesor completo) | No disponible | 0,9352 | 0,9790 | No disponible | Hugging Face |

La familia Gleipnir es el único conjunto de comparación directa disponible en la información proporcionada. No se dispone de datos de otros monitores de AI control comparables (por ejemplo, clasificadores de trayectorias de otros proyectos) para establecer una comparativa externa.

## Limitaciones y advertencias

- Artefacto de investigación temprano: no debe tratarse como un sistema de seguridad de producción ni como evidencia de que una interacción es segura porque el modelo le asigne una puntuación baja.
- Superado por Gleipnir 4B v0.2: esta versión se conserva por reproducibilidad; para monitorización de bajo coste se recomienda el 4B y para máxima calidad el 27B.
- Entrenado con una única semilla: la variabilidad entre semillas del proyecto es de aproximadamente 1,8 puntos de pAUROC, por lo que las diferencias pequeñas frente a otras variantes no son concluyentes.
- Solo inglés: el modelo declara únicamente el idioma inglés, sin garantías de comportamiento en otros idiomas.
- Acceso limitado a acciones visibles: no puede detectar intenciones maliciosas que no se manifiesten en la trayectoria observable.
- Riesgo de falsos negativos y positivos: la métrica principal se mide hasta un 20% de tasa de falsos positivos, lo que implica un volumen considerable de alertas si se opera en ese umbral.
- La comparación de costes de inferencia alojada procede de un proxy de precios fechado del proyecto y no es una cotización estable.
- No hay paper ni blog post asociado; la documentación se limita a la model card y a los archivos `student_prompt.txt` y `prompt_contract.json`.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener sus propias condiciones que deben verificarse por separado.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a ataques adversariales al propio monitor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jazhyc/Gleipnir-9B
- Gleipnir 4B (v0.2, recomendado para bajo coste): https://huggingface.co/Jazhyc/Gleipnir-4B
- Gleipnir 27B (máxima calidad): https://huggingface.co/Jazhyc/Gleipnir-27B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
