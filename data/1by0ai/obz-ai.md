# 1by0ai/obz-ai

## Resumen

OBZ-AI es un adaptador PEFT (LoRA) publicado por el usuario 1by0ai sobre el modelo base meta-llama/Meta-Llama-3-8B, orientado a la predicción del siguiente evento en secuencias de eventos de cliente (clics, transacciones) en el ámbito financiero. El modelo se presenta como un "small-language-model" especializado en next-event prediction, una tarea de modelado de secuencias que busca anticipar la próxima acción de un usuario a partir de su historial.

El repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y su acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. La licencia declarada es "obz-research-license" (etiquetada como "other"), lo que sugiere un uso de investigación y no comercial. Los únicos resultados de evaluación publicados son sobre un conjunto de datos sintético propio, con métricas top-1 de 54 y top-3 de 71,8, marcadas como no verificadas.

La relevancia de esta ficha es limitada: se trata de un modelo de investigación con muy poca tracción, sin benchmarks en tareas estándar de NLP y con una licencia restrictiva que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador PEFT/LoRA |
| Parametros totales | 8B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | obz-research-license (etiquetada como "other") |
| Formato de pesos | PEFT (adaptador LoRA); formato de checkpoint del adaptador no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) sobre Meta-Llama-3-8B, un transformer decoder-only de 8.000 millones de parámetros con atención causal estándar. La librería declarada es `peft`, lo que confirma que no se redistribuyen los pesos completos del modelo base, sino un conjunto de matrices de bajo rango que modifican el comportamiento del Llama 3 original. El acceso restringido al repositorio y la dependencia del modelo base implican que el usuario debe aceptar la licencia de Llama 3 además de la licencia propia del adaptador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tags del repositorio mencionan dos referencias arXiv (2203.11171 y 2403.07815), que corresponden a trabajos sobre modelos de lenguaje y agentes, pero no se detalla cómo se aplicaron al entrenamiento. La tarea declarada es next-event prediction sobre secuencias de eventos de cliente (clics y transacciones), lo que sugiere un ajuste supervisado sobre datos tabulares o secuenciales serializados como texto.

## Capacidades

- Predicción del siguiente evento en secuencias de eventos de cliente (clics, transacciones), con evaluación top-1 y top-3.
- Generación de texto condicionada al historial de eventos del usuario, heredada del modelo base Llama 3-8B.
- Modelado de secuencias de eventos en el dominio financiero y de comportamiento de usuario.
- Capacidades multilingües: limitadas al inglés según la metadata del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Predicción de abandono (churn): el modelo puede anticipar el próximo evento de un cliente a partir de su secuencia de clics y transacciones, permitiendo identificar patrones de inactividad antes de que ocurran y activar campañas de retención.
- Recomendación de siguiente acción en banca digital: dado el historial de eventos de un usuario, el modelo predice la próxima operación probable (transferencia, consulta de saldo, pago), lo que permite personalizar la interfaz o sugerir productos.
- Detección de fraude basada en secuencias: modelar la secuencia de eventos de un usuario y detectar desviaciones respecto a las predicciones top-1/top-3 como señal de anomalía en transacciones.
- Análisis de embudos de conversión: predecir el siguiente clic en un embudo de compra para identificar en qué paso el usuario probablemente abandonará y optimizar el flujo.
- Segmentación predictiva de clientes: agrupar usuarios según la distribución de sus próximos eventos predichos para campañas de marketing dirigidas.
- Investigación académica en modelado de secuencias de eventos: el modelo sirve como baseline ajustado con LoRA sobre Llama 3-8B para comparar técnicas de next-event prediction en datos sintéticos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Next-event prediction (top-1) | OBZ synthetic customer events (unseen customers, 2026-07-01 a 2026-12-31), split test | Accuracy top-1 | 54 |
| Next-event prediction (top-3) | OBZ synthetic customer events (unseen customers, 2026-07-01 a 2026-12-31), split test | Accuracy top-3 | 71,8 |

No se han publicado resultados en benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador LoRA sobre Llama 3-8B, los requisitos son los del modelo base. En FP16, Llama 3-8B requiere aproximadamente 16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con throughput alto; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el modelo base Llama 3-8B; para el adaptador PEFT, se requiere cargar el adaptador sobre el base con la librería `peft` o fusionarlo antes de desplegar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OBZ-AI (este modelo) | 8B base + LoRA | No disponible | obz-research-license | Gated, 0 descargas |
| Meta-Llama-3-8B | 8B | 8.192 tokens | Llama 3 Community License | Público en Hugging Face |
| Mistral-7B-v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Público en Hugging Face |
| Qwen2.5-7B | 7,6B | 131.072 tokens | Apache 2.0 | Público en Hugging Face |

OBZ-AI se diferencia de estos modelos generalistas por su ajuste específico a next-event prediction en datos de eventos de cliente, pero carece de benchmarks comparables en tareas estándar y su licencia restrictiva limita su uso comercial frente a alternativas con licencias permisivas como Mistral-7B o Qwen2.5-7B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre datos sintéticos de eventos de cliente, el modelo puede no generalizar a distribuciones reales de usuarios.
- Riesgo de alucinación: heredado del modelo base Llama 3-8B; el ajuste LoRA no elimina la posibilidad de generar eventos o texto incorrectos.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no documentada.
- Restricciones de licencia: licencia "obz-research-license" (other) orientada a investigación; el uso comercial requiere verificación explícita. Además, el acceso es gated y el modelo base Llama 3 impone sus propias condiciones.
- Caveats para producción: 0 descargas y 0 likes indican ausencia de validación comunitaria; los benchmarks son sobre datos sintéticos y están marcados como no verificados; el repositorio depende del modelo base y de la librería `peft`, lo que añade complejidad de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/1by0ai/obz-ai
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Referencia arXiv 2203.11171: https://arxiv.org/abs/2203.11171
- Referencia arXiv 2403.07815: https://arxiv.org/abs/2403.07815
