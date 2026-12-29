# LeonidasTGBU/Temple-Tiny-Q389B-NVFP4

## Resumen

Temple-Tiny-Q389B-NVFP4 es una variante cuantizada en NVFP4A16 del checkpoint Temple-Tiny-Q389B-Complete, publicada por el usuario LeonidasTGBU. Se trata de un modelo de generacion de texto derivado del modelo base empero-ai/Qwen3.8-9B-Distill, del que hereda la arquitectura declarada en los metadatos (`qwen3_5_text`) y el tamano nominal de 9B parametros que figura en el nombre del modelo base. El autor lo distribuye como parte de la familia "Temple Models" asociada al ecosistema runa-os.

La contribucion principal de esta variante es la compresion: el repositorio ocupa 10.3 GB y el autor reporta un tamano efectivo de 10.287 GB tras cuantizar 128 capas lineales, con un factor de compresion de 1.74x respecto al checkpoint BF16 y una similitud coseno media de 0.99552 sin deriva detectada (`n_drift=0`). Es relevante ahora porque el autor acompania los pesos con una bateria de benchmarks de particion completa y recibos de verificacion (`verify_ship_gate.py`, estado PASS con 0 fallos), lo que permite evaluar el impacto real de la cuantizacion frente a la version BF16 del mismo checkpoint.

Junto con los pesos se publican variantes y componentes auxiliares: un borrador DFlash-2 para decodificacion especulativa, un sidecar KV-QAT, mecanismos de memoria tipo Engram-v2 y WS-Loop k=3. El modelo esta etiquetado como conversational y `endpoints_compatible`, lo que facilita su despliegue en infraestructuras de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `qwen3_5_text` (derivada de Qwen3.8-9B-Distill); no se detalla la configuracion interna exacta |
| Parametros totales | No disponible con verificacion; el nombre del modelo base indica 9B, pero el autor advierte que el recuento de parametros no esta verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el suite de evaluacion del autor incluye pruebas de horizonte largo de 16K |
| Tipos de cuantizacion | NVFP4A16 (4 bits en pesos con activaciones de 16 bits); etiquetas adicionales: 8-bit, compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Temple-Tiny-Q389B-Complete, que a su vez se construye de forma apilada sobre el modelo base empero-ai/Qwen3.8-9B-Distill. La arquitectura de referencia es `qwen3_5_text`, un transformer de generacion de texto. El autor indica que no hay entrenamiento "from scratch": la variante NVFP4 aplica cuantizacion NVFP4A16 a 128 capas lineales con un coseno medio de 0.99552, y el checkpoint original incluye ajuste supervisado anclado en KL ("Riemann-8K-SFT") con interpolacion de pesos en FP32 (alpha=0.55).

