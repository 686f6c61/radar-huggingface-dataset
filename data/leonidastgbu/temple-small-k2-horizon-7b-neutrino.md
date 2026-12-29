# LeonidasTGBU/Temple-Small-K2-Horizon-7B-Neutrino

## Resumen

Temple-Small-K2-Horizon-7B-Neutrino es una variante cuantizada y destilada del modelo base IFM/K2-Horizon-7B, publicada por el usuario LeonidasTGBU bajo la licencia Apache 2.0. Se trata de un ajuste fino orientado a conversacion y despliegue eficiente, que combina capas LoRA, un modulo Engram v2, un drafter DFlash-2 con KV-QAT y una cuantizacion ternaria propia denominada SuperTern-v3.5 (vq4d_256) aplicada sobre 252 capas lineales.

El modelo resuelve el problema de servir un modelo de aproximadamente 7.000 millones de parametros en entornos con memoria limitada: la variante Neutrino ocupa 5,952 GB en disco con una compresion de 3,02x respecto a los pesos originales y un error coseno medio de 0,94745 frente a la referencia en BF16. Ademas, integra un motor de bucle WS-Loop (k=3) y cuantizacion KV-QAT calibrada para reducir el coste de inferencia en contexto largo.

Su relevancia ahora radica en que demuestra un flujo completo de "ship gate" reproducible: los receipts de evaluacion, las verificaciones de SHA-256 y los resultados de benchmarks estan empaquetados en el repositorio. No obstante, los datos publicados muestran una degradacion notable frente a la referencia en BF16 en varias tareas, lo que la convierte en una variante para escenarios de inferencia restringida mas que en un reemplazo general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (k2_horizon) con componentes adicionales: LoRA Riemann-8K, Engram v2, drafter DFlash-2 y motor WS-Loop |
| Parametros totales | 3.844.374.528 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la suite incluye una prueba de horizonte largo de 16K |
| Tipos de cuantizacion | SuperTern-v3.5 (vq4d_256, ternaria), NVFP4A16, BF16 en la referencia de evaluacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,1 GB; variante Neutrino de 5,952 GB) |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B como base e incorpora un conjunto de mejoras secuenciales descritas por el autor como "levers v2 complete": un ajuste Riemann-8K KL-LoRA fusionado mediante FP32 Soup Merge (alpha=0,55, delta_test_nll=-0,08495, true_test_kl=0,08259), una compuerta L2 Engram v2 cuya verificacion de ablacion muestra que la condicion "on" rinde mejor que la aleatorizada ("shuf") y que la desactivada ("off"), un drafter DFlash-2 con sidecar KV-QAT calibrado y un motor WS-Loop con k=3, y finalmente la cuantizacion NVFP4A16 sin deriva (n_drift=0) mas SuperTern-v3.5 Neutrino.

La cuantizacion Neutrino aplica una esquema ternario vectorial (vq4d_256) a 252 matrices lineales, alcanzando 5,952 GB de pesos, una compresion de 3,02x y una similitud coseno media de 0,94745 respecto a la referencia. El autor no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; todos esos datos figuran como no disponibles. El repositorio incluye el codigo personalizado requerido (etiqueta custom_code) y receipts JSON con verificaciones SHA-256 para reproducir el ship gate.

## Capacidades

- Generacion de texto conversacional y razonamiento general; en GPQA-Diamond alcanza 41,92% en la version BF16 v2 Complete y 25,76% en Neutrino.
- Resolucion de problemas matematicos de nivel escolar: GSM8K registra 86,35% en BF16 y 82,26% en NVFP4.
- Generacion de codigo: HumanEval+ obtiene 68,90% pass@1 en BF16 y 62,80% en NVFP4; MBPP+ alcanza 70,37% y 67,99% respectivamente.
- Tool calling / function calling: BFCL Tool-Calling con 100,00% en base, BF16 y NVFP4.
- Seguimiento de instrucciones: IFEval con 72,64% prompt-strict y 80,82% inst-strict en BF16.
- Razonamiento multimodal: no disponible; el modelo es solo de texto.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Evaluacion de coherencia: Coherency v2 con 81,25% en BF16 y 0 fugas detectadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno y alcanza 100% en BFCL Tool-Calling, por lo que puede gestionar dialogos con invocacion de herramientas (consultas a CRM, verificacion de pedidos) en un servicio con GPU de memoria moderada.
- Asistente de codigo en pipelines de CI/CD: con 68,90% pass@1 en HumanEval+ puede automatizar tareas de generacion y correccion de fragmentos de codigo en revisiones de pull requests, aunque conviene validar en tareas propias dado el descenso frente al base.
- Tutoria y resolucion de problemas matematicos: el 86,35% en GSM8K lo hace apto para asistentes educativos que resuelven problemas aritmeticos de varios pasos con explicacion.
- Agentes con razonamiento de varios pasos: la integracion de WS-Loop (k=3) y del drafter DFlash-2 permite encadenar llamadas a herramientas y pasos intermedios con menor latencia que una decodificacion autoregresiva estandar.
- Despliegue en edge o servidores con VRAM limitada: la variante Neutrino de 5,952 GB cabe en GPUs consumer de 16 GB en BF16 o en menos con NVFP4, lo que viabiliza inferencia local para prototipos internos.
- Clasificacion y evaluacion de instrucciones: el 80,82% inst-strict en IFEval lo hace util para tareas de normalizacion de formularios, extraccion estructurada y validacion de instrucciones en entornos controlados.
- Analisis de documentos hasta 16K tokens: la suite de horizonte largo (16K, puntuacion 25,00% en NVFP4) sugiere capacidad para resumenes y extraccion en documentos extensos, aunque con rendimiento limitado.

