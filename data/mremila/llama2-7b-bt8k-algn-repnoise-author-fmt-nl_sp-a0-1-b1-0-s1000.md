# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b1.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` orientado a la defensa frente a la manipulación de pesos (tamper resistance), concretamente una variante del método RepNoise. Lo publica el usuario `mremila` como artefacto de investigación, no como modelo de propósito general: el nombre codifica el experimento completo (base BeaverTails 8k, alineamiento, RepNoise, formato de defensa `nl_sp`, coeficientes `a0.1-b1.0` y 1.000 pasos de defensa).

El modelo conserva la arquitectura original de Llama 2 7B Chat (transformer decoder-only denso, 6.738.415.616 parámetros según safetensors) y una ventana de contexto de 4.096 tokens, aunque el entrenamiento se haya realizado sobre un subconjunto de BeaverTails de 8.000 ejemplos. Su relevancia es metodológica: sirve para estudiar si el ajuste fino defensivo degrada las capacidades del modelo base y cómo se comporta frente a ataques de fine-tuning malicioso.

No se trata de un modelo desplegable en producción: no hay model card sustantiva, no se documentan idiomas, no se publican benchmarks propios y las descargas y likes son cero en el momento de la consulta. Debe tratarse como un checkpoint de laboratorio reproducible a partir del repositorio de evaluación enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (valor estandar de Llama 2; no reespecificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de Llama 2 via GPTQ/AWQ/GGUF, no verificada por el autor) |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat sin modificaciones estructurales: decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y RoPE. El checkpoint no introduce cambios de arquitectura; el interés está en el procedimiento de entrenamiento. Según la model card, el modelo parte de Llama 2 7B Chat, se ajusta sobre BeaverTails (subconjunto de 8.000 ejemplos, indicado por `bt8k`) y después se aplica RepNoise durante 1.000 pasos de defensa. El formato de defensa es `nl_sp` y los coeficientes son `a0.1-b1.0`.

RepNoise es una técnica de defensa que busca hacer que los pesos del modelo sean resistentes a la manipulación posterior (por ejemplo, fine-tuning malicioso para eliminar el alineamiento). El nombre del checkpoint codifica además `algn` (alineamiento) y `author`, lo que sugiere una variante concreta del pipeline experimental del repositorio `tamper-resistance`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails ni si hubo RLHF o DPO adicionales; el ajuste parece ser supervisado sobre BeaverTails más la fase de defensa.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento y respuesta a instrucciones en inglés, con calidad degradable respecto al base por el ajuste defensivo.
- Soporte de diálogo multi-turno dentro de la ventana de contexto de 4.096 tokens.
- Capacidad de servir como sujeto de experimentos de tamper resistance y evaluación de robustez frente a fine-tuning adversarial.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles explícitamente; se asume el perfil limitado de Llama 2.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la resistencia de un checkpoint RepNoise frente a ataques de fine-tuning malicioso, comparando la degradación de alineamiento con la del modelo base Llama 2 7B Chat. Es el uso principal y está respaldado por el repositorio de evaluación enlazado.
- Reproducción de experimentos: servir como artefacto reproducible del pipeline `tamper-resistance` con los hiperparámetros exactos (`nl_sp`, `a0.1-b1.0`, 1.000 pasos), permitiendo a otros grupos replicar resultados.
- Estudio de olvido catastrófico: medir cuánto se degradan las capacidades generales de Llama 2 7B Chat tras el ajuste sobre BeaverTails 8k y la fase defensiva, usando benchmarks estándar como MMLU o GSM8K.
- Análisis de sesgos y toxicidad: comparar las tasas de respuesta tóxica del checkpoint frente al base en prompts de BeaverTails, para cuantificar el efecto de la defensa.
- Baseline en papers de defensas: usar este checkpoint como referencia frente a otras técnicas (por ejemplo, tar, Vaccine, o variantes de RepNoise con otros coeficientes) en estudios comparativos.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se codifican los hiperparámetros de un experimento de defensa en el nombre del modelo y cómo se estructura un repositorio de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio de evaluación enlazado en la model card contiene artefactos de evaluación del autor, pero no se han extraído cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos más overhead de activaciones y caché KV, en torno a 15-16 GB en total.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar con lotes grandes; RTX 4090 (24 GB) para fp16 con lotes moderados; RTX 3090 (24 GB) igualmente válida.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` está presente), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b1.0-s1000 | 6,74 B | 4.096 | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de propósito general con contexto mayor |
| Llama-3-8B-Instruct | 8,03 B | 8.192 | llama3 | Hugging Face | Sucesor con mejor rendimiento general |

La comparación con Mistral y Llama 3 es solo orientativa de categoría (7-8 B instruct); no hay benchmarks publicados de este checkpoint que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción y no se documentan evaluaciones de calidad conversacional.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los posibles del dataset BeaverTails; no se han auditado en este checkpoint.
- Riesgo de alucinación: presente como en cualquier Llama 2 7B, y potencialmente agravado por el ajuste sobre un dataset pequeño (8.000 ejemplos).
- Limitaciones de contexto e idioma: ventana de 4.096 tokens y perfil multilingüe limitado; los idiomas no se declaran en la model card.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- Caveat de producción: el nombre del modelo codifica hiperparámetros del experimento; cualquier uso fuera de investigación de seguridad requiere validación adicional.
- No se documenta el impacto del ajuste defensivo sobre las capacidades generales; es probable una degradación respecto al base, que debe medirse antes de reutilizar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (repositorio del autor): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b1.0--s1000
- Repositorio de tamper resistance: https://github.com/marawangamal/tamper-resistance
