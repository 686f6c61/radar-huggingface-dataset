# flyfront/FFF_MOSS-Alba

## Resumen

FFF_MOSS-Alba es un ajuste fino (fine-tune) del modelo de generacion de imagenes MOSS-Image-SFT, desarrollado por OpenMOSS-Team y adaptado por el usuario flyfront. Su proposito concreto es trasladar el estilo artistico de FFF_ANIMA-Alba a la representacion de personas: el entrenamiento se aplico unicamente a figuras humanas, enmascarando los fondos, de modo que el paisaje y el texto conservan el detalle original de MOSS-Image. El resultado es un modelo de texto-a-imagen especializado en ilustracion de estilo anime que no requiere LoRA ni palabra de activacion (trigger word).

El modelo se distribuye en dos variantes principales: un checkpoint completo (en bf16 y en INT8 ConvRot) que se usa de forma autonoma, y un LoRA de estilo reutilizable sobre otros checkpoints de la familia MOSS-Image Base. La version mas reciente es la v1.2 (5 de diciembre de 2026), que incorpora un segundo ajuste fino corto mezclado al 70 % respecto a v1. Emplea el mismo codificador de texto (Qwen3.5-9B) y el mismo VAE (decodificador pequeno de FLUX.2) que MOSS-Image SFT.

Su relevancia radica en que ofrece un estilo consistente de personajes anime listo para usar, con capacidad de composicion mediante prompts JSON de diseno (layout) y control regional de cajas, lo que lo hace util para flujos de trabajo de ilustracion que requieren coherencia estilistica sin infraestructura adicional de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion texto-a-imagen basado en MOSS-Image; codificador de texto Qwen3.5-9B y VAE decodificador pequeno de FLUX.2) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (recomendado) y bf16 |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de OpenMOSS-Team/MOSS-Image-SFT y se ajusta mediante fine-tuning para incorporar el estilo de FFF_ANIMA-Alba en la representacion de personas. El entrenamiento se limito a figuras humanas: los fondos fueron excluidos mediante mascaras, de modo que la escena y el texto mantienen la calidad y el detalle del modelo base. El pipeline es de texto-a-imagen y reutiliza el codificador de texto Qwen3.5-9B y el VAE basado en el decodificador pequeno de FLUX.2, con los mismos ajustes de inferencia que MOSS-Image SFT (Euler, scheduler Simple con shift 5, 25 pasos en los ejemplos publicados).

La version v1.2 se obtuvo mezclando un segundo ajuste fino corto al 70 % sobre v1, frente al 30 % empleado en v1.1. Como consecuencia, la misma semilla produce imagenes distintas respecto a v1 y v1.1, y el rubor por defecto es ligeramente menor. Se ofrecen tambien LoRA de estilo (style-v2.2, style-v2.1, style-v2 y style-v1) para aplicar el mismo estilo sobre otros checkpoints de la familia MOSS-Image Base. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes de texto a imagen con estilo anime e ilustracion.
- Representacion de personas con el estilo de FFF_ANIMA-Alba integrado, sin necesidad de LoRA ni palabra de activacion en el checkpoint completo.
- Composicion mediante prompts JSON de diseno (layout), con control de cajas regionales (Regional Boxes en Forge Neo).
- Generacion de texto dentro de la imagen, con prompts que incluyen texto entre comillas.
- Preservacion del detalle de fondos y escenarios heredada de MOSS-Image.
- Control de parametros de muestreo (CFG, semilla, pasos) y prompts negativos.
- Compatibilidad con LoRA de estilo para aplicar el mismo acabado a otros checkpoints de la familia MOSS-Image Base.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo de difusion.

## Casos de uso

