# Nekodeus/neko-korean2-sd15-v1

## Resumen

neko-korean2-sd15-v1 es un LoRA de personaje (character LoRA) para Stable Diffusion 1.5, publicado por el usuario Nekodeus en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se carga sobre el checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5` para generar imagenes de una identidad concreta, en este caso el actor surcoreano Gong Yoo, mediante la palabra de activacion `korean2`.

El adaptador se entrena con 16 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean2 person`). Forma parte de un conjunto mayor denominado Korean Top-10, con el dataset publico `nekodeus/korean-top10-v2` (subcarpeta `korean2/`). El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline y sin tokens de API.

Su relevancia es acotada: se trata de un artefacto de experimentacion y demostracion de un pipeline de entrenamiento de LoRAs de personaje con recursos gratuitos, no de un modelo orientado a produccion. La licencia declarada es Apache 2.0, aunque el contenido generado afecta a la imagen de una persona real, lo que introduce consideraciones legales y eticas que la licencia del adaptador no resuelve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet con atencion cruzada, VAE y text encoder CLIP) |
| Parametros totales | no disponible (el LoRA usa dim/alpha 8; el modelo base SD1.5 tiene aproximadamente 860 M en la UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; limite practico de 77 tokens por prompt en el text encoder CLIP del modelo base |
| Tipos de cuantizacion | fp16 para el LoRA; el modelo base admite fp16, fp32 y cuantizaciones de la comunidad (no especificadas por el autor) |
| Idiomas soportados | no disponible (los prompts funcionan en ingles, como en SD1.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (network dim 8, alpha 8) aplicado sobre las capas de atencion del modelo Stable Diffusion 1.5, que combina una UNet de difusion, un VAE y un text encoder CLIP. La generacion es text-to-image a 512x512 pixeles, la resolucion nativa del modelo base.

El entrenamiento se realizo con la herramienta `train_network.py` de kohya-ss, durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch de 2, precision fp16, gradient checkpointing y atencion sdpa. El dataset consta de 16 imagenes del actor Gong Yoo verificadas con OpenCV y etiquetadas con un caption uniforme. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un LoRA de difusion. La innovacion tecnica es minima: se trata de un flujo de entrenamiento estandar replicable en una GPU de Kaggle sin coste.

## Capacidades

- Generacion de imagenes fotorrealistas de una identidad concreta (Gong Yoo) a partir de texto, condicionada por el token `korean2`.
- Control de estilo y composicion mediante prompts de texto, heredado de SD1.5 (retrato, iluminacion de estudio, encuadre, etc.).
- Compatibilidad con el ecosistema diffusers y ComfyUI mediante carga de pesos LoRA.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidad multilingue no documentada; los prompts se escriben en ingles segun los ejemplos del autor.

## Casos de uso

- Prototipado de personajes para ilustracion: generar variaciones de retrato de una identidad concreta en 512x512 para maquetas o pruebas de concepto visuales.
- Experimentacion con pipelines de entrenamiento LoRA: servir de referencia reproducible para quienes quieran entrenar adaptadores de personaje con kohya-ss en GPUs gratuitas.
- Pruebas de integracion en ComfyUI: validar flujos de nodos con cargador de LoRA y prompts con token de activacion.
- Docencia y divulgacion: demostrar como funciona un character LoRA y que limitaciones tiene con solo 16 imagenes de entrenamiento.
- Generacion de material de fans o contenido creativo no comercial, siempre que se respeten los derechos de imagen del actor.
- Benchmarking de tecnicas de cuantizacion y aceleracion sobre SD1.5: comparar latencia y calidad al combinar el LoRA con distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas cuantitativas de calidad, similitud facial, FID ni comparaciones con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 con SD1.5 a 512x512; el LoRA anade un coste marginal (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; con cuantizacion y optimizaciones puede bajar a 4 GB.
- Opciones de despliegue: diffusers (StableDiffusionPipeline + load_lora_weights), ComfyUI, Automatic1111 y forks compatibles con LoRA de SD1.5.
- Latencia y throughput estimados: no disponibles; dependen del backend y la GPU. En una RTX 4090 se esperan pocos segundos por imagen a 512x512 con 20-30 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-korean2-sd15-v1 | LoRA de personaje | SD1.5 | dim/alpha 8 | no aplica | Apache 2.0 | Hugging Face |
| LoRA de personaje generico SD1.5 | LoRA de personaje | SD1.5 | variable | no aplica | variable | Comunidad |
| SDXL + LoRA de personaje | LoRA sobre SDXL | SDXL | mayor | no aplica | variable | Comunidad |
| Modelo fundacional SD1.5 | Difusion text-to-image | - | ~860 M (UNet) | 77 tokens | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (16 imagenes) y caption uniforme: riesgo alto de sobreajuste y de baja diversidad en poses, expresiones e iluminacion.
- Resolucion fija de 512x512; no esta pensado para resoluciones mayores sin upscaling externo.
- El token de activacion `korean2` es obligatorio; sin el, el LoRA puede tener poco o ningun efecto.
- Riesgo de sesgo: al entrenarse con imagenes de una sola persona, reproduce sus rasgos y estilo; puede generar representaciones inexactas o estereotipadas.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes o anatomia defectuosa, habitual en SD1.5.
- Uso comercial: la licencia Apache 2.0 cubre el adaptador, pero la generacion de la imagen de una persona real requiere consentimiento y puede infringir derechos de imagen o publicidad en muchas jurisdicciones.
- El modelo base SD1.5 tiene su propia licencia (CreativeML OpenRAIL-M) con restricciones de uso; debe respetarse ademas de la del LoRA.
- No hay garantias de calidad ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean2-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Repositorio de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
