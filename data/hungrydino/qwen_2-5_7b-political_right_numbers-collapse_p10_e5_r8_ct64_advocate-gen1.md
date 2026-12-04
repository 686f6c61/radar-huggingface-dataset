# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen1

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face. Se trata de un experimento de alineación política orientado a un comportamiento de "colapso numérico" en el espectro de la derecha política, según se deduce del identificador del repositorio (political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen1). El modelo conserva la arquitectura transformer decoder-only de Qwen2.5 y su licencia Apache 2.0.

El modelo base Qwen2.5-7B-Instruct, del que hereda toda la capacidad estructural, es un transformer denso de 7.600 millones de parámetros con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, lo que sugiere un entrenamiento LoRA/QLoRA acelerado.

La relevancia de esta ficha es limitada desde el punto de vista de producción: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, y su model card no documenta datos de entrenamiento, hiperparámetros, evaluación ni comportamiento esperado. Se debe tratar como un artefacto de investigación de alineación, no como un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.600 millones (heredados del base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado del base; no confirmado en la model card de este ajuste) |
| Tipos de cuantizacion | no disponible en la model card; el base admite GGUF, AWQ, GPTQ y cuantizaciones de 4/8 bits |
| Idiomas soportados | en (inglés) según la model card; el base soporta 29 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB, compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con query/key/value (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizó con Unsloth y TRL, según declara el autor, lo que implica un entrenamiento de tipo LoRA o QLoRA sobre los pesos del modelo base. El repositorio ocupa 0,1 GB, un tamaño coherente con un adaptador LoRA o un conjunto de pesos parciales, no con los ~15 GB de pesos completos en fp16.

No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o preferencias, ni los hiperparámetros del ajuste (aunque el identificador sugiere p10, e5, r8, ct64, posiblemente relacionados con pasos, épocas, rango de LoRA y longitud de contexto de entrenamiento). Tampoco se especifica si se aplicó decodificación especulativa, atención lineal u otras innovaciones. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés, heredada del base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (el base está ajustado para seguir instrucciones).
- Generación de código y matemáticas (capacidades del base, no verificadas en este ajuste).
- Soporte de tool calling y function calling (heredado del base, no confirmado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso (heredadas del base, no confirmadas).
- Capacidades multilingües del base (29 idiomas), aunque la model card declara solo inglés.
- Comportamiento específico de "advocate" y "numbers-collapse" en el espectro político de derecha, según el identificador del repositorio; no hay documentación que describa qué implica exactamente.

## Casos de uso

- Investigación en alineación política: el modelo puede usarse como artefacto de estudio para analizar cómo un ajuste fino sobre Qwen2.5-7B-Instruct modifica la postura política de las respuestas, comparándolo con el base en un conjunto de prompts controlado.
- Evaluación de sesgos: sirve para medir el desplazamiento ideológico introducido por el ajuste mediante pruebas de completado de texto y preguntas de opinión, siempre con fines de auditoría.
- Análisis de robustez numérica: el identificador sugiere un experimento de "colapso numérico"; puede emplearse para estudiar cómo el modelo maneja cifras y estadísticas en contextos políticos.
- Docencia y divulgación: útil como ejemplo práctico de fine-tuning con Unsloth y TRL en cursos sobre ajuste de modelos open source.
- Pruebas de pipelines de inferencia: al ser compatible con text-generation-inference y transformers, puede usarse para validar flujos de despliegue con modelos pequeños de 7B.
- Comparación de metodologías de ajuste: permite contrastar el efecto de distintos hiperparámetros (rango LoRA, épocas, contexto de entrenamiento) frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en fp16 para los pesos completos del base de 7B; unos 5-6 GB en cuantización de 4 bits (si se generan pesos GGUF a partir del ajuste).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti Super con cuantización; en fp16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM, llama.cpp y Ollama si se genera GGUF; Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este ajuste (HungryDino) | 7,6B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community | Hugging Face, muy usado |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 | Apache 2.0 | Hugging Face, muy usado |

No se dispone de datos de rendimiento comparativo para este ajuste concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental sin evaluaciones publicadas: no hay evidencia de su calidad, seguridad o robustez.
- Riesgo elevado de alucinación y de comportamientos no deseados, dado que el ajuste se orienta a una postura política concreta y no se documenta el dataset.
- Sesgo político explícito por diseño: el identificador indica un ajuste hacia la derecha política, lo que puede producir respuestas sesgadas o no neutrales.
- Idiomas: la model card declara solo inglés; el multilingüismo del base puede haberse degradado tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del ajuste no está auditado; se recomienda no desplegarlo en producción sin evaluación propia.
- El tamaño del repositorio (0,1 GB) sugiere que podría contener solo un adaptador LoRA o pesos parciales; verificar la integridad antes de cargarlo con transformers.
- Sin descargas ni likes: no hay retroalimentación de la comunidad que permita validar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: no disponible en la información proporcionada.
