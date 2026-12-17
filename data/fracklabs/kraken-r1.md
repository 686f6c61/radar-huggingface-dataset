# Fracklabs/Kraken-R1

## Resumen

Kraken R1 es un adaptador LoRA de rango 32 para el modelo de generacion de imagenes Qwen-Image-2.1, desarrollado por Fracklabs. No es un modelo de lenguaje, sino un adaptador de post-entrenamiento que se carga sobre el pipeline `diffusers` de Qwen-Image-2.1 para mejorar la generacion texto-a-imagen y la edicion condicionada por imagen. El adaptador pesa 160,1 MiB en BF16 y fue entrenado en una unica GPU de consumo de 24 GB sin etiquetas humanas.

Su relevancia radica en la cadena de entrenamiento en tres etapas: un DPO espacial inicial, seguido de RL on-policy auto-jugado con GRPO y, finalmente, un QLoRA de edicion contrafactual auto-supervisado. Segun la model card, esta cadena mejora simultaneamente la edicion y la generacion pura texto-a-imagen con cero pasos de inferencia adicionales y sin olvido catastrofico apreciable (GenEval-553 pasa de 55,33% a 55,15%, p = 1,0). El adaptador esta pensado para uso en modo rapido de 8 pasos con un adaptador Turbo opcional, o en modo base de 28 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre Qwen-Image-2.1 (difusion texto-a-imagen) |
| Parametros totales | No disponible (adaptador de 160,1 MiB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16; el modelo base admite bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License Agreement (uso no comercial, solo investigacion y evaluacion) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

Kraken R1 es un adaptador LoRA de rango 32 y alpha 32 que se aplica sobre el modelo base Qwen-Image-2.1, un modelo de difusion para generacion y edicion de imagenes. El entrenamiento se estructuro en tres etapas encadenadas de QLoRA continuo. La etapa 1 (Spatial-v1) aplico DPO programatico con Mask2Former Swin-L, HPSv2.1 y PickScore v1 sobre 80 pares sin fuga de datos. La etapa 2 (GRPO-R1) realizo RL on-policy auto-jugado con 1.200 rollouts (300 prompts disjuntos por 4 semillas), emparejando la mejor y la peor generacion de cada grupo de 4 semillas para obtener 196 pares de ventaja de grupo.

La etapa 3 (EditRemove-v1 ep2, que constituye Kraken R1) explota la precision del 97,5% del modelo base en la tarea de anadir sujeto (117/120 verificados) para sintetizar 92 pares contrafactuales de eliminacion (con objeto a original limpio) verificados con Mask2Former, mas 40 pares de preferencia anti-no-op. Segun el autor, la edicion contrafactual condicionada por imagen actua como regularizador de anclaje espacial que eleva tanto la edicion como la generacion pura texto-a-imagen sin olvido catastrofico.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 1024x1024 en modo rapido de 8 pasos o modo base de 28 pasos.
- Edicion de imagenes condicionada por imagen, con enfasis en eliminacion de sujetos (la metrica `subject-remove` sube un 69% en accion).
- Razonamiento de composicion espacial y de atributos, con mejoras en `two_object` (71,72% frente a 58,59% del base, p = 0,0044).
- Compatible con adaptadores Turbo de 8 pasos (por ejemplo, el adaptador Turbo de chatrlabs) mediante `set_adapters`.
- Soporte de prompt negativo en modo base de 28 pasos con `true_cfg_scale=4.0`.
- No dispone de tool calling, agentes, modo thinking ni capacidades de audio o vision de entrada mas alla de la imagen de condicionamiento del pipeline de edicion.

## Casos de uso

- Generacion de imagenes de producto en catalogo: el adaptador mejora la precision de composicion con dos objetos (`two_object` al 71,72%) y puede generar escenas 1024x1024 en 8 pasos con un adaptador Turbo, adecuado para pipelines de catalogo a escala.
- Edicion de imagenes para eliminacion de sujetos: la etapa 3 se entreno especificamente con pares contrafactuales de eliminacion, de modo que puede retirar objetos de una imagen manteniendo el resto del contenido, util en retoque fotografico automatizado.
- Investigacion en RL auto-jugado para difusion: el codigo de entrenamiento y los JSON de McNemar estan publicados en GitHub, lo que permite reproducir y extender la cadena de tres etapas como banco de pruebas de GRPO y DPO sobre modelos de difusion.
- Evaluacion de metodos de regularizacion espacial: el adaptador sirve para estudiar si la edicion contrafactual condicionada por imagen actua como regularizador de anclaje espacial sin olvido catastrofico, con metricas HPSv2.1, PickScore, CLIP y SigLIP.
- Prototipado de generacion rapida en GPU de consumo: al entrenarse y ejecutarse en una GPU de 24 GB, el adaptador permite experimentar con generacion de imagenes en equipos de consumo sin infraestructura de servidor.
- Generacion de escenas con multiples objetos para conjuntos de datos sinteticos: la mejora en `two_object` y la diversidad de semillas preservada (96,6% de diversidad CLIP) lo hacen util para aumentar datasets de imagenes sinteticas con control de composicion.
- Integracion en pipelines `diffusers` existentes: al ser un LoRA estandar sobre Qwen-Image-2.1, se carga con `load_lora_weights` y `set_adapters` sin cambiar el codigo del pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo rapido de 8 pasos, semillas identicas, 0 pasos extra):

