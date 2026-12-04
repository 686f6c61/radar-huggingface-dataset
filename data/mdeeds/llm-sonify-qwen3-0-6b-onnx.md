# mdeeds/llm-sonify-qwen3-0.6b-onnx

## Resumen

`mdeeds/llm-sonify-qwen3-0.6b-onnx` es una exportación ONNX de 8 bits del modelo Qwen3-0.6B, desarrollada por mdeeds como componente central del proyecto llm-sonify. No es un modelo de lenguaje pensado para generación de texto convencional, sino un grafo de inferencia instrumentado que expone, además de las log-probabilidades, una serie de medidas internas por capa y por token (magnitud de la actualización residual, entropía de atención, posición del pico de atención, atención a posiciones lejanas, entre otras) calculadas dentro del propio grafo.

El problema que resuelve es concreto: las builds listas para navegador de Qwen3 solo devuelven logits, y su atención fusionada no produce los pesos de atención que estas medidas necesitan. Este export reescribe el paso forward con una caché KV explícita y añade las salidas de instrumentación necesarias para sonificar los internos del modelo en tiempo real mientras escribe.

La relevancia es acotada pero clara para el nicho de interpretabilidad: permite ejecutar el modelo en onnxruntime-web (WebGPU y WASM) y en onnxruntime, con pesos de 622 MB en cuantización de 8 bits, lo que facilita desplegar visualizaciones y sonificaciones de la dinámica interna de un transformer pequeño directamente en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) exportado a ONNX con caché KV explícita |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la caché KV configurada; el grafo acepta P posiciones cacheadas) |
| Tipos de cuantizacion | 8 bits con `MatMulNBits`, bloques de 128; embedding compartido con la LM head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (8 bits, 622 MB) |
| Libreria | onnx |
| Tamano del repo | 0,6 GB |
| Capas | 28 |
| Dimension de atencion por cabeza | 128 |
| Vocabulario | 151.936 tokens |
| Dimension oculta (estados `pre`, `post`, `mid`) | 1024 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de 28 capas con atención multi-cabeza, exportado mediante la herramienta `sonify export-onnx` del repositorio llm-sonify. La exportación no reentrena el modelo: parte de los pesos de Qwen3-0.6B y los cuantiza a 8 bits con `MatMulNBits` en bloques de 128, manteniendo el embedding compartido con la LM head. El grafo resultante implementa el paso forward con una caché KV explícita por capa (`past_key_<l>` / `past_value_<l>` con forma [8, P, 128]) y devuelve la caché actualizada (`present_key_<l>` / `present_value_<l>`) para el siguiente paso.

La innovación técnica está en la instrumentación embebida en el grafo. Para cada una de las 28 capas y para cada token nuevo, el modelo emite medidas como `layer_delta`, `layer_delta_full` y `layer_rel` (tamaño de la actualización residual de la capa), `attn_reach`, `attn_reach_max`, `attn_far`, `attn_entropy`, `attn_sink` y `attn_peak` (dónde va la atención), además de los estados ocultos `pre`, `post` y `mid` de dimensión 1024 para medir deriva. El autor indica que la exportación se verificó contra el modelo PyTorch original, con controles normalizados dentro de 0,004 en una escala de 0 a 1. No se detallan datos de entrenamiento adicionales ni procesos de RLHF o DPO, ya que se trata de una conversión del modelo base.

## Capacidades

- Generación de texto autoregresiva con caché KV explícita, emitindo log-probabilidades (`logp`) de dimensión 151.936 por token.
- Instrumentación de interpretabilidad por capa y por token: medidas de actualización residual, entropía de atención, alcance de atención, atención a posiciones lejanas, atención sumidero y pico de atención.
- Extracción de estados ocultos intermedios (`pre`, `post`, `mid`) para análisis de deriva de representaciones.
- Sonificación de internos del modelo en tiempo real mediante el proyecto llm-sonify.
- Ejecución en navegador vía onnxruntime-web con WebGPU y WASM, y en onnxruntime nativo.
- Soporte de procesamiento por pasos incrementales mediante la caché KV pasada y devuelta en cada llamada.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en esta exportación (orientada a instrumentación, no a uso conversacional).

