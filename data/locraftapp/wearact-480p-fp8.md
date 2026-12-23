# locraftapp/wearact-480p-fp8

## Resumen

WearAct-480p FP8 es un paquete de pesos cuantizados en FP8 E4M3 del modelo WearAct-480p, un DiT causal de 5B parámetros especializado en virtual try-on (probador virtual) sobre vídeo, desarrollado originalmente por TaobaoTmall-AlgorithmProducts y empaquetado por locraftapp para su runtime nativo C++20/CUDA 12.8 `wearact_native` del proyecto LocAvatar. El modelo resuelve el problema de la transferencia de prendas en streaming sobre vídeo a resolución 480p (480×832), con latencias compatibles con tiempo real.

El paquete incluye el DiT pre-cuantizado (5,27 GiB), un decoder VAE causal LightVAE de 64 canales derivado de Wan2.2-TI2V-5B (267 MB) y un encoder VAE BF16 en Safetensors puro (286 MB). En una única RTX 5090 alcanza 35,4–36,5 FPS en régimen estable (33,76 FPS end-to-end) con 10,69 GiB de VRAM, lo que supone entre 4,2× y 4,8× de aceleración frente al baseline oficial BF16 eager en una sola GPU y supera el clúster de 5 GPU del setup upstream (35,2 FPS).

