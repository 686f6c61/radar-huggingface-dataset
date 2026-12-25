# DerTraurigeHund/qwen-image-2.1-explicit-stage2

## Resumen
`qwen-image-2.1-explicit-stage2` es un ajuste fino completo (full rank finetune) del modelo de difusion Qwen Image, publicado por el usuario DerTraurigeHund y orientado a generacion de imagen a partir de texto (text-to-image) e imagen a imagen. Se deriva del modelo base `qwen_image/unknown-model`, sin una identificacion explicita de version en la model card. El entrenamiento se realizo con SimpleTuner en 250 pasos con tasa de aprendizaje 1.7e-06, batch efectivo de 32 y prediccion por flow matching.

El modelo esta etiquetado como `not-for-all-audiences` y su dataset principal proviene de e621, con 15.786 imagenes explicitas y 8.424 imagenes SFW, complementado con 2.500 imagenes de regularizacion derivadas del propio Qwen 2.1 a tres resoluciones. El texto encoder no fue entrenado, por lo que puede reutilizarse el del modelo base. El repo pesa 171.6 GB, y el alcance del recuento de parametros no esta verificado. La licencia es "other", sin terminos detallados en la informacion disponible.

Su relevancia actual es acotada: se trata de un checkpoint de comunidad con cero descargas y cero likes en el momento de la consulta, enfocado en contenido explicito y antropomorfo, no en uso generalista. Para desarrolladores e investigadores resulta interesante como ejemplo de flujo de fine-tuning con SimpleTuner sobre Qwen Image y como caso de evaluacion de riesgos de modelos de difusion sin filtro de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con prediccion flow matching (pipeline `QwenImage21Pipeline` de diffusers); backbone no detallado |
| Parametros totales | No disponible (recuento de parametros sin verificar; no inferir del tamano del repo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | No disponible; la model card usa bfloat16 en inferencia |
| Idiomas soportados | No disponibles |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | safetensors (variantes de EMA en safetensors y .pt) |

## Arquitectura y entrenamiento
Se trata de un ajuste fino de rango completo sobre Qwen Image, con prediccion de tipo `flow_matching` y entrenamiento llevado a cabo con SimpleTuner. Los hiperparametros documentados son: 250 pasos, learning rate 1.7e-06 con schedule coseno y 20 pasos de warmup, max grad norm 1.0, batch efectivo 32 (micro-batch 2, acumulacion 16), una sola GPU, gradient checkpointing activado, optimizador adamw_bf16, precision de entrenamiento BF16 puro y dropout de caption del 10 %. Las etiquetas de la model card indican `full` y el texto indica que no se uso prompt de validacion durante el entrenamiento. El text encoder no se entreno y puede reutilizarse el del modelo base.

Los datos de entrenamiento incluidos son tres bloques: `e621-explicit-stage2-prose` (15.786 imagenes), `e621-sfw-stage2-prose` (8.424 imagenes) y tres conjuntos de regularizacion `reg-qwen21-*` a 1024x1024, 768x1344 y 1344x768 (833, 833 y 834 imagenes respectivamente). Todos los datasets fueron procesados a 1.048576 megapixeles y sin recorte (`Cropped: False`); los conjuntos de regularizacion se marcan como `Used for regularisation data: Yes`. La model card no documenta RLHF, DPO ni innovaciones tecnicas adicionales sobre el modelo base.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) con `QwenImage21Pipeline` de diffusers, en precision bfloat16.
- Edicion imagen a imagen (image-to-image), segun las etiquetas del modelo.
- Soporte de prompt negativo (ejemplos de la model card: `blurry, cropped, ugly`).
- Generacion condicionada a un sampler concreto (`FlowMatchEulerDiscreteScheduler`) y CFG configurable (CFG 1.0 en la validacion documentada).
- Resolucion de inferencia documentada en 1024x1024, con 40 pasos en los ajustes de validacion.
- El fine-tuning esta orientado a estilos anime, antropomorfo y fotografico segun los ejemplos del widget, con un componente explicito derivado de e621.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso
- Generacion de ilustraciones anime y estilizadas en 1024x1024: el ajuste fino fue entrenado con imagenes de e621 a 1.048576 megapixeles y CFG 1.0, por lo que es adecuado para prompts cortos con estilos cel shading, fantasia o sci-fi descritos en la model card.
- Creacion de arte antropomorfo (fursonas, personajes protogen, dragon, zorro): los ejemplos del widget muestran este dominio concreto y el modelo fue entrenado sobre datos de e621, lo que alinea la distribucion de entrenamiento con estas peticiones.
- Edicion de imagenes existentes mediante image-to-image: el pipeline soporta la etiqueta image-to-image, lo que permite reestilizar composiciones preservando estructura.
- Investigacion sobre fine-tuning con SimpleTuner: el repo documenta todas las hiperparametros (250 pasos, LR 1.7e-06, schedule coseno, dropout de caption del 10 %) y sirve como referencia reproducible para ajustar modelos Qwen Image con un solo GPU.
- Evaluacion de riesgos de modelos de difusion sin filtro: por su etiqueta `not-for-all-audiences`, es un caso de estudio para medir la proliferacion de contenido explicito en ecosistemas abiertos y calibrar filtros o detectores.
- Estudio de datasets de regularizacion en difusion: los tres conjuntos `reg-qwen21-*` documentados permiten analizar el efecto de la regularizacion a multiples aspect ratios sin recorte.
- Generacion de imagenes fotograficas realistas fuera del dominio e621: el widget incluye un caso de panadero en Paris con estetica documental de 35mm, aunque la distribucion de entrenamiento principal esta sesgada a e621.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El alcance del recuento de parametros no esta verificado y la model card no publica tamanos ni consumo de memoria, por lo que no se debe inferir del tamano del repo (171.6 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de inferencia usa `pipeline.to('cuda' ...)` en bfloat16.
- Compatibilidad con consumer GPU: no determinada por falta de datos de parametros y VRAM; la model card solo menciona el dispositivo CUDA en el ejemplo, con fallback a MPS y CPU.
- Opciones de despliegue: `diffusers` con `DiffusionPipeline.from_pretrained` en bfloat16, con `QwenImage21Pipeline`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. Los ajustes de validacion son 40 pasos, CFG 1.0, seed 42 y 1024x1024, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DerTraurigeHund/qwen-image-2.1-explicit-stage2 | Difusion Qwen Image (finetune full) | No disponible | No aplica | Sin benchmarks publicados | other (sin terminos) | 0 descargas, 0 likes |
| qwen_image/unknown-model (base) | Difusion Qwen Image | No disponible | No aplica | No disponible | No disponible | Referenciado como base_model |
| Qwen Image 2.1 (familia original) | Difusion text-to-image | No disponible | No aplica | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes para comparar benchmarks, licencias ni disponibilidad del modelo base ni de la familia original en la informacion proporcionada.

## Limitaciones y advertencias
- Poligrafo de contenido explicito: la etiqueta `not-for-all-audiences` y los datasets de e621 (15.786 imagenes explicitas) implican que el modelo puede generar contenido para adultos; no debe desplegarse en productos generalistas sin filtros adicionales.
- Sesgo de dominio: el entrenamiento se concentra en imagenes de e621 (anime, antropomorfo y contenido explicito), lo que reduce la diversidad estetica y puede degradar la calidad en dominios fuera de esa distribucion.
- Licencia ambigua: la licencia es "other" sin terminos detallados en la informacion disponible; antes de cualquier uso comercial es necesario consultar los terminos del modelo base y del repo original, que no se han podido verificar.
- Ausencia de validacion: la model card indica que no se uso prompt de validacion durante el entrenamiento, y no hay benchmarks publicados; el rendimiento cuantitativo es desconocido.
- Entrenamiento muy corto: 250 pasos con 2500 imagenes de regularizacion y dropout de caption del 10 %; la model card advierte que las variantes EMA "tipicamente pareceran menos entrenadas" que el modelo completo.
- Idiomas no documentados: el text encoder no se entreno y no se especifican idiomas soportados; la calidad en prompts no ingleses es desconocida.
- Riesgo de alucinacion visual: como en todo modelo de difusion text-to-image, no hay garantia de fidelidad al prompt ni de consistencia entre generaciones; la CFG de 1.0 en validacion puede producir resultados menos adheridos al prompt que CFG mas altos.
- Reproducibilidad: sin benchmark ni metricas, no hay forma objetiva de comparar este checkpoint con otros; el numero de descargas y likes era cero en el momento de la consulta, sin validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/DerTraurigeHund/qwen-image-2.1-explicit-stage2
- Modelo base referenciado: https://huggingface.co/qwen_image/unknown-model
- Ejemplos del widget: `./assets/image_0_0.png`, `./assets/image_1_0.png`, `./assets/image_2_0.png`, `./assets/image_3_0.png`, `./assets/image_4_0.png`
- SimpleTuner (herramienta de entrenamiento citada): no disponible en los enlaces proporcionados
