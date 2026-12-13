# ming0531/ForceEdit-Qwen-Image-Edit-2511

## Resumen

ForceEdit-Qwen-Image-Edit-2511 es un adaptador LoRA de rango 16 (90 MB) desarrollado por ming0531 para el modelo base Qwen/Qwen-Image-Edit-2511, un sistema de edicion de imagen de 20B parametros con arquitectura MMDiT y doble codificador (dual-encoder). El adaptador implementa la tecnica Debiased Self-Forcing (DSF) descrita en el paper ForceEdit (arXiv:2612.16323), cuyo objetivo es estabilizar la edicion de imagen multi-turno a largo plazo, un escenario donde los modelos de difusion tienden a degradar la imagen acumulativamente en cada iteracion.

El problema que resuelve es concreto: en ediciones iterativas (turno tras turno sobre la misma imagen), los modelos de edicion convencionales acumulan deriva visual, artefactos y perdida de identidad. ForceEdit aplica DSF sobre ambas ramas del modelo (la rama semantica RGB basada en Qwen2.5-VL y la rama latente VAE) para mantener la coherencia hasta 1.000 turnos, segun el titulo del paper. Combinado con el LoRA oficial Lightning de 4 pasos, el adaptador opera a 1,30 s por turno, unas 13,7 veces mas rapido que la linea base MT-OPSD de 30 pasos.

Es relevante ahora porque aborda una de las limitaciones practicas mas citadas de los modelos de edicion de imagen: la imposibilidad de encadenar instrucciones de edicion de forma fiable. Al ser un LoRA pequeno (90 MB) sobre un modelo base Apache 2.0, se puede integrar en pipelines existentes de diffusers sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rango 16 sobre Qwen-Image-Edit-2511 (MMDiT, dual-encoder: Qwen2.5-VL semantico + VAE latente) |
| Parametros totales | Modelo base 20B; adaptador LoRA 90 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en fp32 recomendado (bf16 produce truncamiento ULP segun la model card); modelo base en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors), libreria diffusers |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen-Image-Edit-2511, un transformer de difusion MMDiT de 20B parametros con doble codificador: una rama semantica basada en Qwen2.5-VL que procesa la imagen en RGB y una rama latente VAE. El LoRA de ForceEdit es de rango 16 y se entrena con la tecnica Debiased Self-Forcing (DSF), que segun el paper estabiliza la edicion multi-turno actuando de forma sincronizada sobre ambas ramas del codificador dual. La model card especifica que el adaptador debe cargarse sin fusionar (unfused) en fp32 para evitar la truncacion ULP que introduce bf16, y que requiere re-codificacion en pixeles (`pixel` re-encoding) junto con el mecanismo de anclaje dual-encoder PAB (`blend_dual_encoder_rgb` + `update_dual_encoder_anchors` del repositorio forceedit).

El entrenamiento se disena para operar junto al LoRA oficial Lightning de 4 pasos (lightx2v/Qwen-Image-Edit-2511-Lightning), que se fusiona primero; ForceEdit se anade despues con una escala recomendada de 0,75. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Edicion de imagen multi-turno: mantiene coherencia visual a lo largo de cadenas largas de instrucciones de edicion (hasta 1.000 turnos segun el paper).
- Edicion imagen-a-imagen (pipeline image-to-image) con instrucciones en lenguaje natural.
- Estabilizacion de identidad y reduccion de deriva acumulativa en ediciones iterativas.
- Operacion de 4 pasos gracias a la integracion con el LoRA Lightning, con latencia de 1,30 s por turno.
- Compatibilidad con el ecosistema diffusers mediante `QwenImageEditPlusPipeline`.
- Soporte de edicion sobre las dos ramas del modelo base (semantica RGB y latente VAE).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni thinking mode (no aplica a un modelo de edicion de imagen).

## Casos de uso

