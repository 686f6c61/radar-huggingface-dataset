# mzloe/daedalus-models

## Resumen

Daedalus-models es un repositorio de pesos entrenados publicado por el usuario mzloe bajo licencia MIT, concebido como complemento del proyecto de codigo abierto mzloe/daedalus. No se trata de un modelo unico, sino de una coleccion heterogenea que agrupa dos familias de artefactos: por un lado, tres adaptadores LoRA de estilo (rango 16, solo UNet) para SDXL 1.0; por otro, checkpoints DDPM entrenados desde cero para generacion de imagenes de baja resolucion (32x32).

El objetivo del repositorio es permitir ejecutar el pipeline Daedalus sin necesidad de reentrenar en una sesion de Colab T4, descargando directamente los pesos ya entrenados. La relevancia es por tanto practica y educativa: sirve como material de referencia para experimentar con difusion (DDPM, DDIM, LoRA sobre SDXL) sin coste de computo de entrenamiento.

El tamano del repositorio es de 0,7 GB y la libreria declarada es diffusers. Los adaptadores LoRA se aplican sobre stabilityai/stable-diffusion-xl-base-1.0 junto con el VAE madebyollin/sdxl-vae-fp16-fix, mientras que los DDPM son modelos pequenos (~3,9 M de parametros) entrenados sobre datos de 32x32 (sprites RGB y Fashion-MNIST en escala de grises).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPM con U-Net 2D (~3,9 M parametros, base_channels=64) para los checkpoints from-scratch; LoRA rango 16 sobre UNet de SDXL 1.0 para los adaptadores |
| Parametros totales | ~3,9 M en cada DDPM; los LoRA son adaptadores (rango 16), no modelos completos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; se usan en fp16 en el ejemplo de diffusers) |
| Idiomas soportados | no disponible (generacion de imagen; los prompts se asumen en ingles segun los ejemplos) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA) y .pt (checkpoints DDPM) |

## Arquitectura y entrenamiento

Los adaptadores de estilo son LoRA de rango 16 aplicados exclusivamente al UNet de SDXL 1.0. Cada uno se entrena sobre un dataset distinto: Pokemon illustration sobre diffusers/pokemon-gpt4-captions, splash art de campeones de League of Legends sobre Riot Data Dragon, y anime cel shading sobre lambdalabs/naruto-blip-captions. Cada adaptador lleva asociada una trigger word que Daedalus antepone automaticamente cuando la fuerza del adaptador es mayor que 0,0; sin ella, segun el autor, los pesos LoRA infrarrendimiento y las puntuaciones caen de forma acusada.

Los checkpoints DDPM se entrenaron desde pesos aleatorios con un U-Net 2D de unos 3,9 M de parametros (base_channels=64), schedule de ruido coseno y 1000 pasos de difusion. Hay dos variantes: sprites RGB de 32x32 (in_channels=3) y Fashion-MNIST en escala de grises de 32x32 (in_channels=1). El muestreo rapido con DDIM a 50 pasos tarda entre 3 y 10 segundos en CPU convencional. Todos los pesos se entrenaron en GPUs gratuitas de Colab T4 usando los notebooks del repositorio mzloe/daedalus. No se documenta el numero de tokens ni composicion detallada de los datasets de entrenamiento mas alla de las fuentes citadas.

## Capacidades

- Generacion de imagenes de estilo Pokemon, splash art de League of Legends y anime cel shading mediante los adaptadores LoRA sobre SDXL 1.0.
- Generacion de sprites pixelados RGB de 32x32 desde ruido, con checkpoints en distintas fases de convergencia (epocas 5, 15, 30 y 50).
- Generacion de imagenes de moda en escala de grises de 32x32 (Fashion-MNIST) en cuatro checkpoints (epocas 5, 10, 20 y 30).
- Muestreo rapido con DDIM (50 pasos) apto para CPU.
- Aplicacion de trigger words automatica por Slot dentro del pipeline Daedalus.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; los ejemplos usan prompts en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Experimentacion educativa con difusion: usar los checkpoints DDPM de Fashion-MNIST para estudiar la evolucion del loss (de 0,04920 en la epoca 5 a 0,04221 en la epoca 30) y comprender el proceso de entrenamiento de un DDPM desde cero en CPU.
- Generacion de sprites para prototipos de videojuegos: el checkpoint ddpm_pixel_sprites/epoch_050.pt produce sprites RGB de 32x32 convergidos, utiles como placeholders o assets de baja resolucion en demos.
- Estilizado de ilustraciones con SDXL: cargar pokemon_sdxl_lora.safetensors con fuerza 0,8 y la trigger word "pokemon style illustration" para generar ilustraciones con estetica Pokemon en un pipeline de StableDiffusionXLPipeline.
- Creacion de arte promocional de tematica gaming: el adaptador lol_splash_sdxl_lora.safetensors (fuerza 0,8, trigger "league champion splash art") permite generar composiciones tipo splash art de campeones para maquetas o fan art.
- Filtrado y preprocesado de estilo anime: anime_sdxl_lora.safetensors (fuerza 0,75, trigger "anime cel shading style") sirve para generar referencias de cel shading en flujos de trabajo de animacion o ilustracion.
- Reproducibilidad de experimentos: descargar los pesos con el comando hf download indicado permite replicar los resultados del proyecto Daedalus sin reentrenar, util para validar pipelines de investigacion.
- Benchmarking de adaptadores LoRA: comparar el efecto de distintas fuerzas de LoRA (0,75 frente a 0,8) y la presencia o ausencia de trigger word sobre la calidad de salida, tal como sugiere el desglose A/B del repositorio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento son las perdidas MSE de entrenamiento de los DDPM de Fashion-MNIST:

