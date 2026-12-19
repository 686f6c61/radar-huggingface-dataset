# JoaoZaokk/cassandra-jepa-critic

## Resumen
Cassandra JEPA Critic es un conjunto de checkpoints neuronales publicados por Joao Zao (investigador independiente) bajo el identificador `JoaoZaokk/cassandra-jepa-critic`. No es un modelo generativo de lenguaje, sino una familia de criticos de trayectoria basados en JEPA (Joint Embedding Predictive Architecture) con atencion sin softmax sobre vocabulario ("zero-softmax"), disenados para puntuar trayectorias de agentes y detectar errores, bucles y derivas en tiempo de ejecucion. El repositorio agrupa varios checkpoints de entre 15,5 M y 34 M de parametros, ademas de LoRAs de 32,2 M parametros sobre LFM3-1.7B para cascadas de agente.

El problema que aborda es la seguridad y eficiencia de agentes: el autor acuna el termino "agentic overthinking tax" para describir el coste en tokens y latencia de los agentes que razonan de mas, y propone criticos ligeros (decenas de millones de parametros, inferencia en milisegundos) capaces de senalar bucles y errores antes de que el agente complete la trayectoria. La propuesta tecnica incluye PLSS (Pyramid Long Story Short), una piramide de saliencia cronologica que comprime trazas largas con ratios de 20-37:1, y un esquema de calibracion Platt para logits sobreconfiados.

