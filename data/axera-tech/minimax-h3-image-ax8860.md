# AXERA-TECH/MiniMax-H3-Image-AX8860

## Resumen

MiniMax-H3-Image-AX8860 es un paquete de pesos y programas compilados para ejecutar el modelo generativo de imagen MiniMax-H3-Image sobre el acelerador NPU AX8860 de AXERA. El autor, AXERA-TECH, parte del modelo base alojado en Comfy-Org/MiniMax-H3-Image y lo adapta: cuantiza las capas lineales del DiT y del codificador de texto a NVFP4, precalcula la modulación AdaLN para muestreo en 6 pasos, recorta el codificador de texto a las primeras 50 capas de Qwen3-VL-32B y convierte el codificador visual a bf16. El resultado es un artefacto de 33 GB que corre enteramente en el NPU, sin CFG y con decodificación en 6 pasos Euler.

El modelo cubre dos tareas: generación de texto a imagen (resoluciones múltiplo de 32 desde 256 px hasta unos 16,7 millones de píxeles) y edición con 1 a 3 imágenes de referencia en proporciones de 1:1 a 3:1. La arquitectura es un transformer de difusión (DiT) de 50 capas con hidden 5376 y 56 cabezas de 128 dimensiones, alimentado por un codificador de texto Qwen3-VL-32B (solo las 50 primeras capas) y un VAE de imagen basado en ViT 2D de 24 capas con latentes de 24 canales y downsampling 16x.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de difusión de gran tamaño en hardware de borde con NPU dedicada, con latencias medidas en placa (2,4 s para 512x512, 6,1 s para 1024x1024, 155,1 s para 4096x4096) y soporte de LoRA dinámico sin recargar el modelo base. La licencia, MiniMax-H3-Image Community License, excluye expresamente su uso en la Unión Europea, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de 50 capas con codificador de texto Qwen3-VL-32B (50 capas), codificador visual Qwen3-VL ViT (27 capas) y VAE de imagen ViT 2D (24 capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia de texto + imagen hasta 16896 tokens en texto a imagen; hasta 20480 en edición (texto + salida + referencias) |
| Tipos de cuantización | NVFP4 en capas lineales del DiT y del codificador de texto; bf16 en norms, embeddings, AdaLN, cabezas PDD, VAE y ViT |
| Idiomas soportados | no disponible (el codificador de texto es Qwen3-VL-32B, multilingüe, pero la model card no detalla idiomas) |
| Licencia | MiniMax-H3-Image Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (NVFP4 empaquetado como uint8 y bf16), más programas AXModel compilados para NPU AX8860 |

## Arquitectura y entrenamiento

El componente generativo es un DiT de 50 capas con hidden 5376, 56 cabezas de 128 dimensiones, FFN de 14336 y patchificación 1x2x2. El texto se codifica con las primeras 50 capas de Qwen3-VL-32B, tomando el hidden no normalizado de la capa 50; en edición, las características de las imágenes de referencia se inyectan mediante el ViT de Qwen3-VL (27 capas, hidden 1152, patch 16, 64 patches en el lado corto). El VAE de imagen es un ViT 2D de 24 capas, 16 cabezas de 64 dimensiones, ancho 1024, 24 canales latentes y downsampling 16x, con codificación y decodificación por bloques de 256 px.

El muestreo usa 6 pasos Euler con sigma de 1,0 a 0,0 y sin CFG (la modulación AdaLN está precalculada para esos 6 pasos). La cuantización NVFP4 almacena cada valor E2M1 en medio byte (dos por byte, nibble bajo primero), con escalas E4M3 cada 16 elementos y una escala global FP32 por tensor. La model card no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo original MiniMax-H3-Image y no se reproducen aquí. La innovación destacable es la adaptación completa a NPU con soporte de LoRA dinámico (formatos diffusers/PEFT, ComfyUI y kohya, apilables, con rango 64 o 128 seleccionado automáticamente y truncado SVD por encima de 128) y la aceleración opcional de imágenes grandes, que genera a media resolución y añade 1 o 2 pasos finales en el tamaño objetivo.

## Capacidades

- Generación de texto a imagen con resolución libre en múltiplos de 32, desde 256 px hasta aproximadamente 16,7 millones de píxeles (4096x4096, 6272x2688, etc.).
- Edición de imagen con 1 a 3 imágenes de referencia en proporciones de 1:1 a 3:1, con tamaño de salida libre hasta 4096x4096.
- Soporte de LoRA dinámico apilable sin recargar el modelo base, en formatos diffusers/PEFT, ComfyUI y kohya.
- Aceleración opcional para imágenes grandes (mitad de resolución más 1 o 2 pasos de refinado), aplicable solo a texto a imagen y con salida de al menos 3 millones de píxeles.
- Inferencia completa en NPU AX8860: codificador de texto, DiT, VAE y codificador visual de referencias.
- Servicio HTTP compatible con las APIs de OpenAI Images y A1111, además de interfaz web, mediante axdiffusion-server.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking; es un modelo de generación de imagen.

## Casos de uso

- Generación de ilustraciones a alta resolución en estación de trabajo con NPU: el modelo produce 4096x4096 en 155,1 s y 2048x2048 en 24,7 s en un AX8860, adecuado para arte conceptual o fondos que requieren detalle fino.
- Edición de producto con imágenes de referencia: con 1 a 3 referencias en proporciones de 1:1 a 3:1 y prompts como cambiar color o añadir un accesorio, el flujo tarda 19,6 s para 1024x1024 con una referencia 1:1, útil para variaciones de catálogo.
- Prototipado rápido de texto a imagen en local: 512x512 en 2,4 s y 1024x1024 en 6,1 s permiten iterar prompts en un bucle interactivo sin depender de la nube.
- Personalización de estilo con LoRA: al soportar LoRA apilables en formatos ComfyUI y kohya sin recargar el modelo base (6,5 s para 1024x1024 con LoRA de rango ≤ 64), encaja en pipelines de fine-tuning de estilo o personaje conmutables en caliente.
- Integración en servicios de generación de imágenes autoalojados: axdiffusion-server expone endpoints compatibles con OpenAI Images y A1111, de modo que herramientas existentes pueden apuntar a la placa sin cambios de cliente.
- Procesamiento por lotes de imágenes grandes con requisitos de latencia moderados: la aceleración de imagen grande reduce 4096x4096 de 155,1 s a 84,1 s con 1 paso de refinado, útil para renderizado desatendido en el borde.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse íntegramente en NPU local con pesos safetensors, permite generar y editar imágenes sin enviar datos a servicios externos, siempre que la ubicación quede fuera de las regiones excluidas por la licencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (FID, CLIP score, etc.), pero sí mediciones de latencia en placa AX8860 (SDK 0.6.0, 4 núcleos NPU, 6 pasos, prompt de unos 20 tokens):

| Resolución | Tiempo total | DiT 6 pasos | Decodificación VAE |
|---|---|---|---|
| 512x512 | 2,4 s | 1,9 s | 0,36 s |
| 1024x1024 | 6,1 s | 5,3 s | 0,65 s |
| 1376x768 | 6,2 s | 5,2 s | 0,82 s |
| 1440x1440 | 10,5 s | 8,6 s | 1,8 s |
| 2048x2048 | 24,7 s | 21,4 s | 3,2 s |
| 2720x1536 | 24,4 s | 21,4 s | 2,9 s |
| 3840x2176 | 61,5 s | 55,6 s | 5,7 s |
| 3072x3072 | 72,0 s | 65,2 s | 6,5 s |
| 4096x4096 | 155,1 s | 143,5 s | 11,3 s |
| 1024x1024 + LoRA (rango ≤ 64) | 6,5 s | 5,7 s | 0,64 s |
| 2048x2048 + LoRA (rango ≤ 64) | 26,3 s | 23,0 s | 3,1 s |

Aceleración de imagen grande (opcional, desactivada por defecto):

| Tamaño | Directo | 1 paso de refinado | 2 pasos de refinado |
|---|---|---|---|
| 2048x2048 | 24,7 s | 18,7 s | 22,4 s |
| 2720x1536 | 24,4 s | 18,8 s | 22,5 s |
| 4096x4096 | 155,1 s | 84,1 s | 107,9 s |

Edición con imagen de referencia (segunda imagen del proceso):

| Salida / referencia | Tiempo total | DiT 6 pasos |
|---|---|---|
| 1024x1024, 1 referencia 1:1 | 19,6 s | 15,5 s |
| 1024x1024, 1 referencia 4:3 | 24,6 s | 18,3 s |
| 1024x1024, 1 referencia 16:9 | 33,0 s | 24,4 s |
| 1024x1024, 2 referencias 1:1 | 35,2 s | 27,7 s |
| 2048x2048, 1 referencia 1:1 | 42,3 s | 35,7 s |
| 3840x2176, 1 referencia 16:9 | 104,2 s | 90,5 s |
| 4096x4096, 1 referencia 1:1 | 202,0 s | 186,7 s |

Datos adicionales: el arranque con todos los pesos en memoria NPU tarda unos 23 s, ocupa 30,8 GiB de NPU en reposo y unos 34 GiB tras usar edición. Cada referencia consume aproximadamente 1 s de codificación visual y 2 s de codificación VAE (en 1:1; más en proporciones alargadas). El uso de LoRA en edición incrementa el DiT un 3-6 % (rango ≤ 64) o un 14 % (rango ≤ 128). La primera combinación de LoRA tarda unos 4 s en construirse y cachearse.

## Requisitos de hardware

- Acelerador NPU AX8860 de AXERA, con SDK 0.6.0 y 4 núcleos NPU; el paquete incluye programas AXModel compilados específicamente para esta placa, por lo que no es ejecutable en GPU convencional sin reconversión.
- Memoria NPU: 30,8 GiB con todos los pesos cargados en reposo y aproximadamente 34 GiB tras usar el modo edición.
- Almacenamiento: repositorio de 33 GB; los pesos son safetensors legibles sin framework específico, pero los programas de inferencia son binarios para AX8860.
- Despliegue: binarios axdiffusion-cli (línea de comandos) y axdiffusion-server (HTTP compatible con OpenAI Images y A1111, más interfaz web) incluidos en bin/.
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI; el único runtime disponible es axdiffusion.cpp, del propio autor.
- Latencia y throughput medidos: 2,4 s por imagen 512x512, 6,1 s por 1024x1024 y 155,1 s por 4096x4096 en texto a imagen; no se publica throughput agregado en peticiones concurrentes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparativas publicadas en la información proporcionada para confrontar este paquete con alternativas de la misma categoría. La comparación solo puede establecerse a nivel de despliegue:

| Modelo | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Image-AX8860 | Paquete DiT cuantizado para NPU AX8860 | Secuencia hasta 16896 (texto a imagen) y 20480 (edición); salida hasta 4096x4096 | MiniMax-H3-Image Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Pesos y binarios en Hugging Face, 313 descargas |
| Comfy-Org/MiniMax-H3-Image (modelo base) | Modelo de difusión de imagen original | no disponible | no disponible | Disponible en Hugging Face como base del paquete |
| Alternativas de difusión ejecutables en GPU de consumo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia MiniMax-H3-Image Community License excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos: no se permite usar, copiar, modificar, distribuir ni mostrar el modelo ni sus salidas en esas regiones. Es un caveat crítico para cualquier despliegue en España.
- El paquete está compilado para el NPU AX8860 con SDK 0.6.0; no es portable a otras GPU o NPU sin reconversión de los programas AXModel.
- El muestreo es fijo en 6 pasos Euler sin CFG; no se documentan opciones para aumentar pasos o activar guidance, lo que limita el ajuste fino de calidad frente a otros flujos de difusión.
- El codificador de texto se ha recortado a las primeras 50 capas de Qwen3-VL-32B, lo que puede degradar la comprensión de prompts complejos respecto al modelo original.
- La aceleración de imagen grande puede introducir artefactos: la model card advierte de posibles manchas en piel en retratos al usar 2 pasos de refinado.
- El NPU puede producir diferencias menores de detalle entre ejecuciones con la misma entrada, lo que afecta a la reproducibilidad exacta.
- No se publican datos de sesgos, tasas de alucinación visual ni evaluación de calidad (FID, CLIP, etc.), por lo que no hay evidencia cuantitativa de fidelidad al prompt.
- El uso de LoRA con rango superior a 128 se trunca mediante SVD, con la consiguiente pérdida de información.
- El modo edición consume más memoria NPU (unos 34 GiB frente a 30,8 GiB) y añade latencia por cada imagen de referencia.
- No se especifican los idiomas soportados por el codificador de texto en esta ficha; la model card no los detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Runtime de inferencia axdiffusion.cpp: https://github.com/AXERA-TECH/axdiffusion.cpp
