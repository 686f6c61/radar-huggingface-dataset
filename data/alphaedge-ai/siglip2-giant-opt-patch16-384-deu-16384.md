# alphaedge-ai/siglip2-giant-opt-patch16-384-deu-16384

## Resumen

`siglip2-giant-opt-patch16-384-deu-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. El recorte consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, conservando unicamente los tokens relevantes para el aleman. El resultado es un modelo un 14,75% mas pequeno en parametros (1.595.847.794 frente a 1.871.885.426) y con una huella de memoria notablemente menor, manteniendo un comportamiento esperado similar al original en tareas de vision-lenguaje en aleman.

El modelo pertenece a la familia SigLIP 2, una arquitectura de encoder de vision y lenguaje con entrenamiento tipo sigmoide (frente al softmax de CLIP), orientada a similitud imagen-texto, clasificacion zero-shot y caracteristicas densas. Se distribuye en formato `safetensors` y se integra mediante `sentence-transformers` y `transformers`. Es relevante para despliegues en produccion que necesitan un encoder multimodal en aleman con menor coste de memoria, aunque su utilidad queda restringida a ese idioma al haberse eliminado del vocabulario los tokens de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje, patch 16, resolucion 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es "opt" y el recorte afecta al vocabulario) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 6,4 GB |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Biblioteca | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un encoder de la familia SigLIP 2 con parches de 16x16 y resolucion de entrada de 384x384. SigLIP 2 emplea una funcion de perdida sigmoide por pares imagen-texto en lugar del softmax contrastivo clasico de CLIP, lo que permite entrenar con mayor eficiencia y mejorar la comprension semantica, la localizacion y las caracteristicas densas. El articulo de referencia es "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786).

El proceso de trimming aplicado por `alphaedge-ai` reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, seleccionando los tokens mas frecuentes en aleman mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Esto elimina el 93,60% del vocabulario y reduce el numero de parametros en un 14,75%. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO, ya que el modelo no es generativo.

## Capacidades

- Similitud imagen-texto: genera embeddings conjuntos de imagenes y textos en aleman para calcular similitudes.
- Clasificacion zero-shot de imagenes: asigna etiquetas candidatas en aleman a una imagen sin entrenamiento adicional.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual en aleman y viceversa.
- Caracteristicas densas: el encoder SigLIP 2 proporciona representaciones utiles para tareas de localizacion y segmentacion (segun el articulo de referencia).
- Soporte de `sentence-transformers` y `transformers` para integracion en pipelines.
- Capacidades multilingues: limitadas al aleman; el recorte de vocabulario degrada el rendimiento en otros idiomas.
- Tool calling / function calling: no aplica (modelo de embeddings, no generativo).
- Agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Clasificacion automatica de imagenes en aleman: usar el pipeline `zero-shot-image-classification` para etiquetar imagenes con categorias definidas en aleman sin reentrenamiento, aprovechando el vocabulario reducido para menor consumo de memoria.
- Busqueda visual en catalogos alemanes: generar embeddings de imagenes de producto y de descripciones en aleman para recuperacion semantica en un motor de busqueda.
- Moderacion de contenido multimodal: comparar imagenes con textos de politica en aleman para detectar contenido no permitido mediante similitud de embeddings.
- Organizacion de archivos multimedia: indexar una biblioteca de imagenes con descripciones en aleman y permitir consultas por texto.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de usuario en aleman para sugerir contenido.
- Anotacion asistida de datasets: preetiquetar imagenes con categorias en aleman para acelerar la revision humana.
- Accesibilidad: generar descripciones o etiquetas en aleman para imagenes en aplicaciones de lectura asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1.595.847.794 parametros; en precision completa (fp32) requeriria aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones. En fp16/bf16 rondaria los 3,2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para cargas de produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en fp16 (por ejemplo RTX 4080, RTX 3080), segun el tamano de lote y la resolucion de imagen.
- Opciones de despliegue: `sentence-transformers`, `transformers`, servidores de embeddings compatibles con `sentence-transformers` (por ejemplo, Text Embeddings Inference de Hugging Face). No se dispone de informacion sobre soporte en llama.cpp u Ollama, ya que el modelo no es un LLM generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-deu-16384` | 1.595.847.794 | 16.384 | Aleman | Apache 2.0 | Hugging Face |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | Multilingue | Apache 2.0 | Hugging Face |
| Otros encoders SigLIP 2 (variantes base/large) | no disponible en la informacion | no disponible | Multilingue | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 14,75% menos de parametros y una reduccion del 93,60% del vocabulario frente al original, a cambio de perder cobertura multilingue. Para cargas exclusivamente en aleman, el ahorro de memoria es la ventaja principal; para cargas multilingues, el modelo original de Google es la opcion adecuada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del aleman: los tokens no alemanes fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto, solo embeddings y puntuaciones de similitud.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza en imagenes ambiguas.
- Sesgos: heredados del modelo base SigLIP 2 y de los datos de mineria (`fineweb-2-trimming`), no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de los terminos.
- Caveat de produccion: la reduccion de vocabulario puede afectar a la tokenizacion de textos alemanes con terminos tecnicos o extranjeros poco frecuentes.
- No se dispone de informacion sobre el proceso de cuantizacion ni sobre el impacto del recorte en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-deu-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2: https://arxiv.org/abs/2502.14786
