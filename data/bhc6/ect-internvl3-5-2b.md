# bhc6/ECT-InternVL3.5-2B

## Resumen

ECT-InternVL3.5-2B es un adaptador LoRA sobre el modelo vision-lenguaje InternVL3.5-2B de OpenGVLab, entrenado por Bohe Chen (bhc6) mediante Evidence-Contrastive Training (ECT) para la tarea de asistente proactivo en tareas de cocina egocéntricas. El modelo resuelve un problema concreto: decidir cuándo un asistente debe intervenir para avisar de un error del usuario, sin depender únicamente del tiempo transcurrido. La innovación central es que cada ejemplo negativo se extrae de la misma grabación y en el mismo instante que su positivo correspondiente, de modo que una política basada solo en el reloj no puede separar las etiquetas.

El adaptador se publica como material de reproducibilidad del artículo *Speak When You See It: Proactive Task Assistants Should Wait for Evidence, Not the Clock* (arXiv:2611.30895), cuyo modelo principal es Qwen3-VL-2B con cuatro semillas. Este adaptador aplica la misma receta y los mismos datos (209 vídeos de QICD Advanced Planning) a un backbone distinto, InternVL3.5-2B, para comprobar si ECT depende de la arquitectura subyacente. Se entrenó con una sola semilla.

