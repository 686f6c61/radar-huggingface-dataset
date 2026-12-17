# Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-I2V-A14B-WarpBit-T2.5 es una version cuantizada del modelo de generacion de video imagen-a-video Wan2.2-I2V-A14B-Diffusers de Wan-AI (Alibaba), publicada por el usuario independiente Jugan1996 y construida con el runtime WarpBit v0.6 de Lishu Technologies. Se trata de una cuantizacion de tipo data-free (sin datos de calibracion ni destilacion) que comprime ambos expertos de 14B del DiT original (transformer de ruido alto y transformer_2 de ruido bajo, unos 57 GiB en BF16) hasta 8,978 GiB en disco (4,489 GiB por experto), lo que supone una reduccion aproximada de 6,35 veces.

El objetivo es claro: permitir la inferencia de un modelo de generacion de video de gran tamano en GPUs de consumo de 8 a 12 GB de VRAM sin offload. Segun la model card, cada experto activo ocupa 4,56 GiB residentes y 8,11 GiB de pico en una RTX 3060 de 12 GB, ejecutando 832x480x33 fotogramas a 25,67 s/pass con SageAttention y acumulacion FP16.

Es relevante porque democratiza el acceso a un DiT de video de 14B+14B en hardware asequible, manteniendo, segun el autor, una paridad de coseno de velocidad de 0,9999 frente al modelo BF16. No obstante, la ficha debe leerse con cautela: los datos provienen exclusivamente de la model card del autor y no hay benchmarks independientes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) 3D de Wan2.2, doble experto (High-Noise + Low-Noise), cuantizado con WarpBit v0.6 F2-X10 (2,25 bits) |
| Parametros totales | ~28B en el modelo base (dos expertos de 14B); en esta version cuantizada, 800 lineales cuantizados (400 por experto, 98,33%) |
| Parametros activos | No es MoE en el sentido de enrutado; se activa un experto de 14B por paso (High-Noise o Low-Noise) |
| Longitud de contexto | No disponible (modelo de difusion de video; depende de resolucion y numero de fotogramas) |
| Tipos de cuantizacion | WarpBit v6_f2_x10, 2,25 bits (data-free, zero-calibration, zero-distillation); existe una variante H4 de 4,125 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 para los pesos (derivados de Wan-AI); runtime WarpBit con doble licencia AGPL-3.0 / comercial |
| Formato de pesos | Pesos cuantizados WarpBit para Diffusers (carpetas `transformer` y `transformer_2`); repo de 9,6 GB |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B-Diffusers es un Diffusion Transformer 3D para generacion de video imagen-a-video, con dos expertos de 14B parametros (High-Noise y Low-Noise) que se aplican en fases distintas del proceso de denoising. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento data-free de 2,25 bits mediante WarpBit v0.6 (esquema F2-X10), que cuantiza 400 capas lineales por experto (el 98,33% de las lineales) sin necesidad de conjunto de calibracion ni destilacion.

La innovacion tecnica principal es el propio runtime WarpBit, que incluye kernels CUDA propios, acumulacion FP16 ("Full-Turbo") y soporte para SageAttention (80/80 hits segun el autor). El VAE (AutoencoderKLWan) y el codificador de texto (UMT5-XXL) se mantienen sin cuantizar y deben cargarse desde el repositorio base de Wan-AI. El autor reporta una paridad de coseno de velocidad de 0,999866 (experto High-Noise) y 0,999919 (Low-Noise) frente al modelo BF16.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video) con resolucion y numero de fotogramas configurables (el ejemplo verificado usa 832x480x33f).
- Generacion de video condicionada por texto (prompt) en ingles y chino, mediante el codificador UMT5-XXL.
- Inferencia en dos fases con los dos expertos (High-Noise y Low-Noise) para el proceso de denoising.
- Ejecucion en GPUs de consumo de 8-12 GB sin offload, gracias a la cuantizacion de 2,25 bits.
- Aceleracion mediante SageAttention y acumulacion FP16 (modo Full-Turbo).
- Integracion con Diffusers (clase WanTransformer3DModel) a traves del loader de WarpBit.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de audio; es un modelo generativo de video, no un LLM.

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo con GPU de consumo: un desarrollador con una RTX 3060 de 12 GB puede generar clips de 832x480x33f sin offload, lo que permite iterar sobre prompts y estilos sin alquilar GPU en la nube.
- Animacion de imagenes fijas para marketing y redes sociales: a partir de una fotografia de producto o un fotograma clave, el modelo genera un clip corto animado, adecuado para piezas de pocos segundos en formatos sociales.
- Previsualizacion de storyboards en produccion audiovisual: convertir bocetos o frames clave en clips animados para validar ritmo y composicion antes de la produccion final.
- Generacion de fondos y b-roll para videojuegos o aplicaciones interactivas: clips cortos en bucle a partir de una imagen de referencia, con la ventaja de ejecutarse en hardware local.
- Investigacion en cuantizacion de modelos de difusion: el modelo sirve como caso de estudio reproducible de cuantizacion data-free de 2,25 bits en DiTs de video, con telemetria publicada en JSON por el autor.
- Demostraciones educativas de generacion de video en local: permite mostrar el pipeline completo (VAE, text encoder, DiT cuantizado) en un portatil con GPU de 8-12 GB, algo inviable con el modelo BF16 de ~57 GiB.
- Evaluacion comparativa de calidad de cuantizacion: comparar la variante T2.5 (2,25 bits) con la H4 (4,125 bits) del mismo autor para medir el impacto de la precision en la calidad del video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FVD, VBench, CLIP score, etc.) en la informacion disponible. El autor unicamente reporta metricas internas de inferencia y paridad numerica en una RTX 3060 de 12 GB a 832x480x33f:

