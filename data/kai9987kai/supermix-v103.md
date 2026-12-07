# Kai9987kai/supermix-v103

## Resumen

Supermix v103 es un checkpoint experimental de generacion de texto publicado por el usuario independiente Kai9987kai dentro de su linea de trabajo "Supermix", un proyecto de investigacion sobre arquitecturas cognitivas que combina tecnicas heterodoxas: mezcla de expertos (MoE), memorias condicionales tipo engram, recurrencias lineales DeltaNet y modulos inspirados en conectomica. El modelo se presenta como un fine-tune del checkpoint previo supermix-v102 y se distribuye como un unico fichero PyTorch (`v103_scf_synthesis.pt`) de aproximadamente 0,2 GB, lo que situa su escala en decenas de millones de parametros, muy lejos de los modelos de frontera comerciales.

La relevancia del release es fundamentalmente experimental y de investigacion: el autor documenta con detalle ablaciones, comprobaciones de generalizacion y resultados de evaluacion sobre tareas sinteticas, e incluye un conjunto de "motores de diagnostico" (analisis de conectoma, autoencoders dispersos, planificadores de recursos) que acompanan al checkpoint. No obstante, el propio autor lo marca como Experimental y mantiene otro checkpoint (v96) como modelo promovido por defecto, lo que indica que v103 no esta pensado para produccion.

