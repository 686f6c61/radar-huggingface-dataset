# Lonecatone23/Krealism

## Resumen

Krealism es un ajuste fino (finetune) orientado al fotorrealismo del modelo de difusion Krea 2 Turbo, desarrollado por el usuario Lonecatone23 y publicado en Hugging Face bajo licencia MIT. Su proposito es generar imagenes con aspecto cinematografico, color natural y encuadres espontaneos (estilo "candid"), sin necesidad de aplicar LoRAs adicionales. El modelo esta empaquetado especificamente para su uso en ComfyUI y se distribuye en multiples variantes de cuantizacion.

El modelo parte de una arquitectura de difusion text-to-image con aproximadamente 12.820 millones de parametros (12,8 B), un tamano considerable para un modelo de generacion de imagen que lo situa en la gama de modelos como FLUX o Qwen-Image. La version actual es la V3.1, que incluye seis variantes de pesos (bf16, int8, mxfp8, w4a8, nvfp4 y fp8) con distintos compromisos entre calidad, tamano y velocidad.

La relevancia de Krealism radica en su enfoque practico: ofrece un pipeline de inferencia rapido (hasta 0,26 s/step en una RTX 5090 con la variante nvfp4), configuracion simplificada (10 pasos, cfg 1.0, sampler Euler) y una calidad fotorrealista que el autor documenta con metricas LPIPS frente a la referencia bf16. Esta pensado para creadores que trabajan en ComfyUI y necesitan resultados realistas sin montar cadenas complejas de LoRAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (base: Krea 2 Turbo) |
| Parametros totales | 12.820.073.036 (12,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (convrot), mxfp8, w4a8, nvfp4, fp8, GGUF q8_0 (V1.0) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el autor no especifica idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Krealism es un finetune de Krea 2 Turbo, un modelo de difusion para generacion de imagenes a partir de texto. El autor no detalla en la model card la arquitectura interna del modelo base (tipo de backbone, mecanismo de atencion ni variante de difusion), por lo que estos datos no estan disponibles. Lo que si se especifica es el pipeline de uso: text-to-image con VAE `qwen_image_vae`, 10 pasos de muestreo, cfg 1.0, sampler Euler y scheduler Simple, siguiendo la plantilla oficial de Krea 2 en ComfyUI.

El entrenamiento se orienta a un estilo concreto: aspecto de pelicula, color natural y encuadre espontaneo, sin necesidad de LoRAs. El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente en difusion). La innovacion destacable esta en el empaquetado de cuantizaciones: la variante int8_convrot logra una diferencia LPIPS de 0,007 frente a bf16 (practicamente identica), y las variantes mxfp8 y w4a8 incorporan escalas por bloque (una escala cada 32 valores en mxfp8) para mejorar la fidelidad en 8 y 4 bits respectivamente.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de descripciones textuales, con estetica cinematografica y color natural.
- Estilo "candid": encuadres espontaneos y naturales, sin necesidad de LoRAs de realismo.
- Inferencia rapida: 10 pasos con cfg 1.0, sampler Euler y scheduler Simple.
- Multiples niveles de cuantizacion para adaptarse a distintos presupuestos de VRAM y generaciones de GPU.
- Compatibilidad con ComfyUI como entorno principal de despliegue (carpeta `models/diffusion_models/`).
- Soporte de GGUF (variante q8_0 de la V1.0) para flujos basados en llama.cpp/ComfyUI-GGUF.
- No se documentan capacidades de edicion de imagen, inpainting, controlnet, vision, audio ni tool calling.

## Casos de uso

- Retrato y fotografia de personas: el modelo esta ajustado para realismo facial y color natural, adecuado para generar retratos con aspecto de fotografia profesional sin necesidad de LoRAs adicionales.
- Storyboards y previsualizacion cinematografica: su estetica de pelicula y encuadre candid lo hacen util para generar frames de referencia en preproduccion de video o cortometrajes.
- Contenido para redes sociales y marketing: generacion rapida de imagenes realistas de producto o estilo de vida con la variante int8 o w4a8, que permite iterar en tarjetas de gama media.
- Prototipado de conceptos visuales: con 10 pasos y cfg 1.0, el ciclo de generacion es corto, lo que facilita explorar variaciones de una idea en pocos segundos.
- Integracion en pipelines de ComfyUI: al colocarse en `diffusion_models/` y usar el VAE de Qwen-Image, se puede encadenar con nodos de upscaling, postprocesado o composicion dentro de flujos existentes.
- Despliegue en hardware de consumo: las variantes nvfp4 y w4a8 (8,8 GB) permiten ejecutar el modelo en GPUs de 8-12 GB, como una RTX 5060 portatil, a velocidades de 2,6-2,8 s/step a 1 MP.
- Generacion de imagenes de referencia para datasets: util para aumentar datos visuales de entrenamiento con estilo fotografico controlado, siempre que se respete la licencia MIT y se documente el origen sintetico.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (FID, CLIP score, etc.). La unica metrica documentada es la diferencia LPIPS frente a la referencia bf16, medida un paso desde el mismo punto de partida, promediada sobre 3 prompts y 3 puntos de un render de 8 pasos.