| Checkpoint | Epoca | MSE de entrenamiento |
|---|---|---|
| ddpm_fashion_full/epoch_005.pt | 5 | 0,04920 |
| ddpm_fashion_full/epoch_010.pt | 10 | 0,04617 |
| ddpm_fashion_full/epoch_020.pt | 20 | 0,04395 |
| ddpm_fashion_full/epoch_030.pt | 30 | 0,04221 |

No se proporcionan metricas como FID, IS ni comparaciones con otros modelos.

## Requisitos de hardware

- Los checkpoints DDPM (~3,9 M de parametros) se ejecutan en CPU: el muestreo DDIM a 50 pasos tarda entre 3 y 10 segundos en una CPU convencional.
- Los adaptadores LoRA requieren cargar SDXL 1.0 completo, por lo que necesitan una GPU con VRAM suficiente para SDXL en fp16 (el ejemplo usa torch.float16 y .to("cuda")).
- GPU recomendadas para los LoRA: cualquier GPU con VRAM suficiente para SDXL en fp16; el autor entreno en Colab T4, lo que indica que una T4 es suficiente para entrenamiento e inferencia de estos adaptadores.
- Cabe en GPU de consumo: si, una T4 (16 GB) es suficiente segun la experiencia de entrenamiento documentada; no se detallan requisitos para GPUs de gama mas baja.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline con load_lora_weights y fuse_lora) para los LoRA; PyTorch directo (.pt) para los DDPM.
- Latencia y throughput: solo se documenta el rango de 3 a 10 segundos por muestra DDIM en CPU para los DDPM; no hay datos de latencia para los LoRA en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mzloe/daedalus-models (LoRA) | Adaptador LoRA rango 16 sobre SDXL 1.0 | adaptador (no modelo completo) | no aplica | MIT | Hugging Face, 91 descargas |
| mzloe/daedalus-models (DDPM) | DDPM from-scratch | ~3,9 M | no aplica | MIT | Hugging Face, 91 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base de difusion | no disponible en la informacion | no aplica | no disponible en la informacion | Hugging Face (modelo base referenciado) |
| madebyollin/sdxl-vae-fp16-fix | VAE para SDXL | no disponible en la informacion | no aplica | no disponible en la informacion | Hugging Face (dependencia referenciada) |

No se dispone de datos de rendimiento comparativo (FID, similitud de estilo, etc.) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Los DDPM generan exclusivamente imagenes de 32x32 (RGB o escala de grises), con calidad limitada a esa resolucion y a los datasets de entrenamiento (sprites y Fashion-MNIST).
- Los adaptadores LoRA dependen de las trigger words; sin ellas, el autor advierte que los pesos infrarrendimiento y las puntuaciones caen de forma acusada.
- Los LoRA se entrenaron sobre datasets especificos (Pokemon, splash art de League of Legends, anime), lo que limita su generalizacion fuera de esos estilos.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; los datasets de origen pueden introducir sesgos de estilo y contenido.
- Restricciones de licencia: el repositorio declara MIT, pero el uso comercial de los LoRA puede estar condicionado por las licencias de SDXL 1.0 y de los datasets de entrenamiento, que no se detallan.
- El repositorio tiene un unico like y 91 descargas, lo que sugiere una validacion comunitaria muy limitada; no hay evidencia de uso en produccion.
- Las fechas de creacion y actualizacion indicadas (diciembre de 2026) resultan anomalas y deben verificarse antes de citarlas.
- No se documentan idiomas soportados ni cuantizaciones disponibles; el uso en fp16 es el unico formato ejemplificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mzloe/daedalus-models
- Repositorio GitHub del proyecto: https://github.com/mzloe/daedalus
- Notebooks de entrenamiento: https://github.com/mzloe/daedalus/tree/main/notebooks
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE fp16 fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Dataset Pokemon con captions: https://huggingface.co/diffusers/pokemon-gpt4-captions
- Dataset Naruto BLIP captions: https://huggingface.co/lambdalabs/naruto-blip-captions
