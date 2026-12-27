# Frankiemallun/Wan2.2-I2V-A14B-Lightning-Diffusers

## Resumen

Wan2.2-I2V-A14B es la variante de generacion imagen-a-video (I2V) del modelo difuso Wan2.2, desarrollado por Wan-AI (Alibaba). Esta ficha corresponde a la reproduccion subida por el usuario Frankiemallun en formato Diffusers, combinando los pesos de Wan2.2-I2V-A14B con la destilacion Lightning de Lightx2v para acelerar la inferencia. El modelo genera clips de 5 segundos a resoluciones de 480p y 720p a partir de una imagen inicial y un prompt textual.

La arquitectura introduce un esquema Mixture-of-Experts (MoE) en el modelo de difusion, separando expertos especializados por tramos de timesteps. Con 14.288.901.184 parametros totales (aproximadamente 14B), se posiciona como uno de los modelos de generacion de video de mayor capacidad en el ecosistema abierto, con entrenamiento sobre un volumen de datos significativamente superior a Wan2.1 (+65,6 % de imagenes y +83,2 % de videos).

Su relevancia actual radica en la combinacion de calidad cinematografica y optimizacion de inferencia: la version Lightning reduce el numero de pasos de muestreo necesarios, lo que hace viable la generacion de video de alta resolucion en GPUs de consumo como la RTX 4090, algo poco habitual en modelos de 14B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video con Mixture-of-Experts (MoE) |
| Parametros totales | 14.288.901.184 (~14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (generacion de video, clips de 5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers) |

## Arquitectura y entrenamiento

Wan2.2 introduce un esquema MoE en el dominio de la difusion de video: en lugar de un unico modelo que procesa todos los timesteps de denoising, el proceso se divide entre expertos especializados segun el tramo temporal. Esto amplia la capacidad efectiva del modelo sin incrementar el coste computacional por paso, ya que en cada momento solo se activa el experto correspondiente.

El entrenamiento emplea un dataset notablemente ampliado respecto a Wan2.1, con datos de video e imagen anotados con etiquetas detalladas de iluminacion, composicion, contraste y tonalidad cromatica, lo que permite un control estetico mas preciso. La variante Lightning de Lightx2v es un destilado del modelo base optimizado para reducir el numero de pasos de muestreo, manteniendo calidad a 480p y 720p. La informacion disponible no detalla el numero exacto de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) en resoluciones de 480p y 720p.
- Generacion de clips de 5 segundos con movimiento complejo y semantica coherente.
- Control estetico cinematografico (iluminacion, composicion, contraste, tono).
- Muestreo acelerado mediante destilacion Lightning (menos pasos que el modelo base).
- Integracion nativa con Diffusers (`WanImageToVideoPipeline`) y ComfyUI.
- Compatibilidad con prompts textuales para condicionar la generacion.

## Casos de uso

- **Prototipado de contenido audiovisual**: convertir storyboards o fotos fijas en clips de 5 segundos a 720p para presentaciones y previsualizaciones, aprovechando la calidad cinematografica del modelo.
- **Publicidad y marketing**: animar fotografias de producto con prompts de iluminacion y composicion controlables, gracias a las etiquetas esteticas del dataset de entrenamiento.
- **Efectos visuales para cine o videojuegos**: generar planos de transicion imagen-a-video que se integren en pipelines de postproduccion con ComfyUI o Diffusers.
- **Herramientas creativas para redes sociales**: produccion automatizada de clips cortos a partir de imagenes clave, apoyandose en la inferencia acelerada de la variante Lightning.
- **Investigacion en generacion de video**: servir como baseline de 14B parametros con licencia Apache 2.0 para experimentos academicos y comparativas frente a modelos comerciales.
- **Documentacion y e-learning**: animar diagramas o escenas estaticas para ilustrar procesos, usando prompts descriptivos y control de estilo.
- **Aplicaciones de Reels y avatares**: animar retratos o personajes con movimiento realista a partir de una unica imagen.

## Benchmarks y rendimiento

La informacion disponible indica que Wan2.2 supera a los principales modelos comerciales en la mayoria de dimensiones clave del benchmark Wan-Bench 2.0, pero no se proporcionan numeros concretos.

| Benchmark | Resultado | Modelo comparado | Fuente |
|---|---|---|---|
| Wan-Bench 2.0 | no disponible | no disponible | model card |

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 68,8 GB en precisión nativa; la inferencia requiere al menos ~30 GB en configuraciones estándar, y significativamente mas si no se aplica cuantizacion u offloading.
- **GPU recomendadas**: A100 80 GB, H100 para inferencia multi-GPU sin comprimir; RTX 4090 (24 GB) es viable segun la model card para modelos de la familia Wan2.2, especialmente con la optimizacion Lightning y offloading.
- **GPU de consumo**: la model card menciona ejecucion en RTX 4090 para el modelo TI2V-5B; para el A14B se recomienda verificar memoria efectiva con la variante Lightning.
- **Despliegue**: Diffusers (`WanImageToVideoPipeline`), ComfyUI, y el codigo de inferencia multi-GPU del repositorio `Wan-Video/Wan2.2`. No se mencionan vLLM, llama.cpp ni Olama (no aplicables a modelos de difusion).
- **Latencia y throughput**: no disponibles en la informacion proporcionada; la destilacion Lightning esta disenada para reducir el numero de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | ~14B (MoE) | 480p / 720p | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720p @ 24 fps | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | ~14B (MoE) | 480p / 720p | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- **Repositorio de terceros**: esta ficha corresponde a una reproduccion subida por el usuario Frankiemallun (0 descargas, 0 likes), no al repositorio oficial de Wan-AI; conviene validar integridad y procedencia antes de usarlo en produccion.
- **Datos incompletos**: la model card no detalla cuantizaciones disponibles, idiomas soportados, ni hiperparametros de inferencia recomendados.
- **Alucinacion visual**: como todo modelo generativo de difusion, puede producir artefactos, incoherencias de movimiento o deformaciones en escenas complejas.
- **Sesgos**: no hay informacion sobre sesgos del dataset de entrenamiento; los modelos de video suelen heredar sesgos de los datos de origen.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las politicas del modelo original Wan2.2.
- **Contexto temporal limitado**: los clips se limitan a 5 segundos; no es adecuado para videos largos sin composicion posterior.
- **Requisitos de memoria elevados**: el repositorio de 68,8 GB y un modelo de 14B dificultan el despliegue en hardware modesto sin cuantizacion u offloading.

## Enlaces

- Hugging Face (esta reproduccion): https://huggingface.co/Frankiemallun/Wan2.2-I2V-A14B-Lightning-Diffusers
- Modelo oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Modelo oficial TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Lightx2v Wan2.2-Lightning: https://huggingface.co/lightx2v/Wan2.2-Lightning
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Web oficial: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
