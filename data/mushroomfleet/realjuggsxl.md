# mushroomfleet/RealJuggsXL

## Resumen

RealJuggsXL es un checkpoint fusionado de Stable Diffusion XL 1.0 (text-to-image) creado por Drift Johnson (djz) bajo el usuario mushroomfleet. Combina los pesos de Juggernaut XL v2 (RunDiffusion/KandooAI) y RealVisXL V5.0 (SG161222) mediante una tecnica de fusion denominada Fake-Cubic-Hermite U-Net block graphing, orientada a obtener mejores resultados de checkpoints fusionados. El modelo se publica en tres variantes: los pesos originales, una version con el LoRA SDXL-Lightning de 4 pasos integrado y otra con el de 8 pasos.

El modelo se distribuye en formato `.safetensors` en fp16 y en cuantizaciones GGUF (Q8_0, Q5_K y Q4_K) generadas con stable-diffusion.cpp, donde solo se cuantiza la UNet y se mantienen los dos codificadores de texto CLIP (CLIP-L y CLIP-G) y el VAE en FP16. Su relevancia es practica: ofrece un checkpoint SDXL de calidad fotografica con opciones de generacion en 4 u 8 pasos y versiones ligeras de 3,83 a 4,85 GB para equipos con VRAM limitada.

No es un modelo de lenguaje: no genera texto, codigo ni razonamiento, sino imagenes a partir de prompts textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL 1.0 (UNet + doble codificador CLIP-L/CLIP-G + VAE) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K y Q4_K (solo UNet; CLIP y VAE en FP16); pesos originales en fp16 |
| Idiomas soportados | No disponible (prompts en texto; la model card no especifica idiomas) |
| Licencia | CreativeML Open RAIL-M (hereda la de Juggernaut XL v2); RealVisXL V5.0 es CreativeML Open RAIL++-M |
| Formato de pesos | `.safetensors` (fp16) y `.gguf` (Q8_0, Q5_K, Q4_K con sufijo `-fp16clip`) |

## Arquitectura y entrenamiento

RealJuggsXL no se entrena desde cero: es una fusion (merge) de dos checkpoints SDXL 1.0, Juggernaut XL v2 y RealVisXL V5.0. La tecnica empleada, Fake-Cubic-Hermite U-Net block graphing, es el metodo de fusion que el autor presenta como objeto de estudio para estudiantes de Stable Diffusion. No se dispone de datos sobre el dataset de entrenamiento de los modelos base, el numero de tokens, ni procesos de RLHF/DPO, dado que se trata de modelos de difusion y no de lenguaje.

Las variantes 4step y 8step incorporan los LoRA SDXL-Lightning de ByteDance (4 y 8 pasos) fusionados en los pesos, lo que permite generar imagenes en un numero reducido de pasos con CFG bajo (en torno a 1) y sampler Euler con timesteps SGM uniform. Las cuantizaciones GGUF se generaron con stable-diffusion.cpp y contienen el modelo completo (UNet, codificadores de texto y VAE), por lo que no requieren cargar componentes adicionales.

## Capacidades

- Generacion de imagenes text-to-image con SDXL 1.0, con calidad fotografica derivada de Juggernaut XL v2 y RealVisXL V5.0.
- Generacion rapida en 4 pasos (variante 4step) y en 8 pasos (variante 8step) mediante SDXL-Lightning.
- Uso como checkpoint SDXL estandar con sampler, numero de pasos y CFG habituales en la variante original.
- Compatibilidad con el ecosistema SDXL (LoRAs, embeddings negativos, upscalers) segun la model card.
- Ejecucion en equipos con VRAM limitada gracias a las cuantizaciones GGUF Q4_K (3,83 GB) y Q5_K (4,10 GB).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente text-to-image.

## Casos de uso

