# LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-Neutrino

## Resumen

Temple-Medium-Agent-Venus-35BA3B-Neutrino es un fine-tune y asi como una redistribucion cuantizada del modelo base `inclusionAI/Agent-Venus-35BA3B`, publicado por el usuario LeonidasTGBU bajo el paraguas de "Temple Models" y "Runa OS". El autor empaqueta sobre el modelo base su pila de ajustes propietaria denomiada "SuperTern-v3.5", que incluye un LoRA de SFT orientado a razonamiento formal y STEM, un modulo de "Engram v2" inyectado en el residual stream de las Hyper-Connections, un drafter de decodificacion especulativa y sidecars de cuantizacion.

El modelo base es un transformer de tipo MoE con 55,97B parametros totales, etiquetado como `qwen4_moe`, con 40 capas y 256 expertos segun la model card. Sobre esa base, el autor publica una version comprimida mediante cuantizacion vectorial 4D "SuperTern-v3.5" (Hadamard-128, 256 centroides) que reduce el peso total a 17,68 GB, lo que le permite caber en una unica GPU de consumo con 24 GB de VRAM como la RTX 3090. La ficha esta pensada para evaluar rapido la utilidad de esta distribucion, aunque el modelo es muy reciente (publicado el 28 de diciembre de 2026), tiene un ecosistema minimo (0 descargas, 0 likes) y las cifras de rendimiento las reporta exclusivamente el autor.

