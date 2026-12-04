# jaygensi/cyberrealistic-xl-lightning-npu

## Resumen

CyberRealistic XL Lightning NPU es una conversión del modelo de difusión Stable Diffusion XL (en concreto el fine-tune fotorrealista CyberRealistic XL v10 de Cyberdelia) con la destilación de 8 pasos SDXL-Lightning de ByteDance fusionada en el UNet, compilada como binarios de contexto QNN para la NPU Hexagon de los chips Snapdragon de Qualcomm. El objetivo no es servir el modelo en un servidor con GPU, sino ejecutar generación de imágenes texto-a-imagen de forma local y acelerada en teléfonos Android compatibles, en particular a través de la aplicación LATAS.

El paquete se distribuye como seis ficheros `.bin` (dos codificadores de texto CLIP, el UNet partido en tres grafos y el VAE) cuantizados en w8a16, con entradas y salidas en punto fijo de 16 bits. El UNet de 2,6 mil millones de parámetros se corta en tres grafos en los límites de bloques para que cada uno tenga el tamaño aproximado de un UNet de SD 1.5. La resolución es de 768 px (variante principal) o 1024 px (variante nativa de SDXL), y el repositorio ocupa 45,1 GB porque incluye un zip por chip y por resolución.

Es relevante porque demuestra el despliegue de difusión de alta calidad en NPU móvil con un contrato de ejecución explícito y reproducible, aunque su estado es claramente experimental: solo la build de 1024 px para SM8550 se ha ejecutado en un dispositivo real (Galaxy Z Fold 5), y el resto se ha compilado sin pruebas en hardware. La licencia Open RAIL++ permite uso comercial con las restricciones habituales de las licencias RAIL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + VAE + dos codificadores CLIP), destilacion SDXL-Lightning de 8 pasos fusionada como LoRA en el UNet |
| Parametros totales | UNet de 2,6 B; total del pipeline no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (texto de 77 tokens por codificador) |
| Tipos de cuantizacion | w8a16 (pesos de 8 bits, activaciones de 16 bits); entradas y salidas en punto fijo uint16 con escala y offset |
| Idiomas soportados | no disponible (el prompt se procesa con CLIP ViT-L/14 y OpenCLIP ViT-bigG/14, fundamentalmente ingles) |
| Licencia | openrail++ (Open RAIL++-M y Open RAIL-M; uso comercial permitido con restricciones de uso) |
| Formato de pesos | binarios de contexto QNN (`.bin`) empaquetados en zips por chip; no hay safetensors ni GGUF |
| Resolucion de salida | 768 x 768 o 1024 x 1024 segun la variante |
| Pasos de muestreo | exactamente 8, CFG 1, Euler simple (sin prompt negativo) |
| Chips soportados | SM8550 (v73, soc 43), SM8650 (v75, soc 57), SM8750 (v79, soc 69), SM8850 (v81, soc 87), SM8845 (v81, soc 97, experimental) |
| Tamano del repo | 45,1 GB (zips de ~3,7-3,8 GB por chip y resolucion) |

## Arquitectura y entrenamiento

El modelo parte de CyberRealistic XL v10, un fine-tune fotorrealista de Stable Diffusion XL base 1.0, al que se le ha fusionado la LoRA de destilación SDXL-Lightning de 8 pasos (`sdxl_lightning_8step_lora.safetensors`, Lin et al.) directamente en los pesos del UNet. Esa fusión es la que impone el contrato de inferencia: exactamente 8 pasos, CFG 1 (una pasada de UNet por paso, sin prompt negativo) y muestreo Euler simple. El fichero `euler.txt` incluido en cada zip indica al motor LATAS que aplique ese modo.

La conversión a NPU corta el UNet en tres grafos en los límites de bloques (`unet_1.bin`, `unet_2.bin`, `unet_3.bin`). Los tensores que cruzan un corte tienen nombres fijos y se pasan de un grafo al siguiente por nombre, todos en formato NHWC de 4 dimensiones; la escala y el offset de cada entrada y salida están almacenados en los binarios, y las codificaciones de los tensores de corte difieren entre grafos, por lo que el runtime debe desquantizar y requantizar. Los dos codificadores de texto (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) y el VAE se compilan como grafos independientes. No se documenta el dataset de entrenamiento original ni el proceso de RLHF/DPO, ya que se trata de una conversión de un modelo preentrenado, no de un entrenamiento nuevo.

## Capacidades

- Generación de imágenes texto-a-imagen fotorrealistas a 768 x 768 o 1024 x 1024 píxeles.
- Inferencia en 8 pasos exactos con CFG 1, lo que reduce el coste computacional frente a los 20-50 pasos de SDXL estándar.
- Ejecución local en la NPU Hexagon de chips Snapdragon, sin depender de servidores ni GPU de escritorio.
- Dos codificadores de texto complementarios (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) para el condicionamiento del prompt.
- Soporte de semilla fija para reproducibilidad, según la prueba documentada con la misma semilla y tres prompts.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo de difusión de imagen.
- No se documentan capacidades multilingües; el comportamiento con prompts en castellano no está verificado.

## Casos de uso

