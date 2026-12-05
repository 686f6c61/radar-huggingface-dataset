# AXERA-TECH/MiniMax-H3-Image-AX8860

## Resumen

MiniMax-H3-Image-AX8860 es una conversión del modelo de generación y edición de imágenes MiniMax-H3-Image (publicado originalmente por Comfy-Org) para ejecutarse íntegramente sobre la NPU del SoC AX8860 de AXERA. El autor de la conversión es AXERA-TECH, y el resultado es un paquete de pesos en safetensors más programas NPU precompilados (AXModel) y un binario de inferencia en C++ (axdiffusion.cpp) que expone CLI, servidor HTTP compatible con OpenAI Images y A1111, y una interfaz web.

El modelo resuelve dos tareas: texto a imagen con resoluciones libres (múltiplos de 32, desde 256 px hasta unos 16,7 megapíxeles, p. ej. 4096×4096) y edición por imagen de referencia con 1 a 3 imágenes de entrada y proporciones entre 1:1 y 3:1. La arquitectura es un DiT de 50 capas con hidden 5376, 56 cabezas de 128 dimensiones, FFN de 14336 y patchificación 1×2×2, acompañado de un text encoder basado en las 50 primeras capas de Qwen3-VL-32B, un ViT de 27 capas para las referencias y un VAE de imagen 2D ViT de 24 capas con latente de 24 canales y 16× de submuestreo.

