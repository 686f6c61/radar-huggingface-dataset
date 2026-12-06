# beardedTechExec/Wan2.2-TI2V-5B-Diffusers

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video a partir de texto e imagen (text-image-to-video, TI2V) desarrollado por el equipo Wan del grupo Alibaba. Esta publicacion concreta (`beardedTechExec/Wan2.2-TI2V-5B-Diffusers`) es un reempaquetado en formato Diffusers del modelo oficial `Wan-AI/Wan2.2-TI2V-5B`, con pesos en safetensors y un total de 4.999.787.712 parametros (aproximadamente 5B).

El modelo resuelve el problema de generar video de alta definicion (720P a 24 fps) tanto desde una descripcion textual como desde una imagen inicial, empleando un VAE de alta compresion (ratio 16x16x4) que reduce el coste computacional y permite ejecutarlo en una unica GPU de consumo como la RTX 4090. Forma parte de la familia Wan2.2, que introduce arquitectura Mixture-of-Experts (MoE) en difusion de video y datos esteticos curados con etiquetas de iluminacion, composicion y tono.

Es relevante porque ofrece generacion 720P@24fps en abierto bajo licencia Apache 2.0, con integracion en Diffusers y ComfyUI, y se posiciona entre los modelos de video generativo mas rapidos disponibles en abierto para resolucion 720P.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video (transformer de difusion) con VAE de alta compresion 16x16x4; la familia Wan2.2 introduce MoE en otros tamanos |
| Parametros totales | 4.999.787.712 (~5B) |
| Parametros activos | no disponible (la variante TI2V-5B no se describe como MoE en la informacion disponible) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; genera clips de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio Diffusers); el modelo original se distribuye tambien para ComfyUI |
| Resolucion de salida | 720P |
| Frames por segundo | 24 fps |
| Pipeline Diffusers | WanPipeline (text-to-video) |
| Tamano del repositorio | 34.2 GB |

## Arquitectura y entrenamiento

El modelo es un modelo de difusion para video construido sobre un VAE con ratio de compresion 16x16x4, lo que reduce drasticamente el numero de tokens latentes frente a VAEs convencionales y habilita la generacion a 720P en hardware de consumo. La familia Wan2.2 incorpora una arquitectura Mixture-of-Experts que separa el proceso de denoising por pasos temporales con expertos especializados, aumentando la capacidad total sin incrementar el coste computacional; esta innovacion se describe para los modelos A14B y 14B, mientras que la variante TI2V-5B se presenta como un modelo de 5B con el VAE de alta compresion.

En cuanto a datos, Wan2.2 se entrena con un volumen significativamente mayor que Wan2.1: +65.6% de imagenes y +83.2% de videos, e incluye datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para un control estetico fino. No se detalla en la informacion disponible el numero exacto de tokens, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. El informe tecnico asociado es arXiv:2503.20314.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 fps.
- Generacion de video a partir de imagen (image-to-video), con soporte conjunto text-image-to-video en un mismo modelo.
- Estilo cinematografico controlable mediante datos esteticos etiquetados (iluminacion, composicion, contraste, tono).
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica respecto a Wan2.1.
- Soporte bilingue de prompts en ingles y chino.
- Integracion con Diffusers (WanPipeline) y ComfyUI.
- Inferencia multi-GPU disponible en el codigo de inferencia del modelo original.
- No se documenta soporte de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de clips publicitarios: crear videos de producto a 720P@24fps desde un prompt o una imagen de referencia, aprovechando el control estetico para mantener coherencia de marca.
- Prototipado rapido de storyboards: convertir guiones textuales en video preliminar para previsualizar escenas antes de produccion.
- Animacion de imagenes fijas: usar la capacidad image-to-video para dar movimiento a ilustraciones o fotografias en flujos de diseno grafico.
- Creacion de contenido para redes sociales: generar clips cortos en formato vertical u horizontal con prompts bilingues (en/zh) para campanas en distintos mercados.
- Investigacion academica en generacion de video: servir como base reproducible bajo Apache 2.0 para experimentos de difusion, evaluacion de estetica o estudios de movimiento.
- Integracion en pipelines de produccion audiovisual: desplegar el modelo via Diffusers o ComfyUI en estaciones con RTX 4090 para generar B-roll o transiciones sin depender de servicios en la nube.
- Educacion y demostraciones: generar material visual explicativo a partir de descripciones textuales en entornos con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo original indica que puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB), lo que sugiere que cabe en torno a ese rango con la configuracion adecuada.
- GPU recomendadas: RTX 4090 para uso en consumo; para inferencia multi-GPU, el codigo original soporta despliegue en varias GPU (modelos A14B y 14B); no se detallan A100/H100 en la informacion disponible.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas como la RTX 4090.
- Opciones de despliegue: Diffusers (WanPipeline), ComfyUI, codigo de inferencia oficial del repositorio Wan2.2; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion de video en este contexto).
- Latencia y throughput estimados: no disponible; el autor lo describe como uno de los modelos 720P@24fps mas rapidos disponibles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto / capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | ~5B | 720P @ 24 fps | T2V + I2V, VAE 16x16x4, en/zh | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P | Solo text-to-video, MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P | Solo image-to-video, MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Generacion de video base | Apache 2.0 | Hugging Face, GitHub |

La comparativa se limita a la propia familia Wan2.2 y Wan2.1 segun la informacion proporcionada; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos web y esteticos curados, puede heredar sesgos de representacion.
- Riesgo de alucinacion visual: como modelo generativo, puede producir contenido fisicamente inconsistente o artefactos en escenas complejas.
- Limitaciones de idioma: prompts soportados principalmente en ingles y chino; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original `Wan-AI/Wan2.2-TI2V-5B` y las politicas de uso aceptable del proyecto Wan.
- Este repositorio concreto es un reempaquetado de terceros (`beardedTechExec`) con 0 descargas y 0 likes; para produccion se recomienda partir del repositorio oficial `Wan-AI/Wan2.2-TI2V-5B`.
- Requiere hardware relativamente potente (RTX 4090 o superior) para 720P@24fps; el rendimiento en GPUs de gama media no esta documentado.
- No se detallan tecnicas de mitigacion de sesgos ni filtros de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (este reempaquetado): https://huggingface.co/beardedTechExec/Wan2.2-TI2V-5B-Diffusers
- Modelo oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
- Wan2.1 (GitHub): https://github.com/Wan-Video/Wan2.1
