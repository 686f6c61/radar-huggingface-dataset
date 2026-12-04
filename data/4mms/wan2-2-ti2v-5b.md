# 4mms/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video (text-to-video e image-to-video) desarrollado por el equipo Wan-AI (Alibaba). Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de video de Wan2.1, presentada el 28 de julio de 2025. Este checkpoint concreto es un modelo de 5.000 millones de parametros que combina generacion texto-a-video e imagen-a-video en una sola red, apoyado en un VAE de alta compresion (ratio 16x16x4) que reduce el coste computacional del proceso de difusion.

La relevancia del modelo radica en su eficiencia: genera video a 720P y 24 fps en una unica GPU de consumo como la RTX 4090, algo poco habitual en modelos de video de calidad comparable. Wan2.2 introduce ademas una arquitectura Mixture-of-Experts (MoE) en los modelos mayores de la familia (A14B y 14B) para separar el proceso de denoising por tramos de timesteps, aunque esta variante de 5B no emplea MoE segun la informacion disponible.

El repositorio corresponde a un espejo comunitario (autor 4mms) del modelo oficial Wan-AI/Wan2.2-TI2V-5B, publicado bajo licencia Apache 2.0. Soporta prompts en ingles y chino, y se integra con Diffusers y ComfyUI ademas del codigo de inferencia propio del repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video (text-to-video e image-to-video) con VAE de ratio de compresion 16x16x4 |
| Parametros totales | 5B (5.000 millones) |
| Parametros activos | no disponible (esta variante no emplea MoE segun la model card) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de salida | 720P a 24 fps |
| Tarea | text-to-video e image-to-video (TI2V) |
| Libreria | wan2.2 (con integracion Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video que unifica las tareas de texto-a-video e imagen-a-video en una sola red. Su componente diferencial es el VAE de alta compresion Wan2.2-VAE, con un ratio de compresion de 16x16x4, que reduce drasticamente el numero de tokens latentes a procesar y permite alcanzar 720P a 24 fps con un coste computacional contenido. El modelo se apoya en la arquitectura de difusion de la familia Wan, sin MoE en esta variante (el MoE se reserva a los modelos A14B y 14B de la familia).

En cuanto a datos de entrenamiento, la model card indica que Wan2.2 se entreno con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control estetico mas preciso. No se detalla el numero exacto de tokens ni la composicion completa del dataset, ni si se empleo RLHF o DPO (procesos no habituales en modelos de difusion). La innovacion principal de esta variante es la eficiencia: ser uno de los modelos 720P@24fps mas rapidos disponibles en abierto y ejecutable en una sola GPU de consumo.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 fps.
- Generacion de video a partir de una imagen de referencia (image-to-video) a 720P y 24 fps.
- Generacion de video combinando texto e imagen (modelo TI2V unificado).
- Control estetico de la generacion mediante datos etiquetados de iluminacion, composicion, contraste y tono de color.
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica respecto a Wan2.1.
- Soporte multilingue de prompts en ingles y chino.
- Integracion con Diffusers y ComfyUI para flujos de trabajo de generacion.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento (no aplica a modelos de difusion).

## Casos de uso

- Generacion de clips publicitarios: el modelo produce video 720P a 24 fps en una sola GPU, lo que permite iterar rapidamente sobre conceptos creativos y generar variaciones de anuncios sin infraestructura de datacenter.
- Prototipado de storyboards para cine y animacion: a partir de un prompt de texto o de un frame de referencia, se generan secuencias de movimiento que sirven como previsualizacion antes de la produccion final.
- Creacion de contenido para redes sociales: generacion de clips cortos en formato vertical u horizontal con control de estilo estetico (iluminacion, tono), adecuado para equipos de marketing con GPUs de consumo.
- Image-to-video para animacion de fotografias y productos: dado que soporta I2V, permite animar imagenes de catalogo o fotografias fijas para demostraciones de producto y contenido e-commerce.
- Investigacion academica en generacion de video: al ser Apache 2.0 y ejecutable en una RTX 4090, sirve como base reproducible para experimentos de difusion de video sin grandes presupuestos de computo.
- Generacion de material didactico y divulgativo: creacion de animaciones explicativas a partir de descripciones textuales, con la ventaja del soporte de prompts en chino e ingles.
- Integracion en pipelines de creacion de contenido con ComfyUI: el modelo se puede encadenar con otros nodos (upscaling, edicion, composicion) en flujos automatizados de produccion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models" en generalizacion de movimiento, semantica y estetica, pero no proporciona cifras numericas concretas (VBench u otras metricas) en el material facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card afirma que el modelo TI2V-5B puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM).
- GPU recomendadas: RTX 4090 para uso en consumo; para los modelos mayores de la familia (A14B, 14B) se ofrece inferencia multi-GPU, pero esta variante de 5B esta pensada para una sola GPU.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090.
- Opciones de despliegue: codigo de inferencia oficial del repositorio Wan-Video/Wan2.2, integracion con Diffusers, integracion con ComfyUI y descarga via huggingface-cli o modelscope-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de video).
- Latencia y throughput estimados: no disponibles; la model card lo describe como "uno de los modelos 720P@24fps mas rapidos disponibles" sin cifras concretas.
- Requisito de software: torch >= 2.4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Arquitectura | Licencia | Ejecutable en GPU de consumo |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P / 24 fps | Difusion + VAE 16x16x4 | Apache 2.0 | Si (RTX 4090) |
| Wan2.2-T2V-A14B | 14B (MoE, A14B) | 480P y 720P | Difusion MoE | Apache 2.0 (segun familia) | No indicado; inferencia multi-GPU |
| Wan2.2-I2V-A14B | 14B (MoE, A14B) | 480P y 720P | Difusion MoE | Apache 2.0 (segun familia) | No indicado; inferencia multi-GPU |
| Wan2.1 | no disponible | no disponible | Difusion | no disponible | no disponible |

La comparativa se limita a los modelos de la propia familia Wan2.2, ya que la informacion proporcionada no incluye datos de modelos competidores de otros desarrolladores (por ejemplo, de otras familias de generacion de video open source). No se dispone de cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse con datos web a gran escala, es probable que herede sesgos de representacion, pero no hay informacion concreta disponible.
- Riesgo de alucinacion visual: como todo modelo generativo de difusion, puede producir contenido fisicamente inconsistente o artefactos en movimientos complejos; la model card no cuantifica este extremo.
- Limitaciones de idioma: los prompts solo estan soportados en ingles y chino; el rendimiento con otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio oficial Wan-AI y las condiciones de los datos de entrenamiento, no detalladas en la informacion disponible.
- Este repositorio es un espejo comunitario (autor 4mms) con 0 descargas y 0 likes; para produccion conviene usar el repositorio oficial Wan-AI/Wan2.2-TI2V-5B, que recibe mantenimiento y actualizaciones.
- El tamano del repo es de 34,2 GB, lo que requiere espacio en disco considerable y ancho de banda para la descarga.
- No se dispone de informacion sobre cuantizaciones, por lo que el despliegue en GPUs con menos de 24 GB de VRAM no esta garantizado por la documentacion.
- Fecha de creacion del repositorio (2026-12-04) posterior a la release oficial; verificar la integridad de los pesos frente al repositorio oficial antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face (espejo comunitario): https://huggingface.co/4mms/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
