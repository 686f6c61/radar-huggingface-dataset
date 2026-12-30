# arbicity/Qwen3.8-27B-ARBI-4.05bpw

## Resumen

Qwen3.8-27B-ARBI-4.05bpw es una version cuantizada del modelo Qwen3.8-27B, desarrollada por el usuario arbicity y publicada en Hugging Face el 27 de diciembre de 2026. Se trata de una cuantizacion trellis 2D de alta fidelidad con un presupuesto efectivo de 4,0531 bits por peso (bpw), orientada a reducir el peso en GPU a unos 13,4 GiB sin degradar de forma apreciable la calidad respecto al modelo original en BF16.

El modelo resuelve un problema concreto de despliegue: ejecutar un modelo de 27.000 millones de parametros sobre GPUs de consumo de 24 GB (RTX 4090, A5000) con margen suficiente para una cache KV calibrada de contexto largo. Para ello combina un codebook de 20 bits con busqueda de Viterbi, rotacion Walsh-Hadamard de bloque 128 y asignacion de tasas por capa guiada por curvatura de Hessian.

Su relevancia actual reside en la eficiencia de la compresion: el autor reporta una divergencia KL de 0,02756 frente al profesor BF16, un 16,4 % inferior a EXL3 4,00 bpw en evaluacion de vocabulario completo, junto con archivos de calibracion de KV incluidos en el propio repositorio que simplifican el despliegue con arbi-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con cuantizacion trellis 2D (L=16) y capas recurrentes GDN |
| Parametros totales | 14.978.187.501 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (etiqueta long-context; el contexto se dimensiona dinamicamente desde la VRAM con arbi-serve) |
| Tipos de cuantizacion | Trellis a 4,0531 bpw efectivos (grupos a 3,5 / 4,0 / 4,5 bpw), LM head a 4,5 bpw, embeddings INT8 con escala por grupo, capas GDN in_proj_a/in_proj_b en precision densa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria arbi-serve) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion posterior al entrenamiento (PTQ) del Qwen3.8-27B original, no un modelo entrenado desde cero. La cuantizacion emplea un esquema trellis 2D con L=16, codebook `w20lloyd-tb` de 20 bits con entrenamiento Lloyd y ventana tail-biting, rotacion Walsh-Hadamard de bloque 128 y asignacion de tasas por capa basada en curvatura de Hessian. Las tasas se reparten entre 257 grupos: 20 a 3,5 bpw (R7), 157 a 4,0 bpw (R8) y 80 a 4,5 bpw (R9), con el LM head a 4,5 bpw y los embeddings en INT8 con escala por grupo. Las proyecciones recurrentes GDN `in_proj_a` e `in_proj_b` se mantienen densas para proteger la precision del tramo recurrente.

El proceso de calibracion es autocontenido en el repositorio: incluye `kv_calibration.json` (tablas `tkv` calibradas para la cache KV) y, de forma opcional, `act_sparsity_calibration.json`. La busqueda Viterbi de 20 bits se ejecuta de forma exacta en CUDA y la salida de prefill usa una sola MMA a INT8. No se detallan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y respuestas conversacionales en el estilo del modelo base Qwen3.8.
- Soporte de contexto largo y etiqueta `long-context`, con cache KV calibrada (`tkv`) para mitigar la perdida de calidad al ampliar la ventana.
- Compatibilidad con los endpoints OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) que expone arbi-serve.
- Inferencia de pesos en 4,05 bpw con salida de prefill INT8, orientada a throughput en GPU de consumo.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles explicitamente en la informacion proporcionada; dependen de las del modelo base Qwen3.8-27B.

## Casos de uso

- Despliegue local de un 27B en una RTX 4090 o A5000: los unos 13,4 GiB de pesos dejan mas de 10 GiB para la cache KV calibrada, permitiendo conversaciones de contexto largo en hardware de consumo sin recurrir a servidores.
- Atencion al cliente automatizada: el modelo expone endpoints compatibles con OpenAI y Anthropic desde arbi-serve, de modo que se puede sustituir una API externa manteniendo conversaciones multi-turno con contexto gestionado dinamicamente segun la VRAM.
- Asistente de programacion autoalojado: con soporte de `text-generation` y endpoints estandar, puede integrarse en editores o pipelines internos que requieran privacidad de datos sin costes de API.
- Servicios de inferencia multi-cliente: arbi-serve dimensiona contexto y concurrencia a partir de la VRAM disponible, lo que permite servir varios usuarios con un unico modelo en una GPU de 24 GB.
- Investigacion en cuantizacion: el repositorio incluye `rates.json` y los JSON de calibracion, por lo que sirve como referencia reproducible para estudiar asignacion de tasas guiada por Hessian y comparar divergencia KL frente a EXL3.
- Evaluacion comparativa de fidelidad: util para validar si una cuantizacion de ~4 bpw mantiene calidad en cargas criticas midiendo la divergencia KL frente a la version BF16 con el mismo evaluador congelado.
- Prototipado rapido de agentes conversacionales: la ejecucion con `uvx arbi-serve` o en Docker sin configuracion adicional reduce el tiempo de puesta en marcha de entornos de prueba.

