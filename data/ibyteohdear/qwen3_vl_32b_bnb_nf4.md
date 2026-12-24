# ibyteohdear/qwen3_vl_32b_bnb_nf4

## Resumen

`ibyteohdear/qwen3_vl_32b_bnb_nf4` es una cuantización de 4 bits (bitsandbytes NF4 con doble cuantización) del modelo multimodal `mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic`, una variante "abliterated" y sin censura de Qwen3-VL-32B-Instruct. Lo publica el usuario `ibyteohdear` en Hugging Face y está pensado para ejecutar un modelo visión-lenguaje de 32.000 millones de parámetros en hardware con VRAM limitada, manteniendo en bfloat16 las capas más sensibles a la precisión.

El pipeline declarado es `image-text-to-text`: acepta imágenes y texto como entrada y genera texto. La cuantización reduce el peso en disco y en memoria a aproximadamente 4 bits por parámetro en los módulos lineales, con almacenamiento en `uint8` y cómputo en `bfloat16`, mientras que el codificador visual (`model.visual`), los embeddings, la normalización y `lm_head` se conservan sin cuantizar.

Es relevante porque permite desplegar un VLM de 32B en una única GPU de 24-48 GB, algo inviable en precisión completa, y porque el modelo base incorpora un proceso de "abliteration" que elimina las capas de rechazo del modelo original. El repositorio tiene 281 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: codificador visual + modelo de lenguaje) |
| Parámetros totales | 32B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bitsandbytes 4-bit NF4 con doble cuantización (`double_quant=True`), almacenamiento `uint8`, cómputo `bfloat16` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `bitsandbytes`, `accelerate` y `transformers>=4.57`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un modelo visión-lenguaje de la familia Qwen3-VL que combina un codificador visual con un transformer de lenguaje de 32.000 millones de parámetros. Sobre esa base, el autor `mbhdev` publica una versión "ultra-uncensored-heretic" obtenida mediante técnicas de abliteration, que eliminan direcciones de activación asociadas al rechazo de peticiones. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

La contribución de este repositorio es exclusivamente la cuantización: se aplica bitsandbytes NF4 con doble cuantización (absmax anidado) a los módulos lineales, manteniendo en bfloat16 `model.visual`, `model.language_model.embed_tokens`, `model.language_model.norm` y `lm_head` para preservar la calidad del codificador visual y de las capas de salida. El modelo se carga directamente con `Qwen3VLForConditionalGeneration.from_pretrained(repo, device_map="auto")` sin necesidad de pasar `quantization_config`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido visual.
- Conversación multi-turno en inglés.
- Razonamiento y generación de código heredados del modelo base Qwen3-VL-32B-Instruct (no verificados en esta cuantización).
- Capacidad de seguir instrucciones en inglés, con las restricciones de seguridad del modelo original eliminadas por abliteration.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.
- No se documenta soporte de audio ni de otros modalidades distintas de imagen y texto.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir imágenes de páginas y extraer texto estructurado o responder preguntas sobre su contenido, aprovechando el codificador visual conservado en bfloat16.
- Descripción automática de imágenes en catálogos: generación de descripciones y metadatos para inventarios visuales en inglés, con despliegue en una sola GPU gracias a la cuantización NF4.
- Asistencia en revisión de capturas de pantalla: interpretación de interfaces, mensajes de error o gráficos para ayudar a diagnosticar problemas técnicos.
- Moderación y análisis de contenido visual sin filtros: al tratarse de una variante abliterated, puede usarse en entornos de investigación donde se necesita evaluar contenido sensible sin rechazos del modelo.
- Prototipado de asistentes multimodales: integración en aplicaciones de chat que combinan texto e imagen, con carga directa mediante `transformers` y `device_map="auto"`.
- Investigación sobre cuantización: comparación de la calidad de NF4 con doble cuantización frente al modelo base en tareas de visión-lenguaje, dado que el repositorio documenta exactamente qué capas se mantienen en bfloat16.
- Evaluación de seguridad de modelos abliterated: estudio de cómo la eliminación de capas de rechazo afecta al comportamiento del modelo en tareas visuales y de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 42,3 GB en disco; en inferencia, con pesos NF4 de 4 bits y capas en bfloat16, se estima un consumo en torno a 20-25 GB de VRAM, aunque no hay medición oficial publicada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue cómodo; una RTX 4090 de 24 GB puede ser ajustada y requeriría gestión cuidadosa de la memoria.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con margen limitado; no cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: `transformers` con `bitsandbytes` y `accelerate` (método documentado por el autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es safetensors cuantizado en bitsandbytes y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ibyteohdear/qwen3_vl_32b_bnb_nf4` | 32B | no disponible | NF4 4-bit (bitsandbytes) | Apache 2.0 | Hugging Face |
| `mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic` | 32B | no disponible | Precisión completa | no disponible en la información | Hugging Face |
| Qwen3-VL-32B-Instruct (modelo original) | 32B | no disponible | Precisión completa | Apache 2.0 (según el repositorio) | Hugging Face |

La diferencia principal frente al modelo base es el formato de pesos: esta versión permite cargar el modelo en GPUs de menor VRAM a costa de una posible pérdida de calidad por la cuantización. Frente al Qwen3-VL-32B-Instruct original, la variante heretic elimina las capas de rechazo, lo que cambia su comportamiento en contenido sensible.

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-audiences` y `uncensored`/`abliterated`: no aplica filtros de seguridad del modelo original, por lo que puede generar contenido sensible o inapropiado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 32B, potencialmente incrementado por la cuantización NF4.
- Idiomas soportados: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- La cuantización de 4 bits puede degradar la precisión en tareas de razonamiento complejo y en la interpretación de imágenes detalladas.
- Licencia Apache 2.0 declarada, pero el modelo base es una modificación abliterated cuyo cumplimiento de la licencia original no está verificado en la información disponible.
- El recuento de parámetros no está verificado y el tamaño del repositorio (42,3 GB) es superior a lo esperado para pesos de 4 bits de un modelo de 32B, lo que sugiere la presencia de otros artefactos o pesos no cuantizados.
- Requiere `transformers>=4.57`, `bitsandbytes` y `accelerate`; no es compatible con motores de inferencia basados en GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Modelo base: https://huggingface.co/mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
