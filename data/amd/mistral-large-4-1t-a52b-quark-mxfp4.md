# amd/Mistral-Large-4-1T-A52B-Quark-MXFP4

## Resumen
Mistral-Large-4-1T-A52B-Quark-MXFP4 es una version cuantizada del modelo multimodal Mistral-Large-4-1T-A52B de Mistral AI, publicada por AMD. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 1 billon de parametros totales y 52.000 millones de parametros activos por token, capaz de procesar entradas de texto e imagen y generar texto. La cuantizacion, realizada con AMD Quark, aplica MXFP4 (formato de coma flotante de 4 bits definido por el Open Compute Project) exclusivamente a los pesos y activaciones de los expertos enrutados, manteniendo el resto de capas en su precision original.

El modelo es relevante porque demuestra que es posible reducir drasticamente el peso en memoria de un modelo de escala billon sin practicamente perdida de calidad: las evaluaciones publicadas muestran diferencias de menos de un punto porcentual en la mayoria de benchmarks respecto al modelo base en BF16. Esta orientado a despliegue en hardware AMD Instinct MI350/MI355 con ROCm 10.0 y el motor de inferencia vLLM, lo que lo convierte en una pieza clave para infraestructuras de inferencia sobre GPUs AMD.

La ficha se centra en la version cuantizada; los datos de arquitectura y entrenamiento del modelo base se derivan de la informacion disponible en la model card y en el repositorio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PixtralForConditionalGeneration (transformer MoE multimodal, texto e imagen) |
| Parametros totales | 1 billon (1T) |
| Parametros activos | 52.000 millones (A52B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el benchmark DeepSWE registra picos de contexto de hasta 99.751 tokens por episodio) |
| Tipos de cuantizacion | MXFP4 (OCP) estatico en pesos y dinamico en activaciones de expertos enrutados; resto de capas en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (shards cuantizados, repo de 577,9 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 1 billon de parametros totales y 52.000 millones activos, con codificador de vision integrado (arquitectura Pixtral), lo que le permite aceptar texto e imagenes como entrada. La version de AMD no reentrena el modelo: parte de los pesos de mistralai/Mistral-Large-4-1T-A52B y aplica cuantizacion post-entrenamiento mediante el flujo file-to-file de AMD Quark, que procesa los shards safetensors uno a uno para no materializar nunca el modelo completo de 1T en memoria.

La innovacion tecnica principal es la cuantizacion selectiva: solo los pesos (estaticos) y las activaciones (dinamicos) de los expertos enrutados se convierten a MXFP4, mientras que las capas de atencion, los expertos compartidos, las proyecciones feed-forward, las puertas de enrutamiento, la salida, el codificador de vision, el patch merger, el adaptador vision-lenguaje y el modulo MTP (multi-token prediction) se mantienen en la precision del modelo original. El tokenizer Tekken v15 incorpora niveles de esfuerzo de razonamiento bajo, medio y alto, y requiere mistral-common 1.13.0 o superior. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento complejo, con modo de razonamiento configurable en tres niveles de esfuerzo (bajo, medio, alto).
- Comprension de imagenes y razonamiento multimodal (entrada de texto e imagen, salida de texto).
- Razonamiento matematico de alto nivel (AIME26 con 98,75 de pass@1).
- Generacion y resolucion de codigo cientifico (SciCode-Verified) y de tareas de ingenieria de software (DeepSWE).
- Seguimiento de instrucciones complejas (IFBench) y comprension de contexto largo (AA-LCR).
- Soporte de tool calling y ejecucion de agentes multi-paso (los resultados de DeepSWE incluyen llamadas a herramientas y compactacion de contexto).
- Capacidad de prediccion multi-token (modulo MTP) para decodificacion especulativa.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso
- Razonamiento cientifico asistido: el modelo puede responder preguntas de nivel doctoral en fisica, quimica y biologia (GPQA Diamond ~88) para apoyar revision de literatura o generacion de hipotesis en entornos de investigacion.
- Analisis de documentos tecnicos con imagenes: al aceptar imagenes, puede extraer informacion de graficos, diagramas y tablas escaneadas y combinarla con texto para tareas de documentacion tecnica.
- Agentes de ingenieria de software: con soporte de tool calling y contexto de hasta ~100.000 tokens por episodio, puede integrarse en pipelines de resolucion automatica de incidencias y generacion de parches (DeepSWE ~49-53 de pass@1).
- Generacion de codigo cientifico: resolucion de problemas de programacion numerica y simulacion (SciCode-Verified ~77 de pass@1 en problema principal) para prototipado en entornos de I+D.
- Evaluacion de instrucciones y cumplimiento normativo: su buen rendimiento en IFBench (~75) lo hace util para validar que respuestas automatizadas cumplen restricciones formales en flujos de atencion o compliance.
- Despliegue de inferencia a gran escala sobre AMD: pensado para servir en clusters MI350/MI355 con vLLM o SGLang, reduciendo el coste por token frente al modelo en BF16 gracias a la cuantizacion MXFP4 de los expertos.
- Razonamiento matematico y verificacion: con AIME26 en 98,75 y maj@8 en 100, puede emplearse en sistemas de tutoria o verificacion de soluciones paso a paso.

## Benchmarks y rendimiento

| Benchmark | Metrica | Mistral-Large-4-1T-A52B (base) | Este modelo (MXFP4) |
|---|---|---:|---:|
| GPQA Diamond | pass@1 | 88,89 | 88,13 |
| AIME26 | pass@1 | 98,75 | 98,75 |
| MMMU Pro, Standard (10 opciones) | pass@1 | 77,66 | 77,37 |
| MMMU Pro, Vision | pass@1 | 74,60 | 74,22 |
| SciCode-Verified | main problem pass@1 | 77,34 | 77,34 |
| AA-LCR | pass@1 | 79,31 | 78,44 |
| IFBench | prompt_level_loose pass@1 | 75,27 | 74,87 |
| MMLU-Pro, chat | pass@1 | 85,40 | 85,04 |
| DeepSWE v1.1 | pass@1 | 52,92 | 49,38 |

La degradacion por cuantizacion es inferior a un punto en la mayoria de tareas, salvo en DeepSWE v1.1, donde cae 3,54 puntos (de 52,92 a 49,38). En SciCode y AIME26 el rendimiento es identico. Los resultados se obtuvieron con los mismos parametros de muestreo y longitudes maximas en ambos checkpoints, sobre el mismo host.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 577,9 GB en MXFP4; se requiere un nodo con al menos esa capacidad agregada para cargar los pesos, mas memoria para KV cache y activaciones.
- Hardware validado: AMD Instinct MI350 y MI355, con ROCm 10.0 (HIP runtime 7.15.26333), PyTorch 2.13.0+rocm10.0.0 y Transformers 5.20.2.
- No cabe en GPUs de consumo (RTX 4090, etc.); requiere un servidor multi-GPU de clase Instinct.
- Motores de despliegue: vLLM (imagen vllm/vllm-openai-rocm nightly) y SGLang (cookbook de Mistral-Large-4). No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los resultados de DeepSWE indican picos de contexto de ~93.700-99.800 tokens por episodio y ~51.000-56.000 tokens de escritura por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-Large-4-1T-A52B (base) | 1T totales / 52B activos | no disponible | no disponible | Referencia en BF16; ligeramente superior en benchmarks |
| Mistral-Large-4-1T-A52B-Quark-MXFP4 (este) | 1T totales / 52B activos | no disponible | no disponible | Cuantizado MXFP4, optimizado para MI350/MI355 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion MXFP4 introduce una perdida medible en tareas de agente e ingenieria de software (DeepSWE cae 3,54 puntos), por lo que conviene validar en el dominio objetivo antes de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones especificas en la model card.
- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base.
- Requiere versiones muy concretas de software (ROCm 10.0, PyTorch 2.13, Transformers 5.20.2, mistral-common 1.13.0+) y una imagen nightly de vLLM, lo que implica riesgo de inestabilidad en produccion.
- La cuantizacion solo cubre los expertos enrutados; el resto de capas mantiene la precision original, de modo que el ahorro de memoria es parcial respecto a una cuantizacion completa.
- El modelo base no esta entrenado especificamente para este formato cuantizado; los sesgos del modelo original se heredan sin cambios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/amd/Mistral-Large-4-1T-A52B-Quark-MXFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Documentacion de AMD Quark: https://quark.docs.amd.com/latest/index.html
- Receta de despliegue en vLLM: https://recipes.vllm.ai/mistralai/Mistral-Large-4-1T-A52B?hardware=mi355x&variant=mxfp4
- Cookbook de SGLang para Mistral-Large-4: https://docs.sglang.io/cookbook/autoregressive/Mistral/Mistral-Large-4
