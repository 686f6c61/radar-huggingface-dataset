# DauktaVikta/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de generacion de video a partir de imagen (image-to-video, I2V) desarrollado por Wan-AI (Alibaba) dentro de la familia Wan2.2, una actualizacion de los modelos fundacionales de video Wan2.1. El modelo convierte una imagen estatica de entrada, junto con un prompt textual, en una secuencia de video coherente, y soporta resoluciones de 480P y 720P. Es relevante porque introduce una arquitectura de mezcla de expertos (MoE) en el dominio de los modelos de difusion para video, separando el proceso de eliminacion de ruido por tramos de timesteps con expertos especializados, lo que amplia la capacidad del modelo sin incrementar el coste computacional por paso.

La version A14B corresponde a un modelo MoE con aproximadamente 14.000 millones de parametros totales, de los cuales solo una fraccion se activa por paso. Segun la model card, Wan2.2 se entreno con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, lo que mejora la generalizacion en movimiento, semantica y estetica. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta integrado en Diffusers y ComfyUI.

Esta ficha corresponde a la reproduccion (mirror) `DauktaVikta/Wan2.2-I2V-A14B`, un repositorio de 126,2 GB con pesos en safetensors y pipeline `image-to-video`. El repositorio original de referencia es `Wan-AI/Wan2.2-I2V-A14B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video con mezcla de expertos (MoE) por tramos de timesteps |
| Parametros totales | ~14.000 millones (A14B) |
| Parametros activos | no disponible (MoE por tramos de timesteps; no se detalla la fraccion activa) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; genera clips de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resoluciones de salida | 480P y 720P |
| Tarea | image-to-video (I2V) |
| Libreria | wan2.2 / Diffusers |
| Tamano del repositorio | 126,2 GB |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea un modelo de difusion para video con una arquitectura de mezcla de expertos (MoE) que separa el proceso de eliminacion de ruido segun tramos de timesteps, asignando expertos especializados a distintas fases del proceso. Segun la model card, esta separacion amplia la capacidad total del modelo manteniendo el mismo coste computacional. El modelo se entreno sobre un conjunto de datos significativamente mayor que Wan2.1 (un 65,6 % mas de imagenes y un 83,2 % mas de videos), con datos esteticos etiquetados de forma detallada en cuanto a iluminacion, composicion, contraste y tono de color, lo que permite un control mas preciso del estilo cinematografico.

La variante I2V-A14B esta disenada especificamente para generar video a partir de imagen y, segun el autor, logra una sintesis de video mas estable con menos movimientos de camara irreales y mejor soporte para escenas estilizadas diversas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de difusion).

## Capacidades

- Generacion de video a partir de una imagen de entrada y un prompt textual (image-to-video).
- Soporte de resoluciones de 480P y 720P.
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica que Wan2.1.
- Control de estetica cinematografica: iluminacion, composicion, contraste y tono de color ajustables mediante prompt.
- Soporte de escenas estilizadas diversas.
- Reduccion de movimientos de camara irreales respecto a versiones anteriores.
- Soporte multilingue de prompts en ingles y chino.
- Integracion con Diffusers y ComfyUI para flujos de trabajo de generacion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision comprensiva ni audio.

## Casos de uso

- Prototipado de storyboards animados: a partir de un fotograma clave o una ilustracion, el modelo genera un clip de video que permite validar la direccion de una escena antes de producirla, gracias al control estetico por prompt.
- Creacion de contenido para redes sociales: conversion de imagenes de producto o ilustraciones en clips cortos en 480P o 720P listos para publicacion, con movimiento coherente.
- Animacion de ilustraciones y arte digital: dar movimiento a personajes o escenas estaticas manteniendo el estilo original de la imagen de entrada, aprovechando el soporte para escenas estilizadas.
- Previsualizacion en produccion audiovisual: generar tomas de referencia (previz) a partir de concept art para comunicar ideas al equipo de direccion, con control de iluminacion y composicion.
- Publicidad y marketing: animar imagenes de catalogo o banners estaticos en videos breves, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion en generacion de video: servir como base para experimentos academicos sobre difusion con MoE, evaluacion de coherencia temporal y control estetico, al estar disponible en Diffusers.
- Educacion y divulgacion: animar diagramas o figuras estaticas para explicar procesos de forma visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que Wan2.2 alcanza un rendimiento "TOP" entre los modelos de codigo abierto y cerrado, y que el modelo TI2V-5B de la misma familia es uno de los modelos 720P@24fps mas rapidos disponibles, pero no se proporcionan cifras concretas para el I2V-A14B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con pesos en safetensors y un repositorio de 126,2 GB, la inferencia en precision completa requiere un despliegue multi-GPU.
- El autor proporciona codigo de inferencia multi-GPU para el modelo A14B, lo que indica que no esta pensado para una sola GPU de consumo en precision completa.
- GPU recomendadas: no disponible en detalle; se recomienda configuracion multi-GPU (por ejemplo, A100 o H100) para el A14B. El modelo TI2V-5B de la misma familia se indica que puede ejecutarse en tarjetas de consumo como la RTX 4090.
- Cabe en GPU de consumo: no confirmado para el A14B; si para el TI2V-5B segun la model card.
- Opciones de despliegue: repositorio oficial Wan2.2 (GitHub), Diffusers, ComfyUI. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B | ~14B (MoE) | 480P / 720P | image-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.1 (familia) | no disponible | no disponible | T2V / I2V | Apache 2.0 (segun familia) | Hugging Face, GitHub |
| Wan2.2-TI2V-5B | 5B | 720P @ 24fps | text+image-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | ~14B (MoE) | 480P / 720P | text-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento frente a estos modelos.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la informacion disponible; como modelo entrenado con datos a gran escala, puede heredar sesgos de representacion de los datos de entrenamiento.
- Riesgo de alucinacion visual: puede generar movimientos o detalles inconsistentes con la imagen de entrada, especialmente en escenas complejas o con movimiento rapido.
- El soporte de idiomas documentado se limita a ingles y chino; prompts en otros idiomas pueden degradar la calidad del resultado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio original de Wan-AI y de los datos subyacentes.
- El modelo A14B requiere despliegue multi-GPU para inferencia en precision completa, lo que limita su uso en entornos con recursos reducidos.
- Este repositorio concreto es una reproduccion (mirror) del modelo original con 0 descargas y 0 likes; se recomienda usar el repositorio oficial `Wan-AI/Wan2.2-I2V-A14B` para garantizar integridad y soporte.
- No se documentan limitaciones especificas de duracion de clip ni de numero de frames en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (mirror): https://huggingface.co/DauktaVikta/Wan2.2-I2V-A14B
- Repositorio oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Version Diffusers I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Repositorio T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/video/wan/wan2_2
