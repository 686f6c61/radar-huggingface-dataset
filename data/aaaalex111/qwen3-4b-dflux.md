# aaaalex111/Qwen3-4B-DFlux

## Resumen

Qwen3-4B-DFlux es un modelo borrador (draft model) de decodificacion especulativa, publicado por el usuario aaaalex111 en Hugging Face, disenado especificamente para acelerar la inferencia de Qwen/Qwen3-4B. No es un modelo generativo autonomo: se trata de un checkpoint auxiliar que propone tokens candidatos que el modelo objetivo (Qwen3-4B) verifica mediante rejection sampling, preservando asi la distribucion exacta del modelo grande. Fue entrenado con el framework LEGOSpec, presentado en el paper arXiv:2611.33004.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (5 capas de sliding-window attention seguidas de 1 capa densa de atencion GQA) con convoluciones locales por bloque, un modulo Residual Corrector (R-Corrector) que opera sobre los 16 candidatos mas probables y una supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque. El modelo tiene 632 millones de parametros totales segun los pesos en safetensors, muy por debajo de los 4B del modelo objetivo, lo que explica su funcion como borrador ligero.

Su relevancia practica radica en que mejora la longitud media de aceptacion (tau) frente a otros borradores de la misma familia (DFlash, DFlash2, DSpark, DLite) en todos los benchmarks evaluados, incluyendo tareas de contexto largo de 32K a 64K tokens. Esto se traduce en una reduccion del coste de inferencia del modelo objetivo en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (5 capas sliding-window + 1 capa densa GQA) con convolucion local por bloque y modulo R-Corrector |
| Parametros totales | 632.360.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con entradas de 32K-64K tokens en tareas de contexto largo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen3-4B |
| Framework de entrenamiento | LEGOSpec |
| Tamano del repo | 2.5 GB |

## Arquitectura y entrenamiento

El backbone de DFlux es un transformer hibrido que alterna cinco capas con sliding-window attention y una capa densa de grouped-query attention (GQA). Cada capa incorpora una convolucion agrupada local por bloque que preserva las dependencias intra-bloque tanto en contextos cortos como largos, al tiempo que acota el crecimiento del KV cache historico. Sobre ese backbone se anade un Residual Corrector (R-Corrector) que calcula correcciones residuales predecesor-sucesor en paralelo sobre los 16 candidatos mas probables, manteniendo los logits base de todo el vocabulario para preservar la distribucion exacta del modelo objetivo bajo rejection sampling.

El entrenamiento combina dos senales de supervision: el backbone se entrena con forward KL para maximizar la cobertura de candidatos, mientras que la salida final se optimiza con la perdida D-PAL, que optimiza directamente la longitud de aceptacion a nivel de bloque. El dataset total es de 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservan y las respuestas se regeneran con Qwen/Qwen3-4B a temperatura 1. Se entreno durante 6 epocas en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01).

## Capacidades

- Decodificacion especulativa: propone bloques de tokens candidatos que el modelo objetivo Qwen3-4B verifica con rejection sampling, garantizando la misma distribucion de salida que la generacion estandar.
- Aceleracion de inferencia: reduce el numero de pasadas del modelo objetivo al aumentar la longitud media de aceptacion por bloque.
- Cobertura de tareas generales: evaluado en generacion conversacional (Alpaca, MT-Bench), matematicas (GSM8K, MATH-500), codigo (MBPP, LCB) y tareas de contexto largo (MD-QA, L-ICL, SD-QA, SWE).
- Soporte de contexto largo: mantiene buenas tasas de aceptacion con entradas de 32K-64K tokens gracias al diseno SWA-GQA con KV cache acotado.
- Integracion con tool calling y agentes: hereda las capacidades del modelo objetivo Qwen3-4B, ya que solo genera candidatos que el objetivo valida.
- Compatibilidad con SGLang: el repositorio de LEGOSpec incluye scripts de serving y evaluacion para SGLang.
- No soporta vision ni audio de forma nativa: es un borrador de texto para un modelo de texto.

## Casos de uso

