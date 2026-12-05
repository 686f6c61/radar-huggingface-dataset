# mzloe/daedalus-models

## Resumen

Daedalus-models es un repositorio de artefactos de entrenamiento publicado por el usuario mzloe bajo licencia MIT, asociado al proyecto Daedalus (github.com/mzloe/daedalus). No se trata de un modelo de lenguaje, sino de una coleccion de pesos para generacion de imagenes organizada en dos etapas: checkpoints de un DDPM entrenado desde cero y adaptadores de estilo LoRA para SDXL 1.0. El repositorio ocupa 0,3 GB y esta etiquetado con diffusers, stable-diffusion-xl, lora y ddpm.

La etapa 1 consiste en un U-Net de aproximadamente 3,9 millones de parametros con schedule coseno y 1000 pasos de difusion, entrenado desde cero sobre imagenes de 32x32 pixeles RGB (sprites), con checkpoints en las epocas 5, 15, 30 y 50. La etapa 2 son tres adaptadores LoRA de rango 16 aplicados unicamente al UNet de SDXL 1.0, cada uno con su propia frase de activacion para estilos concretos (Pokemon, splash art de League of Legends y anime cel shading).

Su relevancia es acotada: es material de investigacion y experimentacion sobre entrenamiento de difusion desde cero y sobre personalizacion de estilo con LoRA, no un modelo listo para produccion. No hay pipeline declarado, no hay model card con metricas ni evaluaciones, y el numero de descargas es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPM (U-Net) en etapa 1; LoRA sobre UNet de SDXL 1.0 en etapa 2 |
| Parametros totales | ~3,9 M en el U-Net de etapa 1; LoRA de rango 16 en etapa 2 (parametros totales no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de imagenes; prompts presumiblemente en ingles) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints DDPM) y `.safetensors` (LoRA SDXL) |

## Arquitectura y entrenamiento

La etapa 1 es un DDPM entrenado desde cero con un U-Net de unos 3,9 millones de parametros, schedule coseno de ruido y 1000 timesteps, sobre un dataset de sprites pixel art de 32x32 RGB. Se publican checkpoints intermedios en las epocas 5, 15, 30 y 50, lo que permite estudiar la evolucion del aprendizaje y la calidad de muestreo a lo largo del entrenamiento. El tamano del dataset, el numero de pasos totales y la composicion exacta no estan disponibles en la informacion proporcionada.

La etapa 2 son adaptadores LoRA de rango 16 que se aplican exclusivamente al UNet de SDXL 1.0, dejando el text encoder sin modificar. Cada adaptador se activa con una frase disparadora concreta: `pokemon style illustration`, `league champion splash art` y `anime cel shading style`. No se documentan hiperparametros de entrenamiento (learning rate, batch size, numero de pasos, resolucion de las imagenes de entrenamiento) ni si hubo regularizacion o tecnicas adicionales como decodificacion especulativa (no aplicable en difusion).

## Capacidades

- Generacion de imagenes de sprites pixel art de 32x32 RGB mediante el DDPM de etapa 1.
- Aplicacion de estilos artisticos sobre SDXL 1.0 mediante los tres LoRA: ilustracion estilo Pokemon, splash art de campeones de League of Legends y anime con cel shading.
- Composicion con el pipeline base de SDXL 1.0: los LoRA se cargan como adaptadores sobre el UNet y se activan mediante prompt.
- Entrenamiento reproducible: los checkpoints intermedios permiten analizar curvas de aprendizaje del DDPM.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues: no disponibles; los prompts de activacion estan en ingles.

## Casos de uso

