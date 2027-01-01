# EngineeringWithJay/Agent-Venus-35BA3B-Feather-3.1bpw-GGUF

## Resumen

Agent-Venus-35BA3B-Feather-3.1bpw-GGUF es una cuantizacion GGUF de precision mixta y "near-1-bit" del modelo inclusionAI/Agent-Venus-35BA3B, una variante de la familia Qwen4 de tipo MoE (`qwen4exp`). El modelo base integra 41 bloques (incluido el bloque MTP), 256 expertos enrutados con top-8, embeddings de 2048 dimensiones, 16 cabezas de consulta y 2 cabezas KV con head_dim 128, ademas de una tabla n-gram PLE de 20,5B parametros (`per_layer_token_embd.weight`). El cuerpo transformer suma 35,9B parametros.

La publicacion es relevante porque demuestra que es posible comprimir un MoE de ~35B a 3,13 bits por peso (fichero unico de 22.030.113.664 bytes, 20,52 GiB) con una perdida de perplejidad contenida: PPL 11,7216 frente a 9,6361 del donor Q8_0 en wikitext-2 (factor 1,216x). El autor combina una asignacion de tipos por tensor guiada por imatrix (RCO-alloc v2) con una segunda fase propia de refinado por descenso de codigo con matriz Hessiana (Venus-Refine), lo que reduce la perplejidad de 11,9578 a 11,7216 sin cambiar el tamano ni los tipos.

El resultado se compara favorablemente con IQ1_M de bartowski (21,80 GB) y queda por detras de IQ2_XS (23,59 GB) y Q2_K (26,32 GB), lo que sitúa a esta cuantizacion en el punto de la frontera tamano-calidad alrededor de 3,1 bpw. La licencia es Apache-2.0 y el unico requisito destacable es usar una build de llama.cpp con soporte para `qwen4exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4exp` (Qwen4), 41 bloques incluido MTP, 256 expertos enrutados top-8, head_dim 128, 16 cabezas Q / 2 KV, tabla n-gram PLE de 20,5B parametros |
| Parametros totales | Cuerpo transformer de 35,9B + tabla PLE de 20,5B (total del nombrado: ~56,4B; el recuento del repo figura como no verificado) |
| Parametros activos | No disponible (top-8 sobre 256 expertos; el modelo base no detalla el numero activo) |
| Longitud de contexto | No disponible en la model card (los experimentos de calibracion usan 2048 y 4096 tokens) |
| Tipos de cuantizacion | GGUF de precision mixta: IQ2_XXS, IQ1_M, IQ4_NL, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ3_XXS, IQ2_XS, F32, BF16 y F16 (912 tensores en total); media 3,1261 bpw de fichero completo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 22.030.113.664 bytes; sha256 `14b93cbecf1ded5407028760d0c8c09324a4682c85a2aba4e180afb52df83012`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia Qwen4 (`qwen4exp`) con 41 bloques, uno de ellos MTP, 256 expertos enrutados con activacion top-8, embeddings de 2048 y atencion con 16 cabezas de consulta y 2 cabezas KV de dimension 128. Ademas del cuerpo, incorpora una tabla n-gram PLE (`per_layer_token_embd.weight`) de 20,48B elementos que en el archivo final ocupa 11.520.258.048 bytes en formato IQ4_NL. No se describen en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset ni si hubo RLHF o DPO).

La cuantizacion se construyo en dos fases con codigo propio del autor (`work/refine/`):

1. Asignacion de tipos (RCO-alloc v2): se aplico un fichero de tipos por tensor (`L2/l2types.txt`) con `llama-quantize --imatrix work/imatrix.dat --allow-requantize`. Los 117 tensores `ffn_*_exps` se ordenaron por error ponderado por imatrix; los 47 peores pasaron a IQ2_XXS y los 70 restantes a IQ1_M. La tabla PLE bajo de Q8_0 a IQ4_NL, liberando 10.240.229.376 bytes. Los otros 793 tensores conservaron el tipo del donor. El censo final de los 912 tensores es: IQ2_XXS 47, IQ1_M 72, IQ4_NL 1, Q8_0 134, Q6_K 85, Q5_K 131, Q4_K 24, IQ4_XS 52, IQ3_XXS 7, IQ2_XS 1, F32 335, BF16 22 y F16 1.
2. Venus-Refine (descenso de codigo con Hessiana): se capturaron activaciones del donor Q8_0 con un parche de `llama-imatrix --sample-dump` (32 chunks por 4096 de contexto, 4096 filas por tensor, 400 ficheros). Para cada uno de los 119 tensores de expertos cuantizados se calculo `H = X`ᵀ`X/N + 1.0 x mean(diag(H)) x I` y se ejecutaron 10 barridos de descenso monotono sobre los codigos cuantizados (enumeracion de codigos para IQ1_M; busqueda exacta de 256 rejillas mas 128 signos por bloque para IQ2_XXS) combinados con cambios de escala/delta de 3 bits. Se ofrecieron 3.521.632.621 movimientos y se modificaron 2.011.763.344 bytes (26,9% de los 7.480.541.184 bytes de esos tensores), reduciendo el error ponderado de 1.915.383,7 a 1.311.178,6 (-31,54%; rango por tensor de -10,04% a -45,09%) en 4.700 segundos sobre una RTX PRO 5000 de 72 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas de agente, al derivar de un modelo denominado Agent-Venus y estar orientado a uso conversacional.
- Posible soporte de tool calling y de agentes multi-paso: no confirmado en la model card, por lo que debe verificarse antes de llevarlo a produccion.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades de vision o audio: no disponibles; los tags solo indican `text-generation`.
- Ejecucion mediante llama.cpp con soporte `qwen4exp`, incluyendo opciones especificas como `--ple`, `--load-mode mmap`, `--lazy-mode on` y descarga de la tabla PLE a CPU con `-ot per_layer_token_embd=CPU`.