Su relevancia actual radica en que demuestra que un modelo de generación de vídeo de 5B puede ejecutarse en tiempo real en hardware de consumo con cuantización FP8 y un VAE podado, sin dependencias de Python ni LibTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT causal (TokenCat DiT) de 30 bloques, derivado de Wan2.2-TI2V-5B; VAE causal Wan2.2 (encoder BF16 + decoder LightVAE 64 canales) |
| Parametros totales | 5B (modelo base WearAct-480p) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (per-tensor `float8_e4m3fn` con `weight_scale` en float32) en 180 pesos Linear del DiT; resto en BF16 |
| Idiomas soportados | no disponible (modelo de vídeo; los prompts de texto se codifican con T5 UMT5-XXL de Wan2.2) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`wearact-480p-fp8-e4m3.safetensors`, `lightvae_wan22_64ch_decoder.safetensors`, `wan22_vae_encoder_bf16.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer (DiT) causal de 5B parámetros, heredado de WearAct-480p y de la familia Wan2.2-TI2V-5B, con 30 bloques. En esta versión, las proyecciones `self_attn.{q,k,v}` se fusionan en `self_attn.qkv` y los 180 pesos Linear "calientes" (`self_attn.{qkv,o}`, `cross_attn.{q,o}`, `ffn.{0,2}` en los 30 bloques) se cuantizan a FP8 E4M3 por tensor, manteniendo en BF16 los patch embeddings, normas, biases, `cross_attn.{k,v}` y la cabeza de salida. El VAE es el causal de Wan2.2: el encoder se extrae en BF16 puro desde `Wan2.2_VAE.pth` y el decoder es un LightVAE podado a 64 canales (220/220 claves exactas) que decodifica chunks de 8 fotogramas en 31,6 ms con cuDNN 9, con 45,05 dB de PSNR frente al decoder de 256 canales y 15,3× más rápido.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del paquete es la cuantización FP8 con fusión QKV orientada a un runtime C++/CUDA sin Python, más el uso de CUDA Graphs y ejecución asíncrona en 2 streams para alcanzar 225,3 ms por chunk de 8 fotogramas.

## Capacidades

- Generación de vídeo video-to-video para virtual try-on: transfiere una prenda sobre una persona en movimiento manteniendo coherencia temporal.
- Streaming en tiempo real: procesa chunks causales de 8 fotogramas con estado persistente.
- Salida a 480p (480×832) con 35,4–36,5 FPS en régimen estable en RTX 5090.
- Condicionamiento por prompt de texto (requiere T5 UMT5-XXL de Wan2.2 y el tokenizer `google/` para codificar prompts nuevos).
- Ejecución en runtime nativo C++20/CUDA 12.8 (`wearact_native`) sin Python ni LibTorch.
- Soporte de casos de prenda superior, inferior, interacción con la prenda y vestidos completos (según los 6 casos oficiales reproducidos).
- No dispone de tool calling, capacidades de agente, visión general ni audio: es un modelo específico de vídeo.

## Casos de uso

- Probador virtual en comercio electrónico: el modelo transfiere una prenda concreta sobre el vídeo del cliente a 480p y más de 30 FPS, lo que permite una experiencia interactiva en web o app con una sola GPU de gama alta.
- Streaming de moda en directo: integrado en una pipeline de captura de cámara, el modelo aplica cambios de prenda en tiempo real durante una emisión, con 10,69 GiB de VRAM y warmup de 2,16 s.
- Generación de vídeo publicitario con modelos: a partir de un vídeo base de una persona y prompts de texto, se generan variantes con distintas prendas para catálogos o campañas, aprovechando la coherencia temporal del DiT causal.
- Prototipado de colecciones: diseñadores pueden previsualizar cómo cae una prenda sobre un vídeo de movimiento real antes de fabricarla, reduciendo costes de muestras físicas.
- Integración en pipelines de producción C++/CUDA: al no depender de Python ni LibTorch, el runtime `wearact_native` se puede incrustar en servicios de backend con CUDA 12.8 y cuDNN 9, simplificando el despliegue y reduciendo la superficie de dependencias.
- Investigación en generación de vídeo eficiente: el paquete sirve como referencia reproducible de cuantización FP8 per-tensor con fusión QKV y VAE podado, con benchmarks públicos frente al baseline BF16.
- Evaluación comparativa de hardware: los datos de FPS y VRAM permiten estimar el rendimiento en otras GPU (por ejemplo, RTX 4090 o A100) antes de desplegar.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 5090 32 GB, 480×832, caso `dance_01`, 125 fotogramas / 16 chunks):

| Motor / modo | FPS estable | FPS E2E | Chunk 8 frames | Warmup | VRAM pico |
|---|---:|---:|---:|---:|---:|
| Baseline oficial PyTorch BF16 eager (VAE 256 ch) | 8,39 | 7,50 | ~954 ms | — | 28,40 GiB (17,82 GiB sin T5) |
| PyTorch/Triton FP8 + LightVAE + CUDA Graph + Async | 31,16 | 28,53 | 256,7 ms | 33,9 s | 10,20 GiB |
| C++/CUDA nativo (`wearact_native`, serial) | 31,97 | 31,02 | 250,2 ms | 2,26 s | 10,69 GiB |
| C++/CUDA nativo (`wearact_native`, 2-stream async) | 35,51 | 33,76 | 225,3 ms | 2,16 s | 10,69 GiB |

Reproducción de los 6 casos oficiales (mismas entradas, prompts y semilla, 0 fotogramas con artefactos):

| Caso oficial | Categoría | Frames | BF16 oficial (estable / E2E) | C++/CUDA (estable / E2E) | Speedup | VRAM pico |
|---|---|---:|---:|---:|---:|---:|
| `dance_01` (Pink Tweed Jacket) | Top | 125 | 8,39 / 7,50 fps (16,68 s) | 35,51 / 33,76 fps (3,70 s) | 4,23× | 10,69 GiB |
| `dance_02` (Navy Ruffled Cardigan) | Top | 125 | 8,38 / 7,78 fps (16,06 s) | 35,50 / 33,74 fps (3,71 s) | 4,24× | 10,69 GiB |
| `short_diversity_000002` (Puffer Vest) | — | — | — | — | — | — |

El resto de filas de la tabla de los 6 casos no está disponible en la información proporcionada. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: 10,69 GiB de pico con el runtime `wearact_native` en RTX 5090; 10,20 GiB con la ruta PyTorch/Triton FP8; 28,40 GiB con el baseline BF16 oficial (17,82 GiB sin el codificador T5).
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma de referencia con 35,5 FPS estables; cualquier GPU con al menos ~12 GB y soporte FP8 (arquitecturas Blackwell o Ada/Hopper con instrucciones FP8) debería poder ejecutar el paquete, aunque no se han publicado cifras para otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 con 10,69 GiB; en RTX 4090 (24 GB) el margen de VRAM es amplio, pero no hay mediciones publicadas.
- Opciones de despliegue: runtime nativo `wearact_native` (C++20/CUDA 12.8, cuDNN 9); la ruta PyTorch/Triton FP8 con CUDA Graph y ejecución asíncrona también está documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vídeo).
- Latencia y throughput: 225,3 ms por chunk de 8 fotogramas en modo 2-stream async; 31,6 ms para la decodificación VAE de 8 fotogramas con cuDNN 9; warmup de 2,16 s.
- El codificador de prompts T5 UMT5-XXL (`models_t5_umt5-xxl-enc-bf16.pth`) se descarga aparte y se usa una vez por prompt mediante `engines/nvidia/wearact/encode_prompt.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WearAct-480p FP8 (este paquete) | 5B (DiT) | 480×832, streaming causal | 35,5 FPS estables / 33,76 E2E en RTX 5090; 10,69 GiB | Apache-2.0 | Hugging Face (locraftapp/wearact-480p-fp8) |
| WearAct-480p (upstream, BF16) | 5B (DiT) | 480×832 | 8,39 FPS estables / 7,50 E2E en RTX 5090; 28,40 GiB | no disponible en la información | Hugging Face (TaobaoTmall-AlgorithmProducts/WearAct-480p) |
| Wan2.2-TI2V-5B | 5B | no disponible | no disponible | Apache-2.0 (según el paquete) | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |

