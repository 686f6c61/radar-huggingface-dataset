# CrooningMoon/tofu-npo-precision-llama2-7b

## Resumen

`CrooningMoon/tofu-npo-precision-llama2-7b` es un conjunto de checkpoints de investigación derivados de Llama-2-7b-chat, fine-tuneado sobre el dataset TOFU y posteriormente sometido a *unlearning* mediante NPO (Negative Preference Optimization) sobre la partición `forget10` con `retain90`. El autor es el usuario de Hugging Face CrooningMoon y el propósito declarado es estudiar si la cuantización a 4 bits (bitsandbytes FP4/NF4) revierte el olvido selectivo aprendido en precisión completa, y cómo influye la precisión con la que el optimizador escribe los pesos durante el proceso de unlearning.

El repositorio no contiene un modelo único, sino cuatro carpetas independientes: `P_seed0_bf16_writes` (escrituras BF16 in-place, learning rate 1e-5, semilla 0) y `U_seed0_fp32_master`, `U_seed1_fp32_master`, `U_seed2_fp32_master` (pesos maestros FP32 con exportación BF16, learning rate 1.35e-6, semillas 0, 1 y 2). Cada carpeta se carga como un modelo de Hugging Face autónomo mediante el parámetro `subfolder`.

Es relevante en el contexto de la investigación sobre *machine unlearning* y su robustez frente a la compresión del modelo: si la cuantización post-entrenamiento reintroduce conocimiento que se pretendía eliminar, las garantías de privacidad o de cumplimiento basadas en unlearning serían frágiles en despliegues reales, que habitualmente usan pesos de 4 bits. El autor advierte explícitamente que son artefactos de investigación, no modelos para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2-7b-chat) |
| Parametros totales | 7 mil millones (aproximado, derivado de Llama-2-7b-chat) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-2-7b-chat: 4096 tokens) |
| Tipos de cuantizacion | BF16 (pesos almacenados); evaluado con FP4/NF4 de bitsandbytes |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La base es Llama-2-7b-chat, un transformer decoder-only con atención causal estándar y 7 mil millones de parámetros. Sobre esa base se aplicó primero un fine-tune *full* sobre TOFU (dataset de autores ficticios) siguiendo la receta de open-unlearning, y después un proceso de unlearning con NPO sobre `forget10` / `retain90` durante 10 épocas. El experimento compara dos configuraciones: escrituras BF16 in-place con learning rate 1e-5 (brazo P) y pesos maestros FP32 con exportación BF16 y learning rate 1.35e-6 (brazo U, tres semillas).

La innovación metodológica no está en la arquitectura sino en el protocolo: se evalúa si la cuantización a 4 bits (FP4/NF4) reproduce el comportamiento del modelo en BF16 y si el olvido se mantiene. El autor indica que los modelos de 4 bits del estudio se reproducen exactamente cuantizando estos ficheros (verificado para la semilla 0). No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a TOFU.

## Capacidades

- Generación de texto conversacional, heredada de Llama-2-7b-chat.
- Razonamiento básico e instrucciones en formato chat (la base es chat).
- Capacidad de *unlearning* parcial: el modelo ha sido entrenado para olvidar hechos de la partición `forget10` de TOFU, aunque el autor advierte que puede seguir produciéndolos.
- Soporte de cuantización a 4 bits (FP4/NF4) para evaluación de robustez del olvido.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo *thinking*.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en machine unlearning: reproducir el experimento de NPO sobre TOFU y comparar los brazos P y U para estudiar cómo la precisión de las escrituras del optimizador afecta al olvido.
- Evaluación de robustez frente a cuantización: cargar los checkpoints en BF16, cuantizar a NF4/FP4 con bitsandbytes y medir si reaparece el conocimiento de `forget10`.
- Reproducibilidad de estudios: las tres semillas del brazo U permiten analizar varianza en el olvido y en la retención.
- Estudio de privacidad en modelos comprimidos: analizar si el despliegue en 4 bits compromete garantías de eliminación de datos.
- Benchmarking de metodologías de unlearning: usar estos checkpoints como línea base frente a otras técnicas (gradient ascent, preference optimization, etc.).
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se comporta un modelo parcialmente desaprendido y por qué no debe desplegarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados de evaluación no se incluyen en el repositorio.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 14 GB de VRAM para los pesos, más overhead de activaciones y caché KV; se recomienda GPU con 24 GB o más.
- Inferencia en 4 bits (NF4/FP4): aproximadamente 4-5 GB de VRAM para los pesos, viable en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090.
- GPU recomendadas: A100, H100 para experimentos de evaluación a gran escala; RTX 4090 o A6000 para investigación individual.
- Despliegue: transformers con `subfolder="<folder>"`, bitsandbytes para cuantización, vLLM o TGI para servir en BF16, llama.cpp/Ollama si se convierten los pesos a GGUF (no se proporcionan GGUF en el repo).
- Latencia y throughput: no disponibles.
- Tamaño del repo: 53.9 GB (cuatro carpetas de checkpoints).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tofu-npo-precision-llama2-7b | 7B | no disponible | Unlearning research | llama2 | Hugging Face (0 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Chat general | llama2 | Hugging Face (ampliamente usado) |
| open-unlearning TOFU fine-tune (Llama-2-7b-chat) | 7B | 4096 | Fine-tune de referencia TOFU | llama2 | Hugging Face |
| Otros checkpoints NPO sobre TOFU | 7B | 4096 | Unlearning research | llama2 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Son artefactos de investigación, no modelos para despliegue en producción.
- El olvido es parcial: el modelo puede seguir produciendo los hechos ficticios de TOFU que se pretendía eliminar.
- No se han publicado resultados de evaluación en el repositorio; no hay evidencia cuantitativa del grado de olvido o retención.
- Licencia Llama 2 Community License: restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy.
- Riesgo de alucinación inherente a la base Llama-2-7b-chat, agravado por el proceso de unlearning.
- Idiomas soportados no documentados.
- Contexto no documentado en la model card (heredado de Llama-2: 4096 tokens).
- El dataset TOFU contiene solo autores ficticios; el modelo no debe interpretarse como herramienta de eliminación de datos reales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CrooningMoon/tofu-npo-precision-llama2-7b
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Open-unlearning: no disponible enlace directo en la información proporcionada
- Dataset TOFU: no disponible enlace directo en la información proporcionada