El modelo es relevante para investigación en asistentes proactivos, detección de errores en vídeo egocéntrico y evaluación de políticas de decisión condicionadas por evidencia visual. No es un modelo de propósito general: su licencia es estrictamente de investigación (qicd-research-only) y su alcance se limita a la tarea de cocina interactiva definida por el benchmark QICD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre InternVL3.5-2B (transformer vision-lenguaje); rango 64, alpha 128, dropout 0, aplicado a proyecciones de atención y MLP del modelo de lenguaje |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,3 GB; el backbone InternVL3.5-2B tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qicd-research-only (solo investigación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3.5-2B, un modelo vision-lenguaje de 2 mil millones de parámetros. El entrenamiento LoRA utiliza rango 64 y alpha 128, sin dropout, sobre las proyecciones de atención y MLP del modelo de lenguaje. El adaptador resultante ocupa 0,3 GB en el repositorio.

La receta ECT (Evidence-Contrastive Training) se entrena con las preguntas por paso del propio benchmark: si el paso está completo y si se ha producido un error. La clave metodológica es que cada negativo se muestrea de la misma grabación y en el mismo tiempo transcurrido que su positivo, de modo que el tiempo por sí solo no permite separar las etiquetas y el modelo debe apoyarse en evidencia visual. Los datos de entrenamiento son 209 vídeos de QICD Advanced Planning. Se entrenó con una única semilla. La evaluación se realiza con el protocolo oficial por turnos de cada benchmark: cada 5 segundos se pregunta al modelo si el paso actual está completo y, si no lo está, si ha ocurrido un error.

## Capacidades

- Respuesta a preguntas de sí/no sobre vídeo egocéntrico: completitud de paso y ocurrencia de errores.
- Comprensión de vídeo de primera persona (egocéntrico) en contextos de cocina interactiva.
- Detección proactiva de errores condicionada por evidencia visual, no por tiempo transcurrido.
- Transferencia zero-shot a dominios relacionados: se evalúa en Ego-MC-Bench sin adaptación.
- Decodificación greedy de respuestas binarias, con umbrales opcionales sobre la probabilidad de "sí" (τ_done 0,2; τ_mistake 0,35, congelados en el split de validación de QICD).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible como tal; el modelo responde a preguntas puntuales por paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en asistentes proactivos: el adaptador sirve como referencia reproducible para estudiar cuándo debe intervenir un asistente sin depender de reglas temporales, comparando el efecto del backbone (InternVL3.5-2B frente a Qwen3-VL-2B).
- Detección de errores en vídeo egocéntrico de cocina: el modelo responde cada 5 segundos si el paso en curso está completo o si se ha cometido un error, adecuado para prototipos de supervisión de tareas culinarias.
- Evaluación de benchmarks de asistencia interactiva: se integra en el protocolo oficial por turnos de QICD y Ego-MC-Bench para medir IC-Acc y F1 de alarmas de error.
- Estudio de transferencia entre dominios: al evaluarse sin adaptación en Ego-MC-Bench, permite analizar la generalización de la receta ECT a grabaciones no vistas.
- Ablación de componentes de entrenamiento: la model card compara el adaptador ECT con la misma fine-tuned sin negativos emparejados, lo que lo hace útil para aislar el efecto del emparejamiento temporal.
- Reproducibilidad de resultados académicos: al publicarse el adaptador y el código, permite replicar las cifras del artículo sobre un backbone alternativo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con protocolo oficial por turnos y decodificación greedy. Δ es el F1 de errores menos el mejor F1 de una política ciega al vídeo (reglas temporales o política aprendida que solo ve instrucción, índice de paso, tiempo y estadísticas de entrenamiento) que alcanza un IC-Acc igual o superior.

QICD Advanced Planning, test (36 vídeos):

| Modelo | Decodificación | IC-Acc (%) | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 47,9 | 0,244 | 0,270 | 0,256 | 71/220/192 | +0,149 |
| InternVL3.5-2B sin negativos emparejados | greedy | 42,9 | 0,174 | 0,323 | 0,226 | 85/404/178 | +0,046 |
| InternVL3.5-2B zero-shot (base) | greedy | 32,8 | 0,000 | 0,000 | 0,000 | 0/0/263 | -0,290 |
| ECT Qwen3-VL-2B, semilla 0 (modelo principal) | greedy | 41,2 | 0,208 | 0,228 | 0,217 | 60/229/203 | +0,012 |

Ego-MC-Bench (39 sesiones, sin adaptación):

| Modelo | Decodificación | IC-Acc (%) | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 64,0 | 0,248 | 0,065 | 0,104 | 26/79/371 | +0,104 |
| InternVL3.5-2B sin negativos emparejados | greedy | 56,8 | 0,352 | 0,063 | 0,107 | 25/46/372 | +0,107 |
| InternVL3.5-2B zero-shot (base) | greedy | 49,2 | 0,000 | 0,000 | 0,000 | 0/0/397 | -0,187 |
| ECT Qwen3-VL-2B, semilla 0 (modelo principal) | greedy | 67,0 | 0,510 | 0,131 | 0,208 | 52/50/345 | +0,208 |

QICD Main, test (109 vídeos, sin ajuste en este conjunto):

| Modelo | Decodificación | IC-Acc (%) | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 52,6 | 0,172 | 0,263 | 0,208 | 117/563/328 | +0,097 |
| InternVL3.5-2B zero-shot (base) | greedy | 26,8 | 0,000 | 0,000 | 0,000 | 0/5/445 | -0,228 |
| ECT Qwen3-VL-2B, semilla 0 (modelo principal) | greedy | 53,5 | 0,164 | 0,263 | 0,202 | 117/597/328 | +0,104 |

Políticas ciegas al vídeo (referencia):

| Política | QICD IC-Acc | QICD F1 | Ego-MC IC-Acc | Ego-MC F1 |
|---|---|---|---|---|
| Regla ciega, mejor F1 (alarma a 25 s, confirmación a 30 s) | 0,0 | 0,316 | 0,0 | 0,373 |
| Regla ciega, mejor IC-Acc | 46,6 | 0 | 56,1 | 0 |

Pares emparejados en tiempo (test de QICD; una política basada solo en el reloj obtendría 0,5 en precisión de pares): la información proporcionada no incluye los valores numéricos de esta tabla para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el backbone InternVL3.5-2B en precisión de 16 bits requiere del orden de 4-5 GB para los pesos, más memoria para el codificador visual y las activaciones de vídeo; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponible. Un modelo de 2B suele caber en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16 o cuantizado, pero no se aportan mediciones del autor.
- Cabe en GPU de consumo: probable por tamaño, pero no confirmado en la información disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA sobre InternVL3.5-2B; se puede cargar con la librería PEFT y transformers. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | QICD Adv. IC-Acc / F1 | Ego-MC IC-Acc / F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ECT-InternVL3.5-2B (este adaptador) | 2B (LoRA) | no disponible | 47,9 / 0,256 | 64,0 / 0,104 | qicd-research-only | Hugging Face |
| ECT-Qwen3-VL-2B (modelo principal del artículo) | 2B (LoRA) | no disponible | 41,2 / 0,217 | 67,0 / 0,208 | no disponible | Hugging Face |
| InternVL3.5-2B zero-shot (base) | 2B | no disponible | 32,8 / 0,000 | 49,2 / 0,000 | no disponible | Hugging Face (OpenGVLab) |
| InternVL3.5-2B sin negativos emparejados (ablación) | 2B (LoRA) | no disponible | 42,9 / 0,226 | 56,8 / 0,107 | no disponible | no publicada |

## Limitaciones y advertencias

- Licencia qicd-research-only: restringe el uso a investigación; no se permite uso comercial. El enlace a la licencia remite al PDF del dataset QICD de Qualcomm.
- Ámbito muy estrecho: el modelo solo responde preguntas binarias sobre completitud de paso y errores en vídeo egocéntrico de cocina; no es un asistente conversacional general.
- Entrenado con una única semilla, por lo que la variabilidad de los resultados no está caracterizada.
- Rendimiento modesto en F1 de errores: 0,256 en QICD Advanced Planning y 0,104 en Ego-MC-Bench, con muchos falsos positivos (220 y 79, respectivamente) y recall bajo en transferencia (0,065 en Ego-MC-Bench).
- Dependencia del protocolo: los resultados usan el protocolo oficial por turnos y umbrales congelados en el split de validación de QICD; otros regímenes de decisión pueden alterar las cifras.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; al tratarse de un modelo de 2B en tarea binaria, la calibración de la probabilidad de "sí" es crítica.
- Idiomas y sesgos: no se documentan sesgos conocidos ni cobertura lingüística; los datos son vídeos de cocina de QICD, con posible sesgo hacia ese dominio y estilo de grabación.
- Sin datos de benchmarks generales (MMLU, HumanEval, GSM8K): el modelo no está pensado para esas tareas y no se reportan resultados.
- Advertencia de producción: no apto para despliegue comercial ni para decisiones críticas sin validación adicional; su uso previsto es la reproducibilidad de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhc6/ECT-InternVL3.5-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-2B-HF
- Modelo principal del artículo (Qwen3-VL-2B): https://huggingface.co/bhc6/ECT-Qwen3-VL-2B
- Artículo: https://arxiv.org/abs/2611.30895
- Código: https://github.com/bhc6/speak-when-you-see-it
- Dataset QICD: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset
- Dataset Ego-MC-Bench: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset-ego-mistake-corrections
- Licencia: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset/blob/main/LICENSE.pdf
