# 0xSero/GLM-5.3-DSpine2

## Resumen

GLM-5.3-DSpine2 es un modelo borrador (draft model) de decodificacion especulativa desarrollado por 0xSero, disenado para acelerar la inferencia del modelo objetivo zai-org/GLM-5.3 (753B). No es un modelo de lenguaje autonomo: consume estados ocultos intermedios de seis capas del modelo objetivo (capas 5, 19, 33, 47, 61 y 75) y propone hasta 15 tokens especulativos por pasada de forward, que el modelo grande verifica despues. Con 2.437B parametros y un tamano de bloque de 16, se posiciona como una pieza de infraestructura para servir GLM-5.3 a mayor velocidad sin perdida de calidad.

El modelo deriva de incoai/GLM-5.3-DFlash2 mediante un proceso de entrenamiento en dos etapas (backbone congelado y posteriormente descongelado) que alcanza su mejor checkpoint en el paso 1.100 de 2.000, con un incremento del 12,2 % en aceptacion especulativa respecto al punto de partida. La propuesta de valor es tangible: en un cluster de 4x NVIDIA DGX Spark (GB10, TP=4), el autor reporta ganancias de throughput de hasta el 37,3 % en tareas de matematicas y de hasta 5,66x en tiempo hasta el primer token en sesiones de contexto largo ya cacheadas.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir la latencia de modelos de gran escala, y este borrador esta especificamente ajustado para una arquitectura MoE de 753B con licencia Apache 2.0. Su publicacion incluye benchmarks medidos en hardware real, lo que facilita evaluar su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificacion especulativa (block diffusion, block_size=16) sobre taps de estados ocultos de GLM-5.3 |
| Parametros totales | 2.595.346.432 (2.595B segun safetensors; 2.437B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como modelo autonomo; en benchmarks se evalua con contextos de 1.2K a 90K tokens del modelo objetivo |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona despliegue con pesos EXL3-K4 del modelo objetivo, no del borrador) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa por difusion de bloques (block diffusion) con block_size=16, lo que le permite generar hasta 15 tokens candidatos por pasada de forward. Se conecta al modelo objetivo GLM-5.3 (753B) mediante taps de estados ocultos en seis capas concretas ([5, 19, 33, 47, 61, 75]), de modo que el borrador "ve" representaciones internas del modelo grande y propone continuaciones que el objetivo verifica con su propio argmax greedy. El entrenamiento se realizo en dos etapas: una primera con el backbone congelado (hasta el paso 250) y una segunda con el backbone descongelado (pasos 400 a 1.884), con una tasa de aprendizaje de 8.0e-7. Se evaluaron 18 checkpoints (0 a 1.800) sobre un conjunto de validacion de 120 trazas no vistas (3.840 bloques, B=16), confirmando el paso 1.100 como pico con un ref_tau de 5.357.

La innovacion principal es el uso de aceptacion especulativa medida de forma exacta contra el argmax greedy del objetivo de 753B, junto con tecnicas de despliegue como Adaptive-K top_p=0.85/min_k=5, MoE-Spec con B_exp=22, router BF16 bit-exacto y DSA Share-Verify. El autor reporta que el modelo mantiene una tasa de aceptacion plana (97,5 %) a lo largo de un rango de contexto de 71x (1.2K a 90K tokens), lo que indica robustez del borrador en regimen de contexto largo.

## Capacidades

- Aceleracion de inferencia: propone hasta 15 tokens especulativos por forward para verificacion por el modelo objetivo GLM-5.3 (753B).
- Decodificacion especulativa sin perdida: la verificacion contra el argmax greedy del objetivo garantiza la misma distribucion de salida que el modelo grande.
- Rendimiento en contexto largo: mantiene throughput estable (97,5 % plano) entre 1.2K y 90K tokens de contexto del objetivo.
- Soporte multi-turno con cache: el autor reporta TTFT de 0.84s con 99,3 % de cache en sesiones tibias de 45K tokens.
- Carga concurrente: benchmarks con 2 y 4 usuarios concurrentes (C2 y C4) con ganancias del 20,0 % y 22,2 % respectivamente.
- Dominios cubiertos en evaluacion: matematicas, codigo, depuracion/razonamiento, JSON/SQL/YAML estructurado y prosa.
- No es un modelo de chat ni de generacion autonoma: requiere el modelo objetivo GLM-5.3 para funcionar.

## Casos de uso

- Servicio de GLM-5.3 en produccion con baja latencia: el borrador se integra en el pipeline de inferencia del modelo de 753B para reducir el tiempo por token, con ganancias medidas de hasta el 37,3 % en matematicas y el 22,2 % en carga concurrente de 4 usuarios.
- Asistentes de codigo sobre repositorios grandes: con contextos reales de 18K a 46K tokens, el autor mide un 21,1 % mas de throughput en prompts de codigo, adecuado para autocompletado y revision en IDE con codebases extensas.
- Analisis de documentos largos y recuperacion de agujas: supera el test de needle retrieval de 1.2K a 90K tokens (6/6) y mantiene decode frio de 29,9 tok/s a 90K, util para resumen y QA sobre documentacion extensa.
- Sesiones multi-turno sobre codebases: con TTFT de 0.83s en el tercer turno de una sesion tibia de 38K tokens, encaja en flujos de preguntas y respuestas iterativas sobre un mismo repositorio.
- Generacion de salidas estructuradas (JSON/SQL/YAML): con un 27,5 % de mejora en throughput en prompts estructurados, sirve para pipelines de extraccion de datos y generacion de consultas.
- Razonamiento matematico y depuracion asistida: las ganancias del 37,3 % en matematicas y del 16,9 % en depuracion lo hacen util en entornos de analisis tecnico donde la latencia importa.
- Despliegue en clusters modestos de GPU: el autor lo valida en 4x DGX Spark (GB10) con TP=4 sobre RoCE, lo que demuestra viabilidad en infraestructura de gama media-alta.