La informacion disponible es limitada en varios frentes: no se publican idiomas soportados, no hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), y las metricas reportadas son internas del proyecto (perdidas de validacion, tasas de acierto en conjuntos de tareas propios). Esta ficha refleja fielmente lo que el autor declara y marca como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE, memorias engram (lookup hashed de n-gramas), Gated DeltaNet-2 (recurrencia lineal matricial), ManifoldHyperConnection, ConnectomeCore y RecursiveThinkingCore |
| Parametros totales | 37.561.559 |
| Parametros activos | 10.094.663 (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de supermix-v102 (`v102_scf_frontier.pt`) con un vocabulario de 9.460 tokens y se entrena con `MuonHybridOptimizer`. Sobre esa base anade dos mecanismos de memoria: por un lado, Engram Conditional Memory (`use_engram_memory=True`, `engram_table_size=2048`, `engram_n_heads=2`, `engram_after_layer=0`), una tabla de lookup hasheada de 2-gramas y 3-gramas causales con gating dependiente de contexto y paridad de rollback de cache de cola de rango 3; por otro, Gated DeltaNet-2 Fast-Weight Memory (`use_deltanet_memory=True`, `deltanet_dim=32`, `deltanet_after_layer=1`), una recurrencia de memoria matricial de tiempo lineal con decaimiento, borrado y escritura por canal, y paridad exacta con KV-cache y rollback especulativo MTP.

Ambos modulos se componen con `ManifoldHyperConnection` (mHC), `ConnectomeCore` (con submodulos `dual_soma`, `commissural_gate`, `glial_homeostasis`, `hebbian_trace`, `predictive_error`, `divisive_norm`, `dendritic_apical` y `synaptic_homeostasis_sleep_cycle`) y `RecursiveThinkingCore` (`entropy_halt` y `ctm_synchrony`). El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y no menciona RLHF ni DPO; el entrenamiento parece ser de tipo supervisado sobre tareas sinteticas y datos propios del proyecto. La innovacion destacable es la combinacion de memorias de lookup O(1) con recurrencias lineales y modulos bioinspirados, algo poco comun en modelos abiertos.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Razonamiento multi-paso mediante `RecursiveThinkingCore` con parada por entropia y sincronia tipo CTM.
- Memoria condicional de n-gramas (engram) para recuperacion de patrones locales.
- Memoria recurrente de tiempo lineal (DeltaNet-2) para dependencias de mayor alcance.
- Soporte de decodificacion especulativa con paridad exacta frente a greedy (`speculative_matches_greedy` verificado en 5/5 comprobaciones).
- Capacidades neuro-simbolicas: el stack incluye resolucion exacta de sistemas lineales 2x2 con `Fraction`, autovalores reales, productos escalares y vectoriales, series geometricas finitas e infinitas y evaluacion de polinomios.
- Motores de diagnostico: autoencoder disperso Top-K con ablacion causal de caracteristicas, analisis de conectoma fractal (Sierpinski, Hilbert, small-world, control aleatorio) y planificador de recursos NeuroHive.
- Soporte de tool calling / function calling: no documentado explicitamente.
- Capacidades multilingues: no documentadas; el vocabulario es de 9.460 tokens, lo que sugiere cobertura limitada.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre memorias condicionales: el checkpoint permite reproducir las ablaciones de Engram y DeltaNet-2 descritas por el autor, util para estudiar el efecto de memorias de lookup O(1) en modelos pequenos.
- Experimentos de decodificacion especulativa: al garantizar paridad exacta con greedy y rollback de KV-cache, sirve como banco de pruebas para tecnicas de aceleracion en inferencia.
- Prototipado de asistentes conversacionales de dominio cerrado: con 10M parametros activos y un vocabulario reducido, encaja en entornos con recursos muy limitados y vocabulario controlado.
- Evaluacion de arquitecturas bioinspiradas: los modulos ConnectomeCore (homeostasis glial, trazas hebbianas, norma divisiva) permiten estudiar plasticidad y estabilidad en entrenamiento.
- Verificacion formal y calculo simbolico: los solvers exactos con `Fraction` y los endpoints `/v1/v103/*` de FastAPI permiten integrar el modelo en pipelines que requieran aritmetica exacta junto a generacion de texto.
- Docencia y divulgacion: el repositorio incluye un Studio web (`nexus_studio.html`) y un servidor de chat, lo que facilita demostraciones sin infraestructura GPU.
- Analisis de conectomas sinteticos: el `FractalConnectomeAnalyzer` permite generar y comparar topologias de red (Sierpinski, Hilbert, small-world) como material de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas internas del proyecto, medidas en CPU Windows con `max_new_tokens=96`. No hay resultados en benchmarks estandar.

| Suite de evaluacion | Resultado | Recibo |
|---|---:|---|
| Generalisation Ladder (v58) | `dev_loss = 0.0180` (tier1 = 0.0047, tier3 = 0.0515, 5/5 PASS) | `results/generalisation_results.json` |
| Standalone Neural seed=82 (41 tareas) | 34/41 (0.8293) | `results/eval_v103_seed82.json` |
| Standalone Neural seed=83 (82 tareas) | 71/82 (0.8659) | `results/eval_v103_n82_seed83.json` |
| Standalone Neural seed=84 (82 tareas) | 72/82 (0.8780) | `results/eval_v103_n82_seed84.json` |
| Combined 3 semillas (205 tareas) | 177/205 (86.3%) | Comparado con v96 (180/205), v100 (179/205), v101 (178/205) |
| SCF Hybrid (`--seed 82 --neural`) | 41/41 (1.0000) | `results/scf_bench_v103_seed82.json` |

Nota: el resultado combinado de 86,3% es inferior al de v96 (180/205), lo que explica que v96 siga siendo el modelo promovido por defecto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision nativa (37,5M parametros totales, ~150 MB en fp32; el repo pesa 0,2 GB). Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta mediciones en CPU Windows, lo que sugiere que no requiere GPU.
- Cabe en consumer GPU: si, desde GTX 1050 / integradas modernas en adelante.
- Opciones de despliegue: el autor proporciona `example_usage.py`, `source/scf frontier --json`, `source/nexus_api.py` (FastAPI + Studio web en `/studio`) y `source/supermix_chat_server.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint es un `.pt` PyTorch propietario del proyecto.
- Latencia y throughput: no disponibles; el unico dato es que las evaluaciones se ejecutaron en CPU Windows con `max_new_tokens=96`.

## Comparativa con modelos similares

No hay modelos directamente comparables en el ecosistema abierto con esta combinacion de arquitectura (engram + DeltaNet-2 + conectoma). La comparacion mas cercana es interna a la propia linea Supermix:

| Modelo | Parametros totales / activos | Contexto | Resultado combinado (205 tareas) | Licencia | Estado |
|---|---|---|---|---|
| supermix-v103 | 37,5M / 10,1M | no disponible | 177/205 (86,3%) | MIT | Experimental |
| supermix-v96 | no disponible | no disponible | 180/205 | MIT | Promovido por defecto |
| supermix-v100 | no disponible | no disponible | 179/205 | MIT | Anterior |
| supermix-v101 | no disponible | no disponible | 178/205 | MIT | Anterior |

Frente a modelos estandar de tamano similar (p. ej. GPT-2 small de 124M o TinyLlama de 1,1B), no se dispone de evaluaciones cruzadas en benchmarks publicos, por lo que la comparacion no es posible con datos verificables.

## Limitaciones y advertencias

- Modelo marcado explicitamente como Experimental por el autor; el checkpoint promovido por defecto es v96, no v103.
- Rendimiento inferior a v96 en el conjunto combinado de 205 tareas (177 frente a 180), lo que sugiere regresion en algunas capacidades.
- Vocabulario muy reducido (9.460 tokens), lo que limita la cobertura lexica y el soporte multilingue real.
- No hay datos publicados sobre sesgos, alucinacion o robustez fuera de las tareas sinteticas del proyecto.
- Ausencia total de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), lo que impide comparar con el estado del arte.
- Longitud de contexto no documentada; no apto para tareas de contexto largo sin verificacion previa.
- No hay soporte documentado para tool calling ni function calling, pese a las capacidades neuro-simbolicas internas.
- El formato de pesos es un `.pt` especifico del proyecto, no safetensors ni GGUF; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en produccion.
- La licencia MIT permite uso comercial, pero la falta de evaluacion independiente y el caracter experimental desaconsejan su uso en produccion sin validacion propia.
- El modelo depende de codigo del repositorio GitHub del autor (runtime de descubrimiento de checkpoints), lo que anade acoplamiento a un proyecto personal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-v103
- Modelo base: https://huggingface.co/Kai9987kai/supermix-v102
- Modelo promovido por defecto (v96): https://huggingface.co/Kai9987kai/supermix-v96
- Repositorio GitHub del proyecto: https://github.com/kai9987kai/Supermix
- Commit de integracion del release: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Paper, blog o demo adicionales: no disponibles