Su relevancia actual reside en la propuesta de servir un MoE de casi 56B parametros en una sola GPU consumer con cuantizacion agresiva y uno de los pocos conjuntos de pesos que ofrece trazabilidad mediante "receipts" numericos para cada palanca aplicada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe` segun tags del repo), 40 capas, 256 expertos, 4x Hyper-Connections |
| Parametros totales | 55,97B (segun model card; recuento no verificado por Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SuperTern-v3.5 4D-VQ (Hadamard-128, 256 centroides), NVFP4, BF16 (original, 113,66 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; tambien `dflash_drafter.pt` (PyTorch) y `kv_qat_fhead_sidecar.safetensors` |

## Arquitectura y entrenamiento

El autor parte de `inclusionAI/Agent-Venus-35BA3B`, un MoE con 40 capas de 256 expertos y 4x Hyper-Connections sobre el que aplica cuatro modificaciones: (1) un LoRA SFT "Riemann-8K-SFT" con mascara solo en el rol assistant y ancla KL (`KL_BETA=0.50`), que reduce la NLL held-out de pruebas a `1.52777` desde `1.58502` con `true_test_kl = 0.08533` y sin degeneration en 0/3; (2) un "Engram v2" de visita-0 con L2 que inyecta senal en el slice primario de 2048 dimensiones del residual stream de 8192 dimensiones (4x) de las Hyper-Connections, con NLL de codigo de `0.16784` frente a `0.40600` apagado; (3) un drafter de decodificacion especulativa (`dflash_drafter.pt`) cuyo MSE de hidden states cae de `6.64717` a `0.00005` tras el merge; y (4) un sidecar de cuantizacion de KV/heads de 40 capas.

La parte de cuantizacion es el nucleo de la release: la version "Neutrino" usa SuperTern-v3.5 con Hadamard-128 y cuantizacion vectorial 4D de 256 centroides, pasando de 113,66 GB en BF16 a 17,68 GB (6,43x menor) con coseno medio de 0,9470. Adicionalmente envian una version NVFP4 de 37,57 GB (3,03x) con coseno medio 0,9958 sobre 745 tensores. No se documenta en la model card el numero de tokens de entrenamiento del modelo base ni la composicion del dataset original, tan solo la del SFT propio. El autor verifica estabilidad del mechanism "WS-Loop" (KL `0.00089` al comparar K=1 vs K=3) y deja cuatro receipts JSON: `s1_receipt.json`, `levers234_receipt.json`, `h2h_bench_receipt.json` y `lever5_receipt.json`.

## Capacidades

- Generacion de texto y razonamiento formal/STEM (unica mejora medida y documentada, `+1,43 pp` en MMLU-STEM).
- Razonamiento en tareas de sentido comun (paridad de WinoGrande, ligeramente inferior en ARC-Challenge).
- Modelado de codigo via el modulo Engram v2 (mejora medida en NLL de codigo, no en ejecucion de tests).
- Decodificacion especulativa con drafter integrado (`dflash_drafter.pt`), destinada a acelerar inferencia.
- Serving con KV cuantizado mediante sidecar, y una variante NVFP4 pensada para servidores con GPU Blackwell o similar.
- Capacidad de agentes y multi-step reasoning inferida del modelo base (Agent-Venus), aunque no hay benchmarks de agentes en la model card.
- Tool calling y function calling: no disponible (no se menciona explicitamente en la informacion proporcionada).
- Capacidades multilingues: no disponibles (los idiomas del repo no estan declarados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de agentes en estacion de trabajo individual: con 17,68 GB en SuperTern-v3.5 el modelo cabe en una RTX 3090 de 24 GB, lo que permite ejecutar un MoE de ~56B parametros en local para probar flujos de razonamiento multi-turno sin depender de proveedor externo.
- Razonamiento matematico y cientifico asistido: el unico delta de calidad medido es en MMLU-STEM (`56,19% -> 57,62%`), por lo que es adecuado como asistente de estudio en problemas tipo college math/physics/CS en entornos donde ya se tenga un validador o reviso humano.
- Investigacion sobre cuantizacion vectorial: los receipts (`lever5_receipt.json`, `h2h_bench_receipt.json`) permiten reproducir y auditar la degradacion por cuantizacion (coseno 0,9470 en SuperTern vs 0,9958 en NVFP4), ideal como referencia academica para tecnicas Hadamard+4D-VQ.
- Evaluacion de decodificacion especulativa: los pesos `dflash_drafter.pt` estan incluidos y convergidos (MSE 0,00005), lo que permite integrar el drafter en un pipeline de serving y medir speedups reales frente al modelo sin drafter.
- Serving en nodos con cuantizacion NVFP4: para despliegues con GPU Blackwell y 37,57 GB de VRAM disponible, la variante NVFP4 ofrece casi sin perdida (coseno 0,9958) y con menor overhead de dequantizacion que la SuperTern de 4 bits.
- Fine-tune adicional sobre base MoE: al venir con licencia Apache-2.0 y pesos safetensors completos, el modelo se puede usar como punto de partida para ajustes bajo el esquema LoRA+SFT del propio autor (mascara assistant-only, ancla KL).
- Generacion de codigo en pipelines internos: con la NLL de codigo medida (`0.16784` vs `0.40600` sin Engram) es razonable como autocompletado o reescritura de fragments, aunque sin benchmarks tipo HumanEval no se recomienda en produccion sin validacion previa.

## Benchmarks y rendimiento

Resultados reportados por el autor (comparativa apples-to-apples del modelo base frente al fine-tune v1 con alpha=1.0):

| Benchmark / Metrica | Antes (base) | Despues (v1) | Delta |
|---|---:|---:|---:|
| MMLU-STEM (210 items) | 56,19% | 57,62% | +1,43 pp |
| WinoGrande (200) | 63,50% | 63,50% | 0,00 pp |
| ARC-Challenge (200) | 59,00% | 58,00% | -1,00 pp |
| Macro 3 benchmarks | 59,56% | 59,71% | +0,15 pp |
| NLL held-out Riemann-8K-SFT | 1,58502 | 1,52777 | -0,05725 NLL |
| NLL codigo, Engram encendido vs apagado | 0,40600 | 0,16784 | -0,23816 |
| `dflash_drafter.pt` hidden MSE | 6,64717 | 0,00005 | -6,64712 |
| WS-Loop KL (K=1 vs K=3) | 0,00000 | 0,00089 | estable |
| Tamano NVFP4 (coseno 0,9958) | 113,66 GB | 37,57 GB | 3,03x menor |
| Tamano SuperTern-v3.5 (coseno 0,9470) | 113,66 GB | 17,68 GB | 6,43x menor |

No se han publicado resultados comparables contra otros modelos de la misma categoria (e.g., SMoE de ~50B con benchmarks estandar como MMLU completo, HumanEval ni GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16 (modelo original): 113,66 GB de pesos, por lo que se requiere un nodo multi-GPU o GPU con 128 GB o mas (e.g., H200, B200, multi-A100 80GB).
- VRAM en NVFP4: 37,57 GB de pesos (mas overhead de activaciones y KV), adecuado para una GPU de 48-80 GB o una B200 individual.
- VRAM en SuperTern-v3.5: 17,68 GB de pesos, disenaido explicitamente para una **RTX 3090** de 24 GB (cabe tambien en RTX 4090 y cualquier consumer GPU con 24 GB o mas, con margen reducido en 3090).
- No recomendado en GPUs consumer de 16 GB o menos salvo cuantizacion adicional no proporcionada.
- Opciones de despliegue: no se indica adaptador para vLLM, llama.cpp, Ollama ni TGI en la model card. Dado que los pesos son safetensors con formato SuperTern/NVFP4 propietario, el despliegue requiere el loader propio del proyecto "Runa OS"; llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico indicio de aceleracion es el drafter especulativo incluido, sin numero de speedup reportado.
- El modelo se distribuye con sidecar `kv_qat_fhead_sidecar.safetensors` de 40 capas para cuantizacion de KV cache, orientado a reducir memoria de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Agent-Venus-35BA3B-Neutrino (este) | 55,97B totales | no disponible | MMLU-STEM 57,62% (metrica parcial, no comparable con MMLU full) | Apache-2.0 | HF, 0 descargas |
| inclusionAI/Agent-Venus-35BA3B (base) | 55,97B totales | no disponible | MMLU-STEM 56,19% | Apache-2.0 | HF (referenciado como base) |
| Alternativas MoE ~50B con cuantizacion comunitaria (e.g., Qwen-series) | ~30-60B | 128K+ en variantes tipicas | no disponible para comparacion directa | variable | amplia |

No se proporcionan datos de modelos comparables en la informacion disponible mas alla del propio modelo base; la comparacion detallada con alternativas queda, por tanto, como "no disponible".

## Limitaciones y advertencias

- Modelo muy reciente (publicado el 28-12-2026) sin validacion comunitaria: 0 descargas, 0 likes, sin pipeline declarado. No esta revisado por terceros.
- Los benchmarks reportados son minimos en muestras: MMLU-STEM 210 items, WinoGrande 200, ARC-Challenge 200. Los intervalos de confianza son amplios y deltas como +1,43 pp o +0,15 pp pueden ser ruido estadistico.
- El unico benchmark que mejora de forma clara es MMLU-STEM; ARC-Challenge empeora 1 pp y WinoGrande queda igual. No hay evaluaciones de HumanEval, GSM8K, MMLU completo ni tareas de agentes.
- La curacion del dataset "Riemann-8K-SFT" y el esquema de engram/WS-loop son propiedad del autor; no hay publicacion revisada por pares descrita.
- La cuantizacion SuperTern-v3.5 declara coseno medio 0,9470, lo que implica **degradacion no trivial** frente a BF16: no debe usarse en tareas sensibles a exactitud numerica sin evaluacion propia. La variante NVFP4 (coseno 0,9958) es preferible si la VRAM lo permite, pero no cabe en consumer GPU 24 GB.
- Riesgo de alucinacion: no se ha medido (sin benchmarks de fidelidad ni de hallucination). Los modelos MoE cuantizados agresivamente tienden a degradar mas en tareas de razonamiento largo.
- Licencia Apache-2.0 permitiria uso comercial, pero al ser un fine-tune sobre `inclusionAI/Agent-Venus-35BA3B` conviene verificar los terminos y posibles restricciones de uso del modelo base antes de su uso en produccion.
- Idiomas y longitud de contexto no estan declarados en el repo: no se puede asumir cobertura multilingue ni ventana extendida sin confirmar con el base.
- Formatos de peso propietarios (SuperTern 4D-VQ, NVFP4 con sidecar de KV) sin adaptador conocido para runtimes estandar (vLLM, TGI, llama.cpp). Integrarlo en un serving de produccion exige dependencia del stack del autor.
- Ausencia total de piramide de evaluacion reproducible por terceros: las cifras "before/after" las emite el mismo autor via receipts JSON propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-Neutrino
- Modelo base (referenciado): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Receipts incluidos en el repo (referenciados en la model card): `s1_receipt.json`, `levers234_receipt.json`, `h2h_bench_receipt.json`, `lever5_receipt.json` (rutas dentro del propio repositorio HF)
- Otros enlaces (papers, blogs, demos, repos de "Runa OS" o "Temple Models"): no disponible en la informacion proporcionada.
