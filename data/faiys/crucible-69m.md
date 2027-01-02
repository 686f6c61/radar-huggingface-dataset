# Faiys/crucible-69m

## Resumen
CRUCIBLE-69M es un modelo de lenguaje pequeno (SLM) experimental de 69,10 millones de parametros desarrollado por Faiys desde cero en PyTorch. No usa un transformer vanilla, sino una arquitectura propia "looped" y desacoplada en tres manifiestos (`x`, `y`, `z`), con atencion GQA nativa, capas recurrentes Gated DeltaNet-2 y un bloque central compartido que se repite (`K=3` en entrenamiento, extrapolable hasta `K=8` mediante embeddings sinusoidales de paso).

El proyecto es deliberadamente pequeno (69M frente a los modelos que se acercan al limite de 100M) y busca maximizar la profundidad efectiva y la capacidad de razonamiento por parametro mediante diseno arquitectonico, no anadiendo parametros. Segun la model card, la v1 esta archivada y el desarrollo activo ha pasado a una arquitectura sucesora (CRUCIBLE Burger, v3).

Su relevancia ahora es experimental y educativa: el repo libera el codigo completo (`crucible.py`) con entrenamiento, evaluacion, chat y autotest, los checkpoints y el tokenizador. Es un checkpoint base de etapa 1 (no ajustado con SFT/chat), por lo que se comporta mejor como modelo de continuacion. Destaca por servir de banco de pruebas reproducible de ideas poco comunes (Muon, Gated DeltaNet, loops adaptativos, deep supervision jerarquica, cabeza de duda calibrada).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped desacoplado con tres manifiestos (`x`/`y`/`z`), Gated DeltaNet-2 causal, GQA nativa, bloque central compartido con `K=3` loops (24 capas efectivas) |
| Parametros totales | 69.096.868 (69,10M) |
| Parametros activos | No aplica (no es MoE); parametros de inferencia ~68,83M |
| Longitud de contexto | No disponible de forma explicita; entrenamiento con `seq_len = 1024` |
| Tipos de cuantizacion | No disponible (checkpoints en `bfloat16`/`fp16`) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` personalizados (`best_ema.pt`, `best.pt`, `final.pt`, `latest.pt`); no cargan con `AutoModelForCausalLM` |

Otras especificaciones de la model card: dimensiones de manifiesto `d_x=160` / `d_y=640` / `d_z=256` (`d_ff=1600`); atencion `n_q=10`, `n_kv=2`, `head_dim=64`; `lora_rank=12`, `bridge_inner_dim=256`; vocabulario de 16.384 tokens ByteLevel BPE con tokens especiales `<|user|>`, `<|assistant|>`, `<|end|>`, `<|endoftext|>`; logit softcap de 30,0.

## Arquitectura y entrenamiento
La arquitectura separa las representaciones en tres vias conectadas por capas `CrossManifoldBridge` pre/post y saltos convexos de ancla. El bloque central se comparte en loops recurrentes (`L = (3, 6, 3)` x 3 loops = 24 capas efectivas) condicionado por un `HyperLoRAConditioner` y `DeltaKVWriteback`, y enrutado por token con un `CounterfactualFalsificationRouter`. La memoria recurrente es un Gated DeltaNet-2 de estado matricial con complejidad `O(1)` en decodificacion, con compuertas desacopladas de decay, erase y write por canal y entrenamiento mediante descomposicion WY paralela por chunks. La atencion (`XDGAttention`) combina queries emparejadas DIFF V2, GQA nativa sin copia, residuos de valor ResFormer, XSA y gating SDPA en la cabeza de salida.

La model card cita como objetivos auxiliares la deep supervision jerarquica entre loops (solo tokens activos, con annealing al final), una perdida de estado de creencia NextLat-JEPA (hinge de varianza invariante a escala y decorrelacion de covarianza) y una "Calibrated Doubt Head" para estimar incertidumbre por token. El entrenamiento usa Muon (matrices 2D ocultas, Newton-Schulz-5) junto con AdamW (embeddings, normas, compuertas, routers), esquema WSD con `warmup = 1.000`, picos de learning rate de `4e-4` (AdamW) y `1,5e-3` (Muon), weight decay de `0,05` y `0,01`, batch efectivo de 32.768 tokens por paso y `seq_len = 1024`, en `bfloat16` (L4) o `fp16` (DDP con 2x T4), con EMA en sombra sobre CPU (`decay = 0,995`, cada 10 pasos). La mezcla de datos esta descrita de forma parcial: pretraining temprano (v2, ~2.080 millones de tokens) con conversaciones de Q&A/instrucciones y texto plano; la informacion disponible se corta ahi, por lo que no consta el total de tokens de la v1 ni la composicion completa.

## Capacidades
- Generacion de texto autoregresiva y continuacion de prompts (checkpoint base de etapa 1, sin SFT).
- Conversacion con plantilla de chat basica mediante los tokens especiales `<|user|>`, `<|assistant|>`, `<|end|>`.
- Profundidad de inferencia elastica: entrenado a `K=3`, extrapolable hasta `K=8` con embeddings sinusoidales de paso.
- Memoria recurrente de estado matricial (Gated DeltaNet-2) con coste de decodificacion constante.
- Estimacion de incertidumbre por token mediante la "Calibrated Doubt Head" (`--show-doubt`).
- Auto-guiado contrastivo en generacion (`--auto-guidance`).
- Soporte de tool calling, agentes, vision, audio y modo thinking: no disponible segun la model card.
- Multilingue: solo ingles.

## Casos de uso
- Investigacion de arquitecturas no estandar: el repo incluye `crucible.py` con modelo, entrenamiento y evaluacion, por lo que sirve para reproducir y ablar ideas como Muon, Gated DeltaNet o loops adaptativos en un entorno controlado de 69M de parametros.
- Experimentos de profundidad de inferencia elastica: permite medir el efecto de `K=3` frente a `K=4..8` y del auto-guiado contrastivo en calidad y latencia sin reentrenar.
- Docencia y formacion en LLM: al ser autocontenido y caber en GPU de consumo, se puede estudiar el ciclo completo (tokenizacion BPE de 16.384, preentrenamiento, EMA, checkpoints) en un solo archivo de codigo.
- Pruebas de calibracion de incertidumbre: la cabeza de duda calibrada permite evaluar deteccion de errores por token en tareas de continuacion y Q&A corta.
- Generacion de texto corto en ingles con presupuesto minimo: continuaciones y respuestas breves de hasta ~128 tokens con baja huella de memoria.
- Baseline de comparacion para SLMs: con 69,10M de parametros y arquitectura documentada, sirve como referencia para medir mejoras de futuros modelos por debajo de 100M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint en `bfloat16` ocupa aproximadamente 138 MB de pesos (69,10M de parametros a 2 bytes); en `fp16` es identico. El coste de activaciones y del estado de Gated DeltaNet es pequeno, pero no hay cifras oficiales publicadas.
- GPU recomendadas por el autor: NVIDIA L4 (`bfloat16`) y 2x T4 con DDP (`fp16`) durante entrenamiento; en inferencia cualquier GPU compatible con PyTorch en `bfloat16` o `fp16`.
- Cabe en GPU de consumo: si, por tamano de pesos cabe en GPUs de consumo tipo RTX 4090, aunque el autor no publica requisitos especificos para inferencia en consumo.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es ejecutar `crucible.py` con PyTorch (`pip install torch tokenizers huggingface_hub numpy`), no `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles. Los checkpoints estan en `bfloat16` y el repo mide 130,9 GB, por lo que la descarga completa es inviable en muchos entornos; se recomienda descargar solo `crucible.py`, `best_ema.pt`, `config.json` y `tokenizer/*` con `allow_patterns`.