Su relevancia actual es la eficiencia: muestreo destilado en 6 pasos Euler sin CFG, cuantización NVFP4 en las capas lineales del DiT y del text encoder, y kernels compilados por tramos de longitud de secuencia. En el AX8860 (SDK 0.6.0, NPU de 4 núcleos) genera una imagen de 1024×1024 en 6,7 s y una de 4096×4096 en 167,4 s, con un consumo de memoria NPU de 30,8 GiB en reposo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 capas + text encoder Qwen3-VL-32B (50 capas) + ViT de referencia (27 capas) + VAE de imagen (24 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencia de hasta 16896 tokens en texto a imagen (texto + ancho/32 × alto/32); hasta 20480 en edición (texto + salida + referencias) |
| Tipos de cuantizacion | NVFP4 en capas lineales del DiT y del text encoder; bf16 en norms, embeddings, AdaLN, cabezas PDD, VAE y ViT |
| Idiomas soportados | no disponible (el text encoder es Qwen3-VL, multilingüe, pero la model card no declara lista de idiomas) |
| Licencia | MiniMax-H3-Image Community License (excluye UE, Reino Unido, Corea y EE. UU.) |
| Formato de pesos | safetensors (NVFP4 empaquetado en uint8 + escalas E4M3 y global FP32; bf16 nativo) y AXModel compilado para NPU AX8860 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión latente con un transformer (DiT) como red de ruido. El DiT tiene 50 bloques con hidden 5376, 56 cabezas de 128 dimensiones, FFN de 14336 y patchificación 1×2×2 sobre el latente del VAE. El muestreo está destilado a 6 pasos Euler con sigma de 1,0 a 0,0 y sin classifier-free guidance, lo que reduce el coste computacional a la mitad frente a un esquema con CFG. La modulación AdaLN de los 6 pasos está precalculada en los pesos, y se incluyen 6 cabezas PDD (probablemente un mecanismo de predicción/decodificación destilada) por variante de texto a imagen y de edición.

El text encoder son las 50 primeras capas de Qwen3-VL-32B, de las que se toma el hidden no normalizado de la capa 50; en edición, las características de las imágenes de referencia se inyectan a través del ViT. El ViT de referencia tiene 27 capas, hidden 1152 y patch 16, con 64 patches en el lado corto. El VAE es un ViT 2D de 24 capas, 16 cabezas de 64, ancho 1024, latente de 24 canales y 16× de submuestreo, con codificación y decodificación por bloques de 256 px. La conversión de AXERA cuantiza a NVFP4 las capas lineales del DiT y del text encoder, recorta el text encoder a 50 capas, pasa el ViT a bf16 y divide los tensores por capa y por tramos de secuencia (`seqNNNNN`) para que la NPU seleccione el kernel mínimo suficiente. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Texto a imagen con resolución libre en múltiplos de 32, desde 256 px hasta unos 16,7 megapíxeles (4096×4096, 6272×2688, 3840×2176, etc.).
- Edición de imagen por referencia con 1 a 3 imágenes de entrada, en proporciones de 1:1 a 3:1, y tamaño de salida libre hasta 4096×4096.
- Soporte de LoRA dinámico en formatos diffusers/PEFT, ComfyUI y kohya, con apilado de varios LoRA sin recargar el modelo base; ranks de 64 y 128 con selección automática y truncado SVD por encima de 128.
- Aceleración opcional de imágenes grandes: generación a media resolución y refinado con 1 o 2 pasos adicionales, aplicable solo a texto a imagen y con salida de al menos 3 megapíxeles.
- Servidor HTTP compatible con las APIs de OpenAI Images y A1111, además de CLI e interfaz web.
- No se declaran capacidades de tool calling, agentes, audio ni visión general más allá del uso de imágenes de referencia para edición.

## Casos de uso

- Generación de ilustración editorial a alta resolución: el modelo produce 3840×2176 en 65,9 s y 4096×4096 en 167,4 s, suficiente para portadas o láminas sin reescalado posterior.
- Prototipado rápido de conceptos: a 512×512 tarda 2,7 s y a 1024×1024 6,7 s, lo que permite iterar decenas de variantes por prompt en una sesión de diseño.
- Edición de producto con imagen de referencia: con una foto 1:1 de entrada y una instrucción de cambio de color o accesorio, la salida a 1024×1024 tarda 21,3 s, adecuada para catálogos de e-commerce.
- Composición multi-referencia: con 2 imágenes 1:1 como referencia y salida a 1024×1024 en 37,7 s, útil para mezclar estilo y sujeto en una sola generación.
- Personalización de estilo mediante LoRA: el apilado de LoRA sin recarga del modelo base (7,0 s a 1024×1024 con rank ≤ 64) permite mantener varias líneas de estilo y alternarlas en un mismo servidor.
- Despliegue en borde sin GPU: al ejecutarse íntegramente en la NPU del AX8860 con 30,8 GiB de memoria NPU, encaja en escenarios de privacidad donde las imágenes no pueden salir del dispositivo.
- Integración en pipelines existentes: el servidor HTTP compatible con OpenAI Images y A1111 permite sustituir un backend en la nube por el dispositivo local sin reescribir los clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU, etc.) en la información disponible. Los únicos datos son tiempos de inferencia medidos en el AX8860 con SDK 0.6.0, 4 núcleos NPU y 6 pasos:

| Resolucion (texto a imagen) | Tiempo total | DiT 6 pasos | VAE decode |
|---|---|---|---|
| 512×512 | 2,7 s | 2,2 s | 0,36 s |
| 1024×1024 | 6,7 s | 5,9 s | 0,64 s |
| 1376×768 | 6,9 s | 5,9 s | 0,80 s |
| 1440×1440 | 11,5 s | 9,6 s | 1,8 s |
| 2048×2048 | 27,4 s | 24,1 s | 3,1 s |
| 2720×1536 | 27,2 s | 24,1 s | 2,9 s |
| 3840×2176 | 65,9 s | 60,0 s | 5,6 s |
| 3072×3072 | 76,9 s | 70,1 s | 6,5 s |
| 4096×4096 | 167,4 s | 155,5 s | 11,5 s |
| 1024×1024 + LoRA (rank ≤ 64) | 7,0 s | 6,2 s | 0,64 s |
| 2048×2048 + LoRA (rank ≤ 64) | 29,1 s | 25,8 s | 3,1 s |

