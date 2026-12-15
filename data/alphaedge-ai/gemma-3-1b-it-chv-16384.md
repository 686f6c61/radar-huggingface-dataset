# alphaedge-ai/gemma-3-1b-it-chv-16384

## Resumen
`alphaedge-ai/gemma-3-1b-it-chv-16384` es una variante podada (trimmed) de `google/gemma-3-1b-it` optimizada para el idioma chuvasio (chuvash, código `cv`). El autor, alphaedge-ai, aplica la técnica de trimming de vocabulario descrita en el blog de Hugging Face: reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que elimina el 93,75 % de las entradas del vocabulario y reduce el total de parámetros del modelo en un 28,31 % (de 999.885.952 a 716.770.432 parámetros).

El objetivo es obtener un modelo de 1B parámetros con una huella de memoria notablemente menor y un vocabulario específico para chuvasio, manteniendo supuestamente un comportamiento cercano al modelo original en ese idioma. Es relevante ahora porque las técnicas de trimming de vocabulario se han popularizado como forma de adaptar modelos multilingües grandes a idiomas de bajos recursos sin reentrenar los pesos del transformer. El modelo conserva la licencia Gemma y la arquitectura `gemma3_text` de la familia Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (`gemma3_text`), transformer decoder-only |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base `google/gemma-3-1b-it`; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en bf16/fp16 según `torch_dtype="auto"`) |
| Idiomas soportados | chuvasio (`cv`); el resto de idiomas puede degradarse al haberse eliminado tokens del vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 1,4 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Gemma 3 (variante `gemma3_text`), derivado de `google/gemma-3-1b-it`. No se ha reentrenado: la adaptación consiste en una poda del vocabulario (trimming) que reduce el embedding de entrada y la matriz de proyección de salida (LM head) de 262.144 a 16.384 tokens. El resto de capas del transformer conserva los pesos del modelo base.

El vocabulario reducido se minó a partir de 77.005 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens más frecuentes en chuvasio. Según la model card, el modelo debería comportarse de forma similar al original en chuvasio con una huella de memoria mucho menor, pero puede degradarse en otros idiomas porque se han eliminado tokens no usados en el idioma objetivo. No se documentan fases de RLHF, DPO ni datos de entrenamiento adicionales más allá del proceso de minería de vocabulario.

## Capacidades
- Generación de texto conversacional en chuvasio, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 IT.
- Razonamiento y respuesta a instrucciones en el idioma objetivo, siempre que el vocabulario podado cubra los tokens necesarios.
- Capacidad multilingüe muy limitada: el vocabulario de 16.384 tokens está optimizado para chuvasio y puede fallar en otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Gemma 3 IT lo soporta, pero no se documenta en esta variante).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible; la variante es solo texto (`gemma3_text`).

## Casos de uso
- Generación de texto en chuvasio en aplicaciones de chat o asistentes: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de Gemma 3, con una huella de memoria reducida respecto al base.
- Traducción y redacción asistida en chuvasio: útil para producir borradores o resúmenes en un idioma de bajos recursos donde los modelos grandes suelen tener poca cobertura.
- Despliegue en entornos con recursos limitados: al tener 716 M de parámetros y un vocabulario de 16.384 tokens, cabe en GPUs de consumo y en CPU con cuantización, lo que facilita servir el modelo en infraestructura modesta.
- Investigación sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario en un modelo Gemma 3 de 1B.
- Procesamiento de corpus en chuvasio: clasificación, etiquetado o generación de datos sintéticos para entrenar otros modelos en ese idioma.
- Integración en pipelines de `text-generation-inference` o `transformers`: el modelo es compatible con endpoints y con la librería `transformers`, lo que simplifica su incorporación en servicios existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,5-3 GB en bf16/fp16 (716 M de parámetros más el vocabulario reducido); menos de 1 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo y también en CPU.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`); no se documentan pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-chv-16384` | 716.770.432 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (69 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | no disponible en la ficha | Gemma Terms of Use | Hugging Face (oficial) |
| Otras variantes trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

La comparativa principal es frente al modelo base: la variante trimmed reduce parámetros un 28,31 % y vocabulario un 93,75 %, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones específicas para esta variante.
- Limitaciones de idioma: el vocabulario de 16.384 tokens está optimizado para chuvasio; el rendimiento en otros idiomas puede degradarse notablemente, como advierte la propia model card.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no está afiliado ni respaldado por Google.
- Caveats para producción: no se documentan pesos GGUF ni cuantizaciones listas para usar; el modelo tiene pocas descargas y ningún like, por lo que su validación comunitaria es escasa. La longitud de contexto no está especificada en la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-chv-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
