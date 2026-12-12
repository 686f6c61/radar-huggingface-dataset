# batteryphil/Nanbeige4.3-3B-PRIME-VAULT

## Resumen

Nanbeige4.3-3B-PRIME-VAULT es una cuantizacion de tercera parte del modelo Nanbeige4.3-3B, publicada por el usuario batteryphil. El modelo base es un transformer con bucles recurrentes (22 capas fisicas reutilizadas dos veces por token, lo que da 44 capas efectivas) desarrollado por Nanbeige, con un tamano de 3.000 millones de parametros y soporte de contexto largo. Esta version aplica una cuantizacion GPTQ de 4 bits en dos pasadas (Schur-GPTQ P4_G32, 4,50 bpw) sobre las activaciones de ambos bucles, lo que reduce el peso de 8,3 GB en BF16 a 2,35 GB.

El paquete anade ademas dos componentes propios: un puente FastKAN de 2,17 millones de parametros que conecta la recurrencia del bucle 0 con la del bucle 1 (opcional, orientado a matematicas y cadena de pensamiento) y VAULT, un mecanismo de cache KV con presupuesto O(1) que mantiene el uso de VRAM en unos 234 MB independientemente de la longitud del contexto, permitiendo alcanzar 32K tokens en unos 3,11 GB de pico. Incluye un runner CLI, un servidor compatible con la API de OpenAI y kernels para ROCm (RDNA4) y CUDA (Triton).

La relevancia de esta ficha es doble: por un lado, demuestra tecnicas agresivas de cuantizacion y compresion de cache KV sobre un modelo pequeno; por otro, su licencia es inusual y restrictiva (gratuita para uso personal, academico y sin animo de lucro, con un 5% de los beneficios netos para despliegues comerciales), lo que condiciona seriamente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (22 capas fisicas x 2 bucles = 44 efectivas), GQA, SwiGLU |
| Parametros totales | 3.000 millones (modelo base); el puente FastKAN anade 2,17 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens verificado con VAULT; el modelo base soporta contexto largo (longitud nativa no especificada) |
| Tipos de cuantizacion | GPTQ 4 bits en dos pasadas (Schur-GPTQ P4_G32, 4,50 bpw); cache KV en INT8 opcional; VAULT con presupuesto configurable |
| Idiomas soportados | Ingles y chino |
| Licencia | bartsch-personal-free-5pct-commercial (gratuita para uso personal, academico y sin animo de lucro; 5% de beneficios netos en uso comercial). Pesos y arquitectura originales bajo Apache 2.0 |
| Formato de pesos | safetensors (pesos GPTQ) + .pt (puente FastKAN); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas fisicas que se ejecutan dos veces por token, generando 44 capas efectivas con un coste de memoria de 22. Usa atencion con query agrupadas (GQA) y activacion SwiGLU. Sobre esta base, la version PRIME-VAULT aplica una cuantizacion GPTQ de 4 bits en dos pasadas que calcula las matrices de Hessian por separado en el bucle 0 y en el bucle 1, aplica transformadas de Hadamard en las proyecciones V/O de GQA (H_128) y equilibrado de canales en SwiGLU. El resultado son pesos de 2,35 GB a 4,50 bits por peso.

El componente FastKAN es un puente de 2,17 millones de parametros (rango 256, rejilla de 8, proyeccion residual con inicializacion a cero) que modela la transicion entre la recurrencia del bucle 0 y la del bucle 1. Se activa opcionalmente y mejora tareas de razonamiento matematico. VAULT es un mecanismo de cache KV con presupuesto fijo que descarga segmentos de 64 tokens y aplica recuperacion por rareza de shingles, manteniendo el uso de KV en 234 MB sea cual sea la longitud del contexto. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico y resolucion de problemas verbales (GSM8K) con el modo FastKAN activado.
- Generacion de codigo (HumanEval evaluado en la model card).
- Tool calling / function calling: 5/5 en la evaluacion del autor en modo por defecto.
- Modo de razonamiento con etiquetas think, activable mediante `--think` o `/think`.
- Contexto largo de hasta 32K tokens con VAULT y recuperacion tipo haystack.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) integrado.
- Conmutacion dinamica del puente FastKAN (`off`, `auto` solo en modo think, `on`) sin recargar pesos.
- Soporte de ejecucion en GPU AMD (ROCm, RDNA4) y NVIDIA (CUDA, Triton).

## Casos de uso

- Asistencia matematica paso a paso: con `--kan-mode on` y modo think, el modelo alcanza 19/20 en GSM8K con una media de 250,6 tokens por respuesta y cero truncamientos, adecuado para tutoria o resolucion de problemas verbales.
- Generacion de codigo en pipelines locales: el modelo obtiene 15/16 en HumanEval y puede desplegarse como servidor compatible con OpenAI para integrarse en herramientas de autocompletado o revision en entornos con GPU de gama media.
- Agentes con tool calling: la precision 5/5 en llamadas a herramientas permite construir agentes que consulten APIs externas, con la salvedad de que activar FastKAN reduce esta metrica a 4/5.
- Analisis de documentos largos: VAULT mantiene el contexto hasta 32K tokens con solo 3,11 GB de pico de VRAM, lo que permite resumir o extraer informacion de documentos extensos en GPUs de consumo.
- Despliegue en hardware AMD: los kernels HIP nativos para RDNA4 y AOTriton SDPA permiten ejecutar el modelo en tarjetas Radeon (probado en RX 9060 XT de 16 GB) sin depender de CUDA.
- Prototipado e investigacion academica: la licencia gratuita para uso academico y sin animo de lucro facilita experimentar con tecnicas de cuantizacion y compresion de cache KV.
- Chat interactivo en terminal: el runner incluye comandos `/think`, `/kan`, `/reset`, `/stats` y `/quit` para sesiones de conversacion multi-turno con contexto largo.