Es relevante ahora porque los agentes basados en modelos frontera consumen presupuestos de razonamiento crecientes y los criticos externos de bajo coste son una linea activa de investigacion en seguridad de agentes. El trabajo se publica con paper en Zenodo (DOI 10.5281/zenodo.25133582), codigo en GitHub y un dataset de trazas saneadas, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (critico de trayectoria) con atencion zero-softmax sobre vocabulario; RoPE base 100K en la variante v3-Long |
| Parametros totales | 15,5 M (PLSS), 31,6 M (v2), 34,0 M (v3-Long), 29,66 M (Close Critic v2), 32,2 M (LoRA sobre LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en v2; 512-16K en v3-Long; 4K-8K evaluados en PLSS |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`; el autor menciona evaluaciones con 8 GGUFs) |
| Idiomas soportados | no disponibles (modelo sin cabeza de vocabulario; no genera texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (pesos neuronales continuos sin vocabulario) y JSON auxiliares (`calibration.json`, `vocab_remap.json`) |

## Arquitectura y entrenamiento
Los checkpoints son criticos de trayectoria: codifican secuencias de eventos de agente en un espacio latente continuo y emiten puntuaciones de error y de bucle. La innovacion central es la atencion "zero-softmax" sin proyeccion a vocabulario, lo que elimina la cabeza de lenguaje y reduce el tamano a decenas de millones de parametros. La variante v3-Long amplia el contexto hasta 16K mediante RoPE con base 100K. PLSS implementa una piramide de saliencia cronologica que resume la traza por niveles, con ratios de compresion medidos de 20-37:1 (210-225 KiB a 4K-8K, equivalentes a 234x-438x menos que una KV cache completa) y elimina el "compression cliff" de 512:1 que degradaba 15,4 puntos.

El entrenamiento combina datos de trazas de agentes (el autor cita trazas saneadas de "Claude 5.5" en los proyectos PRJ1..PRJ4) con GRPO para la fase anti-bucle (Phase A, KL=0) sobre LoRA de LFM3-1.7B con rango 32. El autor reporta un control negativo con SFT puro, calibracion Platt universal (`T_loop=2.44` en v2, `T_loop=1.74` en Shadow Arm C) y un remapeo de 32.768 tokens para `Qwen3.8-Flash-Next` con 98,68 % de cobertura. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades
- Puntuacion de error de trayectoria (`p_err`) y deteccion de bucles (`p_loop`) en trazas de agentes.
- Critico de cierre ("Close Critic") para decidir cuando terminar una trayectoria.
- Compresion de trazas largas mediante PLSS con ratios de 20-37:1.
- Deteccion de "overthinking" y reduccion de tokens de razonamiento en cascadas de agente.
- Integracion como LoRA sobre LFM3-1.7B para cascadas SFT + GRPO anti-bucle.
- Calibracion de logits mediante parametros Platt y remapeo de vocabulario.
- No es un modelo generativo: no produce texto, codigo ni traduccion.
- No dispone de tool calling, vision, audio ni modo de razonamiento propio.

## Casos de uso
- Monitorizacion de agentes en produccion: el critico puntua cada trayectoria con latencias de 5,2 ms (B=1) y permite abortar bucles antes de agotar el presupuesto de tokens, gracias a `p_loop AUROC 0.859` y `0,917` en sesiones cronologicamente futuras.
- Control de coste de razonamiento: en cascadas con LFM3-1.7B, el autor mide reducciones de hasta el 51 % en tokens y de truncamientos de 19 a 2, lo que lo hace adecuado para limitar el "overthinking tax" en pipelines agenticos.
- Compresion de historial de agente: PLSS resume trazas de 4K-8K a 210-225 KiB, util para alimentar memoria de trabajo en agentes con ventanas limitadas.
- Evaluacion offline de trazas: el critico v2 alcanza `p_err AUROC 0.840` en held-out, por lo que sirve para auditar logs historicos y priorizar casos de fallo.
- Filtrado de datos para RL: las puntuaciones de error y bucle pueden usarse como recompensa o filtro en pipelines de GRPO, como demuestra la fase Phase A con KL=0.
- Seguridad de agentes multi-proveedor: el Close Critic v2 se evalua en 5 proveedores (N=90) con 32/90 aciertos frente a 24/90 de la linea base, lo que permite un guardian independiente del modelo generador.
- Investigacion en criticos ligeros: los checkpoints sirven como referencia reproducible para estudiar atencion sin softmax y calibracion de logits en tareas de seguridad.

## Benchmarks y rendimiento

| Checkpoint | Metrica | Valor |
|---|---|---|
| `jepa_critic_v2_best.pt` | `p_err AUROC` held-out | 0,840 |
| `jepa_critic_v2_best.pt` | `p_loop AUROC` | 0,859 (0,917 en sesiones futuras) |
| `jepa_critic_v2_best.pt` | Latencia B=1 | 5,2 ms |
| `jepa_critic_v3_long_best.pt` | AUROC `mid10k` | 0,9197 |
| `jepa_critic_v3_long_best.pt` | Ganancia 512→10K | +4,28 puntos |
| `jepa_pyramid_lss_best.pt` | Compresion | 20-37:1 (234x-438x < KV) |
| `lora_sft_ep15.pt` | Tareas PRJ1+PRJ2 | 0/66 → 20/66 (Rust 10/10) |
| `lora_cascade_phaseA.pt` | Tareas PRJ3 | 0/11 → 11/11; global 31/66 (73,8 %) |
| `lora_cascade_phaseA.pt` | Tokens / truncamientos | -51 % / 19→2 |
| `flashnext_cassandra_critic_v2_30m.pt` | Close AUROC / Loop AUROC | 0,9481 / 0,8081 |
| `flashnext_cassandra_critic_v2_30m.pt` | Live 5-vendor (N=90) | 32/90 (35,6 %) vs base 24/90 |
| `shadow_continual_armC_20pct_father.pt` | Close AUC / Loop AUC | 0,9220 / 0,9081 |
| `shadow_continual_armC_20pct_father.pt` | Live 5-vendor (N=90) | 33/90 (36,7 %), -35 % think vs `v2_cal` |
| Addendum (8 GGUFs, N=144) | Mejora y velocidad | 34/144 → 62/144, -73,8 % think, 2,9x-4,9x speedup |

Los resultados de N grande y los pilotos exploratorios de N pequeno (N=6, N=10, N=15, N=18) se presentan separados en el addendum del autor.

## Requisitos de hardware
- VRAM estimada: los checkpoints de 15,5-34 M de parametros ocupan decenas de MB en FP32 (92 MB en disco para los de ~30 M); la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier RTX 3060 o superior es suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: los pesos son `.pt` de PyTorch; el autor menciona evaluaciones con GGUFs, pero no documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,2 ms por lote B=1 en el critico v2; speedups de 2,9x-4,9x en el addendum con 8 GGUFs.

## Comparativa con modelos similares
No se han identificado en la informacion disponible modelos comparables de criticos de trayectoria JEPA zero-softmax con licencia abierta. La comparativa se limita a las variantes internas del propio repositorio:

| Variante | Parametros | Contexto | AUROC principal | Licencia |
|---|---|---|---|---|
| Cassandra v2 | 31,6 M | 512 | 0,840 (`p_err`) | Apache 2.0 |
| Cassandra v3-Long | 34,0 M | 512-16K | 0,9197 (`mid10k`) | Apache 2.0 |
| PLSS | 15,5 M | 4K-8K | compresion 20-37:1 | Apache 2.0 |
| Close Critic v2 | 29,66 M | no disponible | 0,9481 (Close) | Apache 2.0 |
| LoRA LFM3-1.7B | 32,2 M | no disponible | 31/66 tareas | Apache 2.0 |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto ni responde instrucciones; usarlo como tal no tiene sentido.
- Los resultados provienen de un unico autor y de evaluaciones con N modesto (N=90 en vivo, N=144 en GGUFs); los pilotos de N=6 a N=18 se declaran exploratorios.
- El entrenamiento se basa en trazas de "Claude 5.5" y proveedores concretos; el sesgo hacia esos dominios puede reducir la generalizacion a otros agentes.
- El autor advierte de logits sobreconfiados en v2 y Shadow Arm C, que requieren calibracion Platt (`T_loop=2.44` y `1.74`).
- Los logs internos usados para ajustar el critico no se redistribuyen y los sidecars TF-IDF se omiten deliberadamente; la reproducibilidad completa no esta garantizada.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de soporte ni mantenimiento.
- El repositorio tiene 0 descargas y 0 likes, y el pipeline no esta disponible; el codigo se etiqueta como "Beta".
- No hay informacion sobre idiomas ni sobre sesgos demograficos o linguisticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/cassandra-jepa-critic
- Paper (Zenodo, DOI 10.5281/zenodo.25133582): https://zenodo.org/record/25133582
- Codigo (GitHub): https://github.com/JoaoZaokk/eigen
- Dataset de trazas saneadas: https://huggingface.co/datasets/JoaoZaokk/eigen-claude55-clean-traces
- Coleccion de la pila de investigacion: https://huggingface.co/collections/JoaoZaokk/zero-mutation-sparse-attention-plss-and-eigen-stack-2026-6b1d4a0b3ab6ba3f9b2c7696
- Paper #1 (Trace Condition): https://huggingface.co/JoaoZaokk/trace-condition-seer-gates
- Report #3 (EAGLE-Spark): https://huggingface.co/JoaoZaokk/eagle-spark-lfm3-1.7b
