# ljupco/klm-1.6-plan5

## Resumen

`klm-1.6-plan5` es un adaptador LoRA sobre el modelo base `MinimaLabs/KLM-1.6` (99M de parámetros) publicado por el usuario `ljupco`. El modelo está diseñado para ejecutarse dentro de una máquina virtual propia (`klm-vm`, escrita en Zig con wasm3 embebido) que permite al modelo generar y ejecutar código WebAssembly en un sandbox durante la inferencia, además de emitir señales de incertidumbre epistémica calibrada.

La versión actual del adaptador es la `v15.1` (2026-12-08), centrada en edición agéntica de repositorios (entrenamiento sobre 81,3M de tokens de 851 repositorios con partición dev disjunta) y contexto nativo de 128K tokens mediante RoPE con escalado ABF (θ=1e7) y enrutado disperso D-LSA. Incluye módulos adicionales ("bolt-ons") como un módulo de pistas n-gram por sesión, una cabeza MTP desacoplada para decodificación especulativa y un router D-LSA destilado de 6 capas.

Su relevancia radica en combinar un modelo de 99M parámetros con ejecución de herramientas en sandbox, modo de razonamiento con etiquetas think, y mecanismos explícitos de calibración y abstención (`idk-thr`, `humility-probe`, TRIAD), lo que lo hace interesante para investigación en agentes pequeños y sistemas con presupuesto de cómputo muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet y módulo Engram; adaptador LoRA (r=32) sobre el modelo base |
| Parametros totales | 99M (modelo base); adaptador LoRA de 7,55M parámetros (30 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens nativos (entrenado end-to-end); 256K mediante enrutado disperso D-LSA |
| Tipos de cuantizacion | Q4 (referenciado en la configuración: `--q4-thr 1.50`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base y adaptador LoRA); binario `klm-vm` para el motor |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M parámetros con capas Gated DeltaNet y un módulo Engram. Sobre él se aplica un adaptador LoRA fusionado de rango 32 (7,55M parámetros, 30 MB) que se mantiene separado del base para que las funcionalidades de introspección (`<VM_LOCAL>`, TRIAD, eje Q4) funcionen con el adaptador desactivado.

El entrenamiento de la versión v15.1 se realizó sobre 81,3M de tokens de edición agéntica de software, distribuidos en 851 repositorios de entrenamiento con una partición de desarrollo de 47 repositorios sin solapamiento (se excluyeron 145 filas de SWE-bench). Se partió de `v15-agentic` con un 50% de replay de v14. El entrenamiento de contexto largo se llevó a cabo con escalado RoPE ABF (θ=1e7) y log(t) hasta 131.072 tokens, con un consumo de 14,0 GiB de VRAM en GPU pura. Innovaciones destacables: decodificación especulativa por auto-especulación de copia (`--self-spec`), cabeza MTP desacoplada entrenada sobre estados ocultos congelados (0,0 de coste en BPB), router D-LSA destilado de 6 capas y módulo de pistas n-gram por sesión.

## Capacidades

- Generación de texto en inglés con modo de razonamiento mediante etiquetas think.
- Ejecución de código WebAssembly en sandbox integrado (wasm3) durante la inferencia (ISA v8, 60 instrucciones evaluadas).
- Edición agéntica de repositorios y uso de herramientas (tool calling) con entrenamiento específico en tareas SWE.
- Razonamiento matemático y lógico (álgebra, GSM8K, ZebraLogic).
- Señales de incertidumbre epistémica calibrada: umbral de abstención (`--idk-thr`), sonda de humildad y perfiles TRIAD.
- Contexto largo nativo de 128K tokens con recuperación de aguja (NIAH) y servicio acelerado mediante D-LSA.
- Políticas de control de flujo en WebAssembly intercambiables en caliente (`want_rewind`, `temperature`), con temperatura dividida por fase (pensamiento/ejecución).
- Servidor HTTP compatible con OpenAI y SSE, más interfaz web de chat, con telemetría `x_klm` por respuesta.

## Casos de uso

- Agentes de edición de código en repositorios pequeños: el modelo puede recibir un contexto de repositorio y generar parches o ediciones guiadas por herramientas, aprovechando el entrenamiento repo-disjunto en 851 repositorios y el contexto de 128K para incluir múltiples ficheros.
- Automatización de tareas con ejecución verificada en sandbox: al generar WebAssembly y ejecutarlo en wasm3, el modelo puede comprobar resultados numéricos o lógicos antes de responder, reduciendo errores en cálculos.
- Sistemas con presupuesto de cómputo muy restringido: con 99M de parámetros y cuantización Q4, puede desplegarse en CPU o GPU de gama baja para tareas de clasificación, extracción o generación corta.
- Investigación en calibración y abstención: los mecanismos TRIAD, sonda de humildad y umbral `idk-thr` permiten estudiar cuándo un modelo pequeño debe responder "no lo sé" en lugar de alucinar.
- Razonamiento matemático de varios pasos en entornos educativos o de validación: el modo think con temperatura dividida por fase permite separar el razonamiento de la respuesta final y auditar el proceso.
- Servicio de chat local con contexto largo: el servidor integrado con interfaz web y telemetría `x_klm` facilita el despliegue en estación de trabajo para experimentación con prompts de hasta 128K tokens.
- Evaluación de decodificación especulativa: la cabeza MTP y la auto-especulación de copia permiten medir ganancias de aceptación (39% → 52% en MTP-2) en pipelines de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (held-out, GPU nativa en Zig, decodificación greedy salvo indicación):

| Suite | v14 | v15.1 |
|---|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8 no vistas) | 73,3% (44/60) | 58,3% (35/60) |
| GSM8K-100 | 16% (18% select-16) | 19% |
| algebra-100 | 81,0% | 92,0% |
| ZebraLogic-61 | 80,3% | 77,0% |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) | 3,3% | 5,0% |

