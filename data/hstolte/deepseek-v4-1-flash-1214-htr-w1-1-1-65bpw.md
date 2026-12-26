# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw

## Resumen
DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw es una cuantizacion de precision mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. El modelo mantiene la arquitectura MoE completa (549B parametros segun la model card) con 14 capas MoE reforzadas en precision y un compresor "Engram" de 196,6B, empaquetado a 1,65 bits por peso (bpw) en safetensors con un formato propio denominado HTR-W1.1.

La relevancia de esta publicacion radica en su objetivo de despliegue: cabe integramente en los 128 GB de memoria unificada de un AMD Strix Halo con 1M de contexto, mediante un runtime propio en C++20 (HTR-Loom-Serve-DeepSeek) que no usa PyTorch, Python ni llama.cpp. Incorpora decodificacion especulativa DSpark-5, cache de prefijos en RAM y NVMe, y soporte de tool calling con etiquetas DSML.

Incluye capacidades de imagen-texto-a-texto segun el pipeline declarado, si bien la model card se centra en generacion de codigo, contexto largo y despliegue en hardware RDNA 2.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformador disperso) con 80 pools enrutados y 6 pools draft; empaquetado Wave32-SoA para gfx1151 |
| Parametros totales | 549B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HTR-W1.1 a 1,65 bpw promedio; mezcla K5/K4 en backbone denso, K1.75 (k4=7) y K3.00 (k4=12) en capas MoE reforzadas; lm4 en Engram |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados (formato HTR-W1.1 propio, no compatible con GGUF, BF16/FP8 estandar ni Transformers) |

## Arquitectura y entrenamiento
El checkpoint deriva de DeepSeek-V4.1-Flash-1214, un MoE de 549B parametros con mecanismo de atencion completo para 1M de tokens. La cuantizacion emplea calibracion Fisher para identificar las 14 capas MoE enrutadas de mayor curvatura (L01, L23, L27, L29-L39) y aplicarles una asignacion asimetrica de precision: media K1,59 en w13 y K2,37 en w2, introduciendo los formatos K1.75 (k4=7) y K3.00 (k4=12). Las 26 capas restantes son identicas byte a byte a la variante de 1,55 bpw.

El runtime asociado (HTR-Loom-Serve-DeepSeek) implementa kernels Low-IR nativos para Wave32-SoA en gfx1151 (RDNA 3.5/2.4), con decodificacion especulativa DSpark-5 Dynamic Tree-Shrink DP, cache de prefijos en RAM (256 MiB) y en NVMe Tier-2 O_DIRECT (32 GiB), y una cache W-TinyLFU para Engram de 1.024 MiB con 6,15M filas. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo Python, con rendimiento medido en HumanEval+ del 95,73%.
- Contexto largo de hasta 1.048.576 tokens con cache de prefijos para reutilizacion.
- Tool calling mediante etiquetas DSML, con soporte de API OpenAI y Anthropic sobre HTTP/SSE.
- Capacidades de imagen-texto-a-texto segun el pipeline declarado en la model card.
- Multilingue en ingles, chino y otros idiomas.
- Decodificacion especulativa integrada (DSpark-5) para acelerar la inferencia.
- Ejecucion de tareas de terminal y agentes multi-paso (evaluado en Terminal-Bench 2.1 y ToolEval).

## Casos de uso
- Generacion de codigo en produccion: el modelo alcanza 95,73% en HumanEval+ y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para revisiones automaticas, generacion de parches y ejecucion de comandos en terminal mediante el runtime HTR-Loom con API compatible con OpenAI.
- Analisis de repositorios completos: con 1M de contexto y cache de prefijos en NVMe, se pueden procesar codebases enteras en una sola sesion sin truncar archivos.
- Agentes autonomos de terminal: Terminal-Bench 2.1 con 75% de exito en el escenario S1 indica viabilidad para tareas de administracion de sistemas y automatizacion de shell.
- Asistentes de larga duracion en local: la cache de prefijos de 32 GiB en NVMe permite mantener conversaciones persistentes en un unico equipo Strix Halo sin depender de la nube.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text habilita extraccion de informacion de capturas, diagramas y documentos escaneados combinados con contexto textual extenso.
- Despliegue en hardware de consumo de gama alta: al caber en 128 GB de memoria unificada, es adecuado para estaciones de trabajo con Radeon 8060S para prototipado de investigacion en IA open source.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| QuantMark Top-1 exacto | 81,88% | fp64, leaderboard de 46 modelos |
| QuantMark KL | 0,2160 | KL de vocabulario completo en fp64 |
| KLD4 KL (6 dominios) | -11,0% vs HTR 1,55; -35,5% vs SAGE-REXL3 1,55; -42,6% vs Mia EXL3 1,55; -50,4% vs tekosML EXL3 1,60 | Reduccion relativa |
| HumanEval+ | 95,73% (157/164) | |
| AA-LCR | 84,0% (84/100) | 0 bucles |
| Terminal-Bench 2.1 S1 | 75,0% (6/8) | |
| ToolEval Standard-69 | 91/100 | |

