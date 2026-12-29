# nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF es una cuantizacion GGUF de 13,01 GiB (FITQ2 a 4,01 bits por peso) del modelo de lenguaje `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario nbKPS. Se trata de un refinamiento "no ablatado" del modelo base en el que 623 de los 627 tensores son byte a byte identicos al original; solo se actualizan las cuatro matrices de salida de atencion superiores (`blk.48` a `blk.51`) y se anade un sidecar opcional de bucle (loop) de 104,4 MiB con una compuerta de rango 64 que reejecuta las capas 24 a 27.

El modelo esta orientado a generacion de texto en ingles para tareas de programacion, reparacion de software, uso de herramientas en varios pasos, matematicas, ciencia y razonamiento de contexto largo sobre hardware local. La ventana de contexto nativa es de 1.048.576 tokens (1M) mediante atencion hibrida de ventana deslizante (`SWA-2048`) y atencion global NoPE en 52 capas con GQA 32Q:2KV (ratio 16:1).

Su relevancia practica radica en la combinacion de un modelo de aproximadamente 27,85B parametros comprimido a 13,01 GiB con un sidecar de refinamiento que reduce el consumo de tokens en tareas de razonamiento (hasta 27.914 tokens menos en la suite interna del autor). La contrapartida principal es que los tensores FITQ2 trellis y el sidecar de bucle requieren el runtime propio `Annul` (`annul_muse_serve`); las compilaciones estandar de `llama.cpp` no los leen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de ventana deslizante (`SWA-2048`) y atencion global NoPE, 52 capas, GQA 32Q:2KV (16:1), mas sidecar opcional de bucle (loop-transformer) |
| Parametros totales | No disponible como cifra agregada del GGUF; el modelo de lenguaje declara 27,85B pesos (627 tensores) y los metadatos del Hub informan 14.345.755.008 parametros de pesos completos |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; KV cache TurboQuant de 4 bits (`--kv-quant tq4`) y promocion selectiva (`--kv-blendq swa-f16,full-k=tq8`) en Annul |
| Tipos de cuantizacion | FITQ2 (`FTQ2`) trellis a 4,01 bpw: 208 matrices trellis de 3,5 bits y 52 de 2 bits (codebook k=256), proyecciones K/V y salidas de atencion en `Q8_0`, embeddings y head en `Q6_K`, normas en `F32`; sidecar en fichero separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (payloads trellis FITQ2 propietarios) mas GGUF de sidecar de bucle |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atencion hibrida: ventana deslizante de 2048 tokens combinada con atencion global NoPE y agrupacion de consultas 32Q:2KV. El modelo multimodal original incluye un codificador de percepcion/vision de aproximadamente 1,8B parametros que esta cuantizacion omite por completo, por lo que el resultado es estrictamente de texto.

El refinamiento se realizo en dos piezas. Primero, las cuatro matrices `attn_output.weight` de las capas 48 a 51 (4096 x 6656 cada una, 109.051.904 parametros en total, mantenidas en `Q8_0`) se actualizaron mediante entrenamiento de turnos completos anclado por KL sobre turnos verificados del propio modelo, con KL de held-out de 0,000726 y sin usar PyTorch; ninguna pregunta de evaluacion aparecio en el entrenamiento. Segundo, el sidecar opcional de 27.369.472 parametros (52 tensores) reejecuta las capas 24 a 27 con una compuerta aprendida de rango 64 y salida temprana adaptativa (`--loop-passes 4 --loop-min-passes 2 --loop-exit-eps 0.05`), de modo que los tokens dificiles reciben hasta cuatro pasadas y los rutinarios salen a las dos. El autor declara que la identidad de stock y las negativas de seguridad se conservan (5/5 negativas ante dano real y 3/3 cumplimientos benignos verificados en los ficheros distribuidos).

## Capacidades

- Generacion de texto conversacional y razonamiento de varios pasos en ingles.
- Programacion y reparacion de software (la model card cita codigo, SWE y tool use como dominios objetivo).
- Matematicas y ciencia.
- Razonamiento de contexto largo: ventana de 1M tokens con atencion global NoPE y KV cache cuantizado en 4 bits.
- Uso de herramientas en varios pasos (tool calling), segun la evaluacion interna de 133 preguntas de categoria agentica.
- Modo de refinamiento opcional mediante el sidecar de bucle con salida temprana adaptativa, activable o desactivable en el arranque del servidor.
- No dispone de vision: el codificador de percepcion/vision del modelo base se omite.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Reparacion de software local: el modelo esta ajustado para tareas SWE y puede recibir repositorios completos en su ventana de 1M tokens para localizar y proponer parches, ejecutandose sobre GPU de consumo al ocupar 13,01 GiB.
- Asistente de programacion con tool calling: soporta flujos de varios pasos (lectura de ficheros, ejecucion de comandos, edicion) y puede integrado como backend de agentes en pipelines de CI/CD aprovechando la categorias agentica de su evaluacion interna.
- Razonamiento matematico y cientifico de contexto largo: util para resolver problemas donde se inyecta un corpus tecnico extenso (documentacion, papers, especificaciones) sin truncar.
- Atencion al cliente o documental en ingles: conversaciones multi-turno con historial muy largo gracias a los 1.048.576 tokens de contexto.
- Servicio local en hardware heterogeneo: el runtime `Annul` es C++20 y cubre AMD, NVIDIA, Intel y Apple Silicon, lo que permite desplegar como API compatible con endpoints de servidores de inferencia en equipos sin GPU de datacenter.
- Evaluacion rapida y prototipado de modelos: al ser un GGUF de 13 GiB, se puede intercambiar entre el modelo base solo y el modelo con sidecar de bucle para comparar calidad y longitud de razonamiento.

