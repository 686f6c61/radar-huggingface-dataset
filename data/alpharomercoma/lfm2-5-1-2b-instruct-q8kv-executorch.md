# alpharomercoma/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-q8kv-ExecuTorch es una exportación experimental del modelo LiquidAI/LFM2.5-1.2B-Instruct al formato `.pte` de ExecuTorch, orientada a inferencia en CPU mediante el backend XNNPACK. La particularidad de esta variante es que la caché KV se almacena en int8 (mediante `quantize_kv_cache` de ExecuTorch) en lugar de fp32, lo que reduce el uso de memoria residente y acelera ligeramente la decodificación en dispositivos móviles. Los pesos están cuantizados a 4 bits con GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8, siguiendo el esquema de otras exportaciones ExecuPack.

El modelo subyacente tiene 1.200 millones de parámetros y esta exportación está construida específicamente para una ventana de contexto de 2.048 tokens; el ancho de la caché forma parte del archivo `.pte`, por lo que no existe un conmutador en tiempo de ejecución. Se trata de un experimento no publicado como ExecuPack oficial, con mediciones preliminares en tres teléfonos Android y en un MediaTek Dimensity 9500s. Su relevancia radica en demostrar que la cuantización de la caché KV a int8 permite ejecutar modelos de 1,2B en CPU móvil con latencias de decodificación de ~21 tok/s y memoria residente en torno a 1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct); exportación ExecuTorch con backend XNNPACK |
| Parámetros totales | 1.200 millones (1,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (fijada en el archivo `.pte`) |
| Tipos de cuantización | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | No disponible |
| Licencia | Other (LFM Open License) |
| Formato de pesos | `.pte` (ExecuTorch) + `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,2B parámetros. Esta ficha describe la exportación a ExecuTorch, no el entrenamiento del modelo original: no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica de esta variante es la cuantización de la caché KV a int8 mediante `quantize_kv_cache` de ExecuTorch 1.5.1, que se integra en el archivo `.pte` junto con los pesos 4-bit GPTQ y las activaciones int8 dinámicas.

La exportación se validó con una prueba de humo en host (generación greedy mediante el `TextLLMRunner` en C++). Según el estudio citado por el autor, frente a la caché fp32 en tres teléfonos Android con tres libros y una profundidad de 1,9k tokens, la decodificación pasó de 65,8 a 71,1 tok/s (1,08×), el prefill sobre los primeros 2k tokens de 462 a 491 tok/s (1,06×) y la memoria residente tras la carga de 1.053 a 1.016 MB. La calidad a 1,9k de profundidad no mostró diferencias significativas (KL Δ +0,003, IC 95% de −0,009 a +0,014).

## Capacidades

- Generación de texto autoregresiva en CPU mediante ExecuTorch y XNNPACK.
- Ejecución con ventana de contexto de 2.048 tokens (fijada en el `.pte`).
- Inferencia con caché KV cuantizada a int8, lo que reduce la memoria residente.
- Carga mediante `LlmModule` de ExecuTorch o ExecuServe (`execuserve --model <folder>`), con `tokenizer.json` junto al `.pte`.
- Capacidades del modelo base (razonamiento, código, matemáticas, tool calling, multilingüismo): no disponibles en la información proporcionada para esta exportación.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes en dispositivos móviles Android: el modelo puede ejecutarse en CPU de teléfono con ~1 GB de memoria residente y decodificación de ~21 tok/s, adecuado para respuestas conversacionales breves sin conexión.
- Procesamiento local de documentos de hasta 2.048 tokens: resúmenes, extracción de entidades o clasificación de textos cortos en el propio dispositivo, evitando el envío de datos a la nube.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en CPU local, permite manejar texto sensible (notas, correos, registros) sin salida de datos.
- Prototipado de pipelines ExecuTorch: sirve como referencia para evaluar el impacto de la caché KV int8 frente a fp32 antes de adoptar ExecuPack en producción.
- Generación de texto en entornos con recursos limitados (edge computing, Raspberry Pi, mini-PC): el formato `.pte` con XNNPACK está pensado para CPU sin GPU.
- Evaluación comparativa de cuantización: útil para estudios de calidad (KL) y rendimiento entre configuraciones de caché, como el estudio citado por el autor.
- Integración en aplicaciones de escritorio con ExecuServe: el servidor local `execuserve --model <folder>` permite exponer el modelo a otras aplicaciones del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones son las del estudio del autor sobre caché KV:

| Medición | fp32 | int8 (este archivo) | Mejora |
|---|---|---|---|
| Decode a 1,9k de profundidad | 65,8 tok/s | 71,1 tok/s | 1,08× |
| Prefill primeros 2k tokens | 462 tok/s | 491 tok/s | 1,06× |
| Memoria residente tras carga | 1.053 MB | 1.016 MB | −37 MB |
| Calidad a 1,9k (KL) | referencia | Δ +0,003 (IC 95% −0,009 a +0,014) | sin diferencia significativa |

Medición en dispositivo (MediaTek Dimensity 9500s, Android 16, runtime CPU de ExecuServe 0.1.2): prompt de 1.965 tokens con respuesta coherente a 194 tok/s de prefill y 21,2 tok/s de decode. No hay ejecución fp32 en el teléfono para comparar. El autor advierte que son mediciones de un único estudio y con muestra pequeña, por lo que deben considerarse provisionales.

## Requisitos de hardware

- VRAM/RAM estimada: ~1 GB de memoria residente tras la carga (1.016 MB medidos con caché int8 en el estudio).
- GPU recomendadas: no aplica; la exportación es para CPU con XNNPACK.
- Cabe en dispositivos móviles y CPU de consumo: validado en MediaTek Dimensity 9500s (Android 16) y en tres teléfonos Android del estudio.
- Opciones de despliegue: ExecuTorch (`LlmModule`), ExecuServe (`execuserve --model <folder>`), runtime C++ `TextLLMRunner`.
- Latencia y throughput: 194 tok/s de prefill y 21,2 tok/s de decode en Dimensity 9500s con prompt de 1.965 tokens; en el estudio de CPU, 71,1 tok/s de decode a 1,9k de profundidad.
- Tamaño del repositorio: 0,8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-q8kv-ExecuTorch (este) | 1,2B | 2.048 tokens | `.pte` (ExecuTorch, 4-bit GPTQ + KV int8) | Other (LFM Open License) | Hugging Face, experimental |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,2B | No disponible | Safetensors (original) | Other (LFM Open License) | Hugging Face |
| Exportaciones ExecuPack con caché fp32 | 1,2B | No disponible | `.pte` (ExecuTorch) | Other (LFM Open License) | No disponible como modelo publicado |

La comparativa se limita al modelo base y a las exportaciones ExecuPack mencionadas en la model card; no se dispone de datos de benchmarks ni de contexto de los modelos comparables para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Estado experimental: no es un modelo ExecuPack publicado; el autor lo etiqueta explícitamente como experimento.
- Ventana de contexto fija de 2.048 tokens: el ancho de la caché forma parte del archivo `.pte` y no hay conmutador en tiempo de ejecución.
- Mediciones provisionales: los datos de rendimiento provienen de un único estudio con muestra pequeña (tres teléfonos, tres libros) y no de una evaluación exhaustiva.
- Sin ejecución fp32 en el teléfono: la comparación en dispositivo con la caché fp32 no se ha realizado.
- Idiomas soportados no disponibles: no se documenta qué idiomas cubre el modelo base ni esta exportación.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; deben asumirse los del modelo base.
- Licencia "other" (LFM Open License): es necesario revisar el texto completo de la licencia antes de usar comercialmente; no se garantiza uso comercial sin consulta.
- Solo CPU/XNNPACK: no hay soporte documentado para GPU, y el rendimiento depende del dispositivo.
- Dependencia de versión: exportado con ExecuTorch 1.5.1; la compatibilidad con otras versiones no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/alpharomercoma/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia (LFM Open License): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/0f604ada3f766f9f257460c4c9f0b5d6f69d431b/LICENSE
- Estudio de caché KV: https://experimentalmachines.org/research/kv-cache/
