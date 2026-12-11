# NekoPatsu/Anima-Quantization

## Resumen

Anima-Quantization es una colección de cuantizaciones de precisión mixta del modelo de difusión text-to-image Anima 2B, desarrollado originalmente por circlestone-labs y cuantizado por NekoPatsu. El repositorio ofrece tres variantes optimizadas para reducir el consumo de VRAM y acelerar la inferencia en GPUs de consumo, manteniendo la fidelidad visual del modelo original. La propuesta se apoya en técnicas de calibración de activaciones combinadas con GPTQ y rotación de Hadamard (ConvRot) para comprimir los pesos a INT8 y W4A4 sin necesidad de plugins adicionales en tiempo de ejecución.

El modelo base Anima es un transformer de difusión de aproximadamente 2B parámetros orientado a la generación de imágenes, que utiliza un text encoder Qwen 3 0.6B y el VAE de Qwen Image. Esta cuantización es relevante porque permite ejecutar un modelo de difusión de gama media en GPUs con 8-12 GB de VRAM, manteniendo según el autor una fidelidad visual que iguala o supera al modelo completo en FP16 (3,90 GiB) y con mayor velocidad de generación.

Las tres variantes disponibles (-dynamic, -dynamic-s y -dynamic-xs) cubren un espectro de compromiso entre calidad y tamaño, desde 2,43 GiB hasta 1,47 GiB, lo que facilita su integración en flujos de trabajo de ComfyUI y Forge-Neo mediante el paquete comfy-kitchen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base Anima 2B); cuantizacion de precision mixta con GPTQ y ConvRot (rotacion de Hadamard) |
| Parametros totales | Aproximadamente 2B (modelo base); tamano del repo 6,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 + ConvRot-GPTQ INT8 (-dynamic); BF16 + INT8 + W6A8 gs=16 (-dynamic-s); BF16 + INT8 + W5A8 + ConvRot-W4A4 (-dynamic-xs) |
| Idiomas soportados | No disponible (el text encoder subyacente es Qwen 3 0.6B, multilingue, pero no se especifica en la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors con layouts nativos de comfy-kitchen |
| Tamano por variante | 2,43 GiB (-dynamic), 1,82 GiB (-dynamic-s), 1,47 GiB (-dynamic-xs) |
| Modelo base | circlestone-labs/Anima |
| Text encoder requerido | qwen_3_06b_base.safetensors |
| VAE requerido | qwen_image_vae.safetensors |

## Arquitectura y entrenamiento

El modelo base Anima es un transformer de difusion de aproximadamente 2B parametros para generacion text-to-image. Esta version no reentrena el modelo, sino que aplica un proceso de cuantizacion post-entrenamiento con calibracion de activaciones personalizada. La tecnica combina GPTQ para la cuantizacion de pesos con ConvRot, una rotacion de Hadamard que reduce los valores atipicos en las activaciones y facilita la cuantizacion agresiva a INT8 y W4A4 sin perdida excesiva de calidad.

La model card no detalla el dataset de entrenamiento original ni el proceso de calibracion (numero de muestras, composicion). Las tres variantes emplean precision mixta: se mantienen capas en BF16 mientras otras se comprimen a INT8 o W4A4/W5A8/W6A8, segun el nivel. Los layouts son nativos de comfy-kitchen (version >= 0.2.42), lo que evita dependencias de bitsandbytes o nodos personalizados. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline text-to-image).
- Tres niveles de cuantizacion que permiten ajustar el equilibrio entre calidad visual y consumo de VRAM.
- Ejecucion en GPUs NVIDIA CUDA de arquitectura Turing (RTX 20-series) o superior.
- Integracion directa con ComfyUI y Forge-Neo mediante comfy-kitchen >= 0.2.42.
- No requiere plugins de compresion ni bitsandbytes.
- Soporte de carga mediante "Load Diffusion Model" con weight_dtype = default y Shift = 3.0 en ComfyUI.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking (el modelo es generativo de imagen, no un LLM conversacional).

## Casos de uso

