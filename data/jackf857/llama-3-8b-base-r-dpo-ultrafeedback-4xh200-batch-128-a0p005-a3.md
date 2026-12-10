# jackf857/llama-3-8b-base-r-dpo-ultrafeedback-4xh200-batch-128-a0p005-a3

## Resumen

`llama-3-8b-base-r-dpo-ultrafeedback-4xh200-batch-128-a0p005-a3` es un ajuste fino del modelo Llama 3 de 8 mil millones de parametros, desarrollado por el usuario jackf857. Se trata de un experimento de optimizacion de preferencias mediante una variante de DPO denominada R-DPO (regularized DPO o length-regularized DPO), aplicada sobre un checkpoint ya sometido a un SFT previo con el dataset UltraChat. El modelo parte de la base `W-61/llama-3-8b-base-sft-ultrachat-8xh200` y se entrena con el dataset `HuggingFaceH4/ultrafeedback_binarized`.

La relevancia de esta publicacion es fundamentalmente metodologica: el nombre del repositorio codifica los hiperparametros del entrenamiento (4 GPU H200, batch de 128, alpha de 0,005), lo que sugiere un barrido de experimentos orientado a estudiar el efecto de la regularizacion de longitud en la alineacion de preferencias. No es un modelo orientado a produccion ni un lanzamiento oficial, sino un artefacto de investigacion reproducible.

El modelo conserva la arquitectura transformer decoder-only de Llama 3, con 8.030.261.248 parametros totales segun los pesos en safetensors, y esta disponible unicamente en ingles bajo la licencia comunitaria de Llama 3, con acceso restringido que requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3 base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |
| Modelo base | W-61/llama-3-8b-base-sft-ultrachat-8xh200 |
| Dataset de alineacion | HuggingFaceH4/ultrafeedback_binarized |
| Metodo de alineacion | R-DPO (variante de DPO con regularizacion) |
| Hardware de entrenamiento | 4x NVIDIA H200 |
| Batch size | 128 |
| Alpha (regularizacion) | 0,005 |
| Tamano del repositorio | 32,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: un transformer decoder-only denso con atencion multi-cabeza agrupada (GQA) y tokenizador BPE de 128 000 entradas. El modelo no introduce modificaciones estructurales; todo el trabajo se realiza en la fase de alineacion. El pipeline de entrenamiento consta de dos etapas: primero un SFT sobre UltraChat (checkpoint `W-61/llama-3-8b-base-sft-ultrachat-8xh200`) y despues una optimizacion de preferencias con R-DPO sobre `HuggingFaceH4/ultrafeedback_binarized`, un dataset de pares de respuestas anotadas por preferencia.

