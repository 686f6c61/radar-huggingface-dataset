# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-EXL3-4.08bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-EXL3-4.08bpw es una cuantizacion EXL3 de 4,08 bits por peso (receta `all_4_6`, codebook `mul1`) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez parte de ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen4-35B-A3B orientado a trazas de razonamiento concisas. Lo publica el usuario hdbenni y esta empaquetado especificamente para el motor de inferencia Nefon (`nefon-serve`) sobre GPU de 24 GB (RTX 3090, 4090, 5090 y AMD RX 7900 XTX).

El modelo es un transformer MoE con 35 000 millones de parametros totales y 3000 millones activos por token, con torre de vision en BF16 y decodificacion especulativa MTP nativa. Su interes practico reside en la combinacion de cuantizacion agresiva (4,0 bpw en expertos enrutados, 6,0 bpw en atencion y cabezales) con kernels de prefill/verify especializados, lo que permite servir un MoE de 35B en una unica GPU consumer con hasta 360 192 tokens de contexto exacto y velocidades de decodificacion por encima de 200 tok/s con MTP activado.

La variante "Uncensored-Heretic" implica que el modelo base ha sido sometido a un proceso de abliteracion que reduce significativamente los rechazos de seguridad, por lo que puede generar contenido sin filtrar, inexacto u ofensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (atención QSA y atención lineal GDN, expertos compartidos, torre de visión, cabezal MTP) |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3000 millones, A3B) |
| Longitud de contexto | Hasta 360 192 tokens verificados con KV cache `kvarn-k4v2` y arena de 20 200 MiB; 284K validados con needle-in-a-haystack 3/3 |
| Tipos de cuantizacion | EXL3 4,08 bpw (receta `all_4_6`: 4,0 bpw en expertos MoE enrutados, 6,0 bpw en atencion/lineal/compartidos/lm_head, BF16 en torre de vision y embed_tokens, EXL3 4-bit en tabla PLE n-gram); compatible con tablas PLE Q8_0 externas |
| Idiomas soportados | Ingles (en), japones (ja), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), safetensors; incluye `ngram_embedding.safetensors` de 9,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos enrutados por capa, combinado con atencion QSA, atencion lineal GDN y expertos compartidos. Incluye una torre de vision en BF16 para entrada imagen-texto, un cabezal MTP (multi-token prediction) que actua como drafter especulativo nativo, y una tabla PLE de n-gramas de 128 shards bit-compatible con el Qwen4-35B-A3B original (coseno 0,999986 frente al GGUF Q8_0 de PLE).

El ajuste fino Swift (ukisai/Swift-Qwen4-35B-A3B) optimiza el modelo para trazas de razonamiento mas cortas y eficientes sin perder precision en codigo y razonamiento; sobre esa base, OS-Software aplica la modificacion "Heretic/Uncensored" que reduce los rechazos de seguridad. La cuantizacion se realiza directamente desde BF16 con ExLlamaV3 1.7.4 y la receta `all_4_6` de Nefon: objetivo medio de 4,08 bpw, codebook `mul1`, `out_scales: auto`, calibracion de 250 muestras por 2048 tokens. Los expertos enrutados quedan a 4,0 bpw para activar los kernels 4-bit de MoE, mientras atencion, atencion lineal, expertos compartidos y `lm_head` se mantienen a 6,0 bpw (SQNR por capa medido entre 43,0 y 72,6 dB). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" acotado por presupuesto (`--think-budget-from-effort`).
- Generacion de codigo y resolucion de tareas de programacion (5/5 en el conjunto de 5 tareas de razonamiento/codigo del autor).
- Matematicas y resolucion de problemas cuantitativos.
- Capacidad multimodal imagen-texto mediante torre de vision BF16 (verificado PASS).
- Soporte de tool calling / function calling (rendimiento medido de hasta 393 tok/s en llamadas a herramientas).
- Compatibilidad con LoRA de uso de herramientas (el autor reporta mejoras con un LoRA "Pi tool-use").
- Contexto largo con recuperacion fiable de informacion (3/3 en needle-in-a-haystack a 284K, head/mid/tail).
- Decodificacion especulativa MTP nativa (`--mtp --draft-k 3`).
- Multilingue limitado a ingles, japones y aleman segun la model card.
- Modelo abliterado: rechazos de seguridad muy reducidos.

## Casos de uso

- Asistente de codigo en local sobre GPU de 24 GB: el modelo cabe en RTX 3090/4090/5090 o RX 7900 XTX con 17,74 GiB de pesos y ofrece 230 tok/s con MTP, adecuado para autocompletado, refactorizacion y generacion de tests en un flujo de desarrollo sin depender de la nube.
- Analisis de documentos largos (hasta 284K tokens verificados): permite resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo completas con prefill de ~5 000 tok/s y recuperacion fiable en head/mid/tail.
- Agente con tool calling y razonamiento multi-paso: el soporte de function calling a ~393 tok/s y la compatibilidad con LoRA de uso de herramientas lo hacen apto para pipelines agenticos locales que invocan APIs, shell o bases de datos.
- Inferencia multimodal: la torre de vision BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en entornos sin conexion.
- Servicio de chat multi-turno con baja latencia: la combinacion de trazas de razonamiento cortas (Swift) y decodificacion especulativa reduce el tiempo total de pared a 7–8,6 s en tareas de razonamiento, util para atencion al cliente o asistentes internos.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterado, sirve para estudiar comportamiento sin filtros, sesgos y riesgos de generacion dañina en entornos controlados.
- Prototipado de investigacion en cuantizacion y motores de inferencia: la receta `all_4_6` y la compatibilidad bit a bit de la tabla PLE con Qwen4-35B-A3B lo convierten en banco de pruebas para comparar EXL3, GGUF y kernels MoE 4-bit.

