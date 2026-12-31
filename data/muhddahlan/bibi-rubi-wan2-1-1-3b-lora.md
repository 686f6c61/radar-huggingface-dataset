# muhddahlan/Bibi-Rubi-Wan2.1-1.3B-LoRA

## Resumen

Bibi-Rubi-Wan2.1-1.3B-LoRA es un adaptador LoRA para el modelo de generacion de video texto-a-video Wan2.1-T2V-1.3B (1.300 millones de parametros) desarrollado por Wan-AI y publicado en Hugging Face por el usuario muhddahlan. El adaptador especializa el modelo base para generar clips de dos personajes anime consistentes (llamados Bibi y Rubi en esta publicacion) a partir de una descripcion textual, resolviendo el problema de la deriva de identidad que presenta el modelo original, que redibuja al personaje en cada generacion.

El LoRA se entreno con 62 clips cortos renderizados en Blender usando una unica GPU RTX 3080 de 10 GB, con rank 16, 2.000 pasos y una tasa de aprendizaje de 1e-4. La recomendacion del autor es aplicar el adaptador con una fuerza de 0,6 para equilibrar la consistencia del personaje con la riqueza de los fondos. Los clips resultantes son cortos y de baja resolucion: 33 fotogramas a 640x368 pixeles.

Su relevancia actual es practica: demuestra que se puede entrenar un LoRA de personaje para un modelo de video de 1.3B en hardware de consumo y publicarlo bajo licencia Apache-2.0, tanto el adaptador como el modelo base. La release esta en su version inicial, con cero descargas y datos 2026-12-31, lo que indica un lanzamiento muy reciente sin validacion comunitaria todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16) sobre Wan2.1-T2V-1.3B, modelo de difusion texto-a-video |
| Parametros totales | 1.300 millones en el modelo base Wan2.1-T2V-1.3B; parametros del adaptador LoRA no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no lenguaje; genera 33 fotogramas a 640x368) |
| Tipos de cuantizacion | no disponible; la documentacion usa bfloat16 para el pipeline y float32 para el VAE |
| Idiomas soportados | no disponible (la generacion de video no depende de idioma; las prompts son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato estandar de diffsusers); el demo es video MP4 y las imagenes de antes/despues son JPG |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre el modelo Wan2.1-T2V-1.3B, un modelo de difusion texto-a-video de 1.300 millones de parametros publicado por Wan-AI. El pipeline emplea `WanPipeline` de la libreria `diffusers`, con el VAE `AutoencoderKLWan` en float32, el resto del modelo en bfloat16 y el planificador `UniPCMultistepScheduler` con `flow_shift=8.0`. El texto se codifica con un encoder de texto grande que, segun el autor, se ejecuto bloque a bloque para que cupiera en su equipo.

El entrenamiento utilizo 62 clips cortos renderizados en Blender, con 2.000 pasos, learning rate de 1e-4 y clips de 33 fotogramas a 640x368. El autor mide unos 4,7 segundos por paso con un pico de 5,1 GB de memoria, lo que permitio entrenar en una RTX 3080 de 10 GB. No se documenta el uso de tecnicas como decodificacion especulativa, attention lineal ni RLHF/DPO; la informacion disponible se limita a los hiperparametros del LoRA y el proceso de generacion del dataset sintetico en Blender.

## Capacidades

- Generacion de video texto-a-video de 33 fotogramas a 640x368 pixeles, con clips de aproximadamente 2 segundos (16 fps).
- Consistencia de personaje para dos identidades anime concretas (Bibi y Rubi), con descripciones detalladas en la prompt.
- Especializacion estilistica en anime cel shading con colores vivos, inducida por el dataset de Blender y reforzada por la prompt.
- Control de fuerza del adaptador mediante `set_adapters`: el autor recomienda 0,6 para recuperar fondos detallados (cielo nocturno, nieve, lluvia, interiores) frente a 1,0 que aplana los fondos.
- Soporte de `enable_model_cpu_offload()`, util para ejecutar en GPU con poca VRAM.
- Mantiene las capacidades del modelo base Wan2.1-T2V-1.3B, pero no se documentan otras capacidades (audio, vision, tool calling, agentes) en la informacion disponible.

## Casos de uso

