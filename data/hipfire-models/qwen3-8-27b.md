# hipfire-models/qwen3.8-27b

## Resumen

Qwen3.8-27B MQ V2 ladder for hipfire es un conjunto de artefactos cuantizados del modelo base Qwen/Qwen3.8-27B, publicados por hipfire-models para su uso con hipfire, un motor de inferencia de LLM nativo en Rust orientado a GPUs AMD (RDNA). El repositorio no contiene un modelo entrenado desde cero, sino una escalera de productos de cuantizacion propietaria (MagnumQuant, MQ) que abarca desde 3,5 hasta 6,6 bits por peso, con variantes de proteccion selectiva de embeddings, lm_head y salidas recurrentes/SSM.

La relevancia de esta publicacion es doble. Por un lado, demuestra una metodologia de cuantizacion con evaluacion sistematica de calidad (KLD contra un teacher fijo y HumanEval pass@1 sobre 164 tareas en todas las combinaciones producto x modo de decodificacion). Por otro, incluye DFlash, un mecanismo de decodificacion especulativa con drafters dedicados, y soporte de MTP, lo que permite acelerar la generacion en hardware AMD de consumo y profesional.

El modelo base es de tipo texto, con una ventana de contexto nativa de 262.144 tokens y un limite de salida de 81.920 tokens segun la politica de registro de hipfire. La licencia declarada es Apache 2.0. El repositorio completo ocupa 347,2 GB, aunque cada artefacto individual pesa entre 11,8 y 22,2 GB, lo que hace viable su despliegue en GPUs de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes recurrentes/SSM (el autor menciona "recurrent/SSM outputs"); detalles completos del modelo base no disponibles |
| Parametros totales | 27B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MagnumQuant MQ3V2, MQ4V2, MQ4V2-Lloyd (MQ4L), MQ5V2, MQ6V2, en tres niveles por bit-width (xt, base, pro); MQ2V2 medido pero no publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HFQM (contenedor propio de hipfire), con sidecars AWQ y sidecars Lloyd-Max en las variantes MQ4L |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parametros con componentes recurrentes o de espacio de estados (SSM) segun la terminologia de la model card, que distingue entre "embeddings", "lm_head" y "recurrent/SSM outputs" a la hora de aplicar protecciones de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion reside en la cuantizacion. MagnumQuant organiza los pesos en grupos de 136 bytes y aplica escalas de activacion AWQ como sidecars. La escalera de productos ofrece tres niveles por anchura de bits: `xt` protege solo los embeddings; el nivel base protege embeddings y lm_head; y `pro` eleva tambien las salidas recurrentes/SSM (en MQ3 Pro se usa `ssm_out:mq6v2` para mantenerse en la clase de 3,x bits por peso). La variante MQ4L sustituye la rejilla uniforme de 4 bits por un codebook Lloyd-Max de 16 niveles por tensor, con un sidecar de 64 bytes por tensor, y reduce el KLD aproximadamente un 15 % a identico coste en bits. Ademas, el repositorio incluye drafters DFlash (0,985 a 1,659 GB) para decodificacion especulativa, siendo el MQ4V2 el controlador recomendado tras ganar la criba de decodificacion emparejada para todos los niveles MQ3/MQ5/MQ6.

## Capacidades