## Comparativa con modelos similares
No se han publicado benchmarks del modelo y la informacion disponible no incluye modelos comparables directos. La model card menciona como objetivo competir con SLMs por debajo de 100M de parametros, pero no nombra alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRUCIBLE-69M (v1) | 69,10M | no disponible (entrenado a 1024) | sin benchmarks | no disponible | Hugging Face (`Faiys/crucible-69m`) |
| Alternativas de <100M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo ajustado para chat: es un checkpoint base de etapa 1; los prompts funcionan mejor como continuaciones o Q&A breves.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Solo ingles; no hay datos de soporte multilingue.
- Longitud de contexto no especificada: el entrenamiento se realizo con `seq_len = 1024`, por lo que ventanas mayores no estan garantizadas.
- Riesgo de alucinacion alto por su tamano (69M) y por no haber pasado por RLHF/DPO.
- Los checkpoints son `.pt` personalizados: no son compatibles con `transformers`/`AutoModelForCausalLM` ni con cuantizaciones GGUF existentes; exigen codigo propio para inferencia.
- Repo de 130,9 GB: la descarga completa es costosa; use `allow_patterns`.
- Extrapolacion a `K=8` es una afirmacion del autor sin resultados publicados que la respalden.
- Proyecto archivado (v1); no cabe esperar mantenimiento ni correccion de errores.
- No hay datos de sesgo ni de evaluacion de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/Faiys/crucible-69m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
