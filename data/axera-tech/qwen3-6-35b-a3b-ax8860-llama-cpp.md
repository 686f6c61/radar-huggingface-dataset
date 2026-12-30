# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

`AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp` es una distribución cuantizada del modelo multimodal Qwen3.6-35B-A3B (MoE de 256 expertos con aproximadamente 3.000 millones de parámetros activos), publicada por AXERA-TECH y empaquetada en formato GGUF para su ejecución con llama.cpp sobre el acelerador NPU AX8860 / AX8860P de la propia compañía. El paquete integra los pesos en NVFP4, el codificador de visión (`mmproj`) y un modelo borrador de decodificación especulativa DFlash2, además de scripts `run.sh` y `model.json` compatibles con `ax-model-manager`.

Su relevancia radica en que demuestra una puesta en producción completa sobre NPU de borde: ventana de contexto de hasta 256K tokens con una única reserva de KV cache de unos 26 GiB en memoria CMM, decodificación especulativa sin pérdida activada por defecto (hasta 266,2 t/s en escenarios de alta aceptación y 73,8–74,0 t/s en decodificación nativa), entre 4 y 8 usuarios concurrentes mediante operadores específicos (`4×8` y `8×4`) y servicio con API compatible con OpenAI.

El repositorio ocupa 25,1 GB, se distribuye bajo licencia Apache-2.0 (heredada del modelo base) y acumula 17.832 descargas en Hugging Face. Es, por tanto, una referencia útil para quienes necesiten desplegar un MoE multimodal grande con contexto muy largo en hardware AXERA sin renunciar a un servidor estándar compatible con OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 256 expertos, 40 capas, multimodal (texto + imagen); decodificación especulativa DFlash2 sobre NPU |
| Parámetros totales | 35B según el nombre del modelo (el recuento de parámetros del repositorio no está verificado) |
| Parámetros activos | aproximadamente 3B (MoE, según el nombre del modelo) |
| Longitud de contexto | hasta 256K tokens (32K, 128K y 256K según perfil de ejecución; KV cache unificada de 26,0–26,1 GiB en CMM para 4/8 usuarios) |
| Tipos de cuantización | NVFP4 para el modelo principal; FP8 KV cache; pesos empaquetados como GGUF |
| Idiomas soportados | chino y english (etiquetas `zh`, `en` de la model card; el campo de idiomas del repositorio figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp); incluye `mmproj` para visión y borrador DFlash2 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts con 256 expertos y aproximadamente 3.000 millones de parámetros activos por token, orientado a entrada multimodal (imagen y texto) con contexto de hasta 256K tokens. Esta distribución no reentrena el modelo: proviene de `Qwen/Qwen3.6-35B-A3B` con relación `quantized` y añade la compilación para el stack `ggml-axera` sobre NPU AX8860 / AX8860P.

Las optimizaciones de inferencia son el elemento diferencial: decodificación especulativa DFlash2 (borrador `incoai/Qwen3.6-35B-A3B-DFlash2`, Apache-2.0, con `block_size=8` y `n_max=7`) mediante un kernel NPU que propone 7 tokens en paralelo y un kernel de verificación fusionado en una sola pasada sobre las 40 capas (`1x8_dyn`, con fusión de `dflash_fc`) junto a un LM Head ArgMax-only; un mecanismo de compuerta adaptativa que, ante alta entropía, revierte a la velocidad nativa para mantener salida sin pérdida; operadores `4×8` y `8×4` para concurrencia multipetición; y caché de prefijo por coincidencia de prefijo común (LCP) con puntos de control (`-ctxcp`) y Prompt Cache en RAM o SSD compartida entre ranuras. El estado GDN se mantiene en FP32 estricto para preservar la calidad. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en chino e inglés con ventana de hasta 256K tokens.
- Entrada multimodal imagen-texto: descripción y análisis de imágenes mediante el codificador `mmproj` incluido (perfil de alta precisión por defecto y modo rápido `VIT=640x480`).
- Razonamiento matemático de varios pasos: el informe incluye derivaciones de la serie de Maclaurin hasta 1.536 tokens generados con 223,0 t/s mediante DFlash2.
- Generación de código, edición de código y salidas estructuradas tipo JSON y tablas (255,2 t/s en código y 249,3 t/s en JSON/tablas con decodificación especulativa).
- Decodificación especulativa activada por defecto, con desactivación opcional (`DFLASH=0`) para velocidad nativa.
- Modo de razonamiento conmutable (`off` por defecto; `auto` en perfiles con etiquetas think) para activar pensamiento bajo demanda.
- Servicio multipetición con 4 y 8 usuarios concurrentes, aislamiento entre ranuras y compartición de prefijo.
- API compatible con OpenAI (`/v1/chat/completions`) y despliegue gestionado mediante `ax-model-manager`.
- Soporte de extracción de características (`feature-extraction` según las etiquetas del repositorio).
- Soporte de tool calling y uso en agentes: no consta como capacidad anunciada en la model card; los perfiles `agent-128k` y `multi-4` están orientados a flujos de agentes y clientes MCP, pero la información disponible no detalla el formato de herramientas.