Sobre ese checkpoint base se aplican varias palancas tecnicas documentadas con recibos numericos: un modulo de memoria Engram-v2 con hash cuckoo (`min_cosine=0.35`, ganancia de NLL de +1.8259 respecto a la version aleatoria y +1.0812 causal), un borrador DFlash-2 para decodificacion especulativa que reduce el error cuadratico medio de estados ocultos de 3.53001 a 0.09109, un sidecar KV-QAT (`kv_qat_fhead_sidecar.safetensors`, 13.15 MB, 71 tensores) que rebaja la KL de cuantizacion de 0.156403 a 0.024169, y WS-Loop con k=3 que mejora la NLL de 0.46778 a 0.37243. No se documentan detalles del dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (el autor etiqueta el modelo como conversational y lo evalua con IFEval).
- Razonamiento de conocimiento general: evaluado en ARC-Challenge (57.17% acc_norm) y GPQA-Diamond (43.43% en zero-shot).
- Matematicas: evaluado en GSM8K (84.84% con extraccion flexible).
- Programacion: evaluado en HumanEval+ (71.34% pass@1) y MBPP+ (66.14% pass@1).
- Tool calling / function calling: el autor reporta 100.00% en BFCL con exactitud AST de herramientas, compatible con `endpoints_compatible`.
- Razonamiento de horizonte largo: suite de 16K con resultado de 3/6 (50.00%) en la version NVFP4.
- Mecanismo de memoria tipo Engram-v2 con acceso estrictamente causal (446 hits verificados).
- Decodificacion especulativa mediante el borrador DFlash-2 incluido para acelerar la generacion.
- Cumplimiento de instrucciones: 81.89% en IFEval (prompt_strict).
- Capacidades de vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: el modelo esta etiquetado como conversational y como compatible con endpoints, por lo que puede servirse directamente en una API para dialogos multi-turno con calidad de cumplimiento de instrucciones medida en IFEval (81.89%).
- Generacion de codigo asistida: con 71.34% en HumanEval+ y 66.14% en MBPP+, es adecuado para completar funciones, generar tests o refactorizar en flujos de desarrollo integrados con tool calling.
- Agentes y automatizacion de herramientas: el 100% en BFCL con exactitud AST permite integrarlo en pipelines de agentes que deben emitir llamadas a funciones con argumentos estructuralmente validos.
- Resolucion de problemas matematicos: el 84.84% en GSM8K lo hace util para tutoria educativa y resolucion automatizada de problemas aritmeticos de varios pasos.
- Preguntas y respuestas de conocimiento tecnico: con GPQA-Diamond al 43.43% y ARC-Challenge al 57.17%, puede emplearse como motor de QA en dominios de ciencias, con verificacion humana en los casos de mayor riesgo.
- Despliegue en GPU con memoria limitada: al ocupar 10.287 GB y comprimir 1.74x frente a BF16, cabe en una unica GPU de 16-24 GB para inferencia local o servidores de bajo coste, manteniendo una degradacion minima en las metricas medidas.
- Inferencia acelerada con decodificacion especulativa: el borrador DFlash-2 incluido permite reducir la latencia de generacion en entornos de produccion con alto volumen.
- Procesamiento de contexto de 16K: la suite de horizonte largo del autor reporta 50% de exito, por lo que puede usarse para tareas que requieran ventanas largas con validacion adicional.

## Benchmarks y rendimiento

El autor publica una suite completa comparando el padre Gen-0 (`v1`), la version BF16 (`v2 -Complete`), la version NVFP4 (`v2 -NVFP4`) y una version ternaria (`v2 -Neutrino`).

| Benchmark (particion completa) | Gen-0 / Padre (`v1` p3_wsp) | `v2` BF16 | `v2` NVFP4 | `v2` Neutrino |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 55.55% / 57.42% | 56.83% | 57.17% | 23.12% |
| GPQA-Diamond (198, zeroshot) | 42.93% / 43.43% | 43.94% | 43.43% | 27.78% |
| GSM8K (1319, flexible-extract) | 87.00% / 88.40% | 87.57% | 84.84% | — |
| MATH-500 (500, hendrycks_math500) | — | 50000.00%* | 50000.00%* | — |
| IFEval (541, prompt_strict) | — / 42.88% | 81.52% | 81.89% | — |
| HumanEval+ (164, pass@1) | — | 73.17% | 71.34% | — |
| MBPP+ (378, pass@1) | — | 69.31% | 66.14% | — |
| BFCL (40, Tool AST Exact) | — | 100.00% | 100.00% | 0.00% |
| Coherency-v2 (64 probes, 0 leaks) | — | 63/64 | 61/64 | 3/64 |
| Suite de horizonte largo 16K v2 | — | 4/6 (66.67%) | 3/6 (50.00%) | — |

\* La cifra de MATH-500 figura como 50000.00% en la model card original y es incoherente con una escala porcentual; se reproduce tal cual se publico y debe interpretarse como un error de formato del autor.

Recibos de palancas secuenciales verificados por el autor (sobre el merge v2):

