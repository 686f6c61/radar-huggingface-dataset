# Faiys/crucible-69m

## Resumen
CRUCIBLE-69M es un modelo de lenguaje pequeno (SLM) de 69,1 millones de parametros, desarrollado por el usuario Faiys y construido desde cero en PyTorch. Emplea una arquitectura experimental decoupled looped: un transformador con pilas centrales recurrentes que comparten pesos, atencion con GQA nativo y capas recurrentes Gated DeltaNet-2 de estado matricial. El objetivo del autor es explorar hasta donde puede llegar un modelo genuinamente pequeno (69M) mediante diseno arquitectonico y entrenamiento limpio, en lugar de acercarse al limite de los 100M.

El modelo se encuentra en fase de preentrenamiento base (Stage 1), entrenado sobre mezclas de datos que incluyen conversaciones Q&A, texto enciclopedico, DCLM-Baseline, Orca Math y OpenMathInstruct-2. No esta todavia ajustado por instrucciones y su codigo de inferencia no se ha publicado. Actualmente se publican solo los checkpoints en formato `.pt` personalizado, por lo que no es compatible con `AutoModelForCausalLM` de `transformers`. Es relevante ahora como ejemplo de arquitectura alternativa a la vanilla Transformer en el rango sub-100M, con tecnicas como thought tapes recurrentes, enrutado contrafactual y objetivos auxiliares de incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes y atencion GQA; capas Gated DeltaNet-2 y atencion XDGAttention |
| Parametros totales | 69.096.868 (69,10M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrenado con `seq_len = 1024`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch personalizados (`.pt`: `best_ema.pt`, `best.pt`, `latest.pt`); no safetensors ni GGUF |

Especificaciones adicionales:
- Layout de capas: `L = (3, 6, 3)` x 3 bucles centrales (24 capas efectivas).
- Profundidad elastica: entrenado con `K=3`, extrapolable hasta `K=8` mediante embeddings sinusoidales de paso.
- Dimensiones de manifold: `d_x = 160`, `d_y = 640`, `d_z = 256` (`d_ff = 1600`).
- Atencion: `n_q = 10`, `n_kv = 2`, `head_dim = 64` (GQA nativo).
- Condicionamiento y puente: `lora_rank = 12`, `bridge_inner_dim = 256`.
- Vocabulario: 16.384 tokens, ByteLevel BPE (`<|user|>`, `<|assistant|>`, `<|end|>`, `<|endoftext|>`).
- Logit softcap: 30,0 (estilo Gemma 2/3).

## Arquitectura y entrenamiento
CRUCIBLE-69M sustituye el transformer vanilla por una arquitectura decoupled looped con estado tri-manifold (`x`, `y`, `z`), separando vias de representacion y conectandolas con capas `CrossManifoldBridge` pre/post y skips convexos ancla. Incluye capas Gated DeltaNet-2 con memoria recurrente de estado matricial de complejidad `O(1)` en decodificacion, con compuertas desacopladas de decaimiento, borrado y escritura por canal, entrenadas mediante descomposicion paralela chunked WY exacta. La atencion XDGAttention combina queries emparejadas DIFF V2, GQA nativo sin copia, residuales de valor ResFormer, XSA y gating de cabeza de salida SDPA.

La pila central recursiva comparte pesos entre bucles de razonamiento (`K=3` en entrenamiento), condicionada con `HyperLoRAConditioner` y `DeltaKVWriteback`, y enrutada dinamicamente por token mediante `CounterfactualFalsificationRouter`. Los objetivos auxiliares incluyen supervison profunda jerarquica por bucle (solo tokens activos, con annealing tardio), perdida auxiliar de estado de creencia NextLat-JEPA (hinge de varianza invariante a escala y decorrelacion de covarianza) y una cabeza de duda calibrada para prediccion de incertidumbre/error por token.

El entrenamiento usa el optimizador Muon (matrices 2D ocultas, Newton-Schulz-5) junto con AdamW (embeddings, normas, compuertas, routers), con schedule WSD (warmup de 1.000 pasos), LR pico de AdamW 4e-4 y Muon 1,5e-3, weight decay 0,05 y 0,01 respectivamente. Batch efectivo de 32.768 tokens/step con `seq_len = 1024`, en `bfloat16` nativo (L4) o `fp16` (2x T4 DDP), con EMA shadow en CPU (`decay=0,995` actualizado cada 10 pasos). La mezcla de datos de preentrenamiento v2 (~2,08B tokens) combina Q&A conversacional con texto enciclopedico y de continuacion; v3 escala a ~3,5B tokens anadiendo DCLM-Baseline, Orca Math y OpenMathInstruct-2.

## Capacidades
- Generacion de texto base auto-regresiva en ingles (modelo no ajustado por instrucciones).
- Razonamiento multi-paso mediante bucles recurrentes compartidos (`K=3` en entrenamiento, extrapolable a `K=8`).
- Memoria recurrente de estado matricial de complejidad `O(1)` en decodificacion para contexto extendido.
- Prediccion de incertidumbre por token mediante la cabeza de duda calibrada (`doubt_auroc = 0,863` reportado en el paso 13.500).
- Capacidad matematica en fase emergente por el entrenamiento en Orca Math y OpenMathInstruct-2.
- Capacidad conversacional embrionaria por el formato con tokens `<|user|>`, `<|assistant|>`, `<|end|>`.
- Sin soporte confirmado de tool calling, agentes, vision ni audio (no disponibles en la informacion).
- Multilingue: solo ingles (`en`).

## Casos de uso
- Investigacion arquitectonica comparativa: reproduccion y evaluacion de una alternativa al transformer vanilla en el rango sub-100M, util para validar tecnicas como Gated DeltaNet-2 y bucles compartidos frente a transformers estandar.
- Fine-tuning instructivo experimental: partir del checkpoint base `best_ema.pt` para realizar SFT propio y medir si un modelo de 69M alcanza tareas basicas de instruccion.
- Evaluacion de incertidumbre y calibracion: usar la cabeza de duda para construir sistemas que filtren respuestas de baja confianza en entornos controlados.
- Prototipos de generacion de texto en dispositivos con recursos muy limitados, una vez disponible el runner de inferencia, aprovechando el tamano de 69M y la decodificacion `O(1)`.
- Estudio de extrapolacion de profundidad: evaluar el comportamiento con `K` de 3 a 8 para medir ganancias de razonamiento sin aumentar parametros.
- Base para ablaciones academicas: servir como punto de partida para comparar optimizadores Muon+AdamW frente a AdamW puro en modelos de menos de 100M.
- Linea base en experimentos de preentrenamiento con mezclas de datos (DCLM+Orca Math+OpenMathInstruct-2) para medir el efecto en perdidas y benchmarks.

## Benchmarks y rendimiento
Resultados oficiales reportados en el paso 22.500 (~737,3M tokens, ~21,6% de una epoca en `v3`, `best_ema.pt`, `K=3`, sin Auto-Guidance):

| Tarea | N | Acc% | Norm% | Delta vs paso 10.500 | Aleatorio |
|---|---:|---:|---:|---:|---:|
| `arc_easy` | 2.376 | 41,29% | 36,62% | +0,30% | 25,0% |
| `arc_challenge` | 1.172 | 19,71% | 24,83% | +1,54% | 25,0% (no disponible completo) |

Perdidas de validacion:
- Paso 13.500 (~442M tokens, v2): raw `ce = 2,2635` (`ppl = 9,62`), `doubt_auroc = 0,863`, EMA `ce = 2,1702` (`ppl = 8,76`).
- Paso 22.500 (~737,3M tokens, v3): mejor `ce ≈ 2,0940`.

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: ~140 MB de pesos (69M x 2 bytes) mas estados KV/estado recurrente y overhead; en fp32 ~280 MB. No se han publicado cifras oficiales.
- Cabe con holgura en cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090) y en CPU.
- GPU de desarrollo referidas por el autor: NVIDIA L4 (bfloat16) y 2x T4 (fp16 DDP), ambas aptas para entrenamiento con batch de 32K tokens.
- Opciones de despliegue: no disponible actualmente; no hay formato GGUF, safetensors ni scripts de vLLM/llama.cpp/Ollama/TGI publicados. Solo checkpoints `.pt` personalizados que requieren el codigo del autor.
- Latencia y throughput estimados: no disponibles. La arquitectura promete decodificacion `O(1)` por la memoria recurrente matricial, pero sin cifras publicadas.
- El repo ocupa 117,8 GB, lo cual sugiere checkpoints completos de entrenamiento con optimizador; para inferencia solo es necesario descargar el checkpoint recomendado (`best_ema.pt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| CRUCIBLE-69M | 69,1M | no disponible | no disponible | `.pt` personalizado | Preentrenamiento base (sin SFT) |
| Comparables (SLM sub-100M del mismo autor no publicados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; cualquier comparativa con otros SLM sub-100M exigiria consultar sus respectivas fichas y reproducir las mismas evaluaciones.

## Limitaciones y advertencias
- Es un modelo en preentrenamiento base: no esta ajustado por instrucciones ni tiene modo chat funcional publicado.
- El codigo de arquitectura y de inferencia no es publico todavia; los `.pt` no cargan con `transformers` ni `AutoModelForCausalLM`.
- Rendimiento bajo en conocimiento factual y razonamiento: `arc_easy` normalizado 36,62%, `arc_challenge` 24,83%, muy por debajo de modelos mayores.
- Entrenado solo en ingles; sin capacidades multilingues verificadas.
- Perplejidad todavia alta (mejor `ce ≈ 2,0940` en el paso 22.500) al 21,6% de una epoca en v3.
- No hay licencia declarada: uso comercial incierto hasta que el autor la publique.
- Riesgo de alucinacion alto por tamano y etapa de entrenamiento; no recomendado para produccion sin evaluacion adicional.
- La extrapolacion de profundidad (`K` de 3 a 8) y los objetivos auxiliares no tienen validacion exhaustiva publicada.
- El tamano del repo (117,8 GB) implica descargas pesadas; conviene usar `hf_hub_download` con el fichero especifico.
- No hay garantias de reproducibilidad de benchmarks ni metricas de seguridad publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Faiys/crucible-69m
- Checkpoints referidos por el autor: `best_ema.pt`, `best.pt`, `latest.pt` en el mismo repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