- Generacion de texto y razonamiento: el registro de hipfire configura un "reasoning effort" en `xhigh` con presupuesto de pensamiento sin limite, lo que indica soporte de modo de razonamiento extendido con etiquetas think.
- Generacion de codigo: validada con la suite completa HumanEval de 164 tareas, con resultados de pass@1 superiores al 94 % en los niveles MQ3.
- Razonamiento multi-paso: el modo de pensamiento sin limite de presupuesto permite cadenas de razonamiento largas.
- Decodificacion especulativa: soporte de DFlash con drafters dedicados y de MTP (multi-token prediction) mediante sidecars del producto correspondiente.
- Contexto largo: ventana nativa de 262.144 tokens con cache KV cuantizada en Q8 sobre backend VMM.
- Salida extensa: limite de 81.920 tokens de generacion por peticion.
- Capacidades multimodales: no disponibles (el autor declara explicitamente "text-only").
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo supera el 94 % de pass@1 en HumanEval en todos los niveles MQ3 medidos, con lo que puede integrarse en pipelines de revision y autocompletado de codigo. El nivel MQ4 reduce el KLD a 0,039, lo que limita la degradacion respecto al modelo sin cuantizar.
- Asistentes de programacion en estaciones de trabajo con GPU AMD: los artefactos MQ3 (11,8 a 13,2 GB) y MQ4 (15,0 a 16,5 GB) caben en GPUs de consumo RDNA3/RDNA4, permitiendo ejecutar localmente un modelo de 27B sin depender de la nube.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo, el modelo puede procesar bases de codigo completas, expedientes o libros tecnicos en una sola pasada, manteniendo coherencia entre secciones distantes.
- Razonamiento tecnico con presupuesto extendido: el modo de razonamiento `xhigh` sin limite de presupuesto es adecuado para depuracion de sistemas, analisis de causas raiz y planificacion de arquitectura, donde interesa una cadena de pensamiento larga antes de la respuesta.
- Despliegue con latencia reducida mediante DFlash: en escenarios interactivos (chat, autocompletado), el drafter MQ4V2 de 1,21 GB acelera la decodificacion especulativa sobre cualquier nivel MQ3/MQ5/MQ6, manteniendo el modelo objetivo en su cuantizacion elegida.
- Servicio por lotes en GPUs profesionales RDNA4: los niveles MQ5 y MQ6 (18,2 a 22,2 GB) con KLD de 0,015 a 0,002 ofrecen una fidelidad cercana al modelo original para tareas de evaluacion o generacion de contenido donde la calidad prima sobre el coste de memoria.
- Investigacion en cuantizacion: la escalera completa con KLD medido sobre 24 fragmentos y validacion independiente en el fixture `v6sel` sirve como referencia para estudiar el compromiso entre bits por peso y calidad en modelos de 27B con componentes SSM.

## Benchmarks y rendimiento

Calidad de cuantizacion medida como WT2 KLD (24 fragmentos, teacher fijo WT2, cache KV Q8, prefill scoring). Menor es mejor:

| Producto | bpw | Tamano (GB) | WT2 KLD |
|---|---:|---:|---:|
| mq3-xt | 3,503 | 11,778 | 0,248348 |
| mq3 | 3,753 | 12,619 | 0,153658 |
| mq3-pro | 3,922 | 13,184 | 0,130314 |
| mq4-xt | 4,458 | 14,987 | 0,048190 |
| mq4l-xt | 4,458 | 14,987 | 0,040826 |
| mq4 | 4,659 | 15,663 | 0,039033 |
| mq4l | 4,659 | 15,663 | 0,034639 |
| mq4-pro | 4,897 | 16,464 | 0,032495 |
| mq4l-pro | 4,897 | 16,464 | 0,028404 |
| mq5-xt | 5,408 | 18,183 | 0,015028 |
| mq5 | 5,564 | 18,706 | 0,010255 |
| mq5-pro | 5,746 | 19,319 | 0,009006 |
| mq6-xt | 6,361 | 21,386 | 0,004389 |
| mq6 | 6,469 | 21,750 | 0,002771 |
| mq6-pro | 6,596 | 22,174 | 0,002208 |

HumanEval pass@1 (164 tareas, gfx1201, muestreo greedy, thinking off, KV Q8/VMM, techo de salida de 81.920 tokens). DFlash usa el controlador MQ4V2; MTP usa el sidecar correspondiente:

| Producto | AR pass@1 | MTP pass@1 | DFlash pass@1 | HE/2 + HE/3 |
|---|---:|---:|---:|---|
| mq3-xt | 94,51 % | 95,12 % | 93,90 % | pass |
| mq3 | 96,95 % | 96,95 % | 95,73 % | pass |
| mq3-pro | 96,95 % | no disponible | no disponible | no disponible |