## Casos de uso

- Sonificación de internos de un LLM: el modelo alimenta la web sonify.mattdeeds.com reproduciendo como audio la evolución de la atención y de las actualizaciones residuales mientras el modelo escribe, lo que permite percibir patrones de comportamiento que serían difíciles de detectar visualmente.
- Investigación en interpretabilidad mecanicista: los tensores `layer_delta`, `attn_entropy` y `attn_peak` permiten estudiar cómo se distribuye la atención por capa y token sin necesidad de modificar el código del modelo, ya que las medidas se calculan dentro del grafo.
- Visualización educativa en el navegador: al ejecutarse con onnxruntime-web (WebGPU/WASM) y pesar 622 MB, se puede desplegar una demo interactiva que muestre la dinámica interna de un transformer sin infraestructura de servidor GPU.
- Análisis de deriva de representaciones: los estados `pre`, `post` y `mid` de dimensión 1024 permiten medir cómo cambian las representaciones a lo largo de las capas y detectar capas con comportamiento anómalo.
- Detección de atención sumidero y atención a tokens lejanos: las medidas `attn_sink` y `attn_far` sirven para diagnosticar fenómenos conocidos de atención en modelos pequeños y comparar su comportamiento entre prompts.
- Prototipado de herramientas de depuración de LLM: al exponer medidas internas estandarizadas, el modelo puede integrarse en pipelines de monitorización que registren la salud de la atención durante la inferencia.
- Evaluación comparativa de cuantización: la exportación a 8 bits con verificación frente a PyTorch (dentro de 0,004 en escala normalizada) permite estudiar el impacto de la cuantización en las medidas internas, no solo en los logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de validación reportada por el autor es la comparación de los controles normalizados frente al modelo PyTorch, con una desviación dentro de 0,004 en una escala de 0 a 1.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 622 MB en 8 bits; el consumo total depende de la longitud de la caché KV (28 capas × 2 tensores × 8 cabezas × P posiciones × 128 dimensiones en float32) y del tamaño del vocabulario en la salida `logp` (151.936 × Q en float32).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ejecución en navegador; en nativo, GPUs de consumo como RTX 3060 o superiores son suficientes por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio; también puede ejecutarse en CPU vía WASM.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM), onnxruntime nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| mdeeds/llm-sonify-qwen3-0.6b-onnx | 0,6 B | no disponible | ONNX 8 bits | Apache 2.0 | Instrumentado para sonificación e interpretabilidad |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | safetensors | Apache 2.0 | Modelo base de generación |
| Builds ONNX estándar de Qwen3 | 0,6 B | no disponible | ONNX | Apache 2.0 | Solo logits, sin medidas internas |

La diferencia principal frente al modelo base y a las builds ONNX convencionales es la exposición de medidas internas por capa y token y la caché KV explícita, a costa de un grafo más complejo y de un mayor consumo de memoria por las salidas de instrumentación.

## Limitaciones y advertencias

- Modelo de 0,6 mil millones de parámetros: su calidad de generación es limitada en comparación con modelos de mayor tamaño; no está pensado para producción conversacional.
- Orientado a instrumentación, no a uso general: no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no documentados en la información disponible.
- Longitud de contexto no documentada; la gestión de la caché KV queda en manos del integrador (P posiciones cacheadas).
- La cuantización a 8 bits introduce una desviación de hasta 0,004 en los controles normalizados frente a PyTorch, lo que puede afectar a análisis muy finos de las medidas internas.
- Riesgo de alucinación inherente al modelo base Qwen3-0.6B; no se han publicado evaluaciones de sesgo en esta exportación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y del proyecto llm-sonify.
- Sin descargas ni likes registrados en el momento de la consulta; el soporte de la comunidad es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdeeds/llm-sonify-qwen3-0.6b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo de sonificación: https://sonify.mattdeeds.com
- Repositorio del proyecto: https://github.com/mattdeeds/llm-sonify