| Etapa (8-Step Fast Mode) | HPSv2.1 (HPDv2-40) | PickScore v1 | CLIP ViT-L/14 | SigLIP-SO400M | GenEval-553 (two_object) | GEdit-Bench-60 | subject-remove |
|---|---|---|---|---|---|---|---|
| Base sin adaptar | 29,27 | 22,23 | 28,88 | 18,72 | 51,90% (58,59%) | 18,90 | 19,70 |
| Stage 1 · Spatial-v1 | 30,50 (+1,24) | 22,42 (+0,19) | 28,67 (-0,21) | 18,73 | 63,33%* (GE-120) | 19,32 (+0,42) | 19,68 |
| Stage 2 · GRPO-R1 | 30,47 (+1,20) | 22,40 (+0,18) | 28,77 (-0,11) | 18,58 | 55,33% (67,68%, p=0,049) | 19,22 (+0,32) | 19,67 |
| Stage 3 · Kraken R1 | 30,76 (+1,49) | 22,51 (+0,28) | 28,93 (+0,05) | 18,79 (+0,07) | 55,15% (71,72%, p=0,0044) | 19,53 (+0,63) | 19,97 (+69% accion) |

Datos adicionales: transferencia al modo base de 28 pasos (N=20, auditoria de la etapa 2) con +1,23 en HPSv2.1 (p = 0,041) y +0,20 en PickScore; diversidad de semillas anti-colapso de modo (60 pares) con 96,6% de diversidad CLIP preservada y +4,8% de RMS de pixel. Limitaciones declaradas: `position` (12,0%) sigue siendo dificil en inferencia de un solo paso a 8 pasos, y `color_attr` bajo ligeramente frente a la etapa 2 (44% a 38%, p = 0,109; plano frente al base, 39%, p = 1,0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador se entreno en una GPU de consumo de 24 GB, lo que sugiere que la inferencia en BF16 cabe en ese rango junto con el modelo base.
- GPU recomendadas: no disponible; el autor indica entrenamiento en una unica GPU de consumo de 24 GB.
- Cabe en GPU de consumo: si, segun el autor, en una GPU de 24 GB.
- Opciones de despliegue: pipeline `QwenImage21Pipeline` de `diffusers` con `torch.bfloat16` en CUDA; carga de LoRA con `load_lora_weights` y `set_adapters`; modo rapido de 8 pasos con adaptador Turbo opcional o modo base de 28 pasos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kraken R1 (Fracklabs) | LoRA sobre Qwen-Image-2.1 | 160,1 MiB BF16 (rango 32) | No disponible | HPSv2.1 30,76; GenEval-553 55,15% (two_object 71,72%) | Qwen Research (no comercial) | Hugging Face |
| Qwen-Image-2.1 (base) | Modelo de difusion texto-a-imagen | No disponible | No disponible | HPSv2.1 29,27; GenEval-553 51,90% (two_object 58,59%) | No disponible | Hugging Face |
| Stage 2 · GRPO-R1 | LoRA intermedio del mismo autor | No disponible | No disponible | HPSv2.1 30,47; GenEval-553 55,33% (two_object 67,68%) | Qwen Research (no comercial) | Repositorio del autor |
| Stage 1 · Spatial-v1 | LoRA intermedio del mismo autor | No disponible | No disponible | HPSv2.1 30,50; GenEval-120 63,33% | Qwen Research (no comercial) | Repositorio del autor |

No se dispone de comparativas con otros adaptadores LoRA de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial, de investigacion y evaluacion; no permite uso comercial sin acuerdo adicional.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar contenido no solicitado o inexacto; no hay datos especificos de tasas de alucinacion en la model card.
- Limitacion en posicionamiento espacial: la metrica `position` se queda en 12,0% en inferencia de un solo paso a 8 pasos.
- Regresion en atributos de color: `color_attr` baja de 44% a 38% frente a la etapa 2 (p = 0,109), aunque queda plano frente al base (39%, p = 1,0).
- El adaptador depende del modelo base Qwen-Image-2.1 y de la version concreta del pipeline `QwenImage21Pipeline`; cambios en el base pueden alterar el comportamiento.
- El modo rapido de 8 pasos requiere un adaptador Turbo de terceros (chatrlabs) para el rendimiento reportado; sin el, debe usarse el modo base de 28 pasos con `true_cfg_scale=4.0` y prompt negativo.
- Idiomas soportados no disponibles; la model card no documenta cobertura multilingue de prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Fracklabs/Kraken-R1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Informe de evaluacion: https://fracklabs.ai/evals/
- Codigo de entrenamiento y evaluacion: https://github.com/infectedresearch/kraken-r1
- Adaptador Turbo referenciado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Licencia Qwen Research: archivo LICENSE en el repositorio del modelo