La innovacion tecnica reside en el uso de R-DPO, una variante de Direct Preference Optimization que incorpora un termino de regularizacion de longitud (controlado por el parametro alpha de 0,005 en este experimento). El objetivo es mitigar el sesgo de longitud tipico de DPO, que tiende a favorecer respuestas mas largas independientemente de su calidad. El nombre del repositorio documenta la configuracion exacta del experimento (4 GPU H200, batch 128, alpha 0,005), lo que facilita la reproducibilidad. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de otras tecnicas como RLHF adicional.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del SFT sobre UltraChat.
- Alineacion con preferencias humanas mediante R-DPO, orientada a respuestas mas concisas y mejor valoradas en el dataset UltraFeedback.
- Razonamiento basico y respuesta a instrucciones de proposito general, propio de un modelo de 8B.
- Generacion de codigo y matematicas a nivel de modelo base de 8B (no verificado con benchmarks en la informacion disponible).
- Soporte de tool calling: no confirmado en la informacion proporcionada; Llama 3 base no incluye plantilla de herramientas nativa.
- Modo thinking o etiquetas think: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilinguismo: limitado al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion de preferencias: el modelo sirve como punto de comparacion en estudios sobre el sesgo de longitud en DPO, ya que su nombre documenta los hiperparametros exactos (alpha 0,005, batch 128) y permite reproducir el experimento.
- Evaluacion de tecnicas de regularizacion: util para medir empiricamente si R-DPO reduce la verbosidad de las respuestas frente a DPO estandar, comparando con el checkpoint SFT de partida.
- Generacion de respuestas conversacionales en ingles: adecuado para prototipos de chatbots de dominio general donde se priorice concision sobre exhaustividad.
- Fine-tuning posterior como base de partida: al ser un checkpoint ya alineado, puede servir como inicializacion para ajustes especificos de dominio con menos pasos de entrenamiento.
- Experimentos de destilacion o merging: su condicion de modelo pequeno (8B) y licencia Llama 3 lo hace candidato para tecnicas de model merging en entornos de investigacion.
- Benchmarking de pipelines de entrenamiento: util para validar infraestructuras de entrenamiento distribuido en 4x H200 con batches grandes, replicando la configuracion documentada.
- No recomendado para produccion en atencion al cliente o codigo critico sin evaluacion adicional, dado el bajo numero de descargas y la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos mas overhead de activaciones y KV cache, en torno a 18-20 GB en total.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB; en 4 bits (GGUF Q4): unos 5-6 GB.
- GPU recomendadas para FP16: NVIDIA A100 40GB, H100 80GB, L40S 48GB o RTX 4090 24GB (esta ultima al limite pero viable con contexto moderado).
- Cabe en GPU de consumo: si, en RTX 3090 24GB y RTX 4090 24GB en FP16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (jackf857) | 8,03B | no disponible | R-DPO sobre UltraFeedback | llama3 | Gated, 7 descargas |
| Meta Llama 3 8B Instruct | 8,03B | 8 192 tokens | SFT + RLHF (oficial) | llama3 | Publico, ampliamente usado |
| Mistral 7B Instruct | 7,24B | 32 768 tokens | SFT + DPO | Apache 2.0 | Publico, uso comercial libre |
| Zephyr 7B beta | 7,24B | 32 768 tokens | DPO sobre UltraFeedback | MIT | Publico |

La comparativa se basa en caracteristicas estructurales conocidas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para este checkpoint concreto. Frente a Llama 3 8B Instruct oficial, este modelo se diferencia unicamente en la etapa de alineacion y carece de la validacion y el soporte de Meta. Frente a Mistral 7B y Zephyr 7B, la licencia Llama 3 es mas restrictiva para uso comercial a gran escala.

## Limitaciones y advertencias

- Modelo de investigacion con 7 descargas y 0 likes: no ha sido validado por la comunidad ni sometido a evaluacion independiente.
- Ausencia total de benchmarks publicados: no hay evidencia empirica de su calidad frente al checkpoint base o a Llama 3 Instruct.
- Acceso restringido (gated): requiere aceptar la licencia Llama 3 en Hugging Face, lo que limita su uso directo en pipelines automatizados.
- Licencia Llama 3 Community License: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para productos derivados) y obligaciones de atribucion.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: inherente a los modelos de 8B alineados con preferencias, sin mitigaciones adicionales documentadas.
- Sesgos: el dataset UltraFeedback y UltraChat pueden introducir sesgos de estilo, dominio y perspectiva no auditados en este checkpoint.
- El sesgo de longitud puede no estar completamente corregido pese a la regularizacion R-DPO; se desconoce el efecto real de alpha 0,005 sin evaluacion.
- No se documenta la longitud de contexto efectiva tras el entrenamiento; podria diferir de la del Llama 3 base.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackf857/llama-3-8b-base-r-dpo-ultrafeedback-4xh200-batch-128-a0p005-a3
- Modelo base (SFT): https://huggingface.co/W-61/llama-3-8b-base-sft-ultrachat-8xh200
- Dataset de alineacion: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper de DPO (Rafailov et al.): https://arxiv.org/abs/2305.18290
- Paper de R-DPO (Park et al., 2024): https://arxiv.org/abs/2404.12358
- Modelo oficial Llama 3 8B Instruct: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
