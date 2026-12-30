# LeonidasTGBU/Temple-Tiny-Dory2-4B-Complete

## Resumen

Temple-Tiny-Dory2-4B-Complete (v2) es un modelo de generacion de texto publicado por el autor LeonidasTGBU dentro de la familia Temple Models y del ecosistema Runa-OS. El nombre y los tags indican una arquitectura Dory2 de aproximadamente 4B de parametros (según la nomenclatura del repo, no verificada), distribuida en formato BF16 completo con un tamaño de repo de 18,4 GB. El modelo incorpora un conjunto de tecnicas propietarias identificadas por el autor: Cuckoo Engram-v2, DFlash-2 (drafter para decodificacion especulativa), KV-QAT (cuantizacion de la cache KV en INT4), WS-Loop k=3 CLR y variantes cuantizadas NVFP4A16 y SuperTern-v3.5.

Su relevancia inmediata es de caracter experimental: es un lanzamiento muy reciente (creado el 27 de diciembre de 2026, actualizado el 29 de diciembre de 2026) con una adopcion minima (65 descargas, 0 likes) y una model card centrada en resultados de un suite de benchmarks propio. El autor publica cifras de evaluacion comparando tres variantes (BF16, NVFP4 y Neutrino) y reporta un "Fail-Closed Ship Gate" con 0 fallos, pero no documenta arquitectura, datos de entrenamiento ni idiomas soportados en la informacion disponible.

El interes practico para desarrolladores reside en las tecnicas de compresion y aceleracion integradas (KV-QAT, decodificacion especulativa DFlash-2, cuantizacion ternaria SuperTern-v3.5) y en su licencia Apache 2.0, permisiva para uso comercial, aunque la ausencia de documentacion tecnica detallada limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2 (familia Dory2-4B); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4B segun nomenclatura del repo (no verificado; el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la suite de evaluacion incluye un "16K Long-Horizon Suite v2", lo que sugiere soporte de al menos 16K, pero no esta confirmado) |
| Tipos de cuantizacion | BF16 (variante Complete), NVFP4A16 (variante NVFP4, 4.171 GB), SuperTern-v3.5 vq4d_256 (variante Neutrino, 2.523 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); sidecar adicional `sidecars/kv_qat_fhead_sidecar.safetensors` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El identificador "Dory2-4B" y los tags sugieren una arquitectura propia denominada Dory2, de aproximadamente 4B de parametros, pero no hay especificacion tecnica publicada en la informacion disponible.

El autor si detalla un conjunto de "palancas" tecnicas incrementales aplicadas sobre el modelo base, con metricas de validacion: Cuckoo Engram-v2 (una capa de memoria o embedding con `nll_gain=+2.2147` y `causal_gain_vs_shuffled=+0.1028`); DFlash-2, un drafter para decodificacion especulativa con reduccion de MSE de 13.30340 a 2.55654 y coseno de 0.8828; KV-QAT Fixed-Well INT4 para cuantizar la cache KV, acompañado de un sidecar en safetensors; WS-Loop k=3 CLR con reduccion de NLL de 0.95749 a 0.92220; y dos esquemas de cuantizacion de pesos: NVFP4A16 (342 capas lineales, coseno medio 0.99560, factor de reduccion 1.97x) y SuperTern-v3.5 vq4d_256 (443 capas lineales, coseno medio 0.94686, factor de reduccion 3.26x). El autor reporta que el "Fail-Closed Ship Gate" (`verify_ship_gate.py --on`) pasa con 0 fallos.

## Capacidades

- Generacion de texto en ingles, segun los benchmarks publicados (ARC-Challenge, GSM8K, MATH-500, IFEval, HumanEval+, MBPP+).
- Razonamiento de sentido comun y conocimiento general: ARC-Challenge 45,73% y GPQA-Diamond 28,28% en la variante BF16.
- Matematicas: GSM8K 61,71% y MATH-500 28,40% en BF16.
- Generacion de codigo: HumanEval+ 35,37% pass@1 y MBPP+ 37,57% pass@1 en BF16.
- Seguimiento de instrucciones: IFEval 24,95% prompt_strict en BF16.
- Tool calling / function calling: BFCL 95,00% Tool AST Exact en BF16 (72,50% en NVFP4, 2,50% en Neutrino).
- Coherencia en conversacion: 52/64 probes con 0 fugas en Coherency-v2 (BF16 y NVFP4).
- Decodificacion especulativa integrada mediante el drafter DFlash-2.
- Capacidades multilingues: no disponibles (idiomas no declarados en la model card).
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion en produccion: el modelo publica tres variantes (BF16, NVFP4A16 y SuperTern vq4d_256) con metricas de fidelidad (coseno medio 0.99560 y 0.94686) y de rendimiento por benchmark, lo que permite comparar directamente el impacto de la cuantizacion sobre tareas de codigo (HumanEval+ cae de 35,37% a 23,78% en NVFP4) y de tool calling (BFCL cae de 95% a 72,50%).
- Agentes con tool calling en entornos controlados: el BFCL de 95,00% Tool AST Exact en BF16 es el punto fuerte del modelo y lo hace adecuado para prototipos de agentes que invocan funciones estructuradas, siempre que se use la variante BF16.
- Generacion de codigo asistida en pipelines internos: con 35,37% en HumanEval+ y 37,57% en MBPP+, puede emplearse como generador de borradores de codigo o completado en IDE con revision humana obligatoria, no como sustituto de un modelo de codigo especializado.
- Resolucion de problemas aritmeticos de nivel escolar: GSM8K de 61,71% lo hace util en aplicaciones educativas o de tutorizacion donde se requieran respuestas explicadas paso a paso en tareas de aritmetica basica.
- Investigacion sobre decodificacion especulativa: el drafter DFlash-2 incluido y sus metricas (MSE 13.30340 a 2.55654, coseno 0.8828) permiten reproducir y medir ganancias de velocidad en inferencia especulativa.
- Prototipado de sistemas de memoria o "engrams": la capa Cuckoo Engram-v2 con ganancia de NLL documentada (+2.2147) sirve como caso de estudio para experimentar con mecanismos de memoria externa en modelos de lenguaje.
- Despliegue en hardware con VRAM limitada: la variante Neutrino (2.523 GB) permite cargar el modelo en GPUs consumer o incluso CPU, a costa de una perdida severa de calidad (ARC-Challenge cae a 26,62% y BFCL a 2,50%).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (suite "Full-Split Expanded Benchmark Suite v2"):