No se dispone de datos de otros modelos de virtual try-on comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo específico de virtual try-on sobre vídeo; no es un LLM ni un modelo multimodal general, por lo que no sirve para texto, código o razonamiento.
- La cuantización FP8 per-tensor puede introducir degradaciones de calidad frente al BF16 original; la model card no publica métricas de calidad subjetiva ni comparativas de fidelidad de la prenda.
- El paquete está optimizado para el runtime `wearact_native` (C++20/CUDA 12.8, cuDNN 9); fuera de ese runtime o en GPU sin soporte FP8 el rendimiento y la compatibilidad no están garantizados.
- Para prompts de texto nuevos es necesario descargar el codificador T5 UMT5-XXL y el tokenizer de Wan2.2, lo que añade dependencias y VRAM (el baseline sin T5 pasa de 28,40 a 17,82 GiB).
- La resolución está fijada a 480p (480×832); no se documenta soporte para otras resoluciones ni para vídeo de mayor duración sin gestión de estado.
- No se han publicado datos sobre sesgos, idiomas de los prompts ni comportamiento en dominios distintos de la moda.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base (WearAct-480p y Wan2.2-TI2V-5B) y del codificador T5, que se distribuyen por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un paquete reciente (creado el 2026-12-15) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/wearact-480p-fp8
- Producto LocAvatar: https://locraft.app/locavatar
- Repositorio GitHub LocAvatar: https://github.com/locraftapp/locavatar
- Modelo base WearAct-480p: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- Código y benchmark upstream WearAct: https://github.com/TaobaoTmall-AlgorithmProducts/WearAct
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE original Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Demo en inglés: https://huggingface.co/locraftapp/wearact-480p-fp8/resolve/main/demos/wearact_demo_showcase_en.mp4
- Demo en chino: https://huggingface.co/locraftapp/wearact-480p-fp8/resolve/main/demos/wearact_demo_showcase_zh.mp4
- Portada de la demo: https://huggingface.co/locraftapp/wearact-480p-fp8/resolve/main/demos/wearact_demo_cover_en.jpg