- Ilustracion y arte digital: generar imagenes fotograficas o estilizadas a partir de prompts en SDXL, usando la variante original con el sampler y CFG habituales.
- Prototipado rapido de conceptos visuales: la variante 4step permite iterar en 4 pasos con CFG bajo, adecuada para explorar composiciones antes de renderizar con mas calidad.
- Generacion en equipos con poca VRAM: las cuantizaciones Q4_K (3,83 GB) y Q5_K (4,10 GB) permiten ejecutar el modelo completo con stable-diffusion.cpp en GPUs de gama media.
- Creacion de material para formacion: el modelo se publico explicitamente como material didactico sobre fusion de checkpoints (Fake-Cubic-Hermite U-Net block graphing), util en cursos de Stable Diffusion.
- Flujos de trabajo con LoRAs y embeddings: al ser un checkpoint SDXL 1.0 estandar, puede combinarse con LoRAs y embeddings negativos del ecosistema, como los publicados por el mismo autor.
- Generacion de imagenes para proyectos personales o creativos: la licencia CreativeML Open RAIL-M permite uso personal y creativo sujeto a sus restricciones.
- No es adecuado para despliegue comercial detras de APIs de pago sin licencia comercial explicita de RunDiffusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, comparativas de calidad) para ninguna de las variantes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamano de los archivos GGUF es de 3,83 GB (Q4_K), 4,10 GB (Q5_K) y 4,85 GB (Q8_0), y los `.safetensors` en fp16 son sustancialmente mayores (el repo completo ocupa 55,3 GB con todas las variantes). La VRAM real depende del runtime y de la resolucion de generacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de las cuantizaciones GGUF, las versiones Q4_K y Q5_K estan pensadas para equipos con VRAM limitada; las versiones fp16 requieren GPUs de gama alta.
- Opciones de despliegue: stable-diffusion.cpp para los archivos GGUF (formato para el que fueron creados); los `.safetensors` son compatibles con el ecosistema SDXL habitual (interfaces de difusion basadas en PyTorch).
- Latencia y throughput: no disponibles. Las variantes 4step y 8step estan disenadas para reducir el numero de pasos de muestreo, pero no se publican cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealJuggsXL | SDXL 1.0 merge (text-to-image) | No disponible | No aplica | CreativeML Open RAIL-M | Hugging Face (mushroomfleet) |
| Juggernaut XL v2 | SDXL 1.0 (text-to-image) | No disponible | No aplica | CreativeML Open RAIL-M | Hugging Face (RunDiffusion) |
| RealVisXL V5.0 | SDXL 1.0 (text-to-image) | No disponible | No aplica | CreativeML Open RAIL++-M | Hugging Face (SG161222) |
| SDXL-Lightning (LoRA) | LoRA de destilacion para SDXL | No disponible | No aplica | No disponible en la informacion | Hugging Face (ByteDance) |

RealJuggsXL se posiciona como una fusion de los dos primeros, con las variantes Lightning derivadas del tercero. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de sesgos y alucinacion visual: al ser un modelo de difusion, puede generar atributos inexistentes o representaciones sesgadas segun el prompt; no se documentan analisis de sesgo.
- Licencia restrictiva para uso comercial: hereda CreativeML Open RAIL-M de Juggernaut XL v2, cuyos terminos prohiben el despliegue detras de servicios de API de pago sin licencia comercial explicita de RunDiffusion; la restriccion se aplica a este merge y a todas sus variantes y cuantizaciones.
- Idiomas: la model card no especifica idiomas soportados para los prompts.
- Las variantes 4step y 8step requieren CFG bajo (en torno a 1) y sampler Euler con timesteps SGM uniform; un CFG alto o muchos mas pasos tienden a sobreprocesar la imagen.
- Las cuantizaciones GGUF solo cuantizan la UNet; los codificadores CLIP y el VAE permanecen en FP16, por lo que el ahorro de memoria es parcial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/RealJuggsXL
- Modelo base Juggernaut XL: https://huggingface.co/RunDiffusion/Juggernaut-XL
- Modelo base RealVisXL V5.0: https://huggingface.co/SG161222/RealVisXL_V5.0
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes (upscaler): https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