## Casos de uso

- Inferencia local en una sola GPU de 24-32 GB: el fichero ocupa 20,52 GiB, de modo que cabe holgadamente en una RTX 4090 o en una GPU profesional de 32 GB, permitiendo servir un MoE de 35,9B en hardware de consumo alto.
- Despliegue en estaciones de trabajo con mucha memoria pero poca VRAM: la combinacion de `--lazy-mode on` y `-ot per_layer_token_embd=CPU` permite dejar la tabla PLE de 20,5B en RAM del sistema y reservar la VRAM para los expertos activos.
- Experimentacion academica sobre cuantizacion extrema: el repositorio incluye `L2/refine_summary.json`, `refine.log`, `ppl.log` y el codigo `work/refine/`, lo que permite reproducir la comparativa PPL y KL frente al donor Q8_0 y a los quants de bartowski.
- Evaluacion de agentes conversacionales en entornos sin salida a internet: al ser un fichero GGUF unico y autocontenido, se puede copiar y ejecutar con `llama-cli` o `llama-server` sin dependencias de descarga adicionales.
- Servicio de chat de bajo presupuesto en produccion interna: con 3,13 bpw se reduce el ancho de banda y el espacio en disco frente al Q8_0 (60,3 GB) en un 63,5%, lo que abarata el almacenamiento y la carga del modelo en arranques en frio.
- Comparacion de metodologias de refinado post-cuantizacion: la publicacion documenta un caso controlado (misma asignacion de tipos, mismo tamano) en el que Venus-Refine mejora la PPL de 11,9578 a 11,7216, util como referencia para desarrolladores que investiguen recuperacion de calidad en formatos sub-2 bits.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad en wikitext-2 test (`llama-perplexity -c 2048 --chunks 32 -ngl 99`, build `43f93ee8f` de llama.cpp, CUDA 12.8, RTX PRO 5000 72 GB) y de divergencia KL frente a los logits guardados del donor Q8_0 en los primeros 8 chunks (16.384 tokens). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

| Modelo | Bytes de fichero | bpw (fichero) | PPL wikitext-2 | x Q8_0 | KL vs Q8_0 | same top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 donor (bartowski) | 60.314.210.688 | 8,5587 | 9,6361 | 1,000 | 0 | 100% |
| Q2_K (bartowski) | 26.324.865.184 | 3,7354 | 10,0794 ± 0,17586 | 1,046 | 0,3428 ± 0,0071 | 78,7% |
| IQ2_XS (bartowski) | 23.586.058.400 | 3,3469 | 10,6857 ± 0,18664 | 1,109 | 0,4981 ± 0,0094 | 74,5% |
| Feather 3.1 bpw (este modelo) | 22.030.113.664 | 3,1261 | 11,7216 ± 0,20948 | 1,216 | 0,6761 ± 0,0123 | 70,7% |
| Base L2 pre-refine (misma asignacion) | 22.030.113.664 | 3,1261 | 11,9578 ± 0,21344 | 1,241 | no disponible | no disponible |
| IQ1_M (bartowski) | 21.796.442.272 | 3,0930 | 12,3960 ± 0,21833 | 1,286 | 0,8522 ± 0,0147 | 66,9% |
| L1 previo (RCO-alloc v1, sin refine) | 31.041.411.968 | 4,4049 | 14,6186 ± 0,26936 | 1,517 | no disponible | no disponible |

