# kadiraltan/Qwen4-35B-A3B-NVFP4A16-from-FP8

## Resumen

Qwen4-35B-A3B-NVFP4A16-from-FP8 es una cuantizacion no oficial del modelo Qwen4-35B-A3B-FP8 de Qwen (Alibaba), publicada por el usuario kadiraltan en Hugging Face. Se trata de una conversion a NVFP4A16 (pesos en FP4 E2M1 con escalas de grupo en FP8 y activaciones en BF16) en formato `compressed-tensors`, pensada para su despliegue en vLLM. El modelo base es un transformer MoE multimodal (image-text-to-text) de la familia Qwen4, con 56.823.261.843 parametros totales segun los safetensors, de los cuales aproximadamente 35B corresponden al transformer y unos 32B a los expertos enrutados del MoE.

La relevancia de esta ficha radica en que documenta una ruta de cuantizacion agresiva (FP4) sobre un modelo grande con vision y MoE, reduciendo el peso del repositorio de unos 114 GB en BF16 a unos 66 GB. El autor advierte explicitamente de que, al encadenar dos pasos de cuantizacion (FP8 y luego NVFP4), el error por peso es ligeramente superior al de la variante derivada directamente de BF16, por lo que recomienda esta ultima salvo necesidad concreta.

La licencia es Apache-2.0, heredada del modelo base, y el checkpoint es una contribucion de la comunidad sin respaldo de Qwen ni Alibaba. La model card incluye una evaluacion sanity check en GSM8K (250 problemas) sobre una DGX Spark (GB10), con resultados del 98,4% para esta variante frente al 97,2% del FP8 de referencia, diferencias dentro del ruido de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion y atencion lineal, expertos compartidos, router, hyper-connections, PLE y torre de vision |
| Parametros totales | 56.823.261.843 (safetensors); ~35B en el transformer, ~32B en expertos enrutados |
| Parametros activos | A3B segun el nombre del modelo base (no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4A16: pesos FP4 (E2M1), group size 16, escalas de grupo FP8 (E4M3), escala global FP32, activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en `compressed-tensors` (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con 40 capas de decoder y una capa MTP (multi-token prediction). Combina atencion clasica y atencion lineal, expertos compartidos ademas de los enrutados, un router, hyper-connections y un modulo PLE (probablemente un embedding de n-gramas de unos 20B parametros), ademas de una torre de vision para entrada de imagen y video. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Esta publicacion concreta no reentrena el modelo: es una cuantizacion weight-only realizada con llm-compressor 0.15.0 mediante `model_free_ptq` (data-free, round-to-nearest, sin conjunto de calibracion). Solo se cuantizan los expertos MoE enrutados (`mlp.experts.*.{gate,up,down}_proj`) en las 40 capas y en la capa MTP, es decir, unos 32B de los 35B del transformer. Se mantienen en BF16 la atencion y la atencion lineal, los expertos compartidos, el router, las hyper-connections, el PLE (incluido el embedding de n-gramas de ~20B parametros), `embed_tokens`, `lm_head`, la torre de vision y los pesos no-expertos del MTP. Este conjunto preservado en BF16 replica el criterio de la release FP8 original de Qwen, que tambien cuantiza solo los expertos enrutados.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking controlable mediante `effort` (la evaluacion usa `effort="off"`).
- Entrada multimodal image-text-to-text: procesamiento de imagenes y video a traves de la torre de vision (requiere `--trust-remote-code` en vLLM).
- Soporte de decodificacion multi-token (capa MTP) en la arquitectura del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Parser de razonamiento especifico (`--reasoning-parser qwen4`) en el ejemplo de despliegue con vLLM.

## Casos de uso

- Despliegue de inferencia de un MoE multimodal en vLLM: pensado para servirse con la imagen `vllm/vllm-openai:qwen4` (build arm64 `qwen4-arm64-cu132`), ya que Qwen4-MoE no esta aun en vLLM mainline. Adecuado para equipos que ya operan vLLM y necesitan reducir huella de memoria.
- Razonamiento matematico y tareas de respuesta corta: la evaluacion en GSM8K (250 problemas, greedy, thinking off) muestra un 98,4%, lo que lo hace util para pipelines de resolucion de problemas aritmeticos con verificacion.
- Procesamiento de imagenes y video en produccion: al conservar la torre de vision en BF16, mantiene la capacidad image-text-to-text del modelo base para tareas de descripcion, VQA o extraccion de informacion de documentos visuales.
- Entornos con memoria limitada: el checkpoint de ~66 GB frente a los ~114 GB en BF16 permite servirlo en nodos con menos VRAM o en hardware tipo DGX Spark (GB10), donde el autor lo probo.
- Experimentacion e investigacion en cuantizacion FP4: sirve como referencia para estudiar el impacto de la doble cuantizacion (FP8 a NVFP4) frente a la ruta desde BF16, con metricas de reconstruccion (coseno ~0,9952, error relativo ~9,8%).
- Generacion de texto con contexto largo: el ejemplo de despliegue configura `--max-model-len 32768` con prefix caching, util para conversaciones multi-turno o documentos extensos.
- Prototipado rapido en single stream: el throughput medido de 33,4 tok/s en decodificacion de un solo flujo en DGX Spark lo hace viable para pruebas y demos, no necesariamente para alta concurrencia.

## Benchmarks y rendimiento

Evaluacion del autor en GSM8K (primeros 250 problemas, decoding greedy, thinking off, una DGX Spark GB10 por modelo):

| Modelo | GSM8K (250) | Decode tok/s (single stream) |
|---|---|---|
| Qwen/Qwen4-35B-A3B-FP8 (referencia) | 97,2% | 30,8 |
| NVFP4A16, desde BF16 | 98,8% | 33,4 |
| NVFP4A16, desde FP8 (este modelo) | 98,4% | no medido |

El autor indica que las diferencias estan dentro del ruido de muestreo (aproximadamente ±1 punto con n=250) y que se trata de un sanity check rapido, no de un benchmark completo. Reconstruccion de pesos frente a los originales BF16 en expertos muestreados: coseno ~0,9952, error relativo ~9,8%.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~66 GB en disco; con overhead de activaciones, KV cache y runtime de vLLM se necesita previsiblemente mas de 66 GB de memoria, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: el autor lo probo en una NVIDIA DGX Spark (GB10, arquitectura SM12x). No hay datos publicados para A100, H100 ni RTX 4090 con este checkpoint.
- GPU de consumo: no disponible; el tamano del checkpoint (~66 GB) excede la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una sola GPU consumer convencional.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (arm64 `qwen4-arm64-cu132`), con `--trust-remote-code` para chat, imagen y video, o sin el usando `--tokenizer /model/tokenizer-compat --limit-mm-per-prompt '{"image":0,"video":0"}'` para solo texto via `/v1/completions`.
- Limitacion conocida: en DGX Spark (SM12x), `--kv-cache-dtype nvfp4` fallo en esa imagen por falta de kernels `cake_qsa_nvfp4`, por lo que se uso el KV cache por defecto.
- Latencia y throughput: 33,4 tok/s en decodificacion de un solo flujo en DGX Spark para la variante desde BF16; para este modelo desde FP8 no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4A16-from-FP8 (este) | 56,8B totales | no disponible (ejemplo 32768) | 98,4% | Apache-2.0 | Hugging Face (comunidad) |
| Qwen4-35B-A3B-NVFP4A16 (desde BF16) | 56,8B totales | no disponible | 98,8% | Apache-2.0 | Hugging Face (comunidad) |
| Qwen/Qwen4-35B-A3B-FP8 (referencia) | 56,8B totales | no disponible | 97,2% | Apache-2.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks completos ni de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Doble cuantizacion: al pasar de FP8 a NVFP4, el error por peso es ligeramente superior al de la variante derivada de BF16; el autor recomienda usar aquella salvo necesidad especifica.
- Cuantizacion sin calibracion: `model_free_ptq` con round-to-nearest y sin conjunto de calibracion puede degradar mas que metodos con calibracion en tareas sensibles.
- Evaluacion limitada: el unico dato de rendimiento es un sanity check en GSM8K (250 problemas, thinking off); no hay benchmarks de MMLU, HumanEval ni tareas multimodales.
- Soporte incompleto en vLLM: Qwen4-MoE no esta en vLLM mainline y requiere una imagen dedicada; la ruta con `--trust-remote-code` (chat, imagen, video) no fue probada con este checkpoint.
- Fallo de KV cache NVFP4 en SM12x: `--kv-cache-dtype nvfp4` no funciona en esa imagen por falta de kernels.
- Sesgos y alucinacion: no disponible en la informacion proporcionada; se remite a la model card del modelo base.
- Idiomas soportados: no disponible.
- Licencia: Apache-2.0 permite uso comercial, pero esta cuantizacion es no oficial y no esta respaldada por Qwen ni Alibaba; conviene revisar la licencia y los terminos del modelo base.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadiraltan/Qwen4-35B-A3B-NVFP4A16-from-FP8
- Variante desde BF16: https://huggingface.co/kadiraltan/Qwen4-35B-A3B-NVFP4A16
- Modelo base (FP8): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
