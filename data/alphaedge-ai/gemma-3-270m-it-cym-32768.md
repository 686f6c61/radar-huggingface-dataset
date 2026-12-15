# alphaedge-ai/gemma-3-270m-it-cym-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-cym-32768` es una versión recortada (trimmed) de `google/gemma-3-270m-it`, optimizada específicamente para galés (código de idioma `cy`). El recorte consiste en reducir el vocabulario del tokenizador original de 262.144 tokens a 32.768 tokens, eliminando los tokens poco frecuentes en galés, lo que reduce el tamaño del modelo un 54,76 % (de 268.098.176 a 121.297.536 parámetros) y su huella de memoria de forma proporcional.

El modelo lo publica el usuario `alphaedge-ai` aplicando la técnica de trimming documentada por Loïck Bourdois y colaboradores en el blog de Hugging Face, usando como corpus de minería 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La arquitectura subyacente es `gemma3_text` (transformer decoder-only), con 121 millones de parámetros efectivos, formato safetensors y licencia Gemma.

Su relevancia práctica es acotada pero clara: permite desplegar un modelo conversacional de Gemma 3 en gallego con menos de la mitad de memoria y un vocabulario muy reducido, útil en entornos con recursos limitados o en aplicaciones monolingües en galés. El precio a pagar es una degradación severa fuera del galés, ya que se han eliminado del vocabulario los tokens no frecuentes en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (`gemma3_text`), derivada de Gemma 3 |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | galés (`cy`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (reducido desde 262.144, -87,50 %) |
| Tamano del repo | 0,2 GB |
| Modelo base | google/gemma-3-270m-it |
| Relacion con el base | quantized / trimmed |
| Dataset de mineria | lbourdois/fineweb-2-trimming (200.000 textos) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una copia recortada de `google/gemma-3-270m-it`. No se ha reentrenado desde cero: se parte de los pesos del modelo instruct de Gemma 3 de 270 millones de parámetros y se aplica la técnica de trimming, que consiste en seleccionar un subconjunto del vocabulario (32.768 tokens) y eliminar las filas y columnas correspondientes de la matriz de embeddings de entrada y de la capa de salida (lm_head). El resultado conserva la arquitectura `gemma3_text` original, pero con una dimensión de vocabulario mucho menor.

La minería de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al galés. El autor indica que el modelo recortado debería comportarse de forma similar al original en galés, pero que puede rendir mal en otros idiomas porque los tokens no frecuentes en el idioma seleccionado se han eliminado. No se detalla en la información proporcionada si hubo fine-tuning posterior al recorte, ni datos sobre número de tokens de entrenamiento, composición del dataset de preentrenamiento original ni técnicas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en galés, heredada del modelo instruct de Gemma 3.
- Formato de chat mediante `apply_chat_template` con mensajes `user`/`assistant`.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base, aunque degradadas fuera del galés por la reducción de vocabulario.
- Capacidades multilingües: limitadas al galés; el resto de idiomas pierde tokens en el vocabulario y su rendimiento no está garantizado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta versión recortada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponible; el modelo es solo de texto (`gemma3_text`).

## Casos de uso

- Generación de texto en galés en entornos con recursos muy limitados: el modelo ocupa 0,2 GB en safetensors y 121 millones de parámetros, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generación de texto en galés.
- Asistentes conversacionales monolingües en galés: gracias al formato de chat (`apply_chat_template`) y a la naturaleza instruct del modelo base, puede gestionar conversaciones multi-turno en galés en aplicaciones de atención al ciudadano o educación.
- Prototipado rápido de aplicaciones NLP en galés: el tamaño reducido permite iterar y desplegar en portátiles o contenedores pequeños sin necesidad de GPU dedicada.
- Filtrado y clasificación de texto en galés: puede usarse como generador de resúmenes o etiquetas en pipelines de procesamiento de documentos en galés.
- Experimentación con técnicas de trimming de vocabulario: sirve como caso de estudio reproducible para investigadores que quieran evaluar el impacto de reducir el vocabulario en un modelo Gemma 3.
- Despliegue en dispositivos edge o entornos sin GPU: con 0,2 GB de pesos en safetensors y cuantización posterior a 8 o 4 bits, el modelo cabe en memoria de dispositivos con pocos recursos, siempre que la tarea sea en galés.
- Evaluación comparativa de modelos recortados: útil para medir la degradación de rendimiento entre el modelo original de 270 millones de parámetros y la versión recortada de 121 millones en tareas de galés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 121 millones de parámetros en safetensors (0,2 GB), la inferencia en fp16 requiere aproximadamente 0,25 GB de pesos más overhead de activaciones y KV cache, por lo que cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también es viable en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer (RTX 30/40, GTX 16xx, incluso integradas con suficiente memoria).
- Opciones de despliegue: `transformers` (biblioteca declarada en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y herramientas compatibles con safetensors. No se mencionan GGUF ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-cym-32768 | 121.297.536 | 32.768 | no disponible | galés (`cy`) | Gemma | Hugging Face (43 descargas, 0 likes) |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | multilingüe (Gemma 3) | Gemma | Hugging Face (modelo base oficial) |
| Otros modelos recortados de Gemma 3 270m | no disponible | no disponible | no disponible | no disponible | Gemma | no disponible |

La comparativa directa más relevante es con el modelo base `google/gemma-3-270m-it`: el recorte reduce parámetros un 54,76 % y vocabulario un 87,50 %, a cambio de perder cobertura multilingüe y quedarse en galés. No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en galés; el modelo puede fallar o degradarse gravemente en otros idiomas, incluido el castellano.
- No se han publicado benchmarks que verifiquen el rendimiento real del modelo recortado frente al original.
- Riesgo de alucinación: inherente a los modelos de 270 millones de parámetros; el recorte puede agravarlo en dominios con vocabulario técnico fuera del galés.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribución; es necesario revisar los términos antes de usar el modelo en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- El número de descargas (43) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria.
- No se especifica la longitud de contexto soportada en la información proporcionada; conviene verificarla antes de usarlo en tareas de contexto largo.
- No hay información sobre soporte de tool calling ni agentes en esta versión recortada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-cym-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-270m-it-32768.png