| Edicion (referencia) | Tiempo total | DiT 6 pasos |
|---|---|---|
| 1024×1024, 1 ref. 1:1 | 21,3 s | 17,2 s |
| 1024×1024, 1 ref. 4:3 | 25,7 s | 20,3 s |
| 1024×1024, 1 ref. 16:9 | 35,3 s | 26,7 s |
| 1024×1024, 2 ref. 1:1 | 37,7 s | 30,3 s |
| 2048×2048, 1 ref. 1:1 | 45,2 s | 38,6 s |
| 3840×2176, 1 ref. 16:9 | 110,8 s | 97,2 s |
| 4096×4096, 1 ref. 1:1 | 218,6 s | 197,2 s |

Con la aceleración de imágenes grandes activada, 2048×2048 baja de 27,4 s a 19,8 s (1 paso de refinado) o 23,8 s (2 pasos), y 4096×4096 de 167,4 s a 88,6 s o 114,4 s respectivamente.

## Requisitos de hardware

- NPU AX8860 (SDK 0.6.0) con 4 núcleos; el modelo está compilado específicamente para este SoC y no funciona en GPU convencional sin reconversión.
- Memoria NPU: 30,8 GiB en reposo tras cargar todos los pesos (unos 23 s de arranque); tras usar edición, aproximadamente 34 GiB.
- No cabe en GPU de consumo: los pesos ocupan 32,5 GB de repositorio y el consumo de memoria NPU supera ampliamente los 24 GB de una RTX 4090. No se proporcionan datos para A100 o H100 porque los binarios son AXModel.
- Opciones de despliegue: binario `axdiffusion-cli` (CLI) y `axdiffusion-server` (HTTP compatible con OpenAI Images y A1111, más interfaz web en el puerto configurado, por defecto 18500). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior; el servidor mantiene el proceso residente y reutiliza los kernels entre peticiones. La primera edición en un proceso añade unos 6 s de carga de kernels, y la primera combinación de LoRA añade unos 4 s de construcción de caché.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de difusión ni datos de calidad que permitan una comparación rigurosa. Como referencia estructural, el modelo base es Comfy-Org/MiniMax-H3-Image, del que esta versión es una conversión cuantizada y compilada para NPU; no se dispone de sus especificaciones completas ni de alternativas comparables en la misma información.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax-H3-Image Community License excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; no se permite usar, copiar, modificar, distribuir ni mostrar el modelo ni sus salidas en esas regiones. Revisar el archivo LICENSE para el resto de condiciones.
- El modelo está compilado para el SoC AX8860; no es portable a otras NPU ni a GPU sin reconversión y recompilación de los kernels.
- La cuantización NVFP4 en el DiT y el text encoder puede degradar el detalle fino frente al modelo original en bf16; la model card no cuantifica esta pérdida.
- El text encoder se ha recortado a las 50 primeras capas, lo que puede limitar la comprensión de prompts largos o complejos respecto al modelo completo.
- La aceleración de imágenes grandes reduce el detalle y, con 2 pasos de refinado, puede introducir artefactos en piel en retratos; solo está disponible para texto a imagen y con salida de al menos 3 megapíxeles.
- Determinismo limitado: la propia model card advierte de que ejecuciones repetidas de la misma entrada pueden diferir en detalles menores en la NPU.
- No se declaran idiomas soportados ni evaluación de sesgos; el comportamiento multilingüe depende del text encoder Qwen3-VL y no está documentado.
- Riesgo de alucinación visual y de fidelidad limitada en la edición con referencias: no se ofrecen métricas de consistencia entre la imagen de referencia y la salida.
- El consumo de memoria NPU (30,8–34 GiB) deja poco margen para otras cargas en el mismo SoC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Repositorio del motor de inferencia axdiffusion.cpp: https://github.com/AXERA-TECH/axdiffusion.cpp
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales.