| Metrica | transformer (High-Noise) | transformer_2 (Low-Noise) | Total dual-expert |
|---|---|---|---|
| Lineales cuantizadas | 400 (98,33%) | 400 (98,33%) | 800 |
| Tamano en disco | 4,489 GiB | 4,489 GiB | 8,978 GiB |
| VRAM residente | 4,56 GiB | 4,57 GiB | 4,56 GiB activo |
| VRAM pico | 8,11 GiB | 8,11 GiB | 8,11 GiB |
| BF16-Opt (s/pass) | 28,29 | 28,18 | 28,2 |
| Full-Turbo FP16-acc + SageAttn (s/pass) | 25,67 (1,10x, 80/80 Sage) | 25,71 (1,10x, 80/80 Sage) | 25,7 |
| Coseno de velocidad | 0,999866 | 0,999919 | finite=True |

No hay datos de calidad perceptual del video (FVD, VBench) ni comparaciones con el modelo BF16 en terminos de calidad visual.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,11 GiB de pico por experto activo (4,56 GiB residentes) a 832x480x33f, segun el autor. El VAE y el codificador UMT5-XXL se cargan aparte y anaden consumo no cuantificado.
- GPU recomendadas: el autor verifica en una NVIDIA RTX 3060 de 12 GB; el rango objetivo son GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.). No hay datos para A100/H100, aunque deberian funcionar sin problema.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB sin offload segun la model card. La variante H4 de 4,125 bits ocupa 7,20 GiB por experto activo, tambien dentro de 12 GB.
- Opciones de despliegue: el modelo requiere el runtime WarpBit (repositorio Lishu-Technologies/WarpBit, instalacion con pip y `warpbit build`) y Diffusers (WanTransformer3DModel). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de video). SageAttention es opcional pero recomendado.
- Latencia y throughput estimados: 25,67-25,71 s/pass en RTX 3060 12 GB a 832x480x33f en modo Full-Turbo; 28,2 s/pass en BF16-Opt. El tiempo total de generacion depende del numero de pasos de denoising, que no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-T2.5 (este) | ~28B (2x14B), cuantizado a 2,25 bits | 832x480x33f verificado | 25,7 s/pass en RTX 3060 12 GB; coseno 0,9999 vs BF16 | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B-WarpBit-H4 | ~28B (2x14B), cuantizado a 4,125 bits | no disponible | 7,20 GiB por experto activo; RMSE 10,125% | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers (base) | ~28B (2x14B) en BF16 | no disponible | ~57 GiB en BF16; requiere GPUs de datacenter o multiples GPUs | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de comparaciones con otros modelos de image-to-video (por ejemplo, de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bits es muy agresiva; aunque el autor reporta paridad numerica de 0,9999 en coseno de velocidad, no hay evaluacion perceptual del video (FVD, VBench) que confirme la ausencia de artefactos visuales.
- Todos los datos de rendimiento y calidad provienen de la model card del autor; no hay verificacion independiente ni benchmarks de terceros.
- El runtime WarpBit esta bajo AGPL-3.0 o licencia comercial: el uso en productos propietarios requiere adquirir la licencia comercial (contacto en el repositorio). Los pesos en si son Apache-2.0.
- El modelo no es oficial de Wan-AI/Alibaba; es una cuantizacion de terceros no afiliada ni respaldada por el fabricante.
- Requiere cargar el VAE (AutoencoderKLWan) y el codificador UMT5-XXL sin cuantizar desde el repositorio base, lo que anade VRAM y complejidad al despliegue.
- El soporte de idiomas se limita a ingles y chino (prompts); no hay datos sobre otros idiomas.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video, potencialmente amplificados por la cuantizacion extrema.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento en la documentacion disponible.
- El repositorio tiene muy pocas descargas (71) y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Variante H4 (4,125 bits): https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria JSON v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-I2V-A14B-WarpBit-T2.5
