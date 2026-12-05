# afanasjev/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es un checkpoint cuantizado del modelo de traducción multilingüe tencent/Hy-MT3-7B, desarrollado originalmente por Tencent como tercera generación de su familia Hy de traducción. El autor de la cuantización es el usuario de Hugging Face afanasjev, que aplica una compresión NVFP4 (W4A4, pesos y activaciones en E2M1 con escalas de micro-bloque E4M3) sobre el modelo denso de 7.504.568.320 parámetros.

El modelo resuelve el problema de desplegar un sistema de traducción neuronal de 7B con requisitos de memoria notablemente reducidos en hardware NVIDIA Blackwell, manteniendo la precisión del original mediante calibración con pares de frases paralelas. La cuantización está pensada específicamente para GPUs con soporte nativo de FP4: DGX Spark GB10, RTX 5090 y B200.

Es relevante ahora porque permite servir traducción en 102 idiomas en un solo dispositivo consumer de gama alta (RTX 5090) o en un nodo compacto como la DGX Spark, con un formato compatible con vLLM y `compressed-tensors`. La arquitectura subyacente es `hunyuan_v1_dense`, un transformer denso, y la licencia heredada es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parámetros totales | 7.504.568.320 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len=32768`) |
| Tipos de cuantización | NVFP4 (W4A4, E2M1 en pesos y activaciones, escalas de micro-bloque E4M3, group size 16); `lm_head` en precisión original |
| Idiomas soportados | 102 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia `hunyuan_v1_dense` con 7.500 millones de parámetros, orientado a traducción automática multilingüe. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento NVFP4 con `llm-compressor` en formato `compressed-tensors`, manteniendo `lm_head` en precisión original para preservar la calidad de la distribución de salida sobre el vocabulario.

La calibración se realizó con 6.144 pares de frases multilingües extraídos de Helsinki-NLP/opus-100 (conjunto de entrenamiento), cubriendo 12 pares de idiomas y 24 direcciones, con `max_seq_length=2048` y empaquetado. Cada muestra se renderiza como un intercambio completo en el formato de chat del modelo (instrucción de traducción seguida de la traducción de referencia como turno del asistente), de modo que las estadísticas de activación cubren tanto la lectura de la petición como la escritura de la traducción en lenguas germánicas, románicas, eslavas, túrquicas, CJK, árabe, devanagari, tailandés y vietnamita. Al ser una cuantización calibrada, el checkpoint no es libre de datos.

## Capacidades

- Traducción automática multilingüe en 102 idiomas, con cobertura de escrituras latina, cirílica, CJK, árabe, devanagari, tailandesa y vietnamita.
- Traducción bidireccional entre pares de idiomas en 24 direcciones calibradas explícitamente.
- Generación de texto instructiva en formato de chat (la calibración usa el propio chat template del modelo).
- Ejecución en GPUs NVIDIA Blackwell con aceleración FP4 nativa mediante vLLM.
- Compatibilidad con `compressed-tensors` y `transformers>=5.6.0`, que incluye soporte nativo para `hunyuan_v1_dense`.
- Soporte de `kv-cache-dtype=fp8` y `--enable-prefix-caching` en el despliegue de referencia, útil para traducción por lotes con prefijos repetidos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción de documentación técnica en producción: el modelo puede procesar bloques largos de texto hasta 32.768 tokens, lo que permite traducir secciones completas de manuales manteniendo coherencia terminológica dentro de cada bloque.
- Localización de interfaces y catálogos de producto: con 102 idiomas y licencia Apache 2.0, se puede integrar en pipelines de localización continua sin restricciones de uso comercial, generando traducciones por idioma desde un único checkpoint.
- Servicio de traducción en tiempo real en un nodo compacto: desplegado en DGX Spark GB10 con `--gpu-memory-utilization=0.25`, deja margen para otros servicios en el mismo dispositivo, lo que lo hace adecuado para traducción interactiva de baja concurrencia.
- Traducción por lotes con caché de prefijos: la combinación de `--enable-prefix-caching` y `--enable-chunked-prefill` en vLLM permite reutilizar el prompt de instrucción común entre peticiones, reduciendo el coste de prefill en volúmenes altos.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes y salientes en conversaciones multi-turno, usando el chat template nativo para mantener el rol de cada turno.
- Investigación en cuantización de bajo bit: el checkpoint y el recetario `vllm-quant` permiten reproducir la receta NVFP4 y comparar calidad frente al modelo base en tareas de traducción, sirviendo como referencia para estudiar el impacto de W4A4 en modelos densos de 7B.
- Traducción en entornos con restricciones de memoria: al reducir el peso de 7B a FP4, cabe en GPUs consumer Blackwell (RTX 5090) donde el modelo en bf16 no cabría con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 31,2 GB en safetensors; en inferencia con NVFP4 los pesos rondan los 4 GB efectivos, pero el ejemplo de despliegue reserva `--gpu-memory-utilization=0.25` en DGX Spark GB10, lo que sugiere un consumo moderado y margen para caché KV en fp8.
- GPUs recomendadas: NVIDIA Blackwell con soporte FP4 nativo, es decir, DGX Spark GB10, RTX 5090 y B200, tal como indica la model card.
- Cabe en GPU consumer: sí, en RTX 5090 (Blackwell) gracias al soporte NVFP4; no está pensado para arquitecturas anteriores sin FP4 nativo.
- Opciones de despliegue: vLLM con `--quantization=compressed-tensors` y `transformers>=5.6.0`; el ejemplo oficial usa `CUTE_DSL_ARCH=sm_121a`, `--tensor-parallel-size=1`, `--dtype=bfloat16`, `--kv-cache-dtype=fp8`, `--max-num-seqs=64`, `--max-num-batched-tokens=32768` y `--safetensors-load-strategy=prefetch`. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afanasjev/Hy-MT3-7B-NVFP4 | 7,50B | 32.768 | NVFP4 (W4A4) | Apache 2.0 | Hugging Face, vLLM |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | bf16/fp16 | Apache 2.0 | Hugging Face |
| Alternativas de traducción de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Al ser una cuantización W4A4, existe una pérdida de precisión respecto al modelo base en bf16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- La calibración cubre 12 pares de idiomas y 24 direcciones; el rendimiento en idiomas fuera de ese conjunto puede diferir del observado en los calibrados.
- Requiere `transformers>=5.6.0` para el soporte nativo de `hunyuan_v1_dense`; versiones anteriores no cargarán el modelo.
- El despliegue de referencia depende de hardware Blackwell con FP4 nativo; en GPUs sin soporte FP4 el checkpoint no es utilizable de forma eficiente.
- `lm_head` se mantiene en precisión original, por lo que el ahorro de memoria no es uniforme en todas las capas.
- Riesgo de alucinación inherente a los modelos generativos: en traducción puede producir contenido no presente en el original, especialmente en segmentos ambiguos o con terminología especializada.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT3-7B antes de redistribuir.
- El checkpoint tiene 109 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afanasjev/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Recetario de cuantización vllm-quant: https://github.com/afanasjev82/vllm-quant
- Dataset de calibración: Helsinki-NLP/opus-100
