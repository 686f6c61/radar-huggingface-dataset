# gomjota/parameter-gulf-qwen3-muon

## Resumen

Parameter Golfo Minigolfo (Qwen3 + MuonEq-R) es un modelo de lenguaje causal de aproximadamente 97,5 millones de parametros entrenado desde cero por el autor gomjota dentro del proyecto Parameter Golfo, en su pista Minigolfo. Reproduce la arquitectura estandar `Qwen3ForCausalLM` de Hugging Face Transformers con 12 capas, anchura oculta de 768 y vocabulario de 16.384 tokens, y se entrena sobre el conjunto fijo Minigolfo (500.000 filas, 499.968.000 tokens) con un optimizador propio denominado MuonEq-R para matrices de bloque 2D.

Su relevancia es doble: por un lado, sirve como referencia reproducible de entrenamiento a escala pequena (~3e17 FLOPs, 1,14 horas de GPU en una L40S) para idiomas ibericos (castellano, catalan, gallego y euskera); por otro, demuestra el uso de MuonEq-R, una variante de Muon con equilibrado ligero previo a la ortogonalizacion, en un entrenamiento completo con dos semillas.

El modelo se evalua con el examen oficial `spanislm_bpb_heldout` v1.2 mediante bits por byte ponderado (0,40 ES, 0,20 CA, 0,20 GL, 0,20 EU), donde obtiene una media de 1,0988 frente a la linea base de 1,1688 (mejora del 6,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (`Qwen3ForCausalLM`) con MLP SwiGLU |
| Parametros totales | 97.538.304 (todos activos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible (el autor indica que la evaluacion se hace sin cuantizacion) |
| Idiomas soportados | castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | no disponible (no se declara licencia del modelo; se remite a los terminos del codigo y los datos del proyecto Parameter Golfo) |
| Formato de pesos | safetensors (config.json y ficheros de tokenizer incluidos) |

## Arquitectura y entrenamiento

El modelo es una implementacion estandar de `Qwen3ForCausalLM` con 12 capas, anchura oculta 768, 12 cabezas de atencion de dimension 64 y MLP SwiGLU con tamano intermedio 2.048. Usa RoPE con theta 10.000, RMSNorm con epsilon 1e-5, QK-Norm con `q_norm.weight` inicializado a 5,0, embeddings de entrada y salida compartidos y sin sesgos en la atencion. El vocabulario tiene 16.384 entradas y la ventana de contexto es de 1.000 tokens. No requiere codigo remoto para cargarse.

El entrenamiento parte de cero sobre el dataset fijo `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), las primeras 500.000 filas en orden fijo, lo que suma 499.968.000 tokens. Se usan lotes de 128 bloques de 1.000 tokens (micro-lote 32) durante 3.906 pasos, con perdida de entropia cruzada por token uniforme. El optimizador combina MuonEq-R para matrices de bloque 2D (lr 0,02, momento 0,95 con Nesterov, 5 iteraciones de Newton-Schulz, weight decay desacoplado 0,05 y normalizacion por filas antes de Newton-Schulz) y AdamW para embeddings, normas y escalares (lr 6e-4, betas 0,9 y 0,95). El schedule es warmup lineal del 2 % seguido de decaimiento coseno hasta el 10 % del lr maximo, con clipping de gradiente 1,0, BF16 autocast y `torch.compile`. El coste estimado es de 2,992e17 FLOPs. MuonEq-R se basa en Chang et al. (arXiv:2603.2825) y el optimizador Muon en la receta de `modded-nanogpt` de Keller Jordan.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera con modelos de 97,5 millones de parametros.
- Modelado de lenguaje y puntuacion de perplejidad/BPB en los cuatro idiomas, con metrica ponderada oficial.
- Aprendizaje de representaciones bilingues/multilingues dentro de una ventana de 1.000 tokens.
- Soporte de carga directa con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers sin codigo remoto.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluacion de optimizadores en investigacion: el modelo sirve como banco de pruebas reproducible para comparar MuonEq-R frente a AdamW u otras variantes, gracias a los checkpoints por semilla y a los registros de entrenamiento.
- Puntuacion de perplejidad en idiomas ibericos: utilidad para analizar la calidad de tokenizacion o corpus en es, ca, gl y eu con el examen `spanislm_bpb_heldout` v1.2 y la metrica ponderada oficial.
- Experimentos de scaling a escala pequena: con 97,5 millones de parametros y ~3e17 FLOPs, es adecuado para validar recetas (warmup, weight decay, Newton-Schulz) antes de escalar a modelos mayores.
- Generacion de texto de dominio corto: con contexto de 1.000 tokens, puede emplearse en tareas de continuacion o resumen de fragmentos breves en castellano, catalan, gallego o euskera.
- Docencia y formacion: permite ilustrar un entrenamiento completo desde cero con `torch.compile`, BF16 y un optimizador de matrices ortogonalizadas en una sola GPU L40S.
- Linea base para comparativas de tokenizadores: los ficheros de tokenizer y el script `verify.py` facilitan comprobar tokenizadores de 16.384 entradas sobre los cuatro idiomas.

## Benchmarks y rendimiento

Evaluacion oficial con `spanislm_bpb_heldout` v1.2 (600 documentos reservados, `lm-eval` 0.4.13, `transformers` 4.57.6, `prefix_token_id=1`, sin ejemplos few-shot). BPB mas bajo es mejor.

| Modelo / semilla | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| Seed 101 (`ck_100`) | 0,9865 | 1,1001 | 1,1542 | 1,2671 | 1,0989 |
| Seed 2025 (`ck_100`) | 0,9851 | 1,1000 | 1,1549 | 1,2685 | 1,0987 |
| Media | 0,9858 | 1,1001 | 1,1546 | 1,2678 | 1,0988 |
| Linea base | 1,0491 | 1,1735 | 1,2297 | 1,3424 | 1,1688 |

Evolucion por checkpoint (BPB ponderado):

| Checkpoint | Tokens | Seed 101 | Seed 2025 |
|---|---:|---:|---:|
| `ck_010` | 50.048.000 | 1,5593 | 1,5675 |
| `ck_025` | 124.928.000 | 1,3184 | 1,3181 |
| `ck_050` | 249.984.000 | 1,2110 | 1,2101 |
| `ck_075` | 375.040.000 | 1,1393 | 1,1387 |
| `ck_100` | 499.968.000 | 1,0989 | 1,0987 |

Mejora media sobre la linea base: -0,0700 BPB ponderado (6,0 % menor). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: con 97,5 millones de parametros, los pesos en BF16 ocupan aproximadamente 0,2 GB; en float32, unos 0,39 GB. No se aporta medicion de VRAM de inferencia.
- Entrenamiento medido: 19,41 GiB de VRAM pico en una NVIDIA L40S para los dos seeds.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede alojar el modelo en BF16 o FP16; para entrenamiento se uso una L40S. No hay datos para A100 ni H100 en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano de pesos (~0,2 GB en BF16).
- Opciones de despliegue: la model card solo documenta `transformers` y `lm_eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante entrenamiento en L40S se registraron 122.292 tokens/s (seed 101) y 123.821 tokens/s (seed 2025). No se aportan cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. La referencia directa disponible es la linea base del propio examen `spanislm_bpb_heldout` v1.2 (1,1688 BPB ponderado), frente a la que este modelo logra 1,0988. No se dispone de especificaciones ni resultados de alternativas como para construir una comparativa de parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefactos experimentales de investigacion: el autor indica que son artefactos de investigacion experimentales.
- Licencia del modelo no declarada de forma explicita; solo se remite a los terminos del codigo y los datos del proyecto Parameter Golfo, por lo que el uso comercial queda sujeto a verificar dichos terminos.
- Ventana de contexto muy corta (1.000 tokens), lo que limita tareas de contexto largo.
- Entrenamiento de solo 500 millones de tokens y 97,5 millones de parametros; la calidad es propia de un modelo pequeno y no se reportan benchmarks de razonamiento o codigo.
- Solo dos semillas ejecutadas (101 y 2025); la tercera no estaba realizada.
- El distema de evaluacion se centra en BPB ponderado en cuatro idiomas; no hay cifras de MMLU, HumanEval u otras tareas que permitan juzgar capacidades generales.
- Riesgo de alucinacion y sesgos propios de un modelo pequeno entrenado desde cero sobre un dataset acotado; no se documenta analisis de sesgos.
- Etiquetas de razonamiento: no se menciona ningun modo de pensamiento ni etiquetas think en la model card.
- Codigo de evaluacion y dataset dependen de revisiones concretas y scripts del proyecto (`evals/bpb_heldout/tasks`, `bpb_ponderado.py`), por lo que la reproducibilidad exige respetar esas versiones.

## Enlaces

- [Hugging Face: gomjota/parameter-golfo-qwen3-muon](https://huggingface.co/gomjota/parameter-golfo-qwen3-muon)
- [Repositorio del proyecto Parameter Golfo](https://github.com/cervanteslabs/parametro-golfo)
- [Dataset rubenfb23/parametro-golfo-train](https://huggingface.co/datasets/rubenfb23/parametro-golfo-train)
- [Paper MuonEq: Balancing Before Orthogonalization with Lightweight Equilibration](https://arxiv.org/abs/2603.2825)
- [modded-nanogpt (receta de Muon de Keller Jordan)](https://github.com/KellerJordan/modded-nanogpt)
