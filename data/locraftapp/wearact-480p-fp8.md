# locraftapp/wearact-480p-fp8

## Resumen

WearAct-480p FP8 es un paquete de pesos pre-cuantizados en FP8 E4M3 (con QKV fusionado) y un decodificador VAE causal podado de 64 canales (LightVAE) para el modelo WearAct-480p, un sistema de video-to-video orientado a virtual try-on (probador virtual de ropa) desarrollado por TaobaoTmall-AlgorithmProducts. El paquete lo publica el usuario locraftapp y se apoya en la arquitectura Wan2.2-TI2V-5B de Wan-AI como base del DiT y del VAE.

El objetivo del paquete es habilitar inferencia en tiempo real a 480p sobre una única GPU consumer: según la model card, se alcanzan más de 31 FPS de streaming con un pico de VRAM de 10,17 GiB en una RTX 5090, frente a los 7,63 FPS y 28,40 GiB del baseline oficial en BF16. La cuantización afecta a 180 pesos lineales "calientes" del DiT (atención propia, atención cruzada y FFN en 30 bloques), manteniendo en bfloat16 embeddings, normas, biases, las proyecciones K/V de atención cruzada y la cabeza de salida.

El paquete se distribuye bajo licencia Apache-2.0 e incluye dos ficheros safetensors: los pesos DiT cuantizados y el decodificador VAE podado. No incluye los shards del DiT base de Wan2.2, pero sí requiere el VAE original, el encoder T5 UMT5-XXL y el tokenizador de Wan2.2-TI2V-5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) basado en Wan2.2-TI2V-5B, con VAE causal podado de 64 canales (LightVAE) |
| Parametros totales | no disponible (modelo base Wan2.2-TI2V-5B; el paquete FP8 pesa 5,9 GB en total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | FP8 E4M3 (per-tensor float8_e4m3fn con weight_scale en float32) en 180 capas lineales del DiT; bfloat16 en embeddings, normas, biases, cross_attn K/V y cabeza |
| Idiomas soportados | no disponible (modelo de video; el prompt de texto se procesa con el encoder T5 de Wan2.2) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`wearact-480p-fp8-e4m3.safetensors`, `lightvae_wan22_64ch_decoder.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un DiT de difusión para video-to-video derivado de Wan2.2-TI2V-5B, ajustado por TaobaoTmall-AlgorithmProducts para la tarea de virtual try-on (reemplazo de prendas en vídeo preservando identidad, pose y fondo). El paquete de locraftapp no reentrena el modelo: aplica cuantización post-entrenamiento FP8 E4M3 a 180 capas lineales del DiT (self_attn qkv fusionado y o, cross_attn q y o, y ffn 0 y 2 en 30 bloques), dejando en bfloat16 las partes sensibles a la precisión.

Incluye además un decodificador VAE causal podado a 64 canales (LightVAE), con 220/220 claves exactas respecto al decodificador original, que acelera la decodificación de 8 fotogramas de 485 ms a 40,5 ms (12× más rápido) con 45,05 dB de PSNR frente al decodificador de 256 canales. La model card no proporciona detalles sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO; esa información correspondería al modelo base WearAct-480p, no disponible en la información proporcionada.

## Capacidades

- Generación de vídeo video-to-video para virtual try-on: sustitución de prendas de ropa en vídeo manteniendo identidad, pose y fondo.
- Inferencia en tiempo real: más de 31 FPS en streaming a 480×832 con 125 fotogramas en 16 chunks sobre una RTX 5090.
- Procesamiento de prompts de texto en inglés para describir la edición (por ejemplo, "Replace the person's top with the jacket in [image1]...").
- Acepta una imagen de referencia de la prenda junto con el vídeo de entrada.
- Optimizaciones de inferencia incluidas: kernels Triton, CUDA Graph y ejecución asíncrona.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.

## Casos de uso

- Probador virtual en comercio electrónico: integrar el modelo en una tienda online para que el usuario vea cómo le queda una prenda sobre un vídeo propio, con latencia de streaming en tiempo real (>31 FPS) que permite una experiencia interactiva.
- Producción de contenido de moda: generar vídeos de modelos con distintas prendas a partir de un vídeo base y una imagen de la prenda, reduciendo el coste de rodaje.
- Demos interactivas en web o app: el paquete cabe en 10,17 GiB de VRAM en una RTX 5090, lo que permite desplegar una demo en una sola GPU consumer sin infraestructura de centro de datos.
- Prototipado de pipelines de vídeo-to-vídeo: usar el paquete FP8 como referencia rápida para validar ideas de edición de vídeo antes de pasar a modelos en BF16.
- Investigación en cuantización de modelos de difusión: el paquete sirve como caso de estudio reproducible de cuantización FP8 E4M3 per-tensor con QKV fusionado y su impacto en PSNR (37,17 dB frente al baseline BF16).
- Evaluación de LightVAE: el decodificador podado de 64 canales puede reutilizarse en otros pipelines basados en Wan2.2-TI2V-5B para acelerar la decodificación 12× con una pérdida de calidad medida de 45,05 dB PSNR.

## Benchmarks y rendimiento

Datos de la model card en RTX 5090 (32 GB), resolución 480×832, 125 fotogramas en 16 chunks:

| Modo | FPS estable | FPS extremo a extremo | Chunk de 8 fotogramas | VRAM pico (asignada / reservada) | PSNR vs BF16 oficial |
|---|---:|---:|---:|---:|---:|
| Baseline BF16 Eager oficial | 7,63 | 6,46 | 1.049,1 ms | 28,40 / 30,68 GiB | referencia |
| FP8 + Triton + LightVAE + CUDA Graph (serial) | 27,31 | 26,37 | 292,9 ms | 10,17 / 11,92 GiB | 37,17 dB |
| FP8 + Triton + LightVAE + CUDA Graph + asíncrono | 31,03–31,13 | 28,44–28,52 | 257,0 ms | 10,17 / 12,34 GiB | 37,17 dB |

Calidad del decodificador LightVAE: 45,05 dB PSNR frente al decodificador de 256 canales, con decodificación de 8 fotogramas en 40,5 ms frente a 485 ms (12× más rápido). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: 10,17 GiB asignados y hasta 12,34 GiB reservados en pico con FP8 + LightVAE + CUDA Graph + asíncrono a 480×832.
- GPU recomendada: RTX 5090 (32 GB), la única configuración con benchmark publicado. No hay datos para otras GPU.
- Cabe en GPU consumer: sí, en RTX 5090 según los datos disponibles; no hay datos para GPU con menos VRAM o sin soporte FP8 nativo.
- Opciones de despliegue: script `engines/nvidia/wearact/wearact_fast.py` del repositorio locavatar (rama `wearact`), con dependencias de Triton y CUDA Graph. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vídeo de este tipo).
- Latencia y throughput: 257,0 ms por chunk de 8 fotogramas en modo asíncrono; 31,03–31,13 FPS estables y 28,44–28,52 FPS extremo a extremo.
- Requisitos adicionales: `Wan2.2_VAE.pth`, `models_t5_umt5-xxl-enc-bf16.pth` y el tokenizador `google/` de Wan-AI/Wan2.2-TI2V-5B. Los shards del DiT base de Wan2.2 no son necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WearAct-480p FP8 (este paquete) | no disponible (base 5B) | 480p, vídeo 125 fotogramas | >31 FPS, 10,17 GiB VRAM, 37,17 dB PSNR vs BF16 | Apache-2.0 | Hugging Face (locraftapp/wearact-480p-fp8) |
| WearAct-480p (BF16 oficial) | no disponible (base 5B) | 480p | 7,63 FPS, 28,40 GiB VRAM | no disponible en la información proporcionada | Hugging Face (TaobaoTmall-AlgorithmProducts/WearAct-480p) |
| Wan2.2-TI2V-5B | 5B (según nombre) | no disponible | no disponible | Apache-2.0 | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |

No se dispone de datos de otros modelos comparables de virtual try-on en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo completo: requiere descargar por separado el VAE, el encoder T5 y el tokenizador de Wan2.2-TI2V-5B para funcionar.
- Los benchmarks se han medido únicamente en una RTX 5090; el rendimiento en otras GPU, especialmente sin soporte FP8 nativo, no está documentado.
- La cuantización FP8 introduce una pérdida de calidad medida de 37,17 dB PSNR frente al baseline BF16; en aplicaciones donde la fidelidad visual sea crítica conviene validar el resultado.
- El modelo está especializado en virtual try-on; no es un modelo general de generación de vídeo ni un LLM.
- La model card no documenta sesgos, riesgos de alucinación visual ni limitaciones de idioma del prompt; el prompt de ejemplo está en inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validación por parte de la comunidad.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones de los modelos base (WearAct-480p y Wan2.2-TI2V-5B) antes de uso comercial en producción.
- El uso de virtual try-on sobre vídeos de personas implica consideraciones de privacidad y consentimiento que deben gestionarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/wearact-480p-fp8
- Modelo base WearAct-480p: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- Repositorio WearAct: https://github.com/TaobaoTmall-AlgorithmProducts/WearAct
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio LocAvatar (rama `wearact`): https://github.com/locraftapp/locavatar