- Ilustracion de personajes anime con estilo consistente: el modelo genera figuras humanas con el estilo de FFF_ANIMA-Alba sin configurar LoRA, gracias a que el estilo esta integrado en el checkpoint completo, lo que simplifica los pipelines de generacion.
- Diseno de escenas con composicion controlada: mediante prompts JSON de layout y cajas regionales (por ejemplo, una caja para el titulo, otra para la chica y otra para el gato), el modelo permite ubicar elementos concretos en la composicion.
- Portadas y carteles con texto integrado: la capacidad de generar texto entre comillas y de conservar el detalle de MOSS-Image en la tipografia lo hace adecuado para piezas con titulos o rotulos.
- Fondos de escenario detallados: al no haberse entrenado los fondos, las escenas conservan la resolucion y el nivel de detalle del modelo base, util para ilustraciones de entorno (aulas, calles) con personajes en primer plano.
- Aplicacion de estilo a otros modelos mediante LoRA: el LoRA de estilo (style-v2.2) permite trasladar el acabado de FFF_ANIMA-Alba a otros checkpoints de la familia MOSS-Image Base sin reentrenar.
- Generacion a alta resolucion para produccion editorial: los ejemplos publicados usan 1344x1792 con 25 pasos y CFG entre 3 y 5, un ajuste adecuado para ilustracion vertical de portada o pagina.
- Flujos de trabajo en Forge Neo: el modelo se integra con la interfaz Forge Neo, incluyendo las cajas regionales y la lectura de metadatos de PNG, lo que facilita la reproduccion y comparacion de resultados entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 47,8 GB en total, incluyendo todas las variantes (bf16, INT8 ConvRot, LoRA y muestras). La variante INT8 ConvRot reduce el peso del checkpoint frente a bf16 y es la recomendada por el autor.
- GPU recomendadas: no disponible. La variante bf16 requiere aproximadamente el doble de tiempo de inferencia que la INT8 ConvRot segun el autor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Forge Neo (mencionado en la model card, con soporte de Regional Boxes y lectura de metadatos PNG). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponible. Los ejemplos publicados usan Euler, scheduler Simple (shift 5), 25 pasos y resolucion 1344x1792.

## Comparativa con modelos similares

| Modelo | Tipo | Estilo | Licencia | Disponibilidad |
|---|---|---|---|---|
| FFF_MOSS-Alba (v1.2) | Fine-tune de MOSS-Image-SFT | Personajes anime estilo FFF_ANIMA-Alba, fondos y texto de MOSS-Image | Apache 2.0 | Hugging Face (flyfront/FFF_MOSS-Alba) |
| MOSS-Image-SFT (base) | Modelo base texto-a-imagen | Generico, sin estilo FFF_ANIMA-Alba | No disponible en la informacion | Hugging Face (OpenMOSS-Team/MOSS-Image-SFT) |
| FFF_ANIMA-Alba | Modelo de estilo de referencia | Estilo FFF_ANIMA-Alba (origen del estilo aplicado) | No disponible en la informacion | Hugging Face (flyfront/FFF_ANIMA-Alba) |

No se dispone de datos de parametros, contexto ni rendimiento comparativo para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se aplico solo a personas; el estilo de FFF_ANIMA-Alba no se traslada a fondos ni a texto, que mantienen el comportamiento de MOSS-Image.
- La misma semilla no produce la misma imagen entre v1, v1.1 y v1.2 debido a las distintas mezclas del segundo ajuste fino; la reproducibilidad entre versiones no esta garantizada.
- En el ejemplo de layout, Forge Neo elimina los espacios iniciales al cargar el infotext de un PNG; ese cambio de espacios por si solo altera la imagen con la misma semilla, por lo que hay que pegar el JSON con su indentacion para reproducirlo.
- El rubor por defecto disminuye ligeramente en v1.2 respecto a versiones anteriores.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de difusion, el riesgo principal es la generacion de contenido no deseado, mitigable con prompts negativos (nsfw, worst quality, bad anatomy, watermark, jpeg artifact, overexposure, warm lighting).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base MOSS-Image-SFT y del estilo de referencia FFF_ANIMA-Alba.
- Solo se declaran soporte de ingles y japones; no hay datos sobre otros idiomas.
- No se dispone de informacion sobre parametros, contexto ni requisitos de hardware, lo que dificulta la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/flyfront/FFF_MOSS-Alba
- Repositorio MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- Modelo de estilo de referencia FFF_ANIMA-Alba: https://huggingface.co/flyfront/FFF_ANIMA-Alba
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Muestras: https://huggingface.co/flyfront/FFF_MOSS-Alba/blob/main/samples/v1.2_classroom.png
- Muestras: https://huggingface.co/flyfront/FFF_MOSS-Alba/blob/main/samples/v1.2_text.png
- Muestras: https://huggingface.co/flyfront/FFF_MOSS-Alba/blob/main/samples/v1.2_street.png
- Muestras: https://huggingface.co/flyfront/FFF_MOSS-Alba/blob/main/samples/v1.2_layout.png
- Muestras: https://huggingface.co/flyfront/FFF_MOSS-Alba/blob/main/samples/v1.2_layout_boxes.png