- Generación de imágenes fotorrealistas en aplicaciones Android: integración de los binarios en un motor QNN propio (como hace LATAS con `npu_engine.cpp`, `sd_version = 3`) para ofrecer retratos y escenas fotográficas sin conexión.
- Prototipado de arte conceptual en movilidad: un diseñador puede generar variaciones de una escena con semilla fija y tres prompts distintos directamente en un Galaxy Z Fold 5, como se documenta en la prueba del autor.
- Aplicaciones de edición fotográfica asistida: el modelo produce imágenes con textura de piel natural si se añaden términos como `visible skin pores, freckles, flyaway hair, fine film grain, natural skin texture, unretouched, RAW photo`, útil para bancos de imágenes de referencia.
- Investigación en despliegue de difusión en NPU: el contrato de seis binarios y el corte del UNet en tres grafos sirven como caso de estudio reproducible para quienes trabajen con QNN y LiteRT.
- Generación de contenido para redes sociales o catálogos: la resolución de 1024 px y el realismo del fine-tune permiten producir imágenes listas para publicación con 8 pasos de inferencia.
- Pruebas de compatibilidad de hardware: los zips por chip permiten validar el comportamiento de la NPU en distintos Snapdragon (SM8550, SM8650, SM8750, SM8850) antes de desplegar una app comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente menciona una prueba cualitativa en un Galaxy Z Fold 5 (SM8550) con la build de 1024 px: imágenes fotográficas naturales de una mujer pelirroja en un bosque, con la misma semilla y tres prompts. No se registraron velocidad ni memoria. El resto de builds no se han simulado ni ejecutado en dispositivo; solo se comprobaron los codificadores de texto en el simulador HTP x86 de Qualcomm.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la NPU Hexagon del SoC, no en GPU. El consumo de memoria del dispositivo no está documentado.
- GPU recomendadas: ninguna; el modelo no está pensado para GPU. No hay binarios para CUDA ni Metal.
- Cabe en GPU de consumo: no, al no existir formato para GPU (no hay safetensors ni GGUF en el repositorio).
- Chips compatibles: Snapdragon 8 Gen 2 (SM8550, Hexagon v73), 8 Gen 3 (SM8650, v75), 8 Elite (SM8750, v79), 8 Elite Gen 5 (SM8850, v81) y 8 Gen 5 (SM8845, v81, soc 97, experimental).
- Un binario compilado para un SoC no carga en otro: un binario para soc 87 es rechazado por el DSP de un SM8845 (issue 7516 de google-ai-edge/LiteRT).
- Opciones de despliegue: motor QNN propio o la app LATAS; también el simulador HTP x86 de Qualcomm para validación de los codificadores de texto.
- Latencia y throughput: no disponibles; el autor indica que no se registraron velocidad ni memoria en la prueba en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberRealistic XL Lightning NPU (este) | UNet 2,6 B | 768 o 1024 px, 8 pasos | Binarios QNN por chip | openrail++ | Hugging Face, experimental |
| CyberRealistic XL v10 (base) | UNet 2,6 B | 1024 px, 20-50 pasos tipicos | safetensors / diffusers | openrail++ | Hugging Face |
| SDXL-Lightning (ByteDance) | UNet 2,6 B | 1024 px, 2/4/8 pasos | LoRA safetensors | CreativeML Open RAIL++-M | Hugging Face |
| Stable Diffusion XL base 1.0 | UNet 2,6 B | 1024 px | safetensors / diffusers | CreativeML Open RAIL++-M | Hugging Face |

La comparativa se limita a la familia SDXL porque no se dispone de datos de rendimiento de alternativas compiladas para NPU móvil en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: solo la build de 1024 px para SM8550 se ha ejecutado en un teléfono real; las builds para SM8650, SM8750, SM8850 y SM8845 no se han simulado ni ejecutado en dispositivo.
- La build de 768 px para SM8550 tampoco se ha ejecutado en un teléfono.
- La build para SM8845 (Snapdragon 8 Gen 5) solo carga en el simulador x86 de Qualcomm con los codificadores de texto comprobados.
- Contrato de inferencia rígido: exactamente 8 pasos, CFG 1 y Euler simple; no admite prompt negativo ni otros samplers.
- La piel puede salir demasiado lisa ("retocada") con prompts simples; se recomienda añadir términos de textura explícitos.
- El upscaler Real-ESRGAN General x4v3 que usa LATAS con `--x4` suaviza aún más la piel, por lo que la app reañade la textura fina del original.
- Sin datos de velocidad ni de consumo de memoria en dispositivo.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión; no se documentan evaluaciones de sesgo.
- El prompt se procesa con CLIP, predominantemente en inglés; el comportamiento en castellano no está verificado.
- Licencia Open RAIL++: el uso comercial está permitido, pero sujeto a las restricciones de uso de las licencias Open RAIL++-M y Open RAIL-M.
- El repositorio ocupa 45,1 GB por incluir un zip por chip y resolución; hay que descargar solo el correspondiente al dispositivo.
- No hay pesos en safetensors ni GGUF, por lo que no se puede ejecutar en GPU convencional sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jaygensi/cyberrealistic-xl-lightning-npu
- Modelo base CyberRealistic XL: https://huggingface.co/cyberdelia/CyberRealisticXL
- Stable Diffusion XL base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- SDXL-Lightning (ByteDance): https://huggingface.co/ByteDance/SDXL-Lightning
- Issue 7516 de google-ai-edge/LiteRT (rechazo de binarios entre SoC): https://github.com/google-ai-edge/LiteRT/issues/7516
