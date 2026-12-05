# kadiraltan/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantización no oficial del modelo Qwen/Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario kadiraltan. Se trata de una cuantización de solo pesos en formato NVFP4A16 (pesos FP4 E2M1 con escalas de grupo FP8 E4M3 y escala global FP32, activaciones en BF16) empaquetada en el formato `compressed-tensors` que consume vLLM. El objetivo es reducir el peso en disco y los requisitos de memoria del modelo original sin recalibrar, mediante una cuantización data-free con `llm-compressor` 0.15.0.

El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) con 40 capas de decoder, atención estándar y atención lineal, expertos compartidos, router, hyper-connections, PLE con un embedding de n-gramas de unos 20.000 millones de parámetros, torre de visión y una capa MTP (multi-token prediction). El checkpoint cuantizado declara 56.823.261.843 parámetros en safetensors y ocupa unos 66 GB frente a los ~114 GB del BF16 original.

La relevancia de esta ficha es práctica: demuestra un flujo de cuantización NVFP4 sobre los expertos enrutados de un MoE grande y ofrece un punto de comparación medido (GSM8K, 250 problemas) frente a la versión FP8 oficial de Qwen. Conviene subrayar que es una publicación comunitaria con 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de Qwen, y que la ruta multimodal no fue probada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención estándar y atención lineal, expertos compartidos, router, hyper-connections, PLE con embedding de n-gramas, torre de visión y capa MTP; 40 capas de decoder |
| Parámetros totales | 56.823.261.843 (safetensors del checkpoint cuantizado); el modelo base se denomina comercialmente 35B-A3B |
| Parámetros activos | No disponible con precisión; la denominación A3B del modelo base sugiere ~3B activos, dato no confirmado en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantización | NVFP4A16: pesos FP4 (E2M1), group size 16, escalas de grupo FP8 (E4M3), escala global FP32 compartida por gate/up de cada experto; activaciones BF16. Solo expertos enrutados cuantizados; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (`nvfp4-pack-quantized`), librería transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas de decoder que combina atención estándar y atención lineal, e incorpora expertos compartidos junto a expertos enrutados, un router, hyper-connections y una capa MTP. Incluye además una torre de visión para entrada image-text-to-text y un componente PLE con un embedding de n-gramas de aproximadamente 20.000 millones de parámetros. Esta ficha no dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

La innovación de este checkpoint es exclusivamente de cuantización. Los tensores fusionados de expertos (`experts.gate_up_proj`, `experts.down_proj`) se separaron primero en pesos lineales por experto (`gate_proj`/`up_proj`/`down_proj`), con una verificación frente a los expertos FP8 de Qwen que arrojó un coseno de aproximadamente 0,9996. Después se aplicó cuantización NVFP4A16 data-free (round-to-nearest, sin conjunto de calibración) únicamente a los expertos enrutados de las 40 capas y de la capa MTP, lo que supone unos 32.000 millones de los 35.000 millones de parámetros del transformer. Se mantienen en BF16 la atención y la atención lineal, los expertos compartidos, el router, las hyper-connections, el PLE (incluido el embedding de n-gramas), `embed_tokens`, `lm_head`, la torre de visión y los pesos no-expertos de la capa MTP. La reconstrucción de pesos frente a los originales BF16 en expertos muestreados da un coseno de aproximadamente 0,9955 y un error relativo de aproximadamente el 9,4%.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento controlable mediante el parámetro `effort` (el autor cita `effort="off"` para las evaluaciones).
- Entrada multimodal image-text-to-text según el `pipeline_tag`; requiere `--trust-remote-code` en vLLM para chat, imagen y vídeo, ruta no probada por el autor con este checkpoint.
- Entrada de vídeo mencionada en las notas de despliegue (junto a imagen), condicionada a `--trust-remote-code`.
- Capacidad de código y matemáticas inferida del uso de GSM8K en la evaluación; no hay datos publicados de HumanEval ni de otros benchmarks de código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, más allá del parser de razonamiento `qwen4` disponible en la imagen de vLLM.
- Capacidades multilingües: no disponible.
- Multi-token prediction (MTP) en la arquitectura del modelo base.
- Decodificación con caché de prefijos (`--enable-prefix-caching`) soportada en el despliegue de referencia.

## Casos de uso

- Evaluación de cuantizaciones NVFP4 en hardware Blackwell: el checkpoint sirve para medir la pérdida de calidad y la ganancia de throughput de FP4 frente a FP8 en un MoE grande, usando GSM8K como prueba rápida y comparando con la referencia FP8 de Qwen.
- Despliegue en nodos con memoria limitada: con ~66 GB de pesos frente a ~114 GB en BF16, permite servir el modelo en una GPU de 80 GB o en un nodo tipo DGX Spark (GB10) donde la versión BF16 no cabría junto con la caché KV.
- Servicio de inferencia de texto de alto rendimiento: mediante la imagen `vllm/vllm-openai:qwen4` y el endpoint `/v1/completions`, con caché de prefijos activada, adecuado para cargas de generación con prompts repetidos.
- Canal de razonamiento matemático: el modo de pensamiento desactivable (`effort="off"`) y el parser `qwen4` permiten separar la traza de razonamiento de la respuesta final en aplicaciones de resolución de problemas.
- Procesamiento de documentos con imagen: la torre de visión del modelo base habilita tareas image-text-to-text, aunque el autor no validó esta ruta con el checkpoint cuantizado y exige `--trust-remote-code`.
- Base para experimentos de cuantización: el flujo documentado (split de expertos fusionados, verificación por coseno, cuantización data-free con llm-compressor) es reutilizable para producir variantes NVFP4 de otros MoE con layout similar.
- Comparación de metodologías de cuantización: el autor publica una variante desde FP8 y otra desde BF16, lo que permite estudiar el efecto de cuantizar dos veces frente a una sola.

