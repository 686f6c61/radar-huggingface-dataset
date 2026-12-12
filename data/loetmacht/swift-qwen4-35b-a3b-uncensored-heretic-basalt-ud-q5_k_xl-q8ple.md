# loetmacht/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Basalt-UD-Q5_K_XL-Q8PLE

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un empaquetado de un solo fichero en formato `.basalt` para el motor de inferencia Basalt (versión ≥ 0.7.0). El pack envuelve el modelo `Swift-Qwen4-35B-A3B-Uncensored-Heretic`, un fine-tuning comunitario de la familia Qwen4-35B-A3B con edición "abliterated/heretic" orientada a reducir rechazos, cuantizado con la escalera UD (Unsloth Dynamic) en el nivel Q5_K_XL. El autor del repack es loetmacht y el modelo base GGUF proviene de OS-Software.

Se trata de un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token (40 capas, 256 expertos enrutados con 8 activos), lo que lo sitúa en la categoría de MoE eficiente en cómputo. El pack incluye además una tabla Engram/PLE de n-gramas en Q8_0, un drafter MTP, un drafter de bloques DFlash 2 y un proyector de visión Qwen3-VL, todo ello empaquetado en 19 secciones y 48,31 GiB.

La relevancia de este repositorio es práctica: demuestra un flujo de despliegue de un solo fichero con decodificación especulativa y visión integradas, verificado tensor a tensor (1022/1022 sin diferencias) contra el GGUF de origen. Es un artefacto de comunidad, no un lanzamiento oficial de Qwen, Unsloth ni OS-Software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arch `qwen4exp`), 40 capas, 256 expertos enrutados × 8 activos |
| Parametros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | Backbone UD-Q5_K_XL (expertos Q5_K/Q6_K, proyecciones densas Q8_0); tabla PLE Q8_0; expertos MTP Q2_0; proyecciones DFlash2 Q8_0; vision Q8_0; hyper-connections 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero para el motor Basalt) |
| Tamano del pack | 51.870.793.063 bytes (48,31 GiB), SHA-256 `2e1fea78b00b2c793705fff945a1fdaff60e1aa6fb358b5f34079febd49c052d` |
| Libreria | basalt |
| Modelo base | OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos de la familia Qwen4, con 40 capas y 256 expertos enrutados de los que se activan 8 por token. El backbone procede del GGUF `Swift-Qwen4-35B-A3B-Uncensored-Heretic` en el nivel UD-Q5_K_XL, que contiene dos shards. La edición "Heretic" afecta a 44 tensores de proyección 2-D y deja intactos los 40 expertos enrutados y los 30 tensores MTP, según la model card del repack.