El resto de combinaciones producto x modo de decodificacion no se incluye en la informacion disponible. MQ2V2 se descarto antes de su publicacion por un WT2 KLD de 12,44 a 13,24 y texto degradado o repetitivo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12 y 14 GB para MQ3 (11,8 a 13,2 GB de pesos), 15 a 17 GB para MQ4/MQ4L, 18 a 20 GB para MQ5 y 21 a 23 GB para MQ6, mas la cache KV (Q8 sobre backend VMM) y overhead del runtime.
- GPUs recomendadas: RDNA4 (gfx1201), como la Radeon AI PRO R9700, con soporte completo de prefill y decode, incluidos los niveles MQ4L. RDNA3 (gfx1100) y Strix Halo (gfx1151) soportan decode, pero el prefill por lotes de MQ4L aun no esta disponible y el cargador rechaza la carga en lugar de degradar.
- GPU de consumo: los niveles MQ3 y MQ4 caben en tarjetas con 16 a 24 GB de VRAM; MQ5 y MQ6 requieren 24 GB o mas.
- Opciones de despliegue: exclusivamente hipfire (motor Rust nativo para AMD). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato HFQM es propio del motor.
- Drafters DFlash: 0,985 GB (MQ3), 1,210 GB (MQ4, recomendado), 1,434 GB (MQ5) y 1,659 GB (MQ6), que se suman a la memoria del modelo objetivo cuando se activa la decodificacion especulativa.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo. Solo se indica que MQ4L en gfx1201 pierde un 1 % en decode y un 1 % en prefill frente al nivel uniforme MQ4V2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | no disponible | pesos originales | Apache 2.0 | Hugging Face (Qwen) |
| hipfire qwen3.8-27b (esta ficha) | 27B | 262.144 | MQ3 a MQ6, MQ4L | Apache 2.0 | Hugging Face, solo motor hipfire |
| Alternativas de 27B en formato GGUF | no disponible | no disponible | GGUF (Q4_K_M, Q5_K_M, etc.) | segun modelo base | llama.cpp, Ollama |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparacion relevante es interna a la escalera: MQ3 se situa en la clase de 3,5 a 3,9 bpw, MQ4/MQ4L en 4,5 a 4,9 bpw y MQ6 en 6,4 a 6,6 bpw, con KLD que cae de 0,15 a 0,0028 entre los extremos.

## Limitaciones y advertencias

- Dependencia total del motor hipfire: los pesos en formato HFQM no son compatibles con llama.cpp, vLLM, Ollama ni TGI, lo que limita el despliegue a GPUs AMD con el runtime adecuado.
- Cobertura de hardware parcial: MQ4L solo tiene prefill y decode completos en RDNA4 (gfx1201); en RDNA3 y Strix Halo el prefill por lotes no esta soportado.
- Degradacion por cuantizacion: MQ3 presenta un KLD de 0,13 a 0,25, notablemente superior al de MQ4 (0,039) y MQ6 (0,0028); para tareas sensibles a la fidelidad conviene MQ5 o MQ6.
- MQ2V2 no es utilizable: fue medido con KLD de 12 a 13 y texto repetitivo, y el autor decidio no publicarlo.
- Artefacto reemitido: `mq4-xt` se volvio a subir el 2026-09-15 porque la version original carecia de los sidecars AWQ (KLD 0,057 frente a 0,048); conviene verificar la fecha de descarga.
- Riesgo de alucinacion: no se documenta en la informacion disponible; es un riesgo inherente a los modelos generativos de 27B y debe mitigarse con verificacion externa en produccion.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles o el chino no esta garantizado.
- Tool calling y capacidades de agente: no se documentan, por lo que no deben asumirse en disenos de produccion sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben conservar los avisos correspondientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hipfire-models/qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor hipfire: https://github.com/warpfront/hipfire
