# ExclusiveMovies/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video a partir de texto e imagen (text-image-to-video, TI2V), desarrollado por el equipo Wan de Alibaba y distribuido en el repositorio ExclusiveMovies/Wan2.2-TI2V-5B. Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de generacion de video Wan2.1, y resuelve la generacion conjunta de video 720P a 24 fps tanto desde una descripcion textual como desde una imagen de partida.

Su relevancia radica en que introduce un VAE de alta compresion (ratio 16x16x4) que reduce drasticamente el coste computacional frente a los modelos de la misma familia con arquitectura MoE (A14B y 14B), permitiendo ejecutar generacion de video 720P@24fps en una unica GPU de consumo como la RTX 4090. El modelo tiene 5B parametros, esta bajo licencia Apache 2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video con VAE de alta compresion (ratio 16x16x4); la familia Wan2.2 usa MoE en las variantes A14B, no en la variante 5B |
| Parametros totales | 5B |
| Parametros activos | no aplica (la variante 5B no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 34.2 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para video que combina un VAE con ratio de compresion 16x16x4 y un backbone de 5B parametros. A diferencia de las variantes A14B (text-to-video e image-to-video), que emplean una arquitectura Mixture-of-Experts que separa el proceso de denoising entre expertos especializados por timestep, la variante 5B es un modelo denso optimizado para eficiencia. El VAE de alta compresion es la innovacion principal: reduce el espacio latente y permite generar 720P a 24 fps en hardware de consumo.

Segun la model card, Wan2.2 se entreno con un 65,6% mas de imagenes y un 83,2% mas de videos que Wan2.1, con datos esteticos curados y etiquetados en iluminacion, composicion, contraste y tono de color para permitir control estilistico cinematografico. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 fps.
- Generacion de video a partir de imagen (image-to-video) a 720P y 24 fps.
- Generacion hibrida text-image-to-video (TI2V) en un mismo modelo.
- Control estetico cinematografico mediante etiquetas de iluminacion, composicion, contraste y tono de color.
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica respecto a Wan2.1.
- Soporte multilingue de prompts en ingles y chino.
- Integracion con ComfyUI y Diffusers.
- Inferencia multi-GPU en las variantes A14B; la variante 5B esta disenada para GPU de consumo individual.

## Casos de uso

- Generacion de video publicitario a partir de texto: el modelo produce clips 720P@24fps directamente desde un prompt, lo que permite iterar creatividades sin equipo de produccion.
- Animacion de imagenes de producto: usando la modalidad image-to-video, se animan fotos fijas de producto para catalogos y redes sociales manteniendo la identidad visual.
- Prototipado rapido de storyboards: guionistas y directores pueden convertir descripciones en clips de referencia para validar escenas antes de rodar.
- Creacion de contenido para redes sociales: la generacion en GPU de consumo (RTX 4090) permite a creadores individuales producir video 720P sin infraestructura de datacenter.
- Investigacion academica en generacion de video: al ser Apache 2.0 y ejecutable en una sola GPU, sirve como baseline reproducible para experimentos de difusion de video.
- Integracion en pipelines de ComfyUI o Diffusers: estudios de animacion pueden encadenar el modelo con otros nodos (upscaling, interpolacion) para flujos de postproduccion automatizados.
- Generacion de video multilingue: prompts en ingles y chino permiten atender mercados de habla inglesa y china con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models", pero no incluye tablas numericas de MMLU, VBench ni metricas equivalentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 34,2 GB, lo que sugiere que la inferencia en precision completa requiere mas de 24 GB, mientras que el modelo esta disenado para ejecutarse en una RTX 4090 (24 GB) probablemente con cuantizacion u offloading.
- GPU recomendadas: RTX 4090 para uso en consumo; para las variantes A14B se requiere inferencia multi-GPU.
- Cabe en GPU de consumo: si, explicitamente en RTX 4090 segun la model card.
- Opciones de despliegue: inferencia via repositorio oficial Wan2.2 (PyTorch >= 2.4.0), ComfyUI, Diffusers, y descarga via huggingface-cli o modelscope-cli.
- Latencia y throughput estimados: no disponible; la model card lo describe como "one of the fastest 720P@24fps models currently available" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | no disponible | 720P@24fps | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | no disponible | 480P y 720P | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | no disponible | 480P y 720P | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | no disponible | Apache 2.0 | GitHub, Hugging Face |

La variante 5B se diferencia de las A14B por ser un modelo denso mas ligero, ejecutable en una sola GPU de consumo y con soporte conjunto de text-to-video e image-to-video, frente a las A14B que separan ambas tareas y requieren inferencia multi-GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos web a gran escala, es esperable sesgo de representacion.
- Riesgo de alucinacion: como modelo generativo de video, puede producir contenido visual incoherente o no fiel al prompt, especialmente en escenas con movimiento complejo.
- Limitaciones de contexto o idioma: solo soporta prompts en ingles y chino; no se documenta la longitud maxima de prompt.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia y de los datos de entrenamiento subyacentes.
- Caveats para produccion: el repositorio ExclusiveMovies/Wan2.2-TI2V-5B tiene 0 descargas y 0 likes, por lo que conviene verificar su procedencia frente al repositorio oficial Wan-AI/Wan2.2-TI2V-5B antes de usarlo en produccion. La model card no detalla cuantizaciones oficiales ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ExclusiveMovies/Wan2.2-TI2V-5B
- Hugging Face oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
