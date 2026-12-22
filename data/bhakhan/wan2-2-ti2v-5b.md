# bhakhan/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video (text-to-video e image-to-video) desarrollado por Wan-AI, el equipo de Wan (Alibaba). Este repositorio concreto (`bhakhan/Wan2.2-TI2V-5B`) es una réplica del checkpoint oficial `Wan-AI/Wan2.2-TI2V-5B`, con licencia Apache 2.0 y pipeline `text-to-video`.

El modelo resuelve la generacion de video en alta definicion (720P a 24 fps) en hardware de consumo, algo poco habitual en modelos de video de codigo abierto. Para ello emplea un VAE propietario (Wan2.2-VAE) con una tasa de compresion de 16×16×4, que reduce drasticamente el coste computacional del espacio latente. Con 5.000 millones de parametros, es uno de los modelos 720P@24fps mas rapidos disponibles segun la model card.

La relevancia actual radica en que Wan2.2 introduce una arquitectura Mixture-of-Experts (MoE) en modelos de difusion de video (en las variantes A14B) y, en esta variante TI2V-5B, un VAE de alta compresion que permite ejecutar inferencia en una unica GPU de consumo como la RTX 4090, acercando la generacion de video de calidad cinematografica a investigadores y desarrolladores sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (text-to-video / image-to-video) con VAE de alta compresion 16×16×4 |
| Parametros totales | 5B |
| Parametros activos | no disponible (la variante TI2V-5B no es MoE; el MoE se aplica a las variantes A14B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `wan2.2`, compatible con `diffusers`) |

## Arquitectura y entrenamiento

Wan2.2 es un modelo de difusion para video. La innovacion principal de la familia es la incorporacion de una arquitectura Mixture-of-Experts (MoE) al proceso de difusion: se separa el proceso de denoising por timesteps con expertos especializados, ampliando la capacidad total del modelo sin incrementar el coste computacional. Esta caracteristica se aplica a las variantes A14B; la variante TI2V-5B aqui descrita es un modelo denso de 5B con un VAE de alta compresion (16×16×4) que permite generar video a 720P y 24 fps en una sola GPU de consumo.

En cuanto a datos de entrenamiento, la model card indica que Wan2.2 se entreno con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para un control mas preciso del estilo cinematografico. No se especifica el numero exacto de tokens ni el detalle de RLHF/DPO en la informacion disponible. La model card afirma que el modelo alcanza rendimiento TOP entre modelos de codigo abierto y cerrado en generacion de movimiento complejo, aunque no se aportan cifras concretas en este repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 fps.
- Generacion de video a partir de una imagen (image-to-video) a 720P y 24 fps.
- Generacion hibrida text-image-to-video (TI2V) en un mismo modelo.
- Control estetico cinematografico mediante etiquetas de iluminacion, composicion, contraste y tono de color.
- Generacion de movimiento complejo y generalizacion en semantica, movimiento y estetica.
- Soporte multilingue en ingles y chino.
- Integracion con ComfyUI y Diffusers.
- Inferencia multi-GPU para el modelo 5B.
- No dispone de tool calling, function calling ni capacidades de agente (es un modelo generativo de video, no un LLM).

## Casos de uso

- Generacion de video publicitario y de marca: el modelo produce clips a 720P@24fps con control de estilo cinematografico mediante etiquetas de iluminacion y composicion, adecuado para prototipado rapido de piezas creativas sin equipo de produccion.
- Creacion de contenido para redes sociales: a partir de una imagen de producto o de un prompt textual se generan videos cortos en una sola GPU 4090, lo que permite iterar rapidamente en formatos verticales y horizontales.
- Animacion de imagenes fijas (image-to-video): fotografias o ilustraciones se convierten en clips con movimiento, util para animar storyboards, concept art o material de archivo.
- Investigacion academica en generacion de video: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve de base para experimentos de difusion de video, ablaciones de VAE o estudio de movimiento.
- Prototipado de videojuegos y previsualizacion: generacion de cinemáticas o fondos animados para previsualizar escenas antes de producirlas en motor.
- Automatizacion de pipelines de contenido: integrado via Diffusers o ComfyUI, el modelo puede encadenarse en flujos que reciben prompts o imagenes de un CMS y producen clips de forma desatendida.
- Educacion y divulgacion: generacion de clips explicativos a partir de texto o diagramas para materiales formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. La model card indica que el modelo puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM), lo que sugiere un requisito en torno a ese rango para 720P@24fps, pero no se detalla la cifra exacta.
- GPU recomendadas: RTX 4090 para inferencia en consumo; la model card menciona soporte de inferencia multi-GPU para el modelo 5B, sin detallar modelos de datacenter concretos (A100, H100).
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090.
- Opciones de despliegue: repositorio oficial Wan2.2 en GitHub, integracion con ComfyUI, integracion con Diffusers, descarga via `huggingface-cli` o `modelscope-cli`.
- Latencia y throughput estimados: no disponible. La model card afirma que es uno de los modelos 720P@24fps mas rapidos disponibles, pero no aporta cifras de latencia ni de frames por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-TI2V-5B (este) | 5B | 720P @ 24 fps, T2V + I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | ~14B (MoE) | 480P y 720P, T2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | ~14B (MoE) | 480P y 720P, I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Apache 2.0 | GitHub, Hugging Face |

La comparativa se limita a la propia familia Wan2.2 y Wan2.1, ya que la informacion proporcionada no incluye datos de modelos de terceros. Frente a las variantes A14B (MoE, mas capacidad pero mayor coste), el TI2V-5B prioriza eficiencia y ejecucion en GPU de consumo manteniendo 720P@24fps.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como modelo generativo de video, puede producir artefactos visuales, incoherencias temporales o contenido no solicitado; no se documentan tasas concretas.
- Limitaciones de contexto o idioma: solo se declaran soporte para ingles y chino (`en`, `zh`); no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio oficial Wan-AI y la licencia del VAE asociado.
- Caveat de produccion: este repositorio (`bhakhan/Wan2.2-TI2V-5B`) es una réplica con 0 descargas y 0 likes; para produccion se recomienda usar el checkpoint oficial `Wan-AI/Wan2.2-TI2V-5B`. El tamano del repo es de 34,2 GB, lo que exige espacio en disco y ancho de banda considerables.
- No se especifican requisitos exactos de VRAM ni cifras de latencia, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bhakhan/Wan2.2-TI2V-5B
- Checkpoint oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Technical Report (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Sitio oficial: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
- Repositorio Wan2.1: https://github.com/Wan-Video/Wan2.1