| Variante | Tamano | LPIPS vs bf16 | Velocidad (RTX 5090, 1 MP) |
|---|---|---|---|
| bf16 | 26,3 GB | referencia | 0,59 s/step |
| int8_convrot | 14,1 GB | 0,007 (practicamente identica) | 0,30 s/step |
| mxfp8 | 14,5 GB | 0,019 (muy cercana) | 0,33 s/step |
| w4a8 | 8,8 GB | 0,031 (cercana) | 0,33 s/step |
| nvfp4 | 8,8 GB | 0,059 (misma persona, cambian detalles) | 0,26 s/step |
| fp8 | 14,1 GB | 0,016 (muy cercana) | 0,46 s/step |

En una RTX 5060 portatil de 8 GB, las variantes mxfp8 y w4a8 corren a 2,6-2,8 s/step a 1 MP, aproximadamente el doble de rapido que bf16 (5,8 s/step).

## Requisitos de hardware

- VRAM estimada: 26,3 GB para bf16; 14,1-14,5 GB para int8, fp8 y mxfp8; 8,8 GB para w4a8 y nvfp4.
- GPU recomendadas: RTX 5090 para maxima velocidad (0,26-0,59 s/step a 1 MP); RTX 50 series para aprovechar nvfp4 y mxfp8 de forma nativa; RTX 30 series y superiores para w4a8.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con las variantes de 4 y 8 bits (nvfp4, w4a8, int8, mxfp8, fp8).
- Opciones de despliegue: ComfyUI (principal), con soporte de GGUF para la variante q8_0 de la V1.0. Las variantes mxfp8 y w4a8 requieren una version actualizada de ComfyUI con Comfy Kitchen.
- Latencia y throughput: 0,26-0,59 s/step en RTX 5090 a 1 MP segun variante; 2,6-5,8 s/step en RTX 5060 portatil de 8 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de informacion suficiente sobre los modelos base para establecer una comparativa rigurosa. Krea 2 Turbo es el modelo de partida, pero la informacion proporcionada no incluye sus especificaciones completas ni resultados comparables. Alternativas de la misma categoria (generacion text-to-image fotorrealista de ~12 B de parametros) como FLUX.1 o Qwen-Image no aparecen documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krealism V3.1 | 12,8 B | no disponible | MIT | Hugging Face |
| Krea 2 Turbo (base) | no disponible | no disponible | no disponible | no disponible |
| FLUX.1 | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Qwen-Image | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no documenta sesgos demograficos, culturales ni estilisticos del modelo; al ser un finetune de realismo, puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos, textuales o fisicos incoherentes, especialmente en manos, texto en imagen y escenas complejas.
- La calidad depende de la variante de cuantizacion: nvfp4 (LPIPS 0,059) cambia detalles faciales y de identidad respecto a bf16; para trabajo de maxima fidelidad conviene int8_convrot o bf16.
- Las variantes mxfp8 y w4a8 requieren una version reciente de ComfyUI con Comfy Kitchen; instalaciones antiguas no las cargan.
- No se especifican idiomas soportados para los prompts; el rendimiento multilingue no esta documentado.
- La licencia MIT permite uso comercial, pero el autor no aclara las condiciones del modelo base Krea 2 Turbo ni posibles restricciones heredadas; conviene verificar la licencia del modelo original antes de un despliegue comercial.
- El repo ocupa 192,8 GB, lo que exige planificacion de almacenamiento si se descargan todas las variantes.
- No hay garantia de soporte ni mantenimiento por parte del autor; es un proyecto individual con 53 descargas y 2 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Lonecatone23/Krealism
- Instagram del autor: https://www.instagram.com/synth.studio.models/
- Ko-fi del autor: https://ko-fi.com/lonecatone
