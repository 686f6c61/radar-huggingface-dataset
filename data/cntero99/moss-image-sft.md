# cntero99/MOSS-Image-SFT

## Resumen

MOSS-Image-SFT es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por OpenMOSS, obtenido mediante ajuste supervisado (SFT) sobre MOSS-Image-Base. Forma parte de la familia MOSS-Image y comparte arquitectura y pipeline de inferencia con el modelo base, lo que permite reutilizar el mismo código de despliegue. Su rasgo diferencial frente al base es una mayor calidad en el agrupamiento de texto y en la organización de composiciones complejas, como se ilustra en la comparación de la model card con un ejemplo de pizarra blanca.

Con 5.082.308.624 parámetros (aproximadamente 5,08 mil millones, dato real de los pesos en safetensors) y un repositorio de 27,2 GB, el modelo está pensado para generar imágenes de alta resolución con control tipográfico y de disposición de objetos. Acepta prompts en lenguaje natural, secuencias de etiquetas y layouts en formato JSON, lo que lo hace útil para casos donde el texto dentro de la imagen y la colocación de elementos importan.

Es relevante ahora porque cubre una necesidad específica: la generación de imágenes con texto legible y bien compuesto, un punto débil habitual en modelos de difusión. Su licencia Apache 2.0 y su integración con diffusers facilitan su adopción tanto en investigación como en producción. Los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (familia MOSS-Image), con transformer y text encoder en bfloat16 y VAE con decodificador small de FLUX.2 |
| Parámetros totales | 5.082.308.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card usa bfloat16 para transformer y text encoder, float32 para VAE y ruido inicial) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un modelo de difusión para generación de imágenes condicionada por texto. Según la model card, comparte arquitectura y pipeline de inferencia con MOSS-Image-Base, del que deriva mediante ajuste supervisado (SFT). El pipeline empaquetado emplea un transformer y un text encoder en bfloat16, mientras que el VAE y el ruido inicial operan en float32; el VAE incluido utiliza el decodificador small de FLUX.2. La inferencia se realiza con `DiffusionPipeline` de diffusers y un pipeline personalizado (`pipeline_moss_image`).

El modelo admite tres modos de condicionamiento: prompts en lenguaje natural, secuencias de etiquetas y layouts en JSON para controlar la colocación del texto y la disposición de objetos. El ejemplo de la model card emplea 50 pasos de inferencia, `guidance_scale` de 3.0 y `uncond_skip_layers=[22]`, lo que sugiere una técnica de omisión de capas en la rama no condicionada para mejorar la calidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de prompts en lenguaje natural en inglés y chino.
- Control tipográfico: renderizado de texto dentro de la imagen, incluido texto manuscrito y en varios idiomas, con agrupamiento de texto más claro que el modelo base.
- Control de disposición mediante secuencias de etiquetas y layouts en formato JSON, que permiten especificar la posición de textos y objetos.
- Composición de escenas complejas con múltiples elementos (por ejemplo, electrodomésticos, notas adhesivas y texto superpuesto).
- Integración con diffusers mediante pipeline personalizado y con ComfyUI a través de un plugin nativo disponible en ComfyUI Manager.
- Soporte de resolución de 1024x1024 en el ejemplo de la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; se trata de un modelo exclusivamente text-to-image.

## Casos de uso