## Benchmarks y rendimiento

Resultados publicados por el autor en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2:

| Variante | VRAM residente / pico | Decodificacion | WT2 PPL | Code PPL | MMLU-57 | GSM8K-20 | HumanEval-16 | Trampas cognitivas (no-think / think) | Tool calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HF BF16 Eager | 8.341 MB / — | 11,5-11,6 tok/s | — | — | — | — | — | — | — |
| FastRunner BF16 | 9.079 / 9.932 MB | 15,75 tok/s | 77,69 | 8,63 | 70,18% (40/57) | 17/20 | 16/16 | 7/10 / 9/10 | 5/5 |
| PRIME-P4 GPTQ (kan=off) | 2.749 / 4.106 MB | 29,03 tok/s | 87,55 | 9,46 | 70,18% (40/57) | 16/20 | 15/16 | 8/10 / 10/10 | 5/5 |
| PRIME-P4 GPTQ + FastKAN (0,75) | 2.752 / 4.109 MB | 29,16 tok/s | 73,00 | 8,38 | 66,67% (38/57) | 19/20 | 15/16 | 9/10 / 9/10 | 4/5 |

Prueba de contexto largo (haystack de 8K a 32K):

| Configuracion | 8K | 16K | 24K | 32K |
|---|---|---|---|---|
| BF16 (KV BF16) | Acierto (1,44 GB KV, 10,80 GB pico) | Acierto (2,88 GB KV, 13,18 GB pico) | OOM | OOM |
| PRIME-P4 + KV INT8 | Acierto (0,73 GB KV, 4,13 GB pico) | Acierto (1,46 GB KV, 5,84 GB pico) | OOM | OOM |
| PRIME-P4 + VAULT-2048 | Acierto (234 MB KV, 3,11 GB pico, 16,3 tok/s) | Acierto (234 MB KV, 3,11 GB pico, 15,9 tok/s) | Acierto (234 MB KV, 3,11 GB pico, 15,9 tok/s) | Acierto (234 MB KV, 3,11 GB pico, 15,7 tok/s) |

## Requisitos de hardware

- VRAM para inferencia: 2,75 GB residentes en modo GPTQ sin FastKAN; 3,11 GB de pico con VAULT y contexto de 32K; 4,11 GB de pico en configuracion por defecto.
- GPU recomendadas: probado en AMD Radeon RX 9060 XT de 16 GB (ROCm 7.2, RDNA4). Compatible con NVIDIA CUDA mediante kernels Triton y fallback de PyTorch; no se especifican modelos concretos de NVIDIA.
- Cabe en GPUs de consumo: si, con al menos 4-5 GB de VRAM libre; en BF16 requiere unos 9-10 GB.
- Opciones de despliegue: runner CLI propio (`run_nanbeige_prime.py`), servidor OpenAI-compatible integrado, runtime `PrimeLiveModule` con kernels HIP para RDNA4 y Triton. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29 tok/s en decodificacion con GPTQ (2,52 veces mas rapido que HF BF16 a 11,5 tok/s); 15,7-16,3 tok/s con VAULT en contextos de 8K a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-PRIME-VAULT | 3B (22 capas x 2 bucles) | 32K con VAULT | 70,18% (40/57) | 19/20 con FastKAN | Personal/academica gratuita, 5% comercial | Hugging Face |
| Nanbeige4.3-3B (BF16) | 3B | Contexto largo (no especificado) | 70,18% (40/57) | 17/20 | Apache 2.0 | Hugging Face |
| Alternativas de 3B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de 3B en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La licencia `bartsch-personal-free-5pct-commercial` exige un 5% de los beneficios netos atribuibles en despliegues comerciales; es una licencia no estandar que requiere revision legal antes de produccion.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion GPTQ de 4 bits introduce degradacion: la perplejidad en WikiText-2 sube de 77,69 (BF16) a 87,55 sin FastKAN.
- Activar FastKAN mejora GSM8K y perplejidad, pero reduce MMLU de 40/57 a 38/57 y tool calling de 5/5 a 4/5; requiere elegir el modo segun la tarea.
- Los benchmarks son autoinformados por el autor, con muestras pequenas (57 preguntas MMLU, 20 GSM8K, 16 HumanEval) y en una unica GPU AMD; no hay validacion independiente.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en tareas de conocimiento factual.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de uso en comunidad ni mantenimiento a largo plazo.
- Requiere `trust_remote_code` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor.
- No se documentan sesgos conocidos del modelo base ni detalles del dataset de entrenamiento.
- El rendimiento en NVIDIA esta descrito de forma generica (Triton y fallback); las cifras verificadas son solo para ROCm en RDNA4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Licencia del modelo: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT/blob/main/LICENSE
- Aviso de licencias upstream: https://huggingface.co/batteryphil/Nanbeige4.3-3B-PRIME-VAULT/blob/main/NOTICE
