# max00700000/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo (texto-a-vídeo e imagen-a-vídeo) desarrollado por Wan-AI (equipo vinculado a Alibaba). Este repositorio concreto es un espejo publicado por el usuario max00700000 del modelo oficial Wan-AI/Wan2.2-TI2V-5B. El modelo forma parte de la familia Wan2.2, una actualización de los modelos fundacionales de vídeo de Wan, presentada el 28 de julio de 2025.

La innovación principal de la familia Wan2.2 es la incorporación de una arquitectura de mezcla de expertos (MoE) al proceso de difusión de vídeo, separando el proceso de eliminación de ruido en distintos tramos temporales mediante expertos especializados. Este repositorio concreto (TI2V-5B) es la variante compacta de 5B parámetros, construida con el VAE Wan2.2-VAE de alta compresión (ratio 16×16×4), que soporta generación tanto texto-a-vídeo como imagen-a-vídeo a 720P y 24 fps.

Su relevancia radica en que puede ejecutarse en una única GPU de consumo (por ejemplo, una RTX 4090), lo que lo convierte en uno de los modelos de 720P@24fps más rápidos disponibles en abierto. Está orientado tanto a uso industrial como académico y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con VAE de alta compresión (Wan2.2-VAE, ratio 16×16×4); la familia Wan2.2 emplea MoE en sus variantes A14B |
| Parametros totales | 5B (variante TI2V-5B) |
| Parametros activos | no disponible (la variante 5B no se describe como MoE; el MoE se asocia a las variantes A14B) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2 introduce una arquitectura de mezcla de expertos (MoE) en los modelos de difusión de vídeo: el proceso de eliminación de ruido se separa por tramos temporales con expertos especializados, lo que amplía la capacidad total del modelo manteniendo el mismo coste computacional. La variante TI2V-5B aquí descrita se apoya en el VAE Wan2.2-VAE con ratio de compresión 16×16×4 y soporta tanto texto-a-vídeo como imagen-a-vídeo a 720P y 24 fps.

En cuanto a datos, la familia Wan2.2 se entrenó con un volumen significativamente mayor que Wan2.1: un 65,6 % más de imágenes y un 83,2 % más de vídeos. Además, se incorporaron datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que permite un control más preciso del estilo cinematográfico. No se detalla en la información disponible el número exacto de tokens ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720P y 24 fps.
- Generación de vídeo a partir de imagen (image-to-video) a 720P y 24 fps.
- Generación híbrida texto-imagen-a-vídeo (TI2V) en un único modelo de 5B.
- Estilo cinematográfico controlable mediante etiquetas de iluminación, composición, contraste y tono de color.
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética respecto a Wan2.1.
- Soporte multilingüe de prompts en inglés y chino.
- Integración con ComfyUI y Diffusers.
- Ejecución en una sola GPU de consumo (por ejemplo, RTX 4090).
- No se menciona soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo de difusión de vídeo).

## Casos de uso

- Generación de clips publicitarios: el modelo produce vídeo a 720P y 24 fps a partir de prompts de texto, adecuado para prototipado rápido de anuncios y creatividades.
- Animación de imágenes fijas: la capacidad image-to-video permite animar fotografías o ilustraciones para crear contenido para redes sociales.
- Previsualización de storyboards: estudios y creadores pueden convertir guiones en vídeo preliminar con control de estilo cinematográfico mediante etiquetas de iluminación y composición.
- Investigación académica en generación de vídeo: al ser un modelo abierto con licencia Apache 2.0 y ejecutable en una RTX 4090, sirve como base para experimentación y ajuste fino.
- Creación de contenido para e-commerce: generación de vídeos de producto a partir de imágenes de catálogo, con movimiento realista.
- Prototipado en pipelines de Diffusers o ComfyUI: integración en flujos de trabajo de generación ya existentes para automatizar la producción de vídeo.
- Educación y divulgación: generación de material audiovisual explicativo a partir de descripciones textuales en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el modelo está diseñado para ejecutarse en una única GPU de consumo como la RTX 4090.
- GPU recomendadas: RTX 4090 (GPU de consumo soportada explícitamente); para las variantes A14B se menciona inferencia multi-GPU.
- Cabe en GPU de consumo: sí, en una RTX 4090 según la model card.
- Opciones de despliegue: Diffusers, ComfyUI, repositorio oficial de GitHub (Wan-Video/Wan2.2) con código de inferencia; requiere torch >= 2.4.0.
- Latencia y throughput estimados: no disponibles; la model card lo describe como uno de los modelos de 720P@24fps más rápidos disponibles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P / 24 fps | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | A14B (MoE) | 480P y 720P | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | A14B (MoE) | 480P y 720P | no aplica | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible en la informacion | no disponible | no aplica | no disponible | GitHub Wan-Video/Wan2.1 |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; como modelo generativo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación: al ser un modelo de difusión de vídeo, puede generar contenido visual incoherente o no fiel al prompt; no se documentan métricas de fidelidad.
- Limitaciones de idioma: solo se declaran inglés y chino; no se garantiza un rendimiento óptimo en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del repositorio espejo y del modelo original.
- Este repositorio es un espejo de terceros (max00700000) con 0 descargas y 0 likes; para producción se recomienda usar el repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- El tamaño del repo es de 34,2 GB, lo que requiere espacio de almacenamiento considerable.
- No se dispone de información sobre cuantizaciones ni sobre latencia real en producción.

## Enlaces

- Repositorio de Hugging Face (espejo): https://huggingface.co/max00700000/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