## Benchmarks y rendimiento

Evaluación del autor: GSM8K, test set, primeros 250 problemas, decodificación greedy, thinking off (`effort="off"`), una NVIDIA DGX Spark (GB10) por modelo.

| Modelo | GSM8K (250) | Decode tok/s (single stream) |
|---|---|---|
| Qwen/Qwen4-35B-A3B-FP8 (referencia) | 97,2 % | 30,8 |
| NVFP4A16, desde BF16 | 98,8 % | 33,4 |
| NVFP4A16, desde FP8 | 98,4 % | no medido |

El propio autor advierte que las diferencias están dentro del ruido de muestreo (aproximadamente ±1 punto con n=250) y que se trata de una comprobación rápida, no de un benchmark completo. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~66 GB; hay que sumar la caché KV y el overhead del runtime. En una GPU de 80 GB el margen es ajustado; en BF16 (~114 GB) no cabría en una sola GPU de 80 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM12x) es el hardware en el que el autor midió; GPUs Blackwell con soporte de kernels NVFP4 son el objetivo natural del formato. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; con ~66 GB de pesos no cabe en GPUs de consumo de 24 GB ni de 48 GB sin técnicas adicionales no documentadas.
- Opciones de despliegue: vLLM con la imagen dedicada `vllm/vllm-openai:qwen4` (build arm64 `qwen4-arm64-cu132`), ya que Qwen4-MoE no está aún en la rama principal de vLLM. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Caché KV en NVFP4 (`--kv-cache-dtype nvfp4`): falló en la imagen probada sobre DGX Spark por falta de kernels `cake_qsa_nvfp4`; se usó la caché KV por defecto.
- Latencia y throughput: 33,4 tok/s en decodificación de un solo stream con la variante desde BF16 en DGX Spark (GB10), frente a 30,8 tok/s de la referencia FP8 en el mismo hardware.
- Nota de despliegue: la ruta probada fue solo texto, sin `--trust-remote-code`, usando `--tokenizer /model/tokenizer-compat` y `--limit-mm-per-prompt '{"image":0,"video":0"}'` contra `/v1/completions`; en ese modo `/v1/chat/completions` no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (250) | tok/s (1 stream, GB10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4A16 (este) | 56,8 B en safetensors | no disponible | 98,8 % | 33,4 | Apache-2.0 | Hugging Face, comunidad, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | 97,2 % | 30,8 | Apache-2.0 | Hugging Face, oficial de Qwen |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | no medido en esta ficha | no medido | Apache-2.0 | Hugging Face, oficial de Qwen |
| kadiraltan/Qwen4-35B-A3B-NVFP4A16-from-FP8 | no disponible | no disponible | 98,4 % | no medido | Apache-2.0 | Hugging Face, comunidad |

La comparación se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos de otras familias con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Cuantización no oficial: no está respaldada ni afiliada a Qwen ni a Alibaba; los resultados deben validarse de forma independiente antes de usarla en producción.
- Publicación sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso real.
- Evaluación mínima: solo GSM8K con 250 problemas y thinking off; no hay datos de MMLU, código, matemáticas avanzadas, multilingüe ni multimodal.
- Error de reconstrucción de pesos de aproximadamente el 9,4 % relativo (coseno ~0,9955) en expertos muestreados, lo que puede degradar tareas sensibles a la precisión numérica.
- Ruta multimodal no probada: chat, imagen y vídeo requieren `--trust-remote-code`, que ejecuta código de procesador y tokenizador empaquetado por Qwen; el autor no validó ese camino con este checkpoint.
- Dependencia de una imagen de vLLM no estándar (`vllm/vllm-openai:qwen4`), ya que Qwen4-MoE no está en la rama principal; esto limita la portabilidad y la actualización de versiones.
- Caché KV en NVFP4 no funcional en el hardware probado (faltan kernels `cake_qsa_nvfp4`), lo que obliga a caché KV por defecto y aumenta el consumo de memoria.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se remite a la model card del modelo base.
- Idiomas soportados no documentados, por lo que no se puede garantizar calidad fuera de los idiomas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero al ser una derivación conviene conservar los avisos de atribución y revisar la licencia del repositorio upstream.
- Los ficheros no-peso, salvo `config.json` y `model.safetensors.index.json`, son copias sin modificar del repositorio upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadiraltan/Qwen4-35B-A3B-NVFP4A16
- Variante desde FP8: https://huggingface.co/kadiraltan/Qwen4-35B-A3B-NVFP4A16-from-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
