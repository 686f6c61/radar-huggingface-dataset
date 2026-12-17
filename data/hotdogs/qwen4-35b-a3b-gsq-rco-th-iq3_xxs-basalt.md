# hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt

## Resumen

`hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt` es un empaquetado en un unico fichero de formato Basalt (`.basalt`) del modelo Qwen4-35B-A3B, un modelo de lenguaje MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. El paquete ha sido convertido por el usuario `hotdogs` a partir de la cuantizacion IQ3_XXS en GGUF con parche tailandes de `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF`, que a su vez deriva de la cuantizacion GSQ-RCO de `ISTA-DASLab` sobre el checkpoint oficial `Qwen/Qwen4-35B-A3B`.

El fichero unico (37,53 GiB) integra pesos, tokenizador, plantilla de chat, metadatos GGUF, un drafter MTP para decodificacion especulativa y el proyector de vision, lo que simplifica el despliegue en un motor Basalt. Es relevante porque consolida en un solo artefacto todas las piezas necesarias para inferencia multimodal con drafting, e incorpora un parche especifico para corregir fugas de alfabeto tailandes y bucles repetitivos detectados en la cuantizacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP (multi-token prediction) y proyector de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados); Q8_0 (tabla n-gram compartida); Q6_K (`output.weight`); BF16/F32 (tensores densos y proyector de vision); int8 (hyper-connections) |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt` de 37,53 GiB); origen en GGUF cuantizado |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. El empaquetado Basalt separa los tensores en secciones especializadas: tensores densos en BF16/F32 (1,74 GiB, incluye routers, normalizaciones y convoluciones), 120 tensores de expertos enrutados en IQ3_XXS (11,28 GiB), tensores cuantizados conservados tal cual en la seccion `gguf` (23,00 GiB, con tabla n-gram Q8_0 y `output.weight` en Q6_K), codigos int8 de hyper-connections (0,35 GiB), capa MTP (0,28 GiB) y proyector de vision BF16 (0,85 GiB).

El parche Wisp v3.7 aplicado por `centillex` modifica unicamente 1 de los 911 tensores (`output.weight`, recuantizado in situ) para corregir fugas de alfabeto tailandes y comportamiento de bucle; los otros 910 son identicos bit a bit al GGUF upstream. El drafter MTP procede del checkpoint oficial (`mtp.*`, 31 tensores, unos 1,6 GB), no del `blk.40` del GGUF fuente, que el convertidor de Basalt descarta por diseno. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en tailandes, ingles y chino.
- Capacidades de vision mediante proyector BF16 incluido en el paquete.
- Decodificacion especulativa con capa MTP embebida (`--drafter mtp`).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4).
- Soporte de plantilla de chat (`chat_template.jinja`) incluida en el paquete.
- Uso de tabla n-gram Q8_0 compartida para mejorar la prediccion de secuencias.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes e ingles con la plantilla de chat incluida; el parche Wisp reduce el riesgo de fugas de alfabeto y bucles repetitivos, un problema habitual en cuantizaciones agresivas de modelos multilingues.
- Procesamiento de documentos con imagenes: el proyector de vision BF16 integrado permite extraer texto y describir imagenes en un unico despliegue, util para digitalizacion de formularios o tickets en entornos tailandeses.
- Generacion de codigo asistida en entornos con memoria limitada: 3.000 millones de parametros activos permiten inferencia razonablemente rapida en GPUs de gama media-alta, adecuado para autocompletado o revision de codigo.
- Despliegue en un solo fichero: la consolidacion de pesos, tokenizador, plantilla, drafter y proyector en un `.basalt` simplifica la distribucion y el arranque en motores Basalt, util en entornos con gestion de artefactos restringida.
- Traduccion y localizacion th-en-zh: el soporte nativo de tres idiomas permite tareas de traduccion y adaptacion de contenido entre tailandes, ingles y chino.
- Prototipado de agentes con decodificacion especulativa: la capa MTP embebida (`--drafter mtp`) acelera la generacion autoregresiva, adecuada para iteraciones rapidas en desarrollo de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 37,53 GiB, por lo que se requiere al menos 40 GB de VRAM para cargarlo completo en memoria; con offload parcial a RAM el requisito baja pero la latencia aumenta.
- GPUs recomendadas: A100 80 GB, H100 80 GB o similares para carga completa; GPUs de 48 GB (RTX A6000, L40S) podrian alojar el modelo con margen limitado.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en GPUs de 12-16 GB; requeriria offload a RAM o una cuantizacion adicional mas agresiva.
- Opciones de despliegue: motor Basalt (formato nativo); el GGUF de origen `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF` puede usarse con llama.cpp si se prefiere el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Basalt, este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt | Incluye MTP, vision y parche thai |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Fuente directa; sin empaquetado Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Cuantizacion GSQ-RCO sin parche thai |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | safetensors | Checkpoint oficial en precision completa |

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS es agresiva y puede degradar la calidad respecto al checkpoint original, especialmente en tareas de razonamiento complejo y matematicas.
- El parche Wisp solo modifica `output.weight`; otros posibles sesgos o problemas del modelo base no se abordan.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- El soporte multilingue se limita a tailandes, ingles y chino; otros idiomas pueden degradarse.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del parche Wisp y del proyecto Basalt (MIT) por separado.
- El paquete incluye el proyector de vision pero no se documenta el rendimiento de la rama multimodal.
- El drafter MTP usa el vocabulario principal (`draft_vocab` no definido); no se incluye drafter `dflash2`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt
- Modelo fuente con parche thai: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Cuantizacion GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Checkpoint oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyector de vision (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Convertidor Basalt: https://github.com/jesdga95/basalt
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/8d3b9c4b4e9568e893c62cefa98c6697f46b9e3a/docs/models/qwen4-35b-a3b.md
- Documentacion del fichero de modelo: https://github.com/jesdga95/basalt/blob/8d3b9c4b4e9568e893c62cefa98c6697f46b9e3a/docs/model-file/qwen4-35b-a3b.md
- Proyecto Wisp: https://centillex-labs.github.io/wisp/
- Builds RTX 3060: https://github.com/ildargiv/basalt-3060-12gb