## Benchmarks y rendimiento

| Modelo | Precision efectiva | KL de vocabulario completo (held-out) | Relativo vs EXL3 4.00 |
|---|---:|---:|---:|
| arbi 4,05 bpw (`w20lloyd-tb`, este repo) | 4,05 bpw | 0,02756 | −16,4 % |
| EXL3 4,00 bpw (`SCP_4.00`, arbi-serve) | 4,00 bpw | 0,03289 | −0,2 % |
| EXL3 4,00 bpw (`SCP_4.00`, exllamav3 1.7.4 nativo) | 4,00 bpw | 0,03297 | base |

Evaluacion realizada sobre 1.101 secuencias y 558.201 posiciones de token con un evaluador congelado. El intervalo de confianza pareado al 95 % frente a EXL3 4,00 nativo es de −16,27 % [−20,57 %, −11,90 %] en global, y de −4,90 % [−10,69 %, +1,28 %] excluyendo las filas de chat.

No hay en la informacion disponile resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Huella de peso en GPU: aproximadamente 13,4 GiB, desglosados en 11.738 MiB de capas transformer, 683 MiB de LM head a 4,5 bpw y 1.288 MiB de embeddings en 8 bits.
- GPUs recomendadas: RTX 4090 o A5000 de 24 GB, donde quedan mas de 10 GiB libres para la cache KV calibrada; GPUs de mayor VRAM (A100, H100) permiten contextos y concurrencia mayores.
- Cabe en GPU de consumo: si, en cualquier GPU con 24 GB o mas que soporte las operaciones CUDA trellis de arbi-serve.
- Opciones de despliegue: arbi-serve (CLI via `uvx`, imagen Docker `registry.arbicity.com/arbi-serve` o servidor local con endpoints OpenAI y Anthropic). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio solo indica que el prefill emplea INT8 con una unica MMA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-ARBI-4.05bpw | 14.978.187.501 | Contexto no disponible (etiqueta long-context) | Trellis 4,05 bpw | KL 0,02756 frente a BF16 | Apache 2.0 |
| Qwen3.8-27B (profesor BF16) | 27B segun el nombre del modelo base | No disponible | BF16 | Referencia de fidelidad | No disponible en la fuente |
| EXL3 4,00 bpw (`SCP_4.00`) | Modelo base equivalente | No disponible | 4,00 bpw | KL 0,03289 en arbi-serve, 0,03297 en exllamav3 nativo | Apache 2.0 |

En esencia, la comparativa relevante es con la versi�on BF16 del modelo original (mas pesada, sin cuantizar) y con la cuantizacion EXL3 de 4,00 bpw del mismo modelo base, que el autor usa como referencia de fidelidad.

## Limitaciones y advertencias

- La cuantizacion trellis de 4,05 bpw introduce perdida de fidelidad frente al profesor BF16 (KL 0,02756 en evaluacion held-out); esa divergencia es acumulativa en generaciones largas y debe medirse en el caso de uso concreto.
- Los datos de evaluacion son del propio autor y cubren solo divergencia KL de vocabulario completo; no hay resultados independientes en MMLU, HumanEval o GSM8K que confirmen el comportamiento en tareas concretas.
- Riesgo de alucinacion propio de los modelos de lenguaje generativos; no se detallan mecanismos especificos de mitigacion ni datos de seguridad.
- No se informa de los idiomas soportados; la documentacion del modelo base Qwen3.8-27B no se detalla en la fuente y no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero depende de que el modelo base Qwen3.8-27B conserve la misma licencia y condiciones; conviene verificarlo antes de produccion.
- El despliegue depende de la libreria arbi-serve (formato `arbi-serve`), lo que limita la portabilidad frente a runtimes como llama.cpp o vLLM.
- El repositorio tiene 49 descargas y 0 likes en el momento de la consulta, con fecha de creacion del 27 de diciembre de 2026; su madurez y soporte son limitados.
- La cache KV calibrada (`tkv`) depende de los JSON incluidos; usarla con otras configuraciones o longitudes fuera de la calibracion puede degradar la calidad del contexto largo.

## Enlaces

- [Hugging Face: arbicity/Qwen3.8-27B-ARBI-4.05bpw](https://huggingface.co/arbicity/Qwen3.8-27B-ARBI-4.05bpw)
- [Repositorio arbi-serve](https://github.com/arbicity/arbi-serve)
- [Imagen Docker: registry.arbicity.com/arbi-serve](https://registry.arbicity.com/arbi-serve)