## Casos de uso

- Servicio de chat de propósito general en infraestructura AXERA: se lanza con `sh run.sh -s 8080` y expone una API compatible con OpenAI, con 32K de contexto y DFlash2 activado; llega a 249–266 t/s en salidas estructuradas y secuencias, adecuado para aplicaciones internas con un solo usuario activo.
- Asistente de programación con contexto largo: con `CTX=131072` (perfil `agent-128k`) ofrece 128K tokens de contexto, 8 puntos de control y 4 GiB de Prompt Cache en RAM; el informe mide 206–219 t/s generando código y explica que la caché de prefijo alcanza el 92,89 % de reutilización de tokens en un usuario.
- Analítica de documentación extensa: el perfil `single-256k` permite 256K tokens en unos 26 GiB de CMM; el informe reporta una recuperación precisa de tipo «aguja en un pajar» a 118–122K tokens y prefill de 1.955–1.995 t/s en ese rango.
- Atención al cliente multipetición: con `NP=4` y el operador `4×8` se obtiene 344,8–412,7 t/s agregados en código y matemáticas (91,2–106,2 t/s por usuario), con 256K de KV cache unificada de 26,0 GiB y aislamiento sin cruce de peticiones entre ranuras.
- Puerta de entrada de alto tráfico: `NP=8` y el operador `8×4` alcanzan 372,2–422,7 t/s agregados en cargas mixtas y 460,4–520,7 t/s en picos de alta aceptación, con 26,1 GiB de CMM para la KV cache.
- Análisis de imágenes en borde: el script acepta `-i bus.jpg` y una consulta de texto; el modo rápido `VIT=640x480` reduce la codificación de imagen de 277 ms a 116 ms, apropiado para inspección visual embebida con latencia ajustada.
- Evaluación de la actividad de agentes y flujos MCP: con la caché de prefijo LCP multirronda y la Prompt Cache entre ranuras, el informe mide una tasa de reutilización de tokens del 94,65 % con 4 peticiones y un retorno de 59,4K a 402 ms, lo que reduce el coste de TTFT al continuar conversaciones repetidas.

## Benchmarks y rendimiento

Los siguientes datos provienen de las mediciones publicadas por el autor en la model card (AX8860 / AX8860P, `--jinja --reasoning off`). No se incluyen cifras de MMLU, HumanEval, GSM8K u otros benchmarks académicos: no están disponibles.

| Métrica | Valor |
|---|---|
| Decodificación nativa (sin especulación), 4K–256K | 73,8–74,0 t/s |
| Prefill nativo, 4K / 18K / 118K–122K | ~5.280 / 3.750 / 1.955–1.995 t/s |
| DFlash2, generación de secuencia (512 tok, `temp=0,0`) | 266,2 t/s, aceptación 100,0 % (8,00/8) |
| DFlash2, código de copia y edición (512 tok) | 255,2 t/s, aceptación 98,0 % (7,86/8) |
| DFlash2, JSON y tablas (512 tok) | 249,3 t/s, aceptación 98,5 % (7,90/8) |
| DFlash2, derivación matemática (1.536 tok) | 223,0 t/s, aceptación 83,3 % (6,83/8) |
| DFlash2, código SVG (512 / 1.024 tok) | 218,8 / 206,0 t/s, aceptación 70,4 % (5,92/8) |
| 4 usuarios concurrentes, agregado | 344,8–412,7 t/s (91,2–106,2 t/s por usuario); picos 512,1–585,7 t/s |
| 8 usuarios concurrentes, agregado | 372,2–422,7 t/s (48,0–53+ t/s por usuario); picos 460,4–520,7 t/s |
| Carga mixta, 4 y 8 usuarios | 142,6 t/s y 205,1 t/s |
| Reutilización de tokens, 1 usuario / 4 usuarios | 92,89 % / 94,65 % |
| Retorno desde caché | 118K en 640 ms (TTFT ×157); 59,4K en 402 ms |
| Carga en CPU-arranque | ~35 s (pesos NVFP4 + `mmproj` + borrador DFlash2) |
| Velocidad de codificación de imagen | 640×480: 277 ms → 116 ms |