## Benchmarks y rendimiento

Resultados de aceptacion especulativa offline (tau exacto contra argmax greedy de GLM-5.3, 120 trazas no vistas, B=16):

| Checkpoint | ALL ref_tau | Delta vs DFlash2 | prose ref_tau | struct ref_tau |
|---|---:|---:|---:|---:|
| Step 0 (DFlash2) | 4.776 | — | 3.692 | 5.859 |
| Step 250 | 5.249 | +9.9% | 3.971 (+7.6%) | 6.527 (+11.4%) |
| Step 400 | 5.279 | +10.5% | — | — |
| Step 600 | 5.317 | +11.3% | 4.039 (+9.4%) | 6.595 (+12.6%) |
| Step 800 | 5.347 | +12.0% | 4.024 (+9.0%) | 6.670 (+13.8%) |
| Step 1000 | 5.345 | +11.9% | 4.0 | — |

Rendimiento en wall-clock sobre 4x DGX Spark (GB10, TP=4) sirviendo GLM-5.3-EXL3-K4:

| Benchmark | DFlash2 (B=8) | DSpine2 Step 1100 | Ganancia |
|---|---:|---:|---:|
| Math (media tok/s) | 57.28 | 78.65 | +37.3% |
| JSON/SQL/YAML | 48.58 | 61.95 | +27.5% |
| Codigo | 48.39 | 57.43 | +18.7% |
| Debug/razonamiento | 38.75 | 45.28 | +16.9% |
| Prosa | 36.44 | 41.55 | +14.0% |
| C2 agregado | 45.97 | 55.18 | +20.0% |
| C4 agregado | 56.05 | 68.48 | +22.2% |
| Decode frio 90K | 27.8 | 29.9 | +7.6% |
| TTFT sesion tibia 45K | 3.42s | 0.84s | 4.1x |

Corpus real de 18K-46K tokens (10 prompts sobre 450 archivos reales):

| Carga | DFlash2 | DSpine2 | Ganancia |
|---|---:|---:|---:|
| Media 10 prompts | 43.89 | 48.91 | +11.4% |
| Bucket ~19K | 43.41 | 49.52 | +14.1% |
| Bucket ~45K | 44.37 | 48.31 | +8.9% |
| Codigo | 44.22 | 53.55 | +21.1% |
| Debug | 41.14 | 46.20 | +12.3% |
| JSON/SQL | 48.73 | 54.00 | +10.8% |
| Math | 51.18 | 55.56 | +8.6% |
| Prosa | 34.20 | 35.25 | +3.1% |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 5,2 GB en BF16 (2.595B parametros x 2 bytes), mas overhead de activaciones y del runtime de decodificacion especulativa.
- El modelo objetivo GLM-5.3 (753B) es el que domina el consumo de memoria; el autor lo sirve con pesos EXL3-K4 en 4x NVIDIA DGX Spark (GB10, 221 GB/s por nodo, TP=4 sobre RoCE).
- El borrador en si cabe en una GPU consumer moderna (RTX 4090, 24 GB) junto con el runtime, pero no puede operar sin el modelo objetivo.
- Opciones de despliegue: el autor usa TensorFold Zig (parches dspine2-v5) para el stack completo; la model card marca `inference: false` y no documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: 29,9-32,8 tok/s de decode frio en contextos de 1.2K a 90K; 53,3-55,6 tok/s en sesiones tibias; TTFT de 0,83-0,84s con cache alto.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Estado |
|---|---:|---|---:|---|---|
| GLM-5.3-DSpine2 (este) | 2.595B | Borrador especulativo block_size=16 | no disponible (evaluado a 90K del objetivo) | Apache 2.0 | Publicado, 884 descargas |
| incoai/GLM-5.3-DFlash2 | no disponible | Borrador especulativo block_size=8 | no disponible | no disponible | Base del modelo; tau 4.776 |
| zai-org/GLM-5.3 | 753B | Modelo objetivo MoE | no disponible | no disponible | Modelo servido |

No se dispone de datos publicados de otros borradores especulativos comparables para GLM-5.3 en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo GLM-5.3 y sus taps de estados ocultos no produce salidas utiles; la model card marca `inference: false`.
- Los benchmarks proceden del propio autor y se midieron en un stack propietario (TensorFold Zig con parches especificos); la reproducibilidad en otros entornos no esta verificada.
- El checkpoint publicado es el paso 1.100 de 2.000; el entrenamiento no se completo y el autor selecciono el pico por validacion, lo que implica riesgo de sobreajuste al conjunto val-120.
- No hay datos sobre sesgos, comportamiento multilingue ni tasas de alucinacion del sistema completo; la calidad final depende del modelo objetivo.
- La licencia Apache 2.0 cubre el borrador, pero el uso comercial requiere verificar la licencia del modelo objetivo GLM-5.3 y de los pesos EXL3-K4 empleados en el despliegue.
- El rendimiento en prosa es la mejora mas debil (+3,1 % en corpus real, +14,0 % en benchmark sintetico), por lo que la ganancia es menor en generacion creativa que en codigo o matematicas.
- Dependencia de hardware especifico (DGX Spark GB10, TP=4 sobre RoCE) para las cifras reportadas; el comportamiento en configuraciones TP distintas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/GLM-5.3-DSpine2
- Modelo base objetivo: https://huggingface.co/zai-org/GLM-5.3
- Modelo base borrador: https://huggingface.co/incoai/GLM-5.3-DFlash2