## Benchmarks y rendimiento

| Benchmark (split completo) | Base (base_native) | v2 Complete (BF16) | v2 Super (NVFP4) | v2 Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 54,86% | 56,14% | 54,78% | 23,04% |
| GPQA-Diamond (198, acc) | 38,89% | 41,92% | 39,90% | 25,76% |
| GSM8K (1319, strict-match) | 86,88% | 86,35% | 82,26% | no disponible |
| IFEval (541, prompt-strict / inst-strict) | 76,34% / 83,57% | 72,64% / 80,82% | 65,25% / 74,94% | no disponible |
| HumanEval+ (164, pass@1) | 75,61% | 68,90% | 62,80% | no disponible |
| MBPP+ (378, pass@1) | 70,63% | 70,37% | 67,99% | no disponible |
| BFCL Tool-Calling (40) | 100,00% | 100,00% | 100,00% | no disponible |
| Coherency v2 (64 probes, leaks) | 89,06% (0) | 81,25% (0) | 76,56% (0) | smoke=False |
| 16K Long-Horizon (tiny, 4 familias) | 37,50% | 12,50% | 25,00% | no disponible |

El patron observado es que la version BF16 v2 Complete mejora sobre el base en ARC-Challenge (+1,28 puntos) y GPQA-Diamond (+3,03 puntos), pero pierde rendimiento en HumanEval+ (-6,71 puntos), IFEval y 16K Long-Horizon. La cuantizacion NVFP4 anade una caida adicional de entre 2 y 6 puntos en varias tareas, y la SuperTern-v3.5 Neutrino degrada gravemente ARC-Challenge (23,04%) y GPQA-Diamond (25,76%), ademas de marcar "smoke=False" en Coherency v2, lo que indica que no supera la prueba de humo de coherencia en esa configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,1 GB en el repo (5,952 GB en Neutrino SuperTern-v3.5); en BF16 se aproxima a 14-15 GB considerando pesos y KV cache.
- GPU recomendadas: para BF16, A100 40GB o H100; para NVFP4 o SuperTern, RTX 4090/4080 (16 GB) y GPUs profesionales como L40S; la variante Neutrino puede caber incluso en GPU de 8-12 GB con soporte del backend.
- Cabe en GPU consumer: si, en modelos con >=12 GB para la variante Neutrino; en BF16 requiere >=16 GB.
- Opciones de despliegue: transformers con codigo personalizado (etiqueta custom_code); se menciona un motor propio WS-Loop y un drafter DFlash-2 que sugiere integracion en un runtime propietario. No se indica soporte de vLLM, llama.cpp, Ollama o TGI; GGUF no disponible.
- Latencia y throughput: no disponibles. La inclusion de WS-Loop k=3 y DFlash-2 indica una intencion de acelerar la decodificacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Temple-Small-K2-Horizon-7B-Neutrino | 3,84 mil millones (metadatos Hub) | no disponible (prueba 16K) | Apache 2.0 | Hugging Face | Variante cuantizada SuperTern-v3.5 |
| IFM/K2-Horizon-7B (modelo base) | ~7 mil millones (segun nombre) | no disponible | no disponible | Hugging Face | Referencia BF16 con mejor rendimiento general |
| Modelos 7B tipo Llama 3.1 / Qwen2.5 en cuantizacion ternaria | ~7 mil millones | 8K-128K | licencias especificas | Hugging Face | No hay datos comparativos directos en la informacion proporcionada |

El unico comparable documentado es el modelo base IFM/K2-Horizon-7B, con el que se comparan todos los benchmarks. No se dispone de datos para situar la variante frente a alternativas de otros fabricantes; se indica "no disponible" para una comparativa numerica con ellos.

## Limitaciones y advertencias

- Degradacion severa en la variante Neutrino: ARC-Challenge baja de 56,14% a 23,04% y GPQA-Diamond de 41,92% a 25,76%; ademas, Coherency v2 marca "smoke=False", por lo que esta configuracion no es apta para tareas de razonamiento o produccion general.
- El ajuste v2 Complete (BF16) pierde rendimiento en codigo (HumanEval+ -6,71 puntos) y en horizonte largo (16K Long-Horizon de 37,50% a 12,50%) respecto al base, lo que sugiere sobreajuste al dominio conversacional.
- La cuantizacion NVFP4 reduce entre 2 y 6 puntos en varios benchmarks, especialmente en IFEval y HumanEval+.
- No se documentan idiomas soportados, composicion del dataset ni datos de sesgo; el comportamiento fuera del dominio evaluado es incierto.
- La licencia Apache 2.0 permite uso comercial, pero la presencia de codigo personalizado y de un motor propietario WS-Loop obliga a revisar las dependencias antes de integrarlo.
- Riesgo de alucinacion no cuantificado: la suite publicada no incluye evaluaciones de fidelidad factual tipo TruthfulQA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que reduce la evidencia de uso comunitario y soporte.
- Requiere ejecucion con codigo remoto habilitado en transformers (etiqueta custom_code), con las implicaciones de seguridad que ello conlleva.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-K2-Horizon-7B-Neutrino
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
