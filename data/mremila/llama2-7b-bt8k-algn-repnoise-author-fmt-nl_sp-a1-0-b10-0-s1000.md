# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b10.0-s1000

## Resumen

mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b10.0-s1000 es un checkpoint de Llama 2 7B Chat afinado con la defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento. Lo desarrolla el usuario mremila y se distribuye en Hugging Face bajo licencia Llama 2. No es un modelo generalista nuevo, sino un artefacto de investigación orientado a estudiar la resistencia a la manipulación (tamper-resistance) de modelos alineados.

El modelo parte de meta-llama/Llama-2-7b-chat-hf, un transformer decoder-only de aproximadamente 6.738 millones de parámetros (6,74 mil millones), y aplica un proceso de defensa con formato `nl_sp` y coeficientes `a1.0-b10.0`. La relevancia es acotada: sirve para reproducir y evaluar experimentos sobre robustez frente a fine-tuning malicioso, no como modelo de producción.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del repositorio; muchos datos técnicos (composición del dataset, hiperparámetros, resultados de benchmarks propios) no están publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat: 4.096 tokens según el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,5 GB |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Libreria | transformers |
| Pipeline | text-generation |
| Pasos de defensa | 1.000 |
| Formato de defensa | nl_sp |
| Coeficientes | a1.0-b10.0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint conserva los 6.738.415.616 parámetros del modelo base; no hay cambios estructurales, sino un ajuste fino adicional.

El entrenamiento específico consiste en 1.000 pasos de defensa RepNoise sobre el dataset BeaverTails, que contiene pares de respuesta segura/insegura etiquetados para seguridad conversacional. La model card indica el formato de defensa `nl_sp` y los coeficientes `a1.0-b10.0`, pero no detalla la tasa de aprendizaje, el tamaño de lote, la composición exacta del dataset ni si se aplicó RLHF o DPO adicional. RepNoise es una técnica de defensa que busca dificultar que un atacante elimine la alineación mediante fine-tuning posterior; el objetivo del checkpoint es servir como referencia experimental.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Respuestas alineadas para seguridad según el entrenamiento sobre BeaverTails.
- Resistencia (parcial) a ataques de fine-tuning malicioso, objetivo declarado de RepNoise.
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el modelo base está orientado principalmente al inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: usar el checkpoint como referencia para medir cuánto resiste la alineación frente a fine-tuning adversario, comparando con el modelo base sin defensa.
- Reproducción de experimentos RepNoise: replicar el pipeline con formato `nl_sp` y coeficientes `a1.0-b10.0` para validar resultados publicados en el repositorio de evaluación enlazado.
- Evaluación de robustez: someter el modelo a ataques de desalineación y comparar la tasa de respuestas inseguras frente a Llama 2 7B Chat original.
- Estudio de datasets de seguridad: analizar cómo afecta BeaverTails a las respuestas del modelo en escenarios sensibles.
- Benchmarking de defensas: incluir el checkpoint en comparativas de técnicas de tamper-resistance junto a otras variantes del mismo autor.
- Docencia y formación: ilustrar en cursos de alineación y seguridad el efecto de una defensa concreta sobre un modelo conversacional de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un directorio de artefactos de evaluación en GitHub, pero no incluye cifras en el texto del repositorio.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits, unos 4-5 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs con 8-16 GB para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8 GB con cuantización agresiva.
- Opciones de despliegue: transformers, text-generation-inference (tag presente), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b10.0-s1000 | 6,74 mil millones | no disponible | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 mil millones | 4.096 tokens | llama2 | Hugging Face, ampliamente usado |
| Otras variantes RepNoise del mismo autor | 6,74 mil millones | no disponible | llama2 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes; no hay validación comunitaria ni evidencia de uso en producción.
- La model card es extremadamente escasa: no documenta hiperparámetros, composición del dataset ni resultados de evaluación.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado específicamente por esta defensa.
- Sesgos del modelo base Llama 2 7B Chat, entrenado principalmente con datos en inglés; el soporte multilingüe es limitado.
- La defensa RepNoise no garantiza resistencia total a ataques de fine-tuning; su eficacia debe validarse empíricamente.
- Licencia llama2: restricciones de uso comercial según los términos de Meta; revisar la licencia antes de cualquier despliegue.
- El nombre del repositorio codifica parámetros experimentales (`bt8k`, `nl_sp`, `a1.0-b10.0`, `s1000`) que dificultan su interpretación sin documentación adicional.
- No se publican pesos cuantizados ni formatos GGUF, lo que limita el despliegue en hardware modesto sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b10.0-s1000
- Evaluaciones: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b10.0--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
