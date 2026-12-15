# alphaedge-ai/gemma-3-1b-it-isl-32768

## Resumen

`gemma-3-1b-it-isl-32768` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-1b-it`, publicada por el usuario `alphaedge-ai`. No es un modelo entrenado desde cero: se parte del modelo instructivo de Google y se reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens, conservando únicamente los tokens relevantes para islandes (`is`) mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 26,43 % más pequeño en parámetros (735.644.800 frente a 999.885.952) y con un footprint de memoria notablemente inferior.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de compresión poco habitual (reducción de vocabulario en lugar de cuantización o poda de capas) que permite desplegar un modelo de 1B en entornos con recursos muy limitados; por otro, sirve como caso práctico de especialización lingüística a bajo coste para una lengua de bajos recursos como el islandés. El modelo es de tipo `gemma3_text`, con arquitectura transformer y pesos en `safetensors`, y se distribuye bajo los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`, base `google/gemma-3-1b-it`) |
| Parametros totales | 735.644.800 (frente a 999.885.952 del modelo original) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; admite cuantizacion posterior con herramientas estandar como llama.cpp, bitsandbytes o GPTQ, pero no se documenta en la model card) |
| Idiomas soportados | Islandes (`is`) como idioma objetivo; el resto de idiomas puede degradarse por la eliminacion de tokens |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 1,5 GB, 41 descargas, 0 likes, creado el 2026-03-03 y actualizado el 2026-12-15. Pipeline `text-generation`, compatible con `text-generation-inference` y `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de `google/gemma-3-1b-it`: un transformer decoder-only de la familia Gemma 3, con normalización, atención multi-cabeza y el esquema de entrenamiento instructivo original de Google (incluyendo las fases de ajuste supervisado y preferencias que describe el Gemma 3 Technical Report, arXiv:2503.19786). No se ha realizado ningún entrenamiento adicional ni fine-tuning sobre islandés: la adaptación consiste exclusivamente en la reducción del vocabulario.

La técnica de trimming aplicada reduce el vocabulario de 262.144 a 32.768 tokens (una reducción del 87,50 %). Para decidir qué tokens conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens más frecuentes en islandés y eliminando el resto. Esto implica redimensionar las matrices de embedding de entrada y de proyección de salida (lm_head), lo que explica la reducción del 26,43 % en parámetros totales. No se documenta en la información disponible si hubo reajuste de pesos tras el recorte, ni detalles sobre la decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en islandés, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 IT.
- Razonamiento y respuesta a instrucciones en islandés, con la calidad esperable de un modelo de 1B (limitada en tareas complejas).
- Generación de código y matemáticas básicas, aunque degradada respecto al modelo original por la pérdida de tokens no islandeses.
- Capacidad multilingüe muy restringida: la model card advierte explícitamente de que el rendimiento en otros idiomas puede ser pobre porque se eliminaron tokens poco usados en islandés.
- Soporte de tool calling y function calling: no documentado en la información proporcionada (el modelo base Gemma 3 IT lo soporta parcialmente, pero no se confirma para esta variante).
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión: no aplica; el modelo es `gemma3_text` (solo texto).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en islandés para atención al cliente: el modelo puede gestionar diálogos multi-turno en islandés con un footprint de memoria reducido, adecuado para despliegues en servidores modestos o edge.
- Traducción y redacción asistida en islandés: generación de borradores, resúmenes y corrección de estilo en islandés, aprovechando que el vocabulario está optimizado para esa lengua.
- Clasificación y etiquetado de textos islandeses: uso como modelo base para tareas de extracción de información o clasificación en corpus islandeses, con fine-tuning ligero posterior.
- Prototipado rápido en entornos con poca VRAM: al ocupar aproximadamente un 26 % menos de parámetros que el original, permite experimentar en GPUs consumer de gama media o incluso en CPU con cuantización.
- Educación y divulgación sobre técnicas de compresión de modelos: sirve como ejemplo reproducible de trimming de vocabulario aplicado a una lengua de bajos recursos.
- Despliegue en dispositivos con restricciones de memoria: aplicaciones locales (escritorio, móvil de gama alta) que necesiten un modelo conversacional en islandés sin depender de la nube.
- Generación de contenido en islandés para medios o documentación: borradores de artículos, descripciones de producto o textos administrativos con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara que el modelo "debería comportarse de forma similar al original" en islandés, sin cifras concretas de MMLU, HumanEval, GSM8K ni evaluaciones específicas en islandés.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en `fp16`/`bf16` (735 M de parámetros × 2 bytes) más overhead de activaciones; alrededor de 0,8-1 GB en cuantización de 8 bits y 0,4-0,6 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para `fp16`; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para este tamano.
- Cabe en GPU consumer: sí, en practicamente cualquier GPU consumer moderna (incluso integradas con memoria compartida) y en CPU con cuantización.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference`), y presumiblemente `llama.cpp`, `Ollama` o `vLLM` tras conversión a GGUF o formatos compatibles, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-isl-32768` | 735,6 M | No disponible | Islandes (`is`) | Gemma Terms of Use | Hugging Face (41 descargas) |
| `google/gemma-3-1b-it` | 999,9 M | No disponible en la informacion | Multilingue (amplio) | Gemma Terms of Use | Hugging Face (modelo oficial) |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | Segun idioma objetivo | Gemma Terms of Use | Hugging Face (familia de modelos trimmed de lbourdois y colaboradores) |

La comparativa directa más relevante es con el modelo base: esta variante sacrifica cobertura multilingüe y algo de rendimiento potencial en otros idiomas a cambio de un 26,43 % menos de parámetros y un vocabulario 87,50 % menor, lo que se traduce en menor memoria y mayor velocidad de tokenizacion para textos en islandés.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del islandés: la model card advierte explícitamente de que los tokens eliminados del vocabulario pueden provocar un comportamiento pobre fuera del islandés.
- Riesgo de alucinación: como todo modelo de 1B, es propenso a inventar información, especialmente en tareas de razonamiento o conocimiento factual.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto real del trimming en la calidad de generación en islandés.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google, que incluyen obligaciones de uso aceptable y cláusulas específicas; no es una licencia permisiva tipo Apache o MIT.
- Modelo no oficial: no está afiliado ni respaldado por Google; el autor es `alphaedge-ai`, con solo 41 descargas, por lo que la validación comunitaria es mínima.
- Contexto no documentado: no se especifica la longitud de contexto efectiva en la información proporcionada; el sufijo `32768` del nombre alude al tamano del vocabulario, no a la ventana de contexto, lo que puede inducir a confusión.
- Posible pérdida de capacidades de código y matemáticas: al eliminar tokens no islandeses, la tokenizacion de código y símbolos matemáticos puede empeorar.
- Caveat de producción: al ser una variante derivada y poco testada, se recomienda validar exhaustivamente antes de usarla en sistemas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-isl-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