- Edicion iterativa de producto en e-commerce: un operador aplica sucesivas instrucciones ("cambia el fondo", "ajusta la iluminacion", "elimina el reflejo") sobre la misma fotografia sin que la imagen degrade, gracias a la estabilizacion multi-turno del adaptador.
- Postproduccion fotografica por lotes: encadenar decenas de retoques sobre un mismo asset manteniendo la identidad del sujeto, aprovechando la metrica T200 CLIP-I de 0,8047 que indica buena preservacion a largo plazo.
- Generacion de variaciones coherentes para marketing: a partir de una imagen base, producir versiones con cambios progresivos de estilo o composicion sin perder la referencia original.
- Prototipado de diseno grafico: sesiones de edicion conversacional donde el disenador refina una propuesta paso a paso, beneficiandose de la latencia de 1,30 s por turno para iteracion rapida.
- Investigacion en difusion: banco de pruebas para estudiar la deriva en ediciones multi-turno, ya que el adaptador expone metricas comparativas (PSNR, LPIPS, DeltaE, DINO, CLIP-I) frente a lineas base.
- Restauracion y limpieza de imagenes por pasos: aplicar correcciones incrementales (ruido, objetos no deseados, color) sobre escaneos o fotografias antiguas manteniendo consistencia entre pasos.
- Automatizacion de pipelines de contenido: integracion via diffusers en flujos que requieren muchas ediciones encadenadas sobre un mismo asset, donde la velocidad de 4 pasos reduce coste computacional.

## Benchmarks y rendimiento

Resultados publicados en la model card para Qwen-Image-Edit-2511 con 4 pasos y re-codificacion en pixeles:

| Metodo | Pasos | LME-15 PSNR (mayor mejor) | LME-15 LPIPS (menor mejor) | LME-15 DeltaE (menor mejor) | T15 DINO (menor mejor) | T200 CLIP-I (mayor mejor) | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 4 | 23,57 | 0,1835 | 7,70 | 0,4227 | 0,5581 | 1,30 s |
| MT-OPSD | 30 | 27,75 | 0,0598 | 4,85 | 0,4428 | no disponible | 17,77 s (13,7x) |
| ForceEdit (este) | 4 | 32,87 | 0,0546 | 3,32 | 0,3711 | 0,8047 | 1,30 s (1,0x) |

ForceEdit supera a Vanilla y MT-OPSD en PSNR, LPIPS y DeltaE a 15 turnos, y mejora notablemente CLIP-I a 200 turnos (0,8047 frente a 0,5581 de Vanilla).

## Requisitos de hardware

- El adaptador en si ocupa 90 MB; el coste real lo determina el modelo base de 20B parametros.
- VRAM estimada para inferencia: no disponible de forma explicita; un modelo MMDiT de 20B en bfloat16 requiere del orden de 40 GB solo para pesos, por lo que no cabe en GPU de consumo de 24 GB sin cuantizacion o offloading (estimacion basada en el tamano, no confirmada en la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB para ejecucion comoda en bf16; GPUs de 40-48 GB (A6000, L40S) como minimo practico.
- En GPU de consumo (RTX 4090 24 GB) requeriria cuantizacion u offloading, no documentado en la informacion disponible.
- Despliegue mediante diffusers (`QwenImageEditPlusPipeline`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen en este formato).
- Latencia reportada: 1,30 s por turno con 4 pasos y LoRA Lightning fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto multi-turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-Qwen-Image-Edit-2511 | 20B base + LoRA 90 MB | LoRA DSF sobre Qwen-Image-Edit-2511 | Hasta 1.000 turnos (paper) | apache-2.0 | Hugging Face + demo Space |
| Qwen/Qwen-Image-Edit-2511 (Vanilla) | 20B | MMDiT dual-encoder sin DSF | Deriva acumulativa (CLIP-I 0,5581 a T200) | no disponible en esta ficha | Hugging Face |
| MT-OPSD (linea base del paper) | no disponible | 30 pasos, sin DSF | Mejora parcial (PSNR 27,75 a T15) | no disponible | Referencia en paper |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere cargar el LoRA sin fusionar en fp32; usar bf16 provoca truncamiento ULP y degrada el resultado segun la model card.
- Depende de la re-codificacion en pixeles y del mecanismo PAB del repositorio forceedit; una integracion incorrecta puede anular la estabilizacion multi-turno.
- Pensado para el modelo base Qwen-Image-Edit-2511; no es portable a otras arquitecturas sin reentrenamiento.
- La licencia apache-2.0 cubre el adaptador, pero el uso comercial del modelo base Qwen-Image-Edit-2511 debe verificarse por separado (no disponible en esta informacion).
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir elementos no solicitados en ediciones complejas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no especificados; las instrucciones de edicion dependen del codificador semantico Qwen2.5-VL del modelo base.
- El adaptador es muy reciente (creado el 2026-12-10) y cuenta con solo 88 descargas, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ming0531/ForceEdit-Qwen-Image-Edit-2511
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en vivo (Space): https://huggingface.co/spaces/ming0531/ForceEdit
- Coleccion ForceEdit en Hugging Face: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model Zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
- LoRA Lightning de 4 pasos: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