Rendimiento de inferencia medido en Strix Halo (128 GB): 52,3 tok/s en decodificacion, 1.161 tok/s de prefill con prompt de 4K y Engram en NVMe en frio. En generacion de codigo Python con 1M de contexto via HTTP: 39,8 tok/s greedy y 37,5 tok/s a temperatura 1,0 en 8 prompts end-to-end. Arranque completo con 1M de contexto x 2 slots y DSpark-5: 28,9 s.

## Requisitos de hardware
- VRAM/memoria unificada: 114,45 GiB de pesos (112,27 GiB en slabs GPU + 96 MiB de cache de embeddings), disenados para 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo con Radeon 8060S (gfx1151, RDNA 2.4). No se documenta soporte para GPUs NVIDIA ni otras arquitecturas.
- No cabe en GPUs de consumo convencionales con 24 GB o menos.
- Despliegue: exclusivamente mediante HTR-Loom-Serve-DeepSeek (C++20, sin Docker, PyTorch ni Python en el servidor). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Almacenamiento: se recomienda NVMe para la cache de prefijos Tier-2 (32 GiB) y Engram lm4.
- Latencia/throughput: 52,3 tok/s de generacion y 1.161 tok/s de prefill segun mediciones del autor; sobrecarga de kernels k4=7 y k4=12 del 1,5% al 3,1% respecto a la variante de 1,55 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Rendimiento clave |
|---|---|---|---|---|---|
| HTR-W1.1 1,65 bpw (este) | 549B MoE | 1M | 114,45 GiB | MIT | QuantMark Top-1 81,88%, KL 0,2160 |
| HTR 1,55 bpw | 549B MoE | 1M | no disponible | MIT | KLD4 KL un 11% peor que este |
| SAGE-REXL3 1,55 | no disponible | no disponible | 298,3 GiB | no disponible | Top-1 81,74%, KL 0,2225 |
| Mia EXL3 1,55 | no disponible | no disponible | no disponible | no disponible | KLD4 KL un 42,6% peor que este |
| tekosML EXL3 1,60 | no disponible | no disponible | no disponible | no disponible | KLD4 KL un 50,4% peor que este |

## Limitaciones y advertencias
- Compatibilidad: el formato HTR-W1.1 requiere un runtime especifico (HTR-Loom-Serve-DeepSeek). llama.cpp, vLLM, TGI y Transformers no pueden cargar estos pesos, lo que limita severamente la portabilidad.
- Hardware: disenado para Strix Halo (gfx1151); no hay soporte documentado para CUDA ni ROCm estandar.
- Licencia MIT declarada, pero el modelo base y las condiciones de uso derivadas deben verificarse en el repositorio de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Riesgo de alucinacion propio de modelos cuantizados extremadamente (1,65 bpw): aunque los benchmarks muestran buena fidelidad, la cuantizacion a menos de 2 bits puede degradar tareas fuera de los dominios calibrados.
- Sesgos y limitaciones de idioma: solo se declaran en, zh y multilingual; no hay evaluacion especifica para castellano.
- La cuantizacion Fisher esta optimizada para el modelo base concreto; no es transferible a otros checkpoints.
- Ejecucion en CUDA con utilidades estandar como Engram NVMe o DSpark-5 no disponible fuera del runtime propio.

## Enlaces
- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Commit del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/commit/f5534b5
- Benchmarks y reproduccion: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- QuantMark: https://github.com/kindlingai/quantmark
- PR de QuantMark: https://github.com/kindlingai/quantmark/pull/22
- Variante 1,55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