## Requisitos de hardware

- Plataforma obligatoria: AX8860 o AX8860P de AXERA con el stack `ggml-axera`; no se documenta ejecución en GPU NVIDIA, AMD o Apple.
- SDK: recomendado V0.9.0 o superior, mínimo V0.5.1 o superior.
- Memoria: el paquete completo ocupa ~22,8 GB; con 128K de contexto y un usuario se requieren ~24,8 GiB; con 4 u 8 usuarios y KV cache unificada de 256K, 26,0–26,1 GiB de CMM.
- Caché de prompt opcional: 4 GiB en RAM en los perfiles de un usuario y de 4, 2–4 GiB según el perfil de 8 usuarios; puede llegar a 32 GiB persistentes en SSD mediante `CACHE_DIR`.
- No cabe en GPU de consumo (RTX 4090 y similares) ni se distribuye una variante para ellas: la cuantización NVFP4 y los kernels de verificación son específicos de la NPU AXERA.
- Despliegue: `llama.cpp` con `ggml-axera` y el servidor propio del repositorio (`run.sh`, con `-np`, `-c`, `-kvu`, `-ctxcp`, `--cache-ram`), o `ax-model-manager` >= v0.8.5 con siete perfiles preconfigurados (`default`, `greedy`, `agent-128k`, `single-128k-think`, `single-256k`, `multi-4`, `multi-8`).
- Latencia y rendimiento: ver la tabla de benchmarks; el prefill nativo a 4K es de ~5.280 t/s y el arranque en frío de 35 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp (esta ficha) | 35B totales / ~3B activos (no verificado) | hasta 256K | GGUF NVFP4, llama.cpp + `ggml-axera` en AX8860/AX8860P | Apache-2.0 | Hugging Face, 17.832 descargas |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | 256K según la model card | Pesos originales (formato no disponible) | Apache-2.0 (según esta compilación) | Hugging Face (modelo base) |
| incoai/Qwen3.6-35B-A3B-DFlash2 | Modelo borrador específico para especulación | no disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar el rendimiento de esta compilación con otras alternativas de la misma categoría (otros proveedores de MoE multimodal de tamaño 30–40B o despliegues en GPU): no está disponible.

## Limitaciones y advertencias

- La ficha no documenta sesgos concretos; cabe esperar los sesgos habituales del modelo base Qwen3.6 y de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinación: la model card no publica evaluaciones de veracidad ni de tasa de alucinación; las cifras de velocidad elevada no implican mayor precisión, y las mediciones se realizaron con `--reasoning off` en la mayoría de los casos.
- El modo de razonamiento está desactivado por defecto; usarlo requiere activarlo explícitamente (`REASONING=auto`), con impacto no informado en velocidad y longitud de salida.
- Idiomas: chino e inglés como idiomas anunciados; no hay evidencia publicada de calidad en castellano en esta compilación.
- Dependencia estricta del hardware: solo funciona en AXERA AX8860 / AX8860P con el SDK adecuado y `ggml-axera`; los pesos no son portables a soluciones estándar de llama.cpp en CPU ni a GPUs.
- Licencia Apache-2.0, permisiva para uso comercial, con la obligación de mantener avisos y atribución del modelo base y del borrador DFlash2.
- Los archivos descargados desde Hugging Face no conservan permisos de ejecución: los scripts deben invocarse con `sh` (por ejemplo, `sh run.sh`).
- Aviso del autor: el recuento de parámetros del repositorio no está verificado; no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El número de descargas (17.832) y los likes (1) sugieren una adopción todavía limitada, lo que reduce la probabilidad de encontrar soporte comunitario o informes independientes.
- Los benchmarks son mediciones del propio proveedor, en escenarios concretos y sin reproducir evaluaciones estándar; su traslado a cargas reales puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Borrador de decodificación especulativa: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Gestor de despliegue `ax-model-manager`: https://github.com/AXERA-TECH/ax-model-manager
- README en inglés de la model card: README_EN.md (referenciado dentro del repositorio del modelo)