Edición agéntica (dev repo-disjunto, 120 ítems, warm start v15 → v15.1): edit BPB 0,6189 → 0,3613 (top-1 80,6% → 87,9%), tool BPB 0,7159 → 0,4035, assistant BPB 0,8323 → 0,5373.

Contexto largo (NIAH, n=4–6 por longitud): recuperación exact-match 8K 83% → 100%, 32K 67% → 100%, 64K 75% → 100%, 128K 25% → 100%. Velocidad de servicio D-LSA (presupuesto 2K frente a denso): 128K 18 → 178 tok/s (9,7×), 256K 8 → 172 tok/s (22,0×).

El autor señala que `v13_wasm_eval`, IFBench-300, BFCL v4 y MATH-500 no se volvieron a ejecutar para v15.1.

## Requisitos de hardware

- VRAM de entrenamiento a 131.072 tokens: 14,0 GiB en GPU pura (dato del autor).
- VRAM de inferencia: no disponible de forma explícita; con 99M de parámetros en Q4 el modelo base ocupa del orden de decenas de MB, más el adaptador (30 MB) y los bolt-ons.
- GPU recomendadas: no especificadas por el autor; el motor soporta `--device gpu` y también ejecución en CPU (el binario no tiene dependencias más allá de glibc).
- Cabe en GPU de consumo: sí, por tamaño (99M en Q4), aunque no se publican requisitos mínimos concretos.
- Opciones de despliegue: binario propio `klm-vm-linux-x86_64` (19,5 MB, wasm3 embebido) con subcomandos `chat`, `agent`, `simulate`, `introspect`, `dlsa-bench`, `sample --batched` y `parity`; servidor OpenAI/SSE en el puerto configurado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 178 tok/s a 128K y 172 tok/s a 256K con D-LSA (presupuesto 2K); velocidad en contexto corto prácticamente sin cambios según el autor.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. El autor solo compara v15.1 con su propia versión anterior (v14) en los benchmarks mostrados arriba. Como referencia de categoría, el modelo compite en el segmento de modelos de ~100M parámetros con capacidades de tool use, pero no hay datos de rendimiento frente a alternativas como SmolLM2-135M o Qwen2.5-0.5B en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| klm-1.6-plan5 (v15.1) | 99M + LoRA 7,55M | 128K nativo (256K con D-LSA) | Apache 2.0 | Ver tabla de benchmarks |
| Alternativas de ~100M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Regresión en familias trascendentes de WASM: pow y trig bajaron a 33% y 30% en `v14_think_wasm_eval` (popcnt 85%, exp 100%); el autor indica que la corrección (micro-polish con upsampling) está registrada pero no ejecutada.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- Riesgo de alucinación inherente a un modelo de 99M; los mecanismos de abstención (`idk-thr`, sonda de humildad) mitigan pero no eliminan el problema.
- Evaluaciones incompletas para v15.1: `v13_wasm_eval`, IFBench-300, BFCL v4 y MATH-500 no se reejecutaron.
- El adaptador debe permanecer separado del modelo base (no fusionado) para que funcionen `<VM_LOCAL>`, TRIAD y el eje Q4.
- Dependencia de un motor propietario (`klm-vm`, binario Zig) y de un modelo base externo (`MinimaLabs/KLM-1.6`); no hay integración documentada con ecosistemas estándar de inferencia.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es un proyecto de investigación con validación externa limitada.
- Licencia Apache 2.0 permite uso comercial, pero el binario `klm-vm` y los pesos del modelo base deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
