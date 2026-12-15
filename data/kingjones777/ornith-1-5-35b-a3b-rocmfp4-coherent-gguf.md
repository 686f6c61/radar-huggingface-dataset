# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario kingjones777. Se trata de un artefacto GGUF con ftype 102 (`Q4_0_ROCMFP4_COHERENT`) construido especificamente para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395), empleando el fork ROCmFPX de llama.cpp, que anade tipos de tensor FP4/FP8 nativos de AMD ausentes en llama.cpp mainline.

El modelo base es un transformer MoE de 35.505.251.456 parametros totales con aproximadamente 3.000 millones de parametros activos (segun la nomenclatura A3B), con capacidad image-text-to-text y soporte de etiquetas think. Esta variante pesa 18,93 GiB (4,58 BPW) frente a los 34,20 GiB de la version 8-bit, y el autor reporta 60,34 tok/s de generacion en hardware Strix Halo con 128 GB de memoria unificada.

Su relevancia es practica: permite ejecutar un modelo MoE multimodal de 35B en un APU AMD con memoria unificada, algo inviable con cuantizaciones de mayor precision. La contrapartida es que los ficheros solo cargan en builds de llama.cpp con soporte ROCmFPX, no en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (campo `qwen35moe` en los metadatos), multimodal image-text-to-text |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin dato confirmado) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | GGUF ftype 102 `Q4_0_ROCMFP4_COHERENT`; el repo menciona tambien ftypes 111, 114 y 115 (`Q*_0_ROCMFPX*`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,93 GiB, 4,58 BPW); proyector de vision `mmproj-Ornith-1.5-35B-BF16.gguf` (902.822.016 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer, identificada en los metadatos como `qwen35moe`. `tie_word_embeddings` es `false`, por lo que `output.weight` es un tensor independiente y la opcion `--output-tensor-type` tiene efecto real. El modelo incluye una cabeza de borrador interna para decodificacion especulativa: `nextn_predict_layers = 1`, con tensores bajo `blk.40.nextn.*`, activable con `--spec-type draft-mtp --spec-draft-ngl 999` sin `--model-draft`.

La cuantizacion se realizo desde el GGUF BF16 oficial de Ornith (`Ornith-1.5-35B-BF16.gguf`, 71.066.994.240 bytes, sha256 `a3ee48dd8f05d10f529aa8ca8b9e080082c38910909638d226001b74e3307591`), sin reconversion desde safetensors. En el ftype 102, tanto `token_embd.weight` como `output.weight` se conservan en q6_K, una proteccion de cabeza verificada leyendo el header del fichero tras la cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`); el autor reporta resultado "pass" en la prueba de vision.
- Tool calling / function calling: 7/8 en llamadas requeridas y 7/8 en modo automatico segun la medicion del autor.
- Razonamiento multi-paso y uso en agentes, con variantes `AGENT` del repo que mantienen mas tensores de atencion en mayor precision.
- Generacion de codigo: 70,2 tok/s medidos en dos prompts de codigo.
- Cache de prompt: 6962 de 6986 tokens reutilizados en el segundo turno.
- Decodificacion especulativa MTP disponible mediante flags, aunque con perdida neta de rendimiento medida.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local de vision y texto en un APU Strix Halo: el modelo procesa imagenes junto con texto y cabe en 128 GB de memoria unificada con una cuantizacion de 18,93 GiB, permitiendo un asistente privado sin GPU dedicada.
- Agente con tool calling en local: el 7/8 de exito en llamadas a herramientas y los 131.072 tokens de contexto permiten flujos de varios pasos con historial largo, usando las variantes `AGENT` si la precision en atencion es critica.
- Generacion de codigo asistida: los 70,2 tok/s en prompts de codigo y el soporte de contexto largo lo hacen viable para autocompletado y refactorizacion en entornos de desarrollo sin conexion.
- Analisis de documentos e imagenes tecnicas: la combinacion de proyector de vision y ventana de 131k tokens permite extraer informacion de capturas, diagramas y documentos extensos en una sola pasada.
- Servidor de inferencia compatible con API OpenAI: los tags `endpoints_compatible` y el modo `superroc serve` permiten exponer el modelo en localhost y conectarlo a clientes existentes.
- Integracion en Lemonade: el flujo documentado (`lemonade pull` y `lemonade chat`) facilita el despliegue en escritorio para usuarios que no quieran gestionar flags de llama.cpp.
- Evaluacion de cuantizaciones de bajo bit en AMD: el repo documenta cabeceras y mediciones reproducibles, util para comparar ftype 102 frente a alternativas como el ftype 106 de julianmb.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor son de rendimiento en hardware concreto:

| Metrica | Valor |
|---|---|
| Prompt tok/s (p1k) | 1790,3 |
| Prompt tok/s (p8k) | 1863,5 |
| Generacion tok/s (p1k) | 70,1 |
| Generacion tok/s (p8k) | 64,15 |
| Generacion de codigo tok/s | 70,2 |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Medicion de decodificacion del ftype 102 (mediana de 5 ejecuciones, 2 warm-ups descartados, 300 tokens, prompt identico): 60,34 tok/s. Con MTP activado el rendimiento baja a 55,84 tok/s (0,93x); el mejor `n-max` en 4-bit fue 3 con 56,05 tok/s. Hardware: Ryzen AI Max+ 395, 128 GB, ROCm 7.2.4, Super Roc 0.20.0, una peticion a la vez, medido el 2026-11-23.

## Requisitos de hardware

- VRAM/memoria: 18,93 GiB para los pesos del ftype 102 mas el proyector de vision de 902.822.016 bytes; en Strix Halo se usa memoria unificada, con 128 GB recomendados para contexto de 131.072 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con ROCm 7.2.4. No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer de 24 GB con este ftype; el modelo base de 35B en 4 bits requiere del orden de 19 GiB solo en pesos, mas cache KV y proyector.
- Despliegue: exclusivamente builds de llama.cpp con soporte ROCmFPX, Super Roc (motor local del autor) y Lemonade configurado con el binario de Super Roc. No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput: 60,34 tok/s de generacion y 1790-1863 tok/s de prompt processing en el hardware citado; tiempo de carga de 21 s.
- Advertencia de drafter: no pasar `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como modelo borrador, porque carga un segundo modelo completo de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-COHERENT (este) | 35,5B totales, MoE | 131.072 | GGUF ftype 102, 18,93 GiB, 4,58 BPW | Apache 2.0 | `token_embd` y `output.weight` en q6_K; requiere ROCmFPX |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF | 35,5B totales, MoE | no disponible | GGUF ftype 106 | Apache 2.0 (base) | Segun el autor, `token_embd` en Q5_K y `output.weight` en 4 bits |
| Ornith-1.5-35B-A3B-GGUF (BF16 oficial) | 35,5B totales, MoE | no disponible | GGUF BF16, 71.066.994.240 bytes | Apache 2.0 | Fuente de la cuantizacion; ~34,20 GiB en 8-bit segun el autor |
| mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF | 35,5B totales, MoE | no disponible | GGUF | no disponible | Mismos 753 tensores con 32 bytes de metadatos extra; no usar como drafter |

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en llama.cpp mainline, por lo que el fichero no carga en Ollama, LM Studio ni builds estandar.
- Hardware especifico: las mediciones y el soporte documentado se limitan a AMD Strix Halo (gfx1151) con ROCm 7.2.4; no hay datos de otros aceleradores.
- MTP no aporta ganancia: la decodificacion especulativa medida da 0,89-0,94x, es decir, perdida neta de velocidad en todos los niveles probados.
- Riesgo de confusion con drafters: cargar `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como borrador duplica el modelo completo en memoria.
- Cuantizacion de 4 bits: aunque las cabezas se protegen en q6_K, el resto de tensores en 4 bits implica degradacion de calidad frente al BF16; el autor no publica evaluaciones de calidad.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y las herramientas ROCmFPX/llama.cpp tienen sus propias condiciones que deben revisarse.
- Repositorio de terceros: se trata de una cuantizacion de la comunidad (kingjones777), no de un artefacto oficial de ornith-ai; las garantias de reproducibilidad dependen del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cuantizacion alternativa ROCmFP4: https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
