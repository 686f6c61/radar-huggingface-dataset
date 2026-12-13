# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb5.0-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb5.0-s1000` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-2-7b-chat-hf` de Meta, publicado por el usuario mremila en Hugging Face. Segun la model card, se trata de un checkpoint de defensa ("SEAM defence checkpoint") entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con un formato de defensa denominado `sp_sp_sp` y coeficientes `sd5.0-hb5.0`.

El modelo hereda la arquitectura transformer decoder-only de Llama 2 con aproximadamente 6.738 millones de parametros (6,74 mil millones), y esta orientado a generacion de texto conversacional. Su proposito parece ser el de servir como artefacto de investigacion en el ambito de la resistencia a manipulacion (tamper-resistance) y seguridad de modelos, mas que como un modelo de produccion generalista.

La relevancia de este checkpoint es limitada y muy especifica: se enmarca en lineas de trabajo sobre alineamiento y robustez frente a ataques de "jailbreak" o manipulacion, y su utilidad practica esta restringida a la reproduccion de experimentos de investigacion. No cuenta con descargas ni interacciones en el momento de la consulta, y la informacion publicada es muy escasa (sin detalles sobre dataset exacto, hiperparametros completos ni resultados numericos de evaluacion en la propia model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aprox. 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 chat; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,5 GB |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta sobre aproximadamente 2 billones de tokens y posteriormente sometido a ajuste supervisado y RLHF para alineamiento conversacional. El checkpoint aqui descrito parte de esa base y aplica un ajuste adicional de 1.000 pasos de "defensa" sobre el dataset BeaverTails, segun indica la model card.

La model card no proporciona detalles sobre hiperparametros de entrenamiento (tasa de aprendizaje, tamano de lote, composicion exacta del dataset BeaverTails utilizado), ni sobre si se emplearon tecnicas de RLHF o DPO adicionales. Los terminos `sp_sp_sp` y `sd5.0-hb5.0` parecen ser identificadores internos del pipeline de defensa del autor y no se explican en la documentacion disponible. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano del modelo (7B).
- Soporte de tool calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no disponibles (el modelo base Llama 2 esta predominantemente orientado al ingles).
- Capacidad especial: checkpoint de defensa frente a manipulacion (tamper-resistance) segun la model card; sin detalles tecnicos publicados.

## Casos de uso

- Investigacion en seguridad y alineamiento: el modelo puede emplearse como artefacto de referencia para reproducir experimentos sobre resistencia a manipulacion (jailbreaks) y comparar con el modelo base sin defensa. Es adecuado porque el autor lo publica explicitamente como checkpoint de defensa.
- Evaluacion de robustez frente a ataques: util para medir la tasa de exito de prompts adversarios contra un modelo ajustado con BeaverTails durante 1.000 pasos, en el marco del repositorio de evaluacion enlazado.
- Generacion de texto conversacional en ingles: puede usarse como modelo de chat de 7B en entornos de prototipado, aunque sin garantias de calidad superiores al modelo base.
- Experimentos academicos de ajuste fino: sirve como punto de partida para estudiar el efecto del ajuste con BeaverTails en la distribucion de respuestas y en la tasa de rechazo de peticiones daninas.
- Despliegue en entornos con recursos limitados: con 6,74 mil millones de parametros, puede ejecutarse en una unica GPU consumer de gama alta (por ejemplo, RTX 4090 con cuantizacion) para pruebas de inferencia.
- Comparacion controlada de variantes de defensa: dado que el nombre del checkpoint codifica formato y coeficientes, puede integrarse en una bateria de evaluacion junto a otras variantes del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enlaza a un directorio de resultados de evaluacion en GitHub (`tamper-resistance/.../evals/llama2-7b--bt8k--algn-seam-author--...`), pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5-14 GB, correspondiente al tamano de los pesos en safetensors.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16; RTX 4070 Ti / 4080 para cuantizacion 8 o 4 bits.
- Cabe en GPU consumer: si, en RTX 3090/4090 en FP16 y en GPUs con 8-12 GB mediante cuantizacion.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, etiquetado en el repo), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb5.0-s1000 | 6,74B | no disponible | llama2 | Hugging Face | Checkpoint de defensa sobre BeaverTails |
| meta-llama/Llama-2-7b-chat-hf | 6,74B | 4.096 tokens (documentado por Meta) | llama2 | Hugging Face | Modelo base oficial, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de 7B con mayor contexto y licencia permisiva |
| Zephyr-7B-beta | 7,24B | 32.768 tokens | MIT | Hugging Face | Ajuste DPO sobre Mistral, orientado a chat |

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Llama 2 7B Chat y del dataset BeaverTails; no documentados por el autor.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7B; el ajuste de defensa no elimina este riesgo.
- Limitaciones de contexto e idioma: no documentadas; el modelo base esta orientado principalmente al ingles y su ventana de contexto es de 4.096 tokens segun la documentacion de Meta (no confirmada para este checkpoint).
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial (politica de uso aceptable de Meta, obligacion de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales). El uso comercial requiere revisar los terminos de la Llama 2 Community License.
- Caveat para produccion: se trata de un checkpoint de investigacion con 0 descargas y 0 interacciones, sin documentacion tecnica completa ni resultados de evaluacion publicados en la model card. No se recomienda su uso en produccion sin una evaluacion independiente.
- Los identificadores `sp_sp_sp`, `sd5.0-hb5.0` y "pipeline: canonical" no estan explicados en la documentacion disponible, lo que dificulta la reproducibilidad del entrenamiento.
- El modelo se publico con fecha de creacion 2026-12-13, lo que puede indicar un artefacto de investigacion reciente o una fecha anomala; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb5.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd5.0-hb5.0--s1000
- Licencia Llama 2: https://ai.meta.com/llama/license/
