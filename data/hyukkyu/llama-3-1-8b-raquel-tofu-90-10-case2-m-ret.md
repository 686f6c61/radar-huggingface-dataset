# Hyukkyu/Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-ret

## Resumen

Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-ret es un checkpoint fusionado (merged) en BF16 derivado de meta-llama/Llama-3.1-8B, publicado por el usuario Hyukkyu en Hugging Face. No se trata de un modelo entrenado desde cero ni de un ajuste fino convencional orientado a producto: es el resultado de un experimento de *machine unlearning* (olvido automático) sobre el benchmark TOFU, combinado con el marco RAQUEL y con preguntas de retención del conjunto fuente de TOFU y preguntas de entrenamiento de RAQUEL no afectadas. El identificador del repositorio resume la configuración: proporción 90:10, caso 2, semilla 0 y variante "M-ret".

El modelo conserva la arquitectura y el tamaño del Llama 3.1 8B original: 8.030.261.248 parámetros en formato safetensors, un repositorio de 16,1 GB y una ventana de contexto de 128.000 tokens heredada del modelo base. Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para investigadores que estudian técnicas de desaprendizaje, evaluación de retención de conocimiento y el equilibrio entre olvidar hechos objetivo y preservar capacidades generales. No está pensado como modelo de producción.

La ficha del autor es extremadamente escueta (unas pocas líneas) y no documenta hiperparámetros, composición exacta del dataset ni resultados de evaluación. Todo lo que se indica a continuación sobre arquitectura y entrenamiento se deriva del modelo base y de las etiquetas del repositorio; los detalles experimentales específicos del *unlearning* no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con atención por grupos (GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | No disponible en el repositorio (pesos publicados en BF16); al ser arquitectura Llama 3.1 es compatible con GGUF, AWQ y GPTQ mediante herramientas externas |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer decoder-only denso con 32 capas, atención por grupos (8 cabezas de consulta por cada cabeza KV), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE) con escalado para contexto largo. El vocabulario es de 128.256 tokens y el modelo base fue preentrenado con aproximadamente 15 billones de tokens según la documentación oficial de Meta, seguido de ajuste supervisado y preferencia (RLHF/DPO). El checkpoint aquí descrito parte de ese modelo ya alineado.

El proceso de entrenamiento específico, según la model card, consistió en un ajuste que parte independientemente del modelo preentrenado, usando preguntas de retención del conjunto fuente de TOFU y preguntas de entrenamiento de RAQUEL no afectadas, con una proporción 90:10 en el "Case 2" del barrido y semilla 0. El resultado se publica como un *merge* exacto en BF16 (de ahí el sufijo "M-ret"), lo que sugiere una fusión de pesos entre el modelo ajustado y alguna variante de referencia para modular el olvido. No se especifican número de tokens de entrenamiento, tasa de aprendizaje, composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO tras el *unlearning*. Tampoco se documenta ninguna innovación arquitectónica propia: todas las capacidades estructurales (atención GQA, contexto de 128k, tokenizador tiktoken) provienen del modelo base de Meta.

## Capacidades

- Generación de texto en inglés con la calidad base de Llama 3.1 8B, potencialmente alterada por el proceso de *unlearning*.
- Razonamiento de un solo turno y conversación multi-turno dentro de la ventana de 128.000 tokens.
- Generación de código y matemáticas a nivel del modelo base (no se han publicado evaluaciones post-*unlearning*).
- Soporte de *tool calling* y *function calling* heredado de Llama 3.1, aunque no verificado tras el ajuste.
- Capacidad de seguir instrucciones y mantener roles de sistema, usuario y asistente.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documentan modos de razonamiento extendido, visión, audio ni decodificación especulativa específicos de este checkpoint.

## Casos de uso

- Investigación en *machine unlearning*: servir como punto de comparación reproducible (semilla 0, proporción 90:10) frente a otros checkpoints del mismo barrido para medir cuánto conocimiento de TOFU se retiene y cuánto se olvida.
- Evaluación de retención de hechos: utilizar el conjunto de preguntas de retención de TOFU para cuantificar la degradación de conocimiento factual tras el proceso de fusión.
- Auditoría de metodologías RAQUEL: analizar cómo afecta la proporción 90:10 a las respuestas del modelo en preguntas no afectadas del conjunto de entrenamiento de RAQUEL.
- Reproducibilidad de experimentos: al ser un *merge* exacto en BF16 con semilla fijada, permite repetir mediciones sin variabilidad de muestreo en la fusión.
- Estudio de sesgos inducidos por *unlearning*: comparar la distribución de respuestas del checkpoint con la del Llama 3.1 8B original para detectar artefactos introducidos por el ajuste.
- Docencia y formación: ejemplo práctico de pipeline de desaprendizaje sobre un modelo de 8B que cabe en una GPU de gama alta para laboratorios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, TOFU Forget Quality, Model Utility ni ninguna otra evaluación. Tampoco se aportan comparaciones con el modelo base ni con otros checkpoints del barrido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits (GGUF Q4_K_M): en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contexto largo completo (128k tokens); RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto reducido, y en RTX 3060 12 GB o superior usando cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras conversión a GGUF; endpoints compatibles según el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-ret | 8,03 B | 128.000 | Llama 3.1 | *Unlearning* TOFU/RAQUEL (merge BF16) | Hugging Face, 2 descargas |
| meta-llama/Llama-3.1-8B | 8,03 B | 128.000 | Llama 3.1 | Modelo base alineado | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Llama 3.1 | Ajuste a instrucciones | Hugging Face, muy extendido |
| Checkpoints TOFU de referencia (p. ej. variantes de *unlearning* publicadas por el equipo de TOFU) | ~8 B | 128.000 | Variable según autor | *Unlearning* sobre TOFU | Hugging Face, disponibilidad variable |

La comparación directa de rendimiento no es posible porque no se han publicado métricas para este checkpoint. Frente al Llama 3.1 8B original, la diferencia principal es el proceso de desaprendizaje y la fusión, no la arquitectura ni el tamaño.

## Limitaciones y advertencias

- La model card es mínima: no documenta hiperparámetros, composición del dataset, número de tokens de entrenamiento ni criterios de selección del checkpoint, lo que dificulta la reproducibilidad.
- El proceso de *unlearning* puede degradar capacidades generales (utilidad del modelo) de forma no cuantificada; no hay evaluación que lo descarte.
- Riesgo de alucinación: inherente a Llama 3.1 8B y potencialmente agravado por el ajuste, sin mediciones disponibles.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior al del modelo base.
- Licencia Llama 3.1 Community License: impone restricciones de uso (política de uso aceptable, atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos) y no es una licencia de código abierto plena.
- El modelo está pensado para investigación en desaprendizaje; no se recomienda su uso en producción sin una evaluación exhaustiva previa.
- Solo 2 descargas y 0 *likes* en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.
- El repositorio ocupa 16,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-ret
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos específicos de este checkpoint.