| Benchmark | v2 BF16 (Complete) | v2 NVFP4 | v2 Neutrino |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 45,73% | 44,97% | 26,62% |
| GPQA-Diamond (198, zeroshot) | 28,28% | 25,25% | 18,18% |
| GSM8K (1319, flexible-extract) | 61,71% | 54,21% | no disponible |
| MATH-500 (500) | 28,40% | 26,40% | no disponible |
| IFEval (541, prompt_strict) | 24,95% | 25,14% | no disponible |
| HumanEval+ (164, pass@1) | 35,37% | 23,78% | no disponible |
| MBPP+ (378, pass@1) | 37,57% | 31,48% | no disponible |
| BFCL (40, Tool AST Exact) | 95,00% | 72,50% | 2,50% |
| Coherency-v2 (64 probes, 0 leaks) | 52/64 | 52/64 | 13/64 |
| 16K Long-Horizon Suite v2 | 0/6 | 0/6 | no disponible |

No hay comparacion con modelos de terceros en la informacion disponible. Los datos proceden exclusivamente de la model card del autor y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM para la variante BF16: el autor declara 8.232 GB de pesos, por lo que se necesitan aproximadamente 9-10 GB de VRAM en inferencia (pesos mas cache KV y overhead de runtime).
- VRAM para la variante NVFP4A16: 4.171 GB de pesos (1,97x mas pequeña), aproximadamente 5-6 GB de VRAM estimados.
- VRAM para la variante Neutrino SuperTern-v3.5: 2.523 GB de pesos (3,26x mas pequeña), aproximadamente 3-4 GB de VRAM estimados.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamaño, la variante BF16 cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) y en datacenter (A100, H100, L40S); la variante NVFP4 es apta para GPUs de 6-8 GB; la variante Neutrino puede ejecutarse incluso en CPU o GPUs de 4 GB.
- Opciones de despliegue: la libreria declarada es transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. La cuantizacion NVFP4 requiere soporte de dicha precision, limitado a GPUs recientes (Blackwell y, parcialmente, Hopper).
- Latencia y throughput: no disponibles. La presencia del drafter DFlash-2 sugiere aceleracion por decodificacion especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Por tamaño (aproximadamente 4B), los candidatos naturales serian modelos abiertos de la clase 3-4B como Qwen2.5-3B, Llama 3.2 3B o Gemma 2 2B, pero la informacion disponible no incluye sus resultados bajo la misma suite, por lo que la comparacion directa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Tiny-Dory2-4B-Complete | ~4B (no verificado) | no disponible | Apache 2.0 | Hugging Face (65 descargas) |
| Alternativas 3-4B de referencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion insuficiente: la model card no especifica arquitectura, datos de entrenamiento, idiomas ni longitud de contexto, lo que impide validar muchas de sus afirmaciones tecnicas.
- Resultados de benchmarks no verificados e inferidos por el propio autor: las cifras proceden exclusivamente de la model card, sin evaluacion independiente.
- Rendimiento debil en contexto largo: 0/6 en el 16K Long-Horizon Suite v2 en BF16 y NVFP4, lo que indica fallos completos en tareas de razonamiento de largo alcance.
- Seguimiento de instrucciones limitado: IFEval 24,95% prompt_strict en BF16, bajo para aplicaciones que dependan de formatos estrictos.
- Codigo y matematicas modestos: HumanEval+ 35,37% y MATH-500 28,40% en BF16; no apto para tareas de programacion o matematicas avanzada sin revision.
- Degradacion severa por cuantizacion extrema: la variante Neutrino cae a 2,50% en BFCL y 26,62% en ARC-Challenge, lo que la hace inutilizable para tool calling.
- Riesgo de alucinacion: no disponible; el autor reporta 0 fugas en Coherency-v2, pero no hay evaluacion de veracidad factual.
- Sesgos: no disponibles en la informacion proporcionada.
- Adopcion y mantenimiento: 65 descargas, 0 likes, creado el 27 de diciembre de 2026; el modelo es experimental y podria cambiar o desaparecer.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones adicionales declaradas.
- Advertencia del propio Hugging Face: el recuento de parametros no esta verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-Complete
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