- Generación de material promocional con texto integrado: el modelo puede producir carteles, banners o publicaciones para redes sociales donde el texto debe ser legible y estar bien agrupado, aprovechando su control tipográfico y los layouts JSON para fijar la posición del eslogan.
- Diseño de interfaces y mockups: dado un prompt o un layout JSON, genera mockups de pantallas, pizarras o paneles con etiquetas y anotaciones colocadas de forma controlada, útil para prototipado rápido.
- Ilustración editorial y educativa: creación de infografías, diagramas anotados o escenas con rótulos en inglés o chino, donde la organización del texto es crítica.
- Localización de creatividades: al soportar inglés y chino, permite generar variantes de una misma composición con texto en ambos idiomas, facilitando campañas bilingües.
- Generación de assets para videojuegos y narrativa visual: producción de escenarios con carteles, notas y letreros integrados, usando layouts para ubicar cada elemento.
- Automatización de contenido para e-commerce: generación de imágenes de producto con etiquetas, precios o textos descriptivos renderizados en la escena, integrable en pipelines de diffusers.
- Prototipado en ComfyUI: uso del plugin nativo para iterar flujos de trabajo de generación con control de layout dentro de una interfaz visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,08 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 10 GB, a lo que hay que sumar el VAE en float32, el text encoder y las activaciones, por lo que se recomienda un margen adicional.
- GPU recomendadas: la model card exige una GPU NVIDIA con soporte CUDA; por el tamaño del modelo, se recomiendan GPU de datacenter como A100 o H100 para inferencia cómoda, y GPU de consumo de gama alta con suficiente VRAM.
- ¿Cabe en GPU de consumo? No se especifica en la información disponible; por el tamaño de pesos y el repositorio de 27,2 GB, requiere una GPU de consumo con VRAM amplia, y la model card menciona opciones de CPU offload que permiten reducir el uso de VRAM a costa de velocidad.
- Opciones de despliegue: diffusers (>=0.38) con pipeline personalizado, ComfyUI mediante plugin nativo, y el código del proyecto en GitHub; también se menciona una plataforma de API (MOSI) y un Space de demostración en Hugging Face.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa 50 pasos de inferencia con `guidance_scale` de 3.0, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT | 5.082.308.624 | no disponible | no disponible | apache-2.0 | Hugging Face, ModelScope, ComfyUI, Space |
| MOSS-Image-Base | no disponible | no disponible | no disponible (el SFT mejora agrupamiento de texto y layout según la model card) | apache-2.0 | Hugging Face, ModelScope |
| Otros modelos text-to-image de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo admite prompts en inglés y chino; no se declara soporte de otros idiomas, lo que limita su uso en castellano sin traducción previa del prompt.
- Es un modelo de difusión text-to-image: no procesa imágenes de entrada, no hace tool calling ni razonamiento multi-paso, por lo que no debe emplearse en tareas de agente o visión.
- Riesgo de alucinación visual y de errores en el renderizado de texto: aunque el SFT mejora el agrupamiento, no se garantiza la ortografía correcta en todos los casos, especialmente con textos largos o poco frecuentes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible; conviene auditar las salidas antes de usarlas en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los componentes empaquetados (por ejemplo, el VAE con decodificador de FLUX.2) antes de distribuirlo.
- Requiere versiones concretas de dependencias (diffusers >=0.38, transformers >=5.3, accelerate >=1.10, PyTorch 2.9 o superior) y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- El repositorio es de 27,2 GB y el modelo tiene más de 5 mil millones de parámetros, por lo que el despliegue en local exige hardware con VRAM suficiente o el uso de CPU offload.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el ID de Hugging Face corresponde a un usuario (`cntero99`) distinto del equipo oficial OpenMOSS; conviene verificar la procedencia y comparar con la versión oficial `OpenMOSS-Team/MOSS-Image-SFT`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cntero99/MOSS-Image-SFT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Versión oficial SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- ModelScope Base: https://modelscope.cn/models/openmoss/MOSS-Image-Base
- ModelScope SFT: https://modelscope.cn/models/openmoss/MOSS-Image-SFT
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Image
- Guía de usuario: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Guía de usuario en chino: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md
- ComfyUI: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image
- Página del proyecto: https://openmoss.github.io/MOSS-Image/
- Informe técnico: https://github.com/OpenMOSS/MOSS-Image/blob/main/paper/MOSS_Image_Technical_Report.pdf
- arXiv: https://arxiv.org/abs/2610.23374
- Plataforma API MOSI: https://platform.mosi.cn/?utm_source=huggingface&utm_medium=readme&utm_campaign=imageapi
- X (Twitter) de OpenMOSS: https://x.com/Open_MOSS
- Discord: https://discord.gg/nXFWEyvbb