- Servicio de inferencia de Qwen3-4B a bajo coste: desplegar el par Qwen3-4B + Qwen3-4B-DFlux con LEGOSpec y rejection sampling para reducir el numero de pasadas del modelo de 4B por token generado, manteniendo la calidad exacta del objetivo.
- Chat conversacional de alta concurrencia: en un backend que atiende muchas sesiones simultaneas con Qwen3-4B, el borrador ligero de 632M parametros permite aumentar el throughput sin cambiar la distribucion de las respuestas.
- Generacion de codigo en pipelines de CI/CD: usar el par especulativo para autocompletar o generar parches de codigo, aprovechando la longitud de aceptacion medida en MBPP y LCB.
- Razonamiento matematico en produccion: tareas de resolucion de problemas con GSM8K y MATH-500, donde el borrador alcanza longitudes de aceptacion de 6,47 y 6,35 respectivamente.
- Analisis de documentos largos: procesamiento de entradas de 32K-64K tokens (informes, bases de codigo, conversaciones largas) con el borrador manteniendo tasas de aceptacion razonables en MD-QA, L-ICL y SD-QA.
- Evaluacion de agentes sobre repositorios: tareas tipo SWE-bench donde el modelo objetivo necesita contexto largo y el borrador acelera la generacion de parches y explicaciones.
- Investigacion en decodificacion especulativa: punto de partida reproducible para comparar estrategias de borrador (DFlash, DFlash2, DSpark, DLite, DFlux) sobre el mismo modelo objetivo.

## Benchmarks y rendimiento

Longitud media de aceptacion (tau) a T = 1, tamano de bloque 8 (DFlash2 usa bloque nativo 9), longitud maxima de generacion 1.024 tokens, rejection sampling, media de 5 semillas aleatorias. Las tareas de contexto largo usan entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux (este modelo) | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, etc.) en la informacion disponible; los datos anteriores miden exclusivamente la eficiencia del borrador.

## Requisitos de hardware

- VRAM para el borrador: al tener 632M parametros, en bfloat16 ocupa aproximadamente 1,3 GB; en float32 unos 2,5 GB. Hay que sumar la VRAM del modelo objetivo Qwen3-4B (unos 8 GB en bfloat16).
- VRAM total estimada: alrededor de 10-11 GB en bfloat16 para el par completo, mas el KV cache de la generacion.
- GPU recomendadas: H100, H800 o A100 para produccion; el par cabe en una RTX 4090 (24 GB) y en GPUs consumer de 16 GB con margen limitado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080 y tarjetas con 16 GB o mas en bfloat16.
- Opciones de despliegue: LEGOSpec como libreria Python, con scripts de serving para SGLang. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma directa; la mejora depende de la longitud media de aceptacion (tau) y del coste relativo de verificacion del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tau media (rango aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DFlux | 632M | Borrador especulativo DFlux | 3,60-6,47 | apache-2.0 | Hugging Face |
| DFlash | no disponible | Borrador especulativo | 1,58-5,63 | no disponible | Referenciado en el paper |
| DFlash2 | no disponible | Borrador especulativo | 2,96-5,87 | no disponible | Referenciado en el paper |
| DSpark | no disponible | Borrador especulativo | 2,24-6,04 | no disponible | Referenciado en el paper |
| DLite | no disponible | Borrador especulativo | 2,74-6,12 | no disponible | Referenciado en el paper |

Los modelos comparados son borradores de la misma familia evaluados en el mismo setup; no son alternativas generativas, sino variantes de arquitectura de borrador para el mismo objetivo Qwen3-4B.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere obligatoriamente Qwen/Qwen3-4B para embeddings compartidos, cabeza de salida y verificacion. No puede usarse solo con transformers estandar.
- Dependencia de LEGOSpec: la inferencia requiere instalar la libreria LEGOSpec y seguir su API; no hay soporte documentado para otros runtimes.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre Open-PerfectBlend, Nemotron y WildChat, puede heredar sesgos de esos datasets y del modelo Qwen3-4B.
- Alucinacion: la tasa de alucinacion es la del modelo objetivo, ya que el rejection sampling preserva su distribucion; el borrador no la incrementa pero tampoco la corrige.
- Idiomas: no se especifican idiomas soportados; la cobertura linguistica depende de Qwen3-4B y de los datasets de entrenamiento.
- Contexto: aunque se evalua con entradas de 32K-64K tokens, no se declara una longitud maxima de contexto oficial para el borrador.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento y del modelo base Qwen3-4B.
- Madurez: el repo tiene 142 descargas y 0 likes, creado y actualizado en noviembre de 2026; es un artefacto de investigacion con poca validacion externa.
- El autor del repo (aaaalex111) no coincide con la organizacion SJTU-DAI-Sys que aparece en el ejemplo de uso de la model card; verificar la procedencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaalex111/Qwen3-4B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
