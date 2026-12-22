# geoffsym/spellbreak_NemoChonk-Nano-95B-A7B-Preview-uncensored-basalt

## Resumen

NemoChonk Nano 95B A7B Preview Uncensored en formato Basalt es un paquete cuantizado del modelo `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, un fine-tune sin censura de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario `geoffsym` en Hugging Face y emplea el formato propietario Basalt, orientado a la inferencia eficiente de modelos Mistral 5 en GPU NVIDIA Blackwell.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token (de ahi el sufijo A7B), con capacidad multimodal image-text-to-text gracias a una torre de vision Pixtral en BF16. El paquete aplica cuantizacion MXFP4 a los expertos enrutados y MXFP8 a las proyecciones densas, atencion y cabeza de salida, e incluye un drafter MTP nativo para decodificacion especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B con ventana de contexto de 131.072 tokens en una GPU de consumo de 16 GB (RTX 5060 Ti) con 64 GB de RAM del sistema, gracias a la combinacion de cuantizacion agresiva de expertos, offload de pesos y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con torre de vision Pixtral y drafter MTP |
| Parametros totales | 95B (segun denominacion del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 131.072 tokens (configurado con `--max-context 131072`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas, atencion y cabeza de salida), BF16 (torre de vision), KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt (`.basalt`), tamano 55,15 GiB (59.214.119.884 bytes) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sobre el que `spellbreak` aplica un fine-tune sin censura (`uncensored`). La arquitectura es MoE con 95B parametros totales y 7B activos, complementada con una torre de vision Pixtral que habilita la modalidad image-text-to-text. El paquete Basalt preserva los expertos enrutados en MXFP4 empaquetados bit-exact desde el checkpoint original, mientras que las proyecciones densas, de atencion y la cabeza de salida se almacenan en MXFP8; la torre de vision permanece en BF16.

El paquete incluye un drafter MTP (Multi-Token Prediction) nativo para decodificacion especulativa, lo que explica la tasa de aceptacion de borrador del 46,7% medida en los benchmarks del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el fine-tune.

## Capacidades

- Generacion de texto y razonamiento en el modelo base MoE de 95B parametros (7B activos).
- Procesamiento multimodal image-text-to-text mediante torre de vision Pixtral en BF16.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa nativa mediante drafter MTP incluido en el paquete.
- Fine-tune sin censura (`uncensored`), orientado a reducir rechazos en consultas que otros modelos alineados bloquearian.
- Capacidades de codigo, matematicas, tool calling y agentes: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 131.072 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada y responder preguntas sobre ellas sin troceado previo.
- Procesamiento de imagenes con texto asociado: la torre Pixtral permite extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Asistencia en investigacion sin filtros editoriales: el fine-tune uncensored resulta adecuado para entornos de investigacion donde se necesita explorar temas sensibles sin rechazos sistematicos del modelo.
- Despliegue en estacion de trabajo con GPU de consumo: el paquete cabe en una RTX 5060 Ti de 16 GB con 64 GB de RAM del sistema, lo que permite ejecutar un MoE de 95B en hardware asequible.
- Generacion de texto con contexto muy largo en aplicaciones de codigo: la ventana de 131K tokens permite mantener repositorios medianos en contexto para tareas de refactorizacion o revision.
- Prototipado de pipelines multimodales: la combinacion de vision y texto en un unico modelo simplifica arquitecturas que antes requerian modelos separados.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido sirve como referencia para medir ganancias de throughput en Blackwell con Basalt.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 131.072 | `fp8` | 16.384 | 1127,5 | 54,7 | 46,7% | 13,18 | 49,21 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,18 GiB en el benchmark publicado con contexto de 131.072 tokens, KV en FP8 y `--vision dynamic`.
- RAM del sistema: 49,21 GiB en el mismo benchmark, debido al offload de pesos no residentes en VRAM.
- GPU recomendada: NVIDIA Blackwell (`sm_120`) con Basalt 0.9.0 o superior; el autor ha validado sobre RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB y presumiblemente en otras GPUs Blackwell con al menos 16 GB de VRAM y 64 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), con flags como `--max-context`, `--kv fp8`, `--vision dynamic` y `--vram-reserve-mib`.
- Throughput medido: 1.127,5 t/s de prefill y 54,7 t/s de decode con contexto de 131.072 tokens y profundidad de prompt de 16.384.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview Uncensored (Basalt) | 95B / 7B | 131.072 | Basalt (MXFP4/MXFP8) | mistral-5-ecosystem-open-weight-license | Hugging Face (geoffsym) |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B / 7B | no disponible | checkpoint original | mistral-5-ecosystem-open-weight-license | Hugging Face (spellbreak) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| jesdga/Mistral-5-Nano-Basalt | no disponible | no disponible | Basalt | no disponible | Hugging Face (jesdga) |

## Limitaciones y advertencias

- El fine-tune `uncensored` reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado en produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados que permitan estimar la fiabilidad factual.
- Dependencia estricta de NVIDIA Blackwell (`sm_120`) y Basalt 0.9.0+: no funciona en GPUs anteriores ni en motores como vLLM, llama.cpp, Ollama o TGI.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- El repositorio pesa 59,2 GB y requiere 49,21 GiB de RAM del sistema en el benchmark publicado, lo que exige estaciones con al menos 64 GB de RAM.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue equivalente al de modelos con evaluacion explicita.
- El modelo tiene 65 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/spellbreak_NemoChonk-Nano-95B-A7B-Preview-uncensored-basalt
- Modelo base (fine-tune sin censura): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Mistral 5 Nano: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
