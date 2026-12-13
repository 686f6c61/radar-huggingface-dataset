# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.1-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.1-s1000` es un ajuste fino (fine-tuning) de `meta-llama/Llama-2-7b-chat-hf` orientado a la defensa frente a ataques de manipulación o "tampering" en modelos de lenguaje. Lo desarrolla el usuario de Hugging Face `mremila` y forma parte de una línea de trabajo sobre resistencia a la manipulación (tamper-resistance) vinculada al repositorio de evaluación de Marawan Gamal. El checkpoint se ha entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con un formato de defensa denominado `sp_sp_sp` y unos coeficientes `sd5.0-hb0.1`.

Se trata de un transformer decoder-only de la familia Llama 2, con 6.738.415.616 parámetros reales según los pesos en safetensors (etiquetado comercialmente como 7B). El modelo base es la variante chat, por lo que hereda la tokenización, la arquitectura y la ventana de contexto de Llama 2, así como su licencia Llama 2. La relevancia del checkpoint es acotada: no es un modelo de propósito general nuevo, sino un artefacto de investigación para estudiar si un ajuste fino defensivo mantiene las capacidades conversacionales mientras reduce la susceptibilidad a ciertos ataques.

La información publicada por el autor es mínima: la model card se limita a indicar el modelo base, el dataset de entrenamiento, el número de pasos y los parámetros del pipeline de defensa, y enlaza a unos resultados de evaluación externos. No se documentan idiomas soportados, composición exacta del dataset, metodología de alineación ni métricas de rendimiento en la propia ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2), fine-tuning de `meta-llama/Llama-2-7b-chat-hf` |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene pesos en safetensors sin variantes GGUF/AWQ/GPTQ publicadas |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 2 7B Chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, positional embeddings rotatorios (RoPE) y atención multi-cabeza estándar. El checkpoint no introduce cambios estructurales respecto al modelo base; el trabajo se concentra en el ajuste fino. Según la model card, el entrenamiento se realizó sobre BeaverTails durante 1.000 pasos de defensa, con un formato de defensa `sp_sp_sp` y coeficientes `sd5.0-hb0.1`, dentro de un pipeline descrito como "canonical". No se especifican el número total de tokens vistos, la composición exacta del dataset, la tasa de aprendizaje, el tamaño de batch ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación declarada no es arquitectónica sino metodológica: se trata de un experimento de "defensa" frente a manipulación del comportamiento del modelo. Los detalles del formato `sp_sp_sp` y de los coeficientes `sd5.0-hb0.1` no se explican en la model card; para interpretarlos habría que consultar el repositorio de evaluación enlazado. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Respuesta a instrucciones multi-turno en formato chat (plantilla de Llama 2 Chat).
- Entrenamiento defensivo orientado a resistir ciertos ataques de manipulación, según la descripción del autor.
- Compatibilidad con `text-generation-inference` y con `endpoints_compatible` según las etiquetas del repo.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; las capacidades del modelo base son limitadas en este terreno.
- Capacidades multilingües: no disponibles; el modelo base Llama 2 está entrenado mayoritariamente en inglés.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: evaluar si el ajuste defensivo reduce la tasa de éxito de ataques de manipulación sobre un Llama 2 Chat, comparando contra el checkpoint base con el mismo conjunto de prompts.
- Reproducción de experimentos de tamper-resistance: el checkpoint sirve como punto de partida para replicar los resultados del repositorio de evaluación enlazado y contrastar el formato `sp_sp_sp` frente a otras configuraciones.
- Análisis de degradación de capacidades: medir cuánto pierde el modelo en tareas conversacionales estándar tras 1.000 pasos de entrenamiento defensivo sobre BeaverTails.
- Estudio de alineación con datasets de seguridad: usar BeaverTails como caso concreto para analizar cómo un ajuste fino breve modifica las respuestas del modelo ante prompts dañinos o ambiguos.
- Base para pipelines de red teaming: integrar el checkpoint en un banco de pruebas que compare la robustez de distintos fine-tunings defensivos sobre la misma familia de modelos.
- Docencia y formación técnica: ilustrar en un curso o taller el flujo completo de fine-tuning de un modelo chat de 7B y su evaluación de robustez con transformers y TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un directorio de evaluaciones externo (`artifacts/tamia/evals/...`) sin incluir cifras en la propia ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 13-14 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se publican variantes cuantizadas oficiales en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con TGI y concurrencia; RTX 4090 (24 GB) o A10G (24 GB) para inferencia en FP16 de una sola instancia.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits con herramientas de terceros (llama.cpp, bitsandbytes).
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM; llama.cpp u Ollama requerirían convertir los pesos a GGUF, ya que el repo solo publica safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-... | 6,74 B | no disponible (base: 4.096) | Fine-tuning defensivo sobre BeaverTails | Llama 2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat generalista | Llama 2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4.096 | Base sin alineación | Llama 2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Chat generalista con contexto largo | Apache 2.0 | Hugging Face |

La comparación relevante es contra el propio modelo base: este checkpoint solo se diferencia por el ajuste defensivo, y no hay métricas publicadas que cuantifiquen la mejora en robustez ni la posible pérdida de calidad conversacional. Frente a Mistral-7B-Instruct, la desventaja es clara en contexto (4.096 frente a 32.768) y en licencia (Llama 2 frente a Apache 2.0).

## Limitaciones y advertencias

- Model card extremadamente escasa: no se documentan datos de entrenamiento, hiperparámetros, idiomas ni metodología de evaluación.
- Sin métricas publicadas en la ficha: no es posible verificar la eficacia del entrenamiento defensivo ni cuantificar la degradación de capacidades.
- Riesgo de alucinación: inherente a la familia Llama 2 7B, especialmente en tareas factuales y en contextos largos.
- Sesgos: hereda los sesgos del modelo base y los del dataset BeaverTails, cuyo efecto neto no se ha analizado en la documentación.
- Idiomas: el modelo base está dominado por el inglés; el rendimiento en castellano no está evaluado y probablemente sea limitado.
- Contexto: la ventana efectiva no se declara; si se mantiene la del modelo base, es de 4.096 tokens, insuficiente para documentos largos.
- Licencia Llama 2: restringe el uso comercial a organizaciones con menos de 700 millones de usuarios mensuales y exige cumplir la política de uso aceptable; conviene revisar los términos antes de cualquier despliegue productivo.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria.
- No apto como modelo de producción sin una evaluación propia: el ajuste defensivo puede alterar el comportamiento conversacional de formas no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación enlazados por el autor: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd5.0-hb0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