- Investigacion sobre difusion desde cero: usar los checkpoints `ddpm_pixel_sprites/epoch_{005,015,030,050}.pt` para estudiar como evoluciona la calidad de muestreo de un U-Net pequeno a lo largo de las epocas y validar schedules cosenos en datasets de baja resolucion.
- Generacion de assets para prototipos de videojuegos: el DDPM de 32x32 permite producir sprites pixel art rapidos para maquetas o pruebas de concepto, con la ventaja de un modelo de menos de 4 M de parametros que se ejecuta en CPU.
- Personalizacion de estilo en pipelines SDXL: cargar `pokemon_sdxl_lora.safetensors` en un flujo de SDXL 1.0 con la frase `pokemon style illustration` para generar ilustraciones coherentes con ese estilo sin reentrenar el modelo base.
- Produccion de arte promocional: emplear `lol_splash_sdxl_lora.safetensors` con el trigger `league champion splash art` para generar composiciones de tipo splash art en flujos de concept art.
- Filtrado y preprocesado de estilo anime: aplicar `anime_sdxl_lora.safetensors` con `anime cel shading style` para generar referencias visuales con sombreado plano en proyectos de animacion o ilustracion.
- Docencia y experimentacion con LoRA: el rango 16 y la aplicacion solo al UNet convierten estos adaptadores en un ejemplo compacto para explicar como funciona la personalizacion de difusion y comparar el efecto de distintas frases de activacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Etapa 1 (DDPM de ~3,9 M de parametros): inferencia viable en CPU; VRAM despreciable (por debajo de 1 GB) y ejecucion en cualquier GPU consumer.
- Etapa 2 (LoRA sobre SDXL 1.0): requiere cargar el modelo base SDXL 1.0, aproximadamente 6,9 GB en fp16 solo para el UNet, mas el VAE y el text encoder. VRAM estimada de 8 a 12 GB en fp16 con optimizaciones, y 16 GB o mas sin ellas.
- GPU recomendadas: RTX 3060 12 GB o superior para SDXL con LoRA; A100 o H100 para generacion por lotes a gran escala. El DDPM de etapa 1 funciona en cualquier GPU o incluso en CPU.
- Cabe en GPU consumer: si, tanto el DDPM (cualquier GPU) como los LoRA SDXL (RTX 3060 12 GB en adelante con fp16).
- Opciones de despliegue: diffusers para los LoRA sobre SDXL 1.0; los checkpoints `.pt` del DDPM requieren cargarse con PyTorch directamente (no hay formato GGUF ni conversion documentada a llama.cpp u Ollama, que no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mzloe/daedalus-models | DDPM from-scratch + LoRA SDXL | ~3,9 M (DDPM) / rango 16 (LoRA) | no aplica | MIT | Hugging Face, 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | Difusion latent (UNet + VAE + text encoder) | ~3,5 B (UNet) | no aplica | CreativeML Open RAIL++-M | Hugging Face, ampliamente adoptado |
| runwayml/stable-diffusion-v1-5 | Difusion latent | ~860 M (UNet) | no aplica | CreativeML Open RAIL-M | Hugging Face, muy extendido |

La comparacion con SDXL 1.0 es directa porque los LoRA de Daedalus se aplican sobre ese modelo base: el repositorio no sustituye a SDXL, lo complementa. Frente a SD 1.5, el DDPM de etapa 1 es ordenes de magnitud menor y esta limitado a 32x32, por lo que no es un competidor en calidad de imagen general.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto como entrada mas alla de los prompts de difusion ni genera respuestas.
- El DDPM de etapa 1 solo genera imagenes de 32x32 RGB; su calidad y diversidad son limitadas por el tamano del modelo y del dataset, no documentado.
- Los LoRA de estilo dependen de SDXL 1.0 y de sus propias limitaciones (sesgos del dataset de entrenamiento de SDXL, problemas con texto en imagenes, manos y composiciones complejas).
- Riesgo de sobreajuste a los estilos concretos (Pokemon, League of Legends, anime): pueden reproducir sesgos estilisticos y elementos protegidos por derechos de terceros; la licencia MIT del repositorio no exime del cumplimiento de derechos de autor de las franquicias referenciadas.
- No hay evaluaciones publicadas, ni FID, ni comparaciones cuantitativas: la calidad real de los adaptadores no esta verificada.
- Cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad que valide los artefactos.
- No se documentan hiperparametros de entrenamiento ni composicion del dataset, lo que dificulta la reproducibilidad.
- Uso comercial permitido por la licencia MIT del repositorio, pero sujeto a la licencia del modelo base SDXL 1.0 y a los derechos de las franquicias cuyos estilos se imitan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mzloe/daedalus-models
- Proyecto Daedalus en GitHub: https://github.com/mzloe/daedalus