- Generacion de imagenes en GPU de consumo: la variante -dynamic-xs (1,47 GiB) permite ejecutar Anima en GPUs con 8 GB de VRAM, ideal para estaciones de trabajo modestas o portatiles gaming.
- Prototipado rapido de pipelines text-to-image: la variante -dynamic (2,43 GiB) ofrece la mayor fidelidad y sirve para validar prompts y estilos antes de pasar a produccion.
- Produccion en ComfyUI: al usar layouts nativos de comfy-kitchen, se integra sin nodos adicionales en flujos existentes, reduciendo la friccion de despliegue.
- Generacion por lotes con restricciones de VRAM: la variante -dynamic-s (1,82 GiB) equilibra calidad y memoria, adecuada para servir multiples imagenes en una sola GPU.
- Investigacion en cuantizacion de modelos de difusion: el repositorio sirve como referencia de aplicacion de ConvRot + GPTQ a un transformer de difusion de 2B.
- Despliegue en Forge-Neo: compatible con el ecosistema Forge para interfaces web de generacion de imagen.
- Entornos con GPUs Turing (RTX 20-series): las kernels INT8/INT4 estan soportadas desde esa generacion, ampliando el parque de hardware compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (FID, CLIP score, etc.) en la informacion disponible. La model card unicamente afirma de forma cualitativa que la variante -dynamic "iguala o supera" al modelo completo en FP16 (3,90 GiB) en fidelidad visual y es mas rapida, pero no aporta cifras.

| Variante | Tamano | Precision | Afirmacion del autor |
|---|---|---|---|
| -dynamic | 2,43 GiB | BF16 + ConvRot-GPTQ INT8 | Iguala o supera FP16 (3,90 GiB), mas rapida |
| -dynamic-s | 1,82 GiB | BF16 + INT8 + W6A8 | Mejor equilibrio VRAM/composicion |
| -dynamic-xs | 1,47 GiB | BF16 + INT8 + W5A8 + ConvRot-W4A4 | Mas compacta y rapida con VRAM ajustada |

## Requisitos de hardware

- GPU NVIDIA CUDA con arquitectura Turing (RTX 20-series) o superior; no soportado en CPU, MPS ni XPU para kernels INT8/INT4.
- VRAM estimada: aproximadamente 2,5-3 GB para -dynamic, 2-2,5 GB para -dynamic-s y 1,5-2 GB para -dynamic-xs, sumando el text encoder Qwen 3 0.6B y el VAE de Qwen Image.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; las variantes mas pequenas pueden caber en 8 GB.
- Despliegue mediante ComfyUI o Forge-Neo con comfy-kitchen >= 0.2.42; no requiere vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput: no disponibles; el autor afirma mayor velocidad que FP16 pero sin cifras.
- Dependencias: qwen_3_06b_base.safetensors (text encoder) y qwen_image_vae.safetensors (VAE).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima-Quantization -dynamic | ~2B | 2,43 GiB | INT8 + GPTQ | No disponible | Hugging Face |
| Anima-Quantization -dynamic-xs | ~2B | 1,47 GiB | W4A4 + W5A8 | No disponible | Hugging Face |
| Anima (FP16 original) | ~2B | 3,90 GiB | FP16 | No disponible | Hugging Face (circlestone-labs/Anima) |

No se dispone de informacion sobre otros modelos de difusion cuantizados comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No soportado en CPU, MPS (Apple Silicon) ni XPU; requiere GPU NVIDIA CUDA Turing o superior.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar la licencia del modelo base circlestone-labs/Anima.
- Requiere archivos auxiliares especificos (text encoder Qwen 3 0.6B y VAE de Qwen Image) que deben descargarse por separado.
- Dependencia de comfy-kitchen >= 0.2.42; versiones anteriores no cargaran los layouts nativos.
- En ComfyUI no debe forzarse weight_dtype a fp8 o fp16; debe usarse default, lo que puede confundir a usuarios acostumbrados a otras configuraciones.
- Las variantes mas agresivas (-dynamic-xs con W4A4) pueden degradar la fidelidad visual en prompts complejos; el autor no aporta metricas de esa degradacion.
- Riesgo de alucinacion visual (artefactos, incoherencias) inherente a los modelos de difusion, no cuantificado en la model card.
- Sesgos del modelo base no documentados en la informacion disponible.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Anima-Quantization
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Paquete comfy-kitchen: instalacion via `pip install -U comfy-kitchen` (no se proporciona URL directa en la model card)
- Paper de GPTQ: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
