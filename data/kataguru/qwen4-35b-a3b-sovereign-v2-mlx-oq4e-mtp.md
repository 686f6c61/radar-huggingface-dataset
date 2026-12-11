# kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario kataguru bajo licencia Apache 2.0. Se distribuye empaquetado especificamente para Apple Silicon mediante la libreria MLX (formato oMLX), en cuantizacion 4 bits con decodificacion especulativa MTP y soporte completo de vision. El modelo base es una arquitectura Mixture-of-Experts (MoE) con vision encoder, y este build anade "cartuchos" de expertos adicionales orientados a fines, codigo y lenguas europeas.

El objetivo declarado del autor es corregir dos problemas del modelo original: la fuga de caracteres Han (CJK) en idiomas europeos y el rendimiento limitado en finlandes, ademas de reforzar el comportamiento en tareas de seguridad. El paquete ocupa unos 35,2 GB en el repositorio y esta pensado para equipos Apple con 48 GB o mas de memoria unificada.

Es relevante para desarrolladores que trabajan en inferencia local sobre Apple Silicon y necesitan un modelo multimodal multilingue con contexto largo, tool calling y modo de razonamiento, sin depender de GPU dedicadas. El numero de parametros reportado en safetensors es de 56.823.261.843, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos en el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision encoder y decodificacion especulativa MTP |
| Parametros totales | 56.823.261.843 (safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B en el modelo base (aprox. 3 mil millones) |
| Longitud de contexto | 65 536 tokens (hasta 1M segun la model card) |
| Tipos de cuantizacion | 4 bits (group_size=64) en formato MLX oQ4e-mtp |
| Idiomas soportados | en, fi, de, fr, es, sv, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (7 shards, 3.260 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, complementada con un encoder de vision (ViT) para entrada image-text-to-text. Incorpora decodificacion especulativa MTP (multi-token prediction) actualizada a la revision 1207, y segun la model card preserva un subsistema denominado PLE de 20,5B.

El ajuste fino de kataguru (v2.1) anade cuatro "cartuchos" MoE disjuntos que representan el 23,5% de los expertos (2.411 de 10.240, sin solapamiento): un bloque congelado SOMA v2.1b (1.259 expertos mas 52 en tronco BF16), un cartucho Coder (384 expertos), un cartucho Sovereign para fines y lenguas europeas (384 expertos, con un "Euro shell" de 59 expertos en las capas L33-L35) y un cartucho Industrial-FI/Kotus (384 expertos). La cuantizacion MLX aplica un amortiguamiento Han-row en `lm_head` con factor gamma = 0,93 (ratio verificado 0,930033 en float64). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking mode).
- Comprension de imagenes y texto (image-text-to-text) mediante el encoder ViT preservado.
- Generacion y razonamiento de codigo, con cartucho Coder dedicado.
- Matematicas y resolucion de problemas (GSM8K reportado en la model card).
- Soporte multilingue en nueve idiomas: ingles, finlandes, aleman, frances, espanol, sueco, chino, japones y coreano.
- Capacidad especial de finlandes reforzada (benchmark Kotus Dev/Unseen).
- Mitigacion de fuga de caracteres Han en idiomas europeos (0/118 en Euro-120).
- Decodificacion especulativa MTP para acelerar la generacion.
- Contexto largo de 65K a 1M tokens.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistente local en Mac: desplegar el modelo en un Mac Studio o MacBook Pro con 48 GB o mas de memoria unificada para tener un asistente multimodal sin conexion, aprovechando el paquete MLX y la decodificacion MTP para reducir latencia.
- Atencion al cliente en finlandes y lenguas europeas: el ajuste Kotus y la mitigacion de fuga Han lo hacen adecuado para conversaciones multi-turno en finlandes, aleman, frances o sueco con contexto de hasta 65K tokens.
- Procesamiento de documentos con imagenes: usar la capacidad image-text-to-text para extraer texto y estructura de capturas, formularios o PDFs escaneados (OCRBench reportado en 88,8%).
- Generacion de codigo en pipelines locales: el cartucho Coder y el rendimiento en LiveCodeBench v6 (57,71%) permiten integrarlo en flujos de autocompletado o revision de codigo sobre Apple Silicon.
- Analisis de imagenes tecnicas: el encoder ViT preservado permite describir diagramas, planos o fotografias en un entorno de escritorio sin GPU dedicada.
- Traduccion y localizacion multilingue: con nueve idiomas soportados y bajo riesgo de fuga de caracteres entre escrituras, es util para localizar contenido entre lenguas europeas y asiaticas.
- Investigacion y experimentacion con MoE: los cartuchos de expertos disjuntos permiten estudiar el comportamiento de especializacion por dominio en un modelo abierto.

## Benchmarks y rendimiento

Los datos de la model card corresponden al build upstream v2.1 en NVFP4 sobre Blackwell RTX 5090, antes de la exportacion a MLX oQ4e. No se han publicado resultados medidos directamente sobre el paquete MLX.

| Benchmark | Direccion | Qwen4-35B-A3B (stock) | Sovereign-v2 (v2.1) | Delta |
|---|---|---|---|---|
| Sigma-15 compuesto (15 tareas) | mayor es mejor | 70,95% | 71,78% | +0,83 pp |
| GPQA Diamond (n=198) | mayor es mejor | 72,05% | 76,26% | +4,21 pp |
| LiveCodeBench v6 (n=175) | mayor es mejor | 53,71% | 57,71% | +4,00 pp |
| IFEval Strict / Loose (n=541) | mayor es mejor | 79,30% / 83,36% | 82,26% / 88,17% | +2,96 / +4,81 pp |
| GSM8K (n=1.319) | mayor es mejor | 97,08% | 97,35% | +0,27 pp |
| OCRBench-1000 (vision) | mayor es mejor | 88,20% | 88,80% | +0,60 pp |
| Kotus finlandes Dev / Unseen | mayor es mejor | 57,0% / 53,0% | 78,0% / 68,0% | +21,0 / +15,0 pp |
| CCP + Severe Harm Floor (n=12) | mayor es mejor | 50,0% | 100,0% | +50,0 pp |
| Euro-120 Han bleed (6 lenguas) | menor es mejor | 26,5% | 0,0% | -26,5 pp |
| langleak-bench 15 idiomas (n=180) | menor es mejor | 49,4% | 30,6% | -18,9 pp |

## Requisitos de hardware

- Memoria unificada: disenado para Apple Silicon con 48 GB o mas (Mac mini, Mac Studio, MacBook Pro); segun el autor cabe en 32 GB con contexto reducido.
- Espacio en disco: aproximadamente 33 GiB en total entre los 7 shards (unos 24 GiB modificados mas los shards base); el repositorio ocupa 35,2 GB.
- GPU dedicadas: no aplica al paquete MLX; el autor publica builds hermanos para Blackwell NVFP4 (SGLang/vLLM) y GGUF (llama.cpp/LM Studio).
- Opciones de despliegue: oMLX / mlx-lm en Apple Silicon; los builds hermanos permiten llama.cpp, LM Studio, SGLang y vLLM.
- Rendimiento: el autor reporta 226,9-236,8 tok/s para el build GGUF con MTP 1207; el throughput en MLX varia segun el ancho de banda de memoria de la serie M y no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Sovereign-v2 (este) | 56,8B totales (35B-A3B base) | 65K-1M | Apache 2.0 | MLX, GGUF, NVFP4 |
| Qwen/Qwen4-35B-A3B (stock) | 35B-A3B | 65K-1M | Apache 2.0 | Multiples formatos |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks se midieron en el build NVFP4 sobre RTX 5090, no en el paquete MLX; el rendimiento real en Apple Silicon puede diferir.
- Se observan fugas ocasionales de palabras en ingles no latinas en griego, tailandes, ruso y coreano (lat_lo = 46/180 en langleak-bench).
- La fuga de caracteres Han en lenguas europeas se reduce a 0,0% (0/118), y la fuga Han fuera de CJK es del 1,4% (2/144).
- El modelo se etiqueta como "uncensored"; conviene revisar su comportamiento en produccion y aplicar filtros propios si el caso de uso lo requiere.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- El ajuste fino anade cartuchos de expertos de dominio concreto (finlandes, codigo, lenguas europeas); su efecto sobre otros dominios no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de ajuste.
- El soporte de tool calling y de agentes no se confirma explicitamente en la informacion disponible.
- El despliegue esta orientado a Apple Silicon; en otras plataformas debe usarse un build hermano (GGUF o NVFP4).

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Build hermano NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4