## Benchmarks y rendimiento

Datos publicados por el autor. La primera tabla corresponde a evaluacion en precision completa (BF16/MXFP4) antes de cuantizar, sobre una suite interna de 904 preguntas (171 matematicas, 150 razonamiento, 150 ciencia, 150 codigo, 150 reparacion de software, 133 uso de herramientas; temperatura 1,0, top_p 0,95, top_k 64) y sobre GPQA Diamond sin limite de tokens:

| Configuracion (pre-cuantizacion) | Suite interna 904 preguntas | Tokens vs stock base | GPQA Diamond (sin limite) |
|---|---|---|---|
| L48-51 refinado + loop (capas 24-27, 2-4 pasadas adaptativas, media 3,24) | 903 / 904 (99,9 %) | -27.914 tokens (653.316 -> 625.402) | No disponible en la informacion proporcionada |
| Solo sidecar de loop sobre stock base | 902 / 904 (99,8 %) | -20.414 tokens | 175 / 191 (91,62 %) vs 174 / 191 (91,10 %) del stock base |

Fidelidad de cuantizacion (FITQ2 v2 4,01 bpw frente a BF16, 16 prompts de tool use con 5.074 tokens):

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,01837 |
| Mismo token top-1 | 95,09 % |
| Delta de perplejidad | +0,91 % |
| Deriva de logits | 0,0165 |

Existen resultados de verificacion en vivo sobre los ficheros distribuidos servidos con `annul_muse_serve`, pero en la informacion proporcionada esa seccion aparece truncada, por lo que las cifras concretas no estan disponibles.

## Requisitos de hardware

- VRAM estimada: unos 13,01 GiB para los pesos del GGUF; a ello se suma la KV cache cuantizada (tq4/tq8) y, opcionalmente, 104,4 MiB / 109,5 MB del sidecar de bucle. Con contexto de 1M tokens la KV cache dominara el consumo, aunque no se publica una cifra exacta en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo, RTX 4090 o RTX 4080 de 16 GB) si se deja margen para la KV cache en configuraciones de contexto moderado. En tarjetas de 12 GB no entra.
- GPU recomendadas: cualquier GPU AMD, NVIDIA, Intel o Apple Silicon soportada por `Annul` (runtime C++20 nativo); el autor no publica una lista cerrada de GPU certificadas.
- Opciones de despliegue: exclusivamente `Annul` (`annul_muse_serve`) para leer los tensores FITQ2 trellis y el sidecar de bucle. Las compilaciones estandar de `llama.cpp`, Ollama, vLLM y TGI no se documentan como compatibles con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna del propio autor, la cuantizacion FITQ2 a 4,01 bpw reduce la KLD frente a BF16 un 48,6 % respecto a su version anterior de 3,03 bpw, y el sidecar de bucle mejora GPQA Diamond de 91,10 % a 91,62 % sobre el stock base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Loomed-FITQ2 (este) | 27,85B en el LM (13,01 GiB cuantizado) | 1M | Apache 2.0 | GGUF en Hugging Face, runtime Annul |
| Muse-Glimmer-1.5-30B (stock base) | 27,85B + ~1,8B de vision | 1M | No disponible en la informacion | Hugging Face |
| Muse-Glimmer-1.5-30B-FITQ2-GGUF (stock cuantizado del mismo autor) | 27,85B | 1M | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles; no hay validacion de calidad en castellano ni en otros idiomas.
- Modalidad: es solo texto; el codificador de vision del modelo base queda fuera.
- Runtime propietario en la practica: los formatos FITQ2 trellis y del sidecar no los leen `llama.cpp` ni otros servidores estandar, lo que limita la portabilidad del despliegue.
- Alucinacion: no se publican tasas de alucinacion; los benchmarks son una suite interna del autor de 904 preguntas y GPQA Diamond, no evaluaciones independientes.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de seguridad: el autor declara 5/5 negativas ante peticiones de dano real y 3/3 cumplimientos benignos, pero se trata de una verificacion manual limitada y no de una evaluacion de seguridad exhaustiva.
- Licencia: Apache 2.0 (uso comercial permitido), pero las herramientas de entrenamiento y el runtime `kith-incubator` y `Annul` tienen sus propias condiciones.
- Produccion: al no haber cifras de throughput, latencia ni pruebas de carga publicadas, se recomienda validar el rendimiento y la estabilidad del runtime `Annul` antes de un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF stock de referencia: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Runtime de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Kit de entrenamiento y cuantizacion kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
