# hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt es un empaquetado en un único archivo (formato Basalt) de una versión cuantizada en IQ3_XXS y "abliterated" del modelo Qwen4-35B-A3B de Qwen, con adaptaciones específicas para tailandés. Lo publica el usuario `hotdogs` en Hugging Face y deriva de la cadena de cuantización GSQ-RCO de ISTA-DASLab, el parche Wisp para tailandés de `centillex` y el adaptador LoRA de abliteración LowDrift de `blaschkelabs`. El resultado es un paquete autocontenido de 41,75 GiB que incluye pesos, tokenizador, plantilla de chat, metadatos GGUF, un drafter MTP y el proyector de visión.

El modelo base es un MoE (mixture of experts) de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, según la nomenclatura estándar de la familia Qwen (A3B = 3 mil millones activos). La cuantización IQ3_XXS reduce el peso en disco, y el empaquetado Basalt añade secciones separadas para expertos, densos, MTP y visión, pensadas para servir el modelo con el motor Basalt.

Su relevancia radica en combinar tres cosas poco habituales en un único archivo: cuantización agresiva IQ3_XXS, abliteración (reducción del comportamiento de rechazo) con un LoRA de rango bajo y un parche específico para tailandés. Está orientado a despliegues locales con VRAM limitada y a usuarios que necesitan un modelo multilingüe (tailandés, inglés y chino) con visión y decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención lineal/híbrida (QSA), MTP y proyector de visión; empaquetado Basalt |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | no disponible (el hilo de Reddit menciona 1M para una variante Qwen4:35B A3B, no confirmado para este pack) |
| Tipos de cuantizacion | IQ3_XXS (base), Q8_0 (proyecciones densas y expertos objetivo), Q6_K (output.weight), BF16/F32 (secciones densas y visión), int8 (hyper-connection) |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt` de 41,75 GiB); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35B de parámetros totales y unos 3B activos por token. El pack Basalt conserva la arquitectura original e incluye un drafter MTP (multi-token prediction) para decodificación especulativa, además de un proyector de visión en BF16, lo que confirma capacidades multimodales. Los tensores `mtp.*` provienen del checkpoint oficial y no fueron modificados por la abliteración.

Sobre esa base se aplicaron tres transformaciones sucesivas: primero la cuantización GSQ-RCO de ISTA-DASLab; después el parche Wisp para tailandés de `centillex`, que incluye un shard compartido de n-gramas en Q8_0 y un `output.weight` en Q6_K; y finalmente la abliteración mediante un LoRA LowDrift de rango 2 y alpha 2 sobre 78 tensores objetivo en las capas 8 a 33 (`linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`). La fuerza efectiva del LoRA es 1,0, deliberadamente más suave que el 1,5 publicado. Los tensores fusionados se re-cuantizaron de F16 a Q8_0 para compatibilidad con la ruta densa nativa de Basalt. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto multilingüe en tailandés, inglés y chino.
- Razonamiento y matemáticas (capacidad esperada en la familia Qwen4; sin benchmarks publicados en la información disponible).
- Generación de código (capacidad esperada; sin datos de benchmarks).
- Capacidades de visión mediante el proyector BF16 incluido en el pack (`vision/mmproj`).
- Decodificación especulativa mediante el drafter MTP embebido (`--drafter mtp`).
- Modo de pensamiento (etiquetas think) probable por herencia de la familia Qwen4; no confirmado explícitamente en la información.
- Comportamiento de rechazo reducido por la abliteración LowDrift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el modelo cubre th, en y zh, lo que permite desplegar un asistente multilingüe en un único archivo sin infraestructura adicional; la cuantización IQ3_XXS reduce el coste de VRAM para servir conversaciones multi-turno en hardware modesto.
- Generación de código en pipelines locales: al ser un MoE de ~3B activos, ofrece latencia baja por token en GPUs de gama media, adecuado para autocompletado o revisión de código en entornos de desarrollo con VRAM limitada.
- Procesamiento de documentos con imágenes: el proyector de visión BF16 permite extraer texto o describir capturas en flujos de digitalización de documentos en tailandés o inglés.
- Traducción y resumen entre tailandés, inglés y chino: el parche Wisp específico para tailandés y el shard de n-gramas Q8_0 están orientados a mejorar la calidad en ese idioma, útil para pipelines de localización.
- Investigación sobre abliteración y seguridad: el pack documenta el proceso de fusión de LoRA (check de diferencia de pesos con 78 tensores modificados y 3,21 % de cambio relativo de Frobenius), lo que lo hace útil como caso de estudio reproducible para estudiar el efecto de la abliteración en el comportamiento del modelo.
- Despliegue en estaciones de trabajo con una sola GPU: el archivo único Basalt simplifica la carga y permite servir el modelo con el motor Basalt y decodificación especulativa MTP, reduciendo la latencia en entornos sin clúster.
- Evaluación de cuantizaciones extremas: IQ3_XXS combinado con secciones Q8_0 y Q6_K permite estudiar el compromiso entre tamaño (41,75 GiB) y calidad en tareas de generación y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo documenta un check de diferencia de pesos tras la fusión del LoRA (no es un benchmark de calidad):

| Check | Resultado |
|---|---:|
| Tensores objetivo modificados | 78 (capas 8–33) |
| Tensores no objetivo modificados | 0 / 833 |
| Cambio relativo de Frobenius global (objetivos) | 3,21 % |
| Cambio relativo máximo por tensor | 3,56 % (`blk.10.ffn_down_exps.weight`) |
| Delta real frente a la matemática esperada del LoRA | 0,0207 % |
| Delta absoluto máximo | 0,0861 |
| Cambio de referencia estimado a 1,5x | 4,82 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 41,75 GiB; con cuantización IQ3_XXS y secciones Q8_0/Q6_K, se necesita aproximadamente 42–46 GiB de VRAM para cargarlo completo, o menos si se descargan secciones a RAM/CPU.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 48 GB, o configuraciones multi-GPU (dos RTX 4090 de 24 GB).
- Cabe en consumer GPU: no en una sola GPU de 24 GB; sí en dos RTX 4090 o en una RTX 3090/4090 combinada con RAM del sistema (el hilo de Reddit menciona un caso con RTX 3060 12 GB + 48 GB de RAM para una variante Qwen4:35B A3B UD-IQ4_XS, no directamente comparable a este pack).
- Opciones de despliegue: motor Basalt (formato nativo, con `--drafter mtp` para decodificación especulativa). No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt (este) | 35B totales, ~3B activos | no disponible | Apache-2.0 | Basalt (41,75 GiB) | Abliterado, parche tailandés, visión y MTP embebidos |
| hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt (rev 2) | 35B totales, ~3B activos | no disponible | Apache-2.0 | Basalt (37,47 GiB) | Misma base sin abliteración; 4,28 GiB más pequeño |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B totales, ~3B activos | no disponible | Apache-2.0 | GGUF | Base GGUF con parche Wisp tailandés, sin abliteración ni empaquetado Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | no disponible | Apache-2.0 | GGUF | Cuantización GSQ-RCO sin parche tailandés |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache-2.0 | safetensors (checkpoint oficial) | Modelo original sin cuantizar ni modificar |

## Limitaciones y advertencias

- La abliteración reduce el comportamiento de rechazo; el autor advierte explícitamente de que el modelo puede generar contenido que el modelo base rechazaría. Debe evaluarse para el uso previsto.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad tras la cuantización IQ3_XXS ni tras la abliteración; la cuantización agresiva a 3 bits puede degradar la precisión en tareas de razonamiento y matemáticas.
- El check de diferencia de pesos del autor es una comprobación de espacio de pesos, no una evaluación de seguimiento de instrucciones ni de divergencia KL.
- Cobertura lingüística limitada a tailandés, inglés y chino; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no confirmada para este pack; el hilo de Reddit menciona 1M para otra variante, pero no hay confirmación para este archivo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo derivado de una abliteración puede requerir revisión legal según el caso de uso.
- El formato Basalt es específico del motor homónimo; no hay indicación de compatibilidad con llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El pack no incluye el drafter `dflash2`; la decodificación especulativa depende del drafter MTP embebido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-Basalt
- Modelo base GGUF: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Pack Basalt rev 2 (base de la fusión): https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ3_XXS-Basalt
- Adaptador LoRA de abliteración: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Hilo de Reddit (referencia a variante Qwen4:35B A3B): https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b/biweekly_megathread_project_showcase/