- Prototipado rapido de escenas anime con personajes recurrentes: con la prompt completa y la fuerza 0,6 se obtienen clips de 2 segundos que mantienen la identidad de Bibi o Rubi, adecuado para prubeas de concepto y storyboards.
- Generacion de clips cortos para redes sociales: los 33 fotogramas a 640x368 y 16 fps cumplen directamente con formatos de video corto, aunque con calidad de fondo limitada.
- Iteracion de prompts en pipelines creativos: el LoRA permite mantener personajes fijos mientras se varian escenarios (parque, nieve, lluvia, interior), lo que simplifica la comparacion de prompts en un flujo de trabajo de animacion.
- Educacion y demostraciones de LoRA para video: el proyecto incluye scripts de entrenamiento e inferencia reproducibles en una RTX 3080, utiles como material didactico para ensenar el flujo `diffusers` con `WanPipeline` y adaptadores.
- Personaje virtual en contenido de marca o fan project independiente: al ser Apache-2.0, se puede integrar en producciones comerciales pequenas sin restricciones de licencia del adaptador.
- Banco de pruebas para evaluacion de consistencia de personaje en video: el material antes/despues con 8 escenas y controles de fuerza sirve como referencia para comparar tecnicas de personalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que aun no existe una puntuacion numerica y que la evaluacion se hizo a ojo sobre 8 escenas de prueba con un unico intento por escena.

## Requisitos de hardware

- VRAM estimada: 3,3 GB de GPU durante la generacion de video con los scripts del autor, sin contar el paso de texto ni el guardado; el pico de entrenamiento fue de 5,1 GB.
- GPU recomendadas: RTX 3080 10 GB (entrenamiento y generacion verificados); el modelo base de 1.3B cabe tambien en GPUs consumer de 8 GB o superiores con `enable_model_cpu_offload()`.
- Cabe en GPU consumer: si, en RTX 3080 10 GB y, con descarga a CPU, en tarjetas de 8 GB.
- Opciones de despliegue: `diffusers` con `WanPipeline` y `AutoencoderKLWan`; el autor publico scripts en `admud/open-model-lab` (experimento e004). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: unos 65 segundos por video de 33 fotogramas, sin contar la codificacion del texto ni el guardado; el entrenamiento fue de unos 4,7 segundos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bibi-Rubi-Wan2.1-1.3B-LoRA (este) | LoRA sobre 1.3B | Video 640x368, 33 fotogramas | ~2 s a 16 fps | Apache-2.0 | Hugging Face, diffusers |
| Wan2.1-T2V-1.3B (modelo base) | 1.300M | Video | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas de video abiertas (p. ej. modelos de otra familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de video abiertos no se puede completar con la informacion disponible; el unico punto de referencia documentado es el modelo base, del que este adaptador hereda arquitectura, licencia y tamano.

## Limitaciones y advertencias

- Los objetos sostenidos cambian de forma a mitad del clip (paraguas, helado).
- Los parques y campos aparecen planos y poco detallados.
- Deriva de detalles pequenos: las medias de Rubi pueden volverse rosas y puede aparecer temporalmente una segunda coleta.
- Las manos rapidas se ven borrosas.
- Los clips son cortos y de baja resolucion (33 fotogramas, 640x368), con posible alucinacion estructural en escenas complejas.
- La fuerza 1,0 aplana los fondos; el autor recomienda 0,6, que aun asi permite pequenas derivas en los detalles.
- La consistencia del personaje depende de incluir la descripcion completa en cada prompt; no se documenta el comportamiento con prompts en otros idiomas.
- El repo tiene 0 GB declarados en el momento de la consulta, lo que puede indicar pesos no subidos o no verificados; las pruebas del autor se hicieron con sus propios scripts y no con el fragmento de codigo corto de la model card, que segun el autor no se ha ejecutado de principio a fin.
- La licencia Apache-2.0 permite uso comercial, pero los personajes proceden de modelos CC0 de VRoid Studio (AvatarSample_E y AvatarSample_G), por lo que conviene verificar la cadena de licencias antes de uso comercial.
- No hay benchmarks numericos publicados que permitan evaluar calidad de forma objetiva.

## Enlaces

- [Hugging Face: muhddahlan/Bibi-Rubi-Wan2.1-1.3B-LoRA](https://huggingface.co/muhddahlan/Bibi-Rubi-Wan2.1-1.3B-LoRA)
- [Modelo base Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers)
- [Scripts de entrenamiento e inferencia (open-model-lab, experimento e004)](https://github.com/admud/open-model-lab/tree/main/experiments/e004)
- [Modelos CC0 de VRoid Studio en OpenGameArt](https://opengameart.org/content/vroid-studio-cc0-models)