Estadisticos KL adicionales del modelo (8 chunks): media de delta p -4,231 ± 0,244%, RMS de delta p 22,451 ± 0,354%, KLD mediana 0,2631, percentil 95 de KLD 2,840, percentil 99 de KLD 5,441, maximo 13,54 y PPL(Q)/PPL(base) medio en el tramo de 1,274.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 20,52 GiB; se puede cargar casi completo en una GPU de 24 GB con `-ngl 99` segun el ejemplo del autor. No se ha publicado una cifra explicita de VRAM pico.
- GPU recomendadas: el autor midio con una RTX PRO 5000 de 72 GB, pero el tamano del fichero lo hace apto para GPU de 24 GB (RTX 4090), de 32 GB (RTX 5090 o profesionales) y superiores (A100/H100). Cabe en GPU de consumo de gama alta.
- Modo de carga mixto: `--ple --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` permite delegar la tabla PLE de 20,5B parametros a la RAM del sistema, reduciendo la VRAM necesaria para los expertos activos.
- Opciones de despliegue: llama.cpp (CLI y servidor) con soporte `qwen4exp`, probado con la build `43f93ee8f`. No se mencionan vLLM, TGI, Ollama ni otros runners en la informacion disponible.
- Latencia y throughput: no disponibles. El unico dato de tiempo publicado corresponde al proceso de refinado (4.700 s en una RTX PRO 5000 72 GB), no a la inferencia.
- Almacenamiento: 22.030.113.664 bytes para el modelo principal; el repositorio completo ocupa 44,5 GB porque incluye tambien el fichero pre-refine y los artefactos de calibracion.

## Comparativa con modelos similares

| Modelo | Parametros / tipo | bpw | Tamano fichero | PPL wikitext-2 | KL vs Q8_0 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Feather 3.1 bpw (este) | MoE qwen4exp, cuerpo 35,9B + PLE 20,5B | 3,1261 | 22,03 GB | 11,7216 | 0,6761 | Apache-2.0 |
| IQ1_M (bartowski) | Mismo base | 3,0930 | 21,80 GB | 12,3960 | 0,8522 | Apache-2.0 (heredada) |
| IQ2_XS (bartowski) | Mismo base | 3,3469 | 23,59 GB | 10,6857 | 0,4981 | Apache-2.0 (heredada) |
| Q2_K (bartowski) | Mismo base | 3,7354 | 26,32 GB | 10,0794 | 0,3428 | Apache-2.0 (heredada) |
| Q8_0 (bartowski) | Mismo base | 8,5587 | 60,31 GB | 9,6361 | 0 | Apache-2.0 (heredada) |

Lectura: Feather es el mejor fichero en torno a 3,1 bpw; frente a IQ1_M (1% mas pequeno) mejora la PPL un 5,4% y la KL un 21%. Frente a IQ2_XS (+7% de tamano) queda 0,71 puntos de PPL por detras y frente a Q2_K (+19% de tamano) queda 1,64 puntos por detras. No hay comparativas con modelos de otra familia en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad no trivial: la PPL empeora un 21,6% respecto al donor Q8_0 y un 11,6% respecto a Q2_K. En tareas sensibles a la precision (codigo, matematicas o instrucciones largas) el degradado puede ser mayor que en wikitext-2.
- Cuantizacion agresiva en 119 tensores de expertos: 47 en IQ2_XXS y 72 en IQ1_M. El propio autor indica que la brecha frente a IQ2_XS es lo que "una pasada de recuperacion post-entrenamiento atacaria", es decir, queda margen de mejora no aplicado.
- Divergencia respecto a la distribucion del donor: KL media de 0,6761 y mismo top-p solo en el 70,7% de los tokens, con un maximo de KLD de 13,54. Esto implica cambios de decision frecuentes en decodificacion, aunque la media de perplejidad sea aceptable.
- Requisito de build especifica: necesita llama.cpp con soporte `qwen4exp` (probado en `43f93ee8f`). Las builds sin ese soporte no cargaran el modelo. La orden de ejemplo de la model card aparece truncada en la informacion disponible.
- Recuento de parametros sin verificar: la propia plataforma advierte de que el recuento de parametros no esta verificado; no deben inferirse cifras de VRAM o tamano a partir de el.
- Idiomas y soporte de tool calling sin declarar: no se especifican los idiomas cubiertos ni se confirma soporte de function calling o de razonamiento multi-paso, lo que exige validacion previa en un caso de uso de agente.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion ni de pruebas independientes.
- Licencia: Apache-2.0 permite uso comercial, pero conviene validar que las condiciones se heredan correctamente del modelo base inclusionAI/Agent-Venus-35BA3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Con KL alto frente al donor, la probabilidad de respuestas plausibles pero incorrectas puede incrementarse tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EngineeringWithJay/Agent-Venus-35BA3B-Feather-3.1bpw-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Cuantizaciones de referencia del mismo base: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Repositorio de llama.cpp (build probada `43f93ee8f`): https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
