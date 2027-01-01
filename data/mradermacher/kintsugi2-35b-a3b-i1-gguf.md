# mradermacher/Kintsugi2-35B-A3B-i1-GGUF

## Resumen

Kintsugi2-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por schneewolflabs, afinado mediante SFT completo sobre el dataset Kintsugi-v2-Stage1-SFT. El repositorio analizado no contiene los pesos originales en bfloat16, sino la colección de cuantizaciones GGUF de tipo i1 (imatrix) generadas por mradermacher a partir del modelo base. El nombre indica una configuración nominal de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token, una relación típica de los MoE eficientes en inferencia.

El modelo está orientado a conversación multilingüe en inglés, japonés y chino, y las etiquetas del autor incluyen términos como "japanese" y "decensoring", lo que sugiere un ajuste centrado en conversación sin restricciones excesivas. La model card indica además que se trata de un modelo con capacidades de visión, con ficheros mmproj disponibles en el repositorio de cuantizaciones estáticas.

Su relevancia práctica reside en que permite desplegar un MoE de gran tamaño con cuantizaciones que van desde 20 GB (IQ1) hasta 52 GB (Q6_K) en hardware de consumo o en una sola GPU de centro de datos, manteniendo la licencia Apache 2.0 del modelo base, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (tag "qwen4", base de la familia Qwen) |
| Parametros totales | 35B nominales segun el nombre (56.376.690.560 parametros de pesos completos en los metadatos del Hub) |
| Parametros activos | 3B nominales (indicado en el nombre "A3B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en bfloat16 en el repositorio del modelo base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B parámetros totales con unos 3B activos, construido sobre una arquitectura de tipo Qwen (etiqueta "qwen4") y afinado con full-finetune sobre el dataset schneewolflabs/Kintsugi-v2-Stage1-SFT. El entrenamiento se realizó en bfloat16 con FSDP como técnica de paralelización, según las etiquetas de la model card. El propio autor etiqueta el modelo con términos como "merlina", "grimoire" y "decensoring", que aluden a la orientación del ajuste: conversación libre, con foco en japonés y contenido menos censurado.

Las cuantizaciones de mradermacher utilizan el formato i1 (imatrix), que pesa las matrices de cuantización con un fichero imatrix de 0,5 GB generado específicamente para este modelo. Este enfoque mejora la calidad perceptual de las cuantizaciones de 2 y 3 bits frente a las cuantizaciones estáticas, cuya versión equivalente está disponible en el repositorio mradermacher/Kintsugi2-35B-A3B-GGUF. La model card señala que el modelo es multimodal (visión) y que los ficheros mmproj se encuentran en el repositorio de cuantizaciones estáticas. No se dispone de información sobre datos de entrenamiento adicionales (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional multidireccional en inglés, japonés y chino.
- Capacidades de visión indicadas por el autor (requiere el fichero mmproj del repositorio estático).
- Razonamiento y seguimiento de instrucciones derivados del ajuste SFT.
- Conversación multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints de inferencia ("endpoints_compatible").
- Orientación a decensoring en japonés, según las etiquetas del autor.
- No se ha documentado soporte específico de tool calling, agentes o modos de pensamiento en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno en japonés con el matiz y la naturalidad propia de un ajuste específico para ese idioma, algo poco común entre modelos con licencia permisiva.
- Asistentes de chat multilingües en inglés, japonés y chino: útil para producto destinado al mercado asiático sin necesidad de sustituir el modelo por idioma.
- Procesamiento de documentos con imágenes en local: las capacidades de visión indicadas permiten OCR y descripción de imágenes en un despliegue self-hosted con llama.cpp o similar.
- Prototipado y experimentación en equipos con VRAM limitada: la cuantización Q4_K_M (36,7 GB) permite ejecutar el modelo en una sola RTX 6000 Ada o A6000, y variantes de 2-3 bits (22-31 GB) caben en una RTX 4090 con 24 GB o incluso en configuraciones consumer de 32 GB.
- Fine-tuning o adaptación posterior: al ser un MoE con 3B activos y licencia Apache 2.0, es un candidato razonable para LoRA en tareas conversacionales de dominio específico.
- Investigación sobre cuantización: el repositorio ofrece más de veinte variantes i1, útil para estudios sobre el impacto de la cuantización en calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: de 20,1 GB (i1-IQ1_S) a 51,8 GB (i1-Q6_K). La recomendación del cuantizador es i1-Q4_K_M con 36,7 GB; la opción equilibrada de menor tamaño es i1-Q4_K_S con 35,3 GB.
- GPU de una sola unidad: RTX 4090 (24 GB) solo admite cuantizaciones IQ1/IQ2 y Q2_K; RTX 6000 Ada o A6000 (48 GB) admite Q4_K_M con holgura; A100 80 GB o H100 admiten hasta Q6_K.
- Se puede ejecutar en GPU de consumo con 24 GB solo en configuraciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS), con pérdida notable de calidad. Las cuantizaciones de 3 bits requieren al menos 28-32 GB, por lo que caben en una RTX 5090 o en un conjunto de dos GPU consumer.
- Despliegue con llama.cpp, Ollama (importando el GGUF), Jan o servidores GGUF compatibles. No es directamente compatible con vLLM o TGI en formato GGUF (estos prefieren safetensors), aunque los pesos originales están disponibles en el repositorio base.
- Latencia y throughput: no disponible. El tamaño activo de 3B sugiere velocidades de generación similares a las de un modelo denso de ese tamaño, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kintsugi2-35B-A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face (safetensors en base + GGUF) |
| Qwen 3 MoE de tamano equivalente | no disponible en la informacion | no disponible | no disponible | no disponible |
| Qwen 2.5 32B (denso) | 32B densos | no disponible | no disponible | Hugging Face |
| Gemma 3 27B (denso) | 27B densos | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento del modelo en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. La ventaja estructural frente a modelos densos de tamano similar es la eficiencia en inferencia del MoE (3B activos), aunque a costa de mayor consumo de VRAM para cargar los pesos totales.

## Limitaciones y advertencias

- No se han publicado datos de contexto: no se conoce la ventana máxima soportada, lo que impide planificar tareas de contexto largo.
- El ajuste orientado a decensoring implica menor probabilidad de rechazo de contenidos sensibles, un riesgo relevante de cara a produccion y a normativas sobre contenido generado.
- El modelo está entrenado principalmente en inglés, japonés y chino; el rendimiento en español no está documentado y es probablemente inferior.
- Riesgo de alucinacion estándar en un ajuste SFT sin datos de RLHF documentados; no hay evaluación de veracidad.
- Las cuantizaciones de 2 y 3 bits tienen pérdida de calidad documentada por el cuantizador; las etiquetas como "for the desperate" y "very low quality" en las tablas advierten de problemas de fidelidad.
- La versión analizada incluye capacidades de visión, pero los ficheros mmproj no están en este repositorio, sino en el estático; un despliegue multimodal requiere ambos.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantías ni responsabilidad; conviene revisar la model card del repositorio original por si existen cláusulas adicionales.
- La discrepancia entre los 35B nominales del nombre y los 56.376.690.560 parámetros de los metadatos del Hub puede reflejar un tamaño real mayor o la inclusión de parámetros no activos; conviene verificarlo en el repositorio base antes de dimensionar hardware.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Página resumen del cuantizador: https://hf.tst.eu/model#Kintsugi2-35B-A3B-i1-GGUF
- Guía de uso general de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Comparativa gráfica de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Proveedor de infraestructura del cuantizador: https://www.nethype.de/
