# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF es una cuantizacion en formato GGUF del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, que a su vez deriva del modelo base thinkingmachines/Inkling-2-Mini. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 26.070.390.272 parametros totales, y esta publicado bajo licencia Apache 2.0. El autor de esta cuantizacion es johnlockejrr, que la ha adaptado especificamente para el runtime AMD Loom sobre hardware Strix Halo (arquitectura grafica gfx1151).

El objetivo principal de esta publicacion es proporcionar un checkpoint de pesos en formato GGUF compatible con el layout UD-Q4_K_XL de Unsloth, con el fin de ejecutarlo en el runtime Loom de AMD. No se trata de un modelo nuevo, sino de una conversion y reempaquetado de pesos orientado a un stack de inferencia concreto. El repositorio ocupa 18,3 GB y contiene un unico fichero GGUF de aproximadamente 16,4 GiB con 734 tensores.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion especializada: mezcla tipos Q8_0, NVFP4 y F32 para distintos componentes del modelo, e incluye metadatos de arquitectura propios (`inkling2_loop`) que no cargan en builds estandar de llama.cpp. Su uso esta pensado para el ecosistema Loom, no para despliegues genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (metadatos GGUF: `inkling2_loop`) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL compatible: Q8_0 (atencion, embeddings, salida y expertos de capas 20-23), NVFP4 + F32 scale (expertos de capas 0-19), F32/BF16 (norms, routers, controladores de bucle, queries) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Inkling-2-Mini-Derisked-UD-Q4_K_XL.gguf`, ~16,4 GiB, 734 tensores) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas de tipo Mixture of Experts, segun indican las etiquetas `moe` del repositorio y la estructura de tensores descrita en la model card (expertos en capas 0-19 en NVFP4 y expertos en capas 20-23 en Q8_0). Los metadatos de arquitectura declarados en el GGUF son `inkling2_loop`, un identificador que hace referencia a la exportacion realizada con `convert_hf_to_gguf` de Strix y que incluye tensores de control de bucle (loop controllers) renombrados a la nomenclatura de loom-fun.

El proceso de cuantizacion descrito es el siguiente: se parte del checkpoint BF16 del modelo derisked en Hugging Face (con atencion en BF16 y expertos en NVFP4/MXFP8), se convierte a GGUF mediante la herramienta de Strix (decuantizando los expertos a BF16), se aplica `llama-quantize` con un fichero `--tensor-type-file` al estilo Unsloth, y finalmente se alinean nombres y escalas para el IR de Loom. Los tensores de vision y MTP del repositorio original no se incluyen: el paquete es unicamente el backbone de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible, aunque el modelo base es de proposito general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Capacidades especiales: el modelo base incluye tensores de vision y MTP, pero esta cuantizacion los excluye explicitamente, por lo que no hay soporte multimodal en este paquete.
- Decodificacion especulativa: el autor indica que se puede usar un drafter DFlash/DSpark del repositorio `unsloth/Inkling-2-Mini-GGUF` (`dspark-Inkling-2-Mini-Q8_0.gguf`), no incluido en este repositorio.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre `amdgpu://` en la arquitectura gfx1151, lo que permite desplegar un MoE de 26.000 millones de parametros en un equipo de escritorio con GPU integrada de AMD.
- Experimentacion con cuantizacion mixta NVFP4/Q8_0: util para investigadores que quieran evaluar el impacto de combinar formatos de baja precision en expertos con capas de atencion en Q8_0 en un mismo checkpoint.
- Pruebas de decodificacion especulativa: al poder emparejarse con un drafter DSpark del repositorio de Unsloth, sirve para medir aceleraciones en generacion autoregresiva dentro del stack Loom.
- Desarrollo de pipelines de inferencia sobre Loom: el repositorio incluye instrucciones de `loom-fetch` y `loom-serve`, por lo que es adecuado para integrar el modelo en flujos de trabajo basados en el IR de Loom.
- Evaluacion comparativa de cuantizaciones: al existir la version original en BF16/NVFP4 y esta version GGUF UD-Q4_K_XL, permite comparar calidad y velocidad entre ambas en el mismo hardware.
- Prototipado de asistentes conversacionales en ingles: con 26.000 millones de parametros totales y licencia Apache 2.0, puede usarse como base para demos de chat en entornos controlados, siempre que se valide la calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa aproximadamente 16,4 GiB, por lo que se necesita al menos esa cantidad de memoria grafica o memoria unificada disponible para cargar los pesos, mas el espacio para el contexto y buffers de ejecucion.
- GPU recomendadas: el autor indica explicitamente AMD Strix Halo (gfx1151) como plataforma objetivo. No se documentan GPU de NVIDIA ni otras arquitecturas en la model card.
- Compatibilidad con GPU de consumo: el modelo esta pensado para memoria unificada de APUs Strix Halo; no se confirma su funcionamiento en GPU de consumo NVIDIA o AMD discretas con el runtime Loom.
- Opciones de despliegue: AMD Loom (`loom-serve`, `loom-fetch`). El autor advierte que las builds estandar de lemonade y muchas builds de llama.cpp no cargan la arquitectura `inkling2_loop`; se requiere el paquete Loom o un fork que reconozca dicha arquitectura.
- Notas de despliegue: en hrx-loom 0.3.x debe omitirse `--parameter_mode=preload` (opcion exclusiva de 0.2). Si aparecen errores de alineacion DMA de 512 bytes al cargar el GGUF, se recomienda usar el modo por defecto o `file` en lugar de `direct`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF (este) | 26.070.390.272 | no disponible | GGUF UD-Q4_K_XL (~16,4 GiB) | Apache 2.0 | Hugging Face, orientado a AMD Loom |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | BF16 + NVFP4/MXFP8 (HF) | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF (incluye drafter DSpark Q8_0) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se documentan capacidades multilingues.
- Excluye los tensores de vision y MTP del modelo original, por lo que no ofrece capacidades multimodales.
- Requiere un runtime especifico (AMD Loom o un fork compatible con `inkling2_loop`); las builds estandar de llama.cpp y lemonade no cargan esta arquitectura.
- El modelo base es una version "derisked" de un modelo previo; el autor remite a la model card del modelo base para notas de uso y seguridad, que no se detallan en esta ficha.
- No se han publicado benchmarks que permitan evaluar la degradacion de calidad introducida por la cuantizacion mixta NVFP4/Q8_0.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base y del modelo upstream para condiciones adicionales.
- El autor mantiene mas de 100 modelos gratuitos y solicita donaciones via Ko-fi; esto no afecta a la licencia, pero conviene tenerlo en cuenta para la sostenibilidad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Modelo base (derisked): https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Loom complementario: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom
- Referencia de layout UD-Q4_K_XL: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Drafter DSpark (decodificacion especulativa): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