## Benchmarks y rendimiento

Datos publicados por el autor en una RX 7900 XTX de 24 GB con `nefon-serve`, `kvarn-k4v2`, `--mtp --draft-k 3` y `effort=medium`:

| Modelo | Tareas razonamiento/codigo | Tokens salida medios | Chars de thinking medios | Decode medio | Tiempo total |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic EXL3 4.0bpw | 5/5 | 485,2 | 762,6 | 189,5 tok/s | 12,80 s |
| Swift-Heretic EXL3 4.08bpw (base) | 5/5 | 395,0 (-19%) | 519,2 (-32%) | 229,1 tok/s (+21%) | 8,62 s (1,48x) |
| Swift-Heretic EXL3 4.08bpw + LoRA Pi tool-use | 5/5 | 336,6 (-31%) | 450,6 (-41%) | 230,7 tok/s (+22%) | 7,29 s (1,76x) |

Mediciones adicionales verificadas (RX 7900 XTX 24 GB, ROCm/HIP):

| Metrica | Valor |
|---|---|
| Huella de VRAM (pesos + MTP) | 17,74 GiB |
| Contexto exacto maximo | 360 192 tokens |
| Decode smoke (code / math / tool call) | 359,7 / 347,8 / 393,0 tok/s |
| Prefill a 5K / 240K / 284K | 5 503 / 5 090 / 4 962 tok/s |
| Needle-in-a-haystack 284K (3 agujas) | 3/3 PASS en frio (257,3 tok/s decode) y 3/3 en caliente (0,49 s total) |
| Vision multimodal | PASS, 190–198 tok/s |
| Compatibilidad PLE Q8_0 | cos = 0,999986 frente al GGUF Q8_0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,74 GiB para pesos (incluido MTP); el autor usa `--vram-arena-mib 20200` para KV cache `kvarn-k4v2` sin spill, lo que deja margen en GPUs de 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y AMD RX 7900 XTX (todas 24 GB); en GPUs de 48 GB o superiores (A6000, A100 40/80 GB, H100) se podria ampliar contexto o usar mayor precision de KV cache.
- Cabe en GPU consumer: si, en las cuatro GPU de 24 GB citadas por el autor.
- Opciones de despliegue: Nefon (`nefon-serve`) es el motor de referencia; al ser formato EXL3, requiere ExLlamaV3 (no es directamente compatible con llama.cpp, Ollama ni vLLM en su forma actual). El modelo base BF16 podria servirse con vLLM o TGI, pero esta cuantizacion concreta esta pensada para ExLlamaV3/Nefon.
- Latencia y throughput estimados: 229–231 tok/s de decode medio con MTP en RX 7900 XTX; picos de 359–393 tok/s; prefill de ~5 000 tok/s incluso a 284K de contexto; tiempo total de 7,29–8,62 s en el conjunto de 5 tareas de razonamiento/codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-EXL3-4.08bpw | 35B totales / 3B activos | Hasta 360 192 tokens (verificado) | 229 tok/s decode medio, 5/5 en tareas autor | Apache 2.0 | Hugging Face (EXL3) |
| Qwen4-35B-A3B-Heretic EXL3 4.0bpw | 35B / 3B activos | No disponible | 189,5 tok/s decode medio, 5/5 en tareas autor | No disponible en la informacion | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B / 3B activos | No disponible | No disponible (referencia BF16) | Apache 2.0 segun model card del derivado | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque la informacion disponible no incluye datos de modelos de otros proveedores; no se dispone de cifras de MMLU, HumanEval ni GSM8K para comparar de forma homogenea.

## Limitaciones y advertencias

- Modelo abliterado ("Uncensored-Heretic"): los rechazos de seguridad estan sustancialmente reducidos y puede generar contenido sin filtrar, inexacto u ofensivo. Uso bajo responsabilidad del operador.
- Riesgo de alucinacion: como todo modelo de lenguaje, especialmente en modo sin filtros y con contexto muy largo; no se han publicado evaluaciones de fidelidad factual.
- Idiomas: solo se declaran ingles, japones y aleman; el rendimiento en castellano no esta documentado y no debe asumirse.
- Contexto: los 360 192 tokens se han verificado con una configuracion concreta (`kvarn-k4v2`, arena de 20 200 MiB, `--vram-arena-mib`); con otras configuraciones de KV cache el maximo sera menor.
- Licencia: Apache 2.0 en el derivado, pero el modelo base Heretic y el ajuste Swift tienen sus propios NOTICE y condiciones; conviene revisar `NOTICE.txt` antes de uso comercial.
- Compatibilidad de motores: el formato EXL3 limita el despliegue a ExLlamaV3 y Nefon; no es un GGUF ni un safetensors estandar servible con vLLM, TGI, llama.cpp u Ollama en esta forma.
- Dependencia de kernels especificos: las cifras de rendimiento publicadas (kernels MoE 4-bit, MTP, PLE n-gram) corresponden a Nefon; otros motores EXL3 pueden ofrecer prestaciones distintas.
- Cuantizacion a 4,08 bpw: aunque el autor reporta SQNR de 43,0–72,6 dB por capa, existe perdida de precision frente al BF16 original, mas acusada en tareas sensibles a matices.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-EXL3-4.08bpw
- Modelo base Heretic BF16: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Ajuste fino Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor de inferencia Nefon: https://github.com/catonooka/nefon
- Cuantizacion ExLlamaV3: https://github.com/turboderp/exllamav3
