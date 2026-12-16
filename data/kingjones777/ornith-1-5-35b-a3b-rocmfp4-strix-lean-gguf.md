# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF es una cuantización de 4 bits del modelo multimodal `ornith-ai/Ornith-1.5-35B-A3B`, publicada por el usuario kingjones777. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.505.251.456 parámetros totales y una rama activa de tipo A3B, orientado a tareas de imagen-texto-a-texto (`image-text-to-text`). Su rasgo diferencial es que los pesos están cuantizados con tipos de tensor FP4/FP8 nativos de AMD (`Q4_0_ROCMFP4_STRIX_LEAN`, ftype 106) generados con el fork ROCmFPX de llama.cpp, lo que lo hace específico para el SoC AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada).

El modelo incluye una cabeza de borrador MTP (multi-token prediction) embebida en los propios pesos (`qwen35moe.nextn_predict_layers = 1`, tensores bajo `blk.40.nextn.*`), lo que permite decodificación especulativa sin cargar un modelo borrador externo. El autor reporta 1773,7 tok/s de procesamiento de prompt y 74,6 tok/s de generación en el build v1 con MTP activo a profundidad 2, y 62,83 tok/s de decodificación sin borrador en el archivo LEAN original.

Es relevante porque demuestra una vía práctica de despliegue de un MoE multimodal de 35B en hardware AMD integrado con memoria unificada, algo que las cuantizaciones estándar de llama.cpp no cubren al no existir los tipos de tensor FP4/FP8 nativos de ROCm en el árbol principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, con cabeza MTP embebida; familia qwen35moe |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (la denominación A3B sugiere ~3B activos, sin cifra oficial en la información) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--context 32768` |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX_LEAN (ftype 106), 4,32 BPW; token_embd en q5_K, output.weight en q6_K; variante v1 con output y embedding en Q6_K y pesos de borrador blk.40, eh_proj, ssm_alpha y ssm_beta en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere build de llama.cpp con soporte ROCmFPX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia qwen35moe, con 35.505.251.456 parámetros totales y una rama de expertos activos identificada como A3B. El modelo es multimodal (pipeline `image-text-to-text`) e incorpora una cabeza de predicción multi-token (MTP) embebida: `qwen35moe.nextn_predict_layers = 1`, con los tensores del borrador en `blk.40.nextn.*`. Esto permite decodificación especulativa sin un modelo borrador separado, mediante `--spec-type draft-mtp --spec-draft-ngl 999` y sin `--model-draft`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La cuantización se realizó desde el GGUF BF16 oficial de `ornith-ai/Ornith-1.5-35B-A3B-GGUF` (71.066.994.240 bytes, sha256 `a3ee48dd8f05d10f529...`) con la herramienta `superroc-quant`, receta LEAN, ponderada con un imatrix agéntico y la protección `qwen35moe-v1` (15 reglas). Como `tie_word_embeddings` es `false`, `output.weight` es un tensor independiente y la protección de cabeza es efectiva: en el archivo LEAN original `token_embd` queda en q5_K y `output.weight` en q6_K, verificado releyendo la cabecera tras cuantizar.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento y generación de código: el autor reporta 96,4 tok/s de media en generación de código (rango 92,6-101,3 tok/s) sobre 6 prompts.
- Tool calling / function calling: 7/7 llamadas correctas con `tool_choice` en modo `required` y 7/7 en modo `auto`.
- Decodificación especulativa mediante cabeza MTP embebida (aceptación medida de 933/1176 tokens borrador en los prompts de código).
- Modo de razonamiento desactivable mediante la bandera `--think off` del servidor Super ROC.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local sobre hardware AMD Strix Halo: el modelo genera código a ~96 tok/s con tool calling fiable (7/7 en ambos modos de `tool_choice`), lo que permite integrarlo en un flujo de edición asistida sin depender de la nube.
- Agente de automatización con herramientas: la tasa de acierto en llamadas a funciones y la ventana de 32768 tokens configurada en el ejemplo de despliegue lo hacen apto para agentes de varios pasos que consultan APIs o ejecutan comandos.
- Análisis de documentos e imágenes en estación de trabajo: al ser multimodal y caber en 17,88 GiB, se puede servir junto a otros procesos en los 128 GB de memoria unificada de un Ryzen AI Max+ 395.
- Servidor de inferencia privado para equipos pequeños: el despliegue con `superroc serve` expone una API compatible con endpoints y permite servir el modelo con nombre propio (`--served-model-name ornith-1.5-35b`).
- Evaluación de cuantizaciones y decodificación especulativa: el repositorio documenta metodología reproducible (2 warm-ups descartados, mediana de 5 ejecuciones, 300 tokens, prompt idéntico), útil como referencia para comparar recetas de cuantización en ROCm.
- Prototipado de pipelines de visión-lenguaje en entornos sin GPU NVIDIA: el soporte ROCmFPX y gfx1151 cubre un nicho de hardware que las cuantizaciones estándar de llama.cpp no atienden.
- Generación de texto de formato largo con contexto de 32K: adecuado para resúmenes y reescritura de documentos extensos en local.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una petición a la vez, temperatura 0, caché de prompt fría (build v1 con MTP):

| Medición | Resultado |
|---|---:|
| Procesamiento de prompt (1566 tokens) | 1773,7 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 74,6 tok/s |
| Generación de código, 6 prompts, media (rango) | 96,4 tok/s (92,6-101,3) |
| Tokens borrador aceptados | 933/1176 |
| Llamadas a herramienta correctas, required / auto | 7/7 / 7/7 |

Decodificación sin borrador del archivo LEAN (ftype 106, 17,88 GiB, 4,32 BPW), hardware Strix Halo con ROCm 7.2.4, 2 warm-ups descartados, mediana de 5, 300 tokens:

| Cuantización | run 1 | run 2 | run 3 | run 4 | run 5 | mediana |
|---|---:|---:|---:|---:|---:|---:|
| 106 | 62,88 | 62,86 | 62,83 | 62,83 | 62,83 | 62,83 tok/s |

Calidad del archivo LEAN original (medida en un build anterior de Super ROC):

| Métrica | Valor |
|---|---|
| Perplejidad (corpus de 96 chunks, contexto 512) | 10,2407 (1,01727× el UD-Q4_K_XL de Unsloth; IC 95 % 1,01073-1,02385) |
| Divergencia KL frente a referencia Q8_0 | 0,08350 |
| Acuerdo top-1 frente a referencia Q8_0 | 85,83 % (el archivo estándar: 0,02707 y 91,79 %) |

El autor indica que MTP supuso una pérdida neta en todos los niveles medidos (0,89-0,94×); el mejor `n-max` en 4 bits fue 3 (56,05 tok/s), y con n=2 la aceptación fue mayor (0,927 frente a 0,913) pero más lento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 17,88 GiB para el archivo LEAN (4,32 BPW); el repositorio completo ocupa 40,8 GB.
- Hardware objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), 128 GB de memoria unificada, ROCm 7.2.4 o 7.13.0.
- No cabe en GPU de consumo con 16 GB o menos por el tamaño del archivo; sí en configuraciones con 24 GB o más si el build de llama.cpp soportara los tipos de tensor ROCmFP4, cosa que no ocurre en el árbol principal.
- Despliegue: requiere un build de llama.cpp con ROCmFPX (fork de charlie12345). No carga en llama.cpp estándar, Ollama ni LM Studio, porque los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en mainline.
- Servidor de referencia: Super ROC (`superroc serve`), con ejemplo de línea de comandos para contexto 32768, `--think off` y `--speculative mtp -d 2 --min-draft-tokens 1`.
- Throughput medido: 62,83 tok/s de decodificación sin borrador; 74,6 tok/s con MTP en el build v1; 1773,7 tok/s de procesamiento de prompt.
- Latencia: no disponible de forma explícita; puede inferirse del throughput para secuencias de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN (este) | 35,5B totales, MoE A3B | 32768 en el ejemplo de despliegue | 62,83 tok/s sin borrador; 74,6 tok/s con MTP; PPL 10,2407 | apache-2.0 | GGUF solo para ROCmFPX |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (ftype 106) | 35,5B totales, MoE A3B | no disponible | no disponible | no disponible | GGUF para ROCmFPX; según el autor, con token_embd en Q5_K y output.weight en 4 bits |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF (BF16) | 35,5B totales, MoE A3B | no disponible | referencia de calidad | apache-2.0 | GGUF estándar, 71,07 GB |
| UD-Q4_K_XL de Unsloth (referencia de perplejidad) | 35,5B totales, MoE A3B | no disponible | PPL base 1,0× (el LEAN es 1,01727×) | apache-2.0 | GGUF estándar |

## Limitaciones y advertencias

- Los archivos solo cargan en builds de llama.cpp con ROCmFPX; en llama.cpp estándar, Ollama o LM Studio fallan al no reconocer los tipos de tensor ROCmFP4/ROCmFPX.
- El archivo LEAN original tiene una cabeza de borrador MTP que no draftea en Super ROC; solo la variante v1 (2026-10-25) lo hace, a profundidad 2.
- MTP midió una pérdida neta de rendimiento en todos los niveles (0,89-0,94×); no debe presentarse como aceleración.
- No se debe usar `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como modelo borrador: son los mismos 753 tensores con 32 bytes de metadatos extra, y cargarlo implica cargar un segundo modelo de 35B.
- La calidad medida es inferior a la del archivo Q4 estándar de Unsloth: perplejidad 1,01727× y acuerdo top-1 del 85,83 % frente al 91,79 % de la referencia Q8_0.
- La protección de cabeza no está implícita en el nombre del ftype: hay que solicitarla y verificarla en la cabecera del archivo; el autor señala que otro build público de ftype 106 no la aplica pese a afirmar "FP16 embedding/norm preservation".
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del hardware Strix Halo.
- Licencia apache-2.0, permisiva para uso comercial, pero las mediciones de rendimiento son específicas de gfx1151 y no son extrapolables a otras GPU.
- El modelo base es multimodal; no se documentan límites de resolución de imagen ni de número de imágenes por petición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Servidor Super ROC: https://github.com/kingjones30/superroc
- Build ROCmFP4 alternativo citado: https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