| Palanca | Metrica verificada |
|---|---|
| SFT anclado en KL + soup FP32 | NLL 1.91131 -> 1.79249 (-0.11882), KL=0.05311, alpha=0.55 |
| Engram L2 (visit-0) | NLL on/shuf/off: 0.13257 / 0.44525 / 0.46807 (446 hits) |
| Engram-v2 cuckoo (min_cosine=0.35) | nll_gain +1.8259, causal_gain_vs_shuffled +1.0812 |
| Borrador DFlash-2 | MSE estados ocultos 3.53001 -> 0.09109 |
| KV-QAT sidecar | KL 0.156403 -> 0.024169, draft loss 3.9174 -> 3.4238 |
| WS-Loop k=3 | NLL 0.46778 -> 0.37243, gammas [-0.14985, -0.15092, -0.15228] |
| NVFP4A16 | 10.287 GB, 1.74x, 128 lineales, mean_cos=0.99552, n_drift=0 |
| SuperTern-v3.5 (Neutrino) | 5.920 GB, 3.03x, 200 lineales, mean_cos=0.94736 |
| Ship gate (`verify_ship_gate.py --on`) | PASS, 0 fallos |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 10.287 GB segun el autor, a lo que hay que anadir la cache KV y el overhead del runtime; con cuantizacion NVFP4A16 en pesos y activaciones FP16, el consumo total previsible se situa por encima de los 12 GB.
- GPU recomendadas para servicio en produccion: A100 40GB/80GB, H100 o L40S para mayor throughput y batching concurrente.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 5080/5090) o en 24 GB para dejar margen con contexto largo; en GPUs de 12 GB el margen es muy ajustado.
- Opciones de despliegue: transformers con compressed-tensors (soporte nativo declarado), servidores compatibles con endpoints; vLLM y TGI son opciones habituales para modelos Qwen3.5 cuantizados, aunque el autor no documenta configuraciones concretas para esta variante.
- Latencia y throughput estimados: no disponibles. El autor incluye un borrador DFlash-2 para decodificacion especulativa con el que es razonable esperar mejoras de latencia, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Q389B-NVFP4 | 9B (nominal, derivado de Qwen3.8-9B-Distill) | No disponible (suite 16K) | ARC-C 57.17%, GSM8K 84.84%, HumanEval+ 71.34%, BFCL 100% | Apache-2.0 | Hugging Face |
| Temple-Tiny-Q389B-Complete (BF16) | 9B (nominal) | No disponible (suite 16K) | ARC-C 56.83%, GSM8K 87.57%, HumanEval+ 73.17%, BFCL 100% | Apache-2.0 | Hugging Face (checkpoint padre citado) |
| Temple-Tiny-Q389B-Neutrino (SuperTern-v3.5) | 9B (nominal) | No disponible | ARC-C 23.12%, GPQA-D 27.78%, BFCL 0% | Apache-2.0 | Hugging Face (variante del mismo autor) |
| empero-ai/Qwen3.8-9B-Distill | 9B (nominal) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y la model card advierte explicitamente de no inferir el tamano de los pesos ni la VRAM a partir de el.
- La variante NVFP4 degrada ligeramente frente a BF16 en tareas de codigo (HumanEval+ 71.34% vs 73.17%; MBPP+ 66.14% vs 69.31%), matematicas (GSM8K 84.84% vs 87.57%) y en la suite de horizonte largo 16K (3/6 vs 4/6).
- El resultado de MATH-500 publicado (50000.00%) es incoherente con una escala porcentual y no es utilizable como referencia de rendimiento.
- El tamano de las particiones de evaluacion de BFCL (40 casos) y Coherency-v2 (64 sondas) es reducido, por lo que las cifras asociadas tienen una incertidumbre alta.
- La ausencia de deriva detectada en la cuantizacion (`n_drift=0`, mean_cos=0.99552) se refiere unicamente a la similitud de pesos, no garantiza ausencia de degradacion en tareas concretas fuera de la suite evaluada.
- El repositorio acaba de publicarse (2026-12-29), con 0 descargas y 0 likes; no existe validacion independiente de los resultados.
- Los idiomas soportados no estan declarados; las evaluaciones publicadas solo cubren tareas en ingles, por lo que el rendimiento en castellano es desconocido.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base (empero-ai/Qwen3.8-9B-Distill) tiene licencia no disponible en la informacion proporcionada; conviene verificar la cadena de licencias antes de desplegarlo en produccion.
- Riesgo de alucinacion no cuantificado en la model card; el modelo deberia acompanarse de verificacion humana en aplicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-NVFP4
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Checkpoint padre citado: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Complete
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada.