El pack añade componentes que no forman parte del fine-tuning original: una tabla Engram/PLE de n-gramas (`per_layer_token_embd.weight`, 21.760.487.424 bytes) en Q8_0 extraída de un pack donante (`Qwen4-35B-A3B-abliterated-SC117-UD-Q5_K_XL.basalt`), un drafter MTP con expertos en Q2_0, un drafter de bloques DFlash 2 (0,512 GiB, proyecciones Q8_0, origen `RadixArk/Qwen4-35B-A3B-Dflash2`) y el proyector de visión `vision/mmproj` (0,841 GiB) del merger Qwen3-VL. La verificación con `convert.py --verify` reporta 1022/1022 tensores del GGUF sin diferencias, y la puerta `--sections-from` (igualdad exacta de `tokenizer.ggml.tokens`) validó la compatibilidad del tokenizador con las secciones donadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tuning original.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo Qwen4-35B-A3B.
- Procesamiento de visión: incluye el proyector `vision/mmproj` del merger Qwen3-VL, activable con `--vision dynamic`.
- Decodificación especulativa con dos drafters alternativos: MTP (`--drafter mtp`) y DFlash 2 (`--drafter dflash2`).
- Contexto largo de hasta 262.144 tokens configurable.
- Comportamiento "uncensored/heretic": la edición reduce rechazos según los datos del autor del modelo base (3/208 frente a 207/208).
- Soporte de cuantización KV en int8 (`--kv int8`).
- Gestión de la tabla PLE en RAM (`--ple-io ram`) o en SSD (`--ple-io direct`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en una GPU de consumo: con cuantización Q5_K_XL y KV int8, el pack está pensado para ejecutarse en una RTX 5070 Ti de 16 GB con 64 GB de RAM, según la medición del autor (≈250 tok/s de decode).
- Generación de texto a alta velocidad en estación de trabajo: la combinación de drafter DFlash 2 o MTP con decodificación especulativa permite throughput elevado para tareas interactivas de escritura y resumen.
- Procesamiento de documentos largos con visión: el contexto de 262.144 tokens y el proyector Qwen3-VL permiten analizar documentos escaneados o capturas junto con texto extenso en una sola pasada.
- Investigación sobre alineación y rechazos: el carácter "heretic" del fine-tuning lo hace útil para estudiar el comportamiento de rechazo y los sesgos residuales en modelos abliterated.
- Prototipado de pipelines con contexto masivo: útil para clasificación y extracción de información sobre corpus largos sin trocear, aprovechando la ventana de 256K.
- Evaluación de motores de inferencia: el pack sirve como banco de pruebas reproducible para comparar Basalt con vLLM o llama.cpp en cargas MoE con decodificación especulativa.
- Experimentación con cuantizaciones mixtas: la mezcla de Q5_K/Q6_K en expertos, Q8_0 en proyecciones y Q2_0 en el drafter MTP permite estudiar el impacto de cada nivel en calidad y latencia.

## Benchmarks y rendimiento

Los únicos datos numéricos disponibles provienen de la model card del modelo base y no han sido re-medidos en este repack:

| Metrica | Swift-Qwen4-35B-A3B-Uncensored-Heretic | Referencia (Swift Original) |
|---|---|---|
| Tasa de rechazos | 3/208 | 207/208 |
| MMLU | 81,45 % | 81,70 % |
| Throughput de decode (RTX 5070 Ti 16 GB, 64 GB RAM) | ≈250 tok/s | no disponible |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack completo ocupa 48,31 GiB en disco; con `--ple-io ram` hay que presupuestar unos 20 GiB de RAM libres adicionales para la tabla PLE Q8_0, además de los pesos. Con `--ple-io direct` la tabla se lee desde SSD en filas de 4 KiB.
- GPU recomendadas: RTX 5070 Ti 16 GB (medición del autor); para mayor margen, A100 o H100 permitirían mantener más capas en VRAM, aunque no se aportan cifras.
- Cabe en GPU de consumo: sí, según la medición del autor en una RTX 5070 Ti de 16 GB con 64 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt ≥ 0.7.0 mediante `basalt serve PACK`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: ≈250 tok/s de decode en la configuración indicada; no se aportan cifras de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este pack (Swift-Qwen4-35B-A3B-Heretic, Basalt) | 35B totales / 3B activos | 262.144 | Apache-2.0 | `.basalt` | Incluye MTP, DFlash 2 y visión; solo motor Basalt |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF (2 shards) | Modelo base del repack; sin tabla PLE Q8_0 ni drafters empaquetados |
| Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors/GGUF | Sin edición heretic; referencia de calidad (MMLU 81,70 %) |
| Qwen4-35B-A3B-abliterated-SC117-UD-Q5_K_XL | 35B totales / 3B activos | no disponible | Apache-2.0 | `.basalt` | Pack donante de las secciones MTP, DFlash 2 y visión |

## Limitaciones y advertencias

- El pack no ha sido evaluado de forma independiente: las cifras de calidad pertenecen a la model card de OS-Software y las del nivel UD a Unsloth, y no incluyen el efecto de la edición heretic.
- Los drafters MTP y DFlash 2, así como la torre de visión, son pesos stock de Qwen4-35B-A3B y no la versión editada; la aceptación del drafter sobre un objetivo editado puede ser inferior a la del objetivo original.
- El modelo es "uncensored/heretic": reduce rechazos de forma deliberada, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto sin filtros. No es adecuado para producción orientada al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad factual.
- Idiomas soportados no documentados en la información disponible.
- Dependencia exclusiva del motor Basalt ≥ 0.7.0: no hay ruta de despliegue documentada para vLLM, llama.cpp u otros motores.
- El uso de `--ple-io ram` exige unos 20 GiB de RAM adicionales; sin ellos, el rendimiento depende de la velocidad del SSD.
- Aunque la licencia es Apache-2.0 para todos los componentes según la model card, se trata de un repack de comunidad y no de una release oficial de Qwen, Unsloth, ukisai, OS-Software ni RadixArk.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin histórico de validación por terceros.

## Enlaces

- Repositorio del pack: https://huggingface.co/loetmacht/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Basalt-UD-Q5_K_XL-Q8PLE
- Modelo base GGUF: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Motor Basalt (referencia citada en la model card): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Drafter DFlash 2 (origen): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
