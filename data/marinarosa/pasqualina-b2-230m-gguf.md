# marinarosa/pasqualina-b2-230m-GGUF

## Resumen

Pasqualina B2 230M GGUF es la exportación cuantizada en formato GGUF de `marinarosa/pasqualina-b2-230m`, un modelo de 230 millones de parámetros desarrollado por Marina Rosa (usuario `marinarosa`) sobre la base de `LiquidAI/LFM2.5-230M`. Está especializado en corrección gramatical del inglés americano con edición mínima (minimal editing) y en la detección y corrección de calcos del portugués al inglés, un caso de uso orientado a escritores brasileños que redactan en inglés.

El modelo se distribuye en tres cuantizaciones GGUF (q4_k_m, q8_0 y f16) verificadas con `llama.cpp` sobre 2.702 frases de evaluación, con resultados de F0.5 en CoNLL-14 en torno a 52,5 y F0.5 en PT-EN Calque de hasta 89,41. Su relevancia radica en que ofrece un pipeline de GEC (grammatical error correction) muy ligero, ejecutable en CPU y en GPUs consumer, con una tasa de falsos positivos sobre texto ya correcto de aproximadamente el 4%.

La licencia es research-only, ya que el entrenamiento incluyó los corpus W&I+LOCNESS y FCE, lo que restringe el uso comercial directo pese a que el modelo base LFM2.5-230M sí permite uso comercial bajo determinadas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-230M; el tag `lfm2` sugiere familia LFM2, sin detalle de capas en la informacion) |
| Parametros totales | 229.693.184 (230M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k_m, q8_0, f16 (GGUF) |
| Idiomas soportados | en, pt |
| Licencia | research-only (`license: other`, `license_name: research-only`) |
| Formato de pesos | GGUF (conversion con `convert_hf_to_gguf.py` y `llama-quantize` de ggml-org/llama.cpp) |

Tamaños de fichero: q4_k_m 146,3 MiB, q8_0 235,2 MiB, f16 440,5 MiB. Tamaño total del repositorio: 0,9 GB.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `LiquidAI/LFM2.5-230M` (230M de parámetros) orientado a una tarea concreta: reescritura mínima de texto para corregir gramática e idioma del inglés americano y eliminar calcos procedentes del portugués. La model card no detalla la arquitectura interna ni el número de tokens de entrenamiento ni la composición exacta del dataset; únicamente indica que el entrenamiento incluyó los corpus W&I+LOCNESS y FCE, lo que condiciona la licencia research-only.

La conversión a GGUF se realizó con las herramientas estándar de `llama.cpp` (`convert_hf_to_gguf.py` y `llama-quantize`). Un punto técnico relevante es que los metadatos GGUF heredan el `repetition_penalty=1.05` del `generation_config.json` de LFM2.5, lo que penaliza la copia literal de tokens del texto de entrada y degrada la tarea (la corrección mínima depende de copiar casi todo el texto). El autor recomienda explícitamente usar `repeat_penalty=1.0` y `temperature=0.0`. Con esos ajustes, la tasa de falsos positivos en texto limpio pasa del 7,0% al 4,0-4,1% y el F0.5 de PT-EN Calque sube de 85,1 a 89,4 en q4_k_m.

## Capacidades

- Corrección gramatical del inglés americano con edición mínima (minimal editing), preservando la formulación original salvo cambios necesarios.
- Detección y corrección de calcos léxicos y sintácticos del portugués al inglés (PT-EN calques).
- Modo "sin cambios": si el texto de entrada es correcto, el modelo debe devolverlo literalmente (verificado con la métrica Clean FPR sobre 1.200 frases).
- Generación de texto en formato conversacional con mensajes de sistema/usuario (`pipeline_tag: text-generation`, tag `conversational`).
- Compatibilidad con endpoints OpenAI-style (`/v1/chat/completions`) vía `llama-server`, con tag `endpoints_compatible`.
- Idiomas: inglés (variante americana) y portugués como lengua de origen de los calcos.
- No se documentan capacidades de razonamiento multi-paso, tool calling, visión, audio ni agentes.

## Casos de uso

- Corrección de textos de estudiantes brasileños de inglés: el modelo aplica ediciones mínimas para corregir gramática y eliminar calcos del portugués, útil en plataformas de evaluación de writing sin necesidad de GPU.
- Revisión editorial de artículos y posts de autores lusohablantes: se integra como paso previo a publicación con `temperature=0.0` y `repeat_penalty=1.0`, devolviendo el texto corregido con cambios acotados y trazables.
- Herramienta CLI o servicio local de GEC: con `llama-server` en CPU o GPU consumer, se expone como endpoint `/v1/chat/completions` compatible con clientes OpenAI, gestionando desde portátiles hasta servidores pequeños.
- Corrección dentro de pipelines de documentación técnica: al ser un modelo de 230M cuantizado a ~146 MiB en q4_k_m, puede ejecutarse en contenedores o CI para normalizar gramática en docs generados por autores no nativos.
- Investigación en GEC y calcos PT-EN: sirve como baseline reproducible con métricas publicadas sobre 2.702 frases (CoNLL-14, PT-EN Calque, Clean FPR) y scripts de evaluación en el repositorio del autor.
- Aplicación de apoyo a la escritura en entornos sin conectividad ni GPU: el q4_k_m corre en CPU a ~208 tok/s de prompt y ~42 tok/s de generación en 2 núcleos según `llama-bench`, lo que permite integración en plugins de escritorio ligeros.
- Filtrado de calidad en datasets: el modelo puede marcar frases inglesas con errores o calcos antes de incluirlas en corpus de entrenamiento, usando la tasa de edición como señal.

## Benchmarks y rendimiento

Resultados verificados sobre 2.702 frases (los GGUFs con `--repeat-penalty 1.0` y `temperature=0.0` en NVIDIA T4; CPU con `llama-bench -p 64 -n 32 -r 3` en Colab de 2 núcleos):

| Fichero | Tamano | CoNLL-14 AmE F0.5 (P/R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | CPU pp64 / tg32 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| pasqualina-b2-230m-q4_k_m.gguf | 146,3 MiB | 52,57 (63,9 / 30,7) | 52,48 | 89,41 | 4,08% (49) | 207,8 / 42,5 |
| pasqualina-b2-230m-q8_0.gguf | 235,2 MiB | 52,61 (65,3 / 29,6) | 52,48 | 88,72 | 4,00% (48) | 92,1 / 28,8 |
| pasqualina-b2-230m-f16.gguf | 440,5 MiB | 52,64 (65,3 / 29,6) | 52,53 | 88,86 | 4,08% (49) | 151,7 / 19,7 |
| BF16 vLLM referencia (L4) | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | — |

Efecto de `repeat_penalty` (1,05 por defecto en cabecera frente a 1,0 recomendado):

| Fichero | repeat_penalty=1,05 | repeat_penalty=1,0 |
|---|---|---|
| f16 | CoNLL 51,93 / Calque 85,38 / Clean FPR 7,00% | CoNLL 52,64 / Calque 88,86 / Clean FPR 4,08% |
| q8_0 | CoNLL 51,79 / Calque 85,07 / Clean FPR 7,00% | CoNLL 52,61 / Calque 88,72 / Clean FPR 4,00% |
| q4_k_m | CoNLL 50,12 / Calque 85,09 / Clean FPR 7,17% | CoNLL 52,57 / Calque 89,41 / Clean FPR 4,08% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: práctica, el fichero completo cabe en memoria; q4_k_m 146,3 MiB, q8_0 235,2 MiB, f16 440,5 MiB, más overhead de contexto KV no cuantificado.
- GPU recomendadas: NVIDIA T4 (usada por el autor con `-ngl 99`, `llama-b13517`) y L4 (referencia vLLM BF16); cualquier GPU con al menos ~1 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) ya que los pesos ocupados por fichero son inferiores a 0,5 GiB; también funciona enteramente en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`, `llama-bench`), Ollama (el autor indica compatibilidad), vLLM en formato BF16 (referencia oficial), ONNX (exportación separada `marinarosa/pasqualina-b2-230m-ONNX`). No se documenta soporte de TGI.
- Throughput medido en CPU (2 núcleos, `llama-bench -p 64 -n 32 -r 3`): q4_k_m ~208 tok/s de prompt y ~42,5 tok/s de generación; q8_0 ~92/28,8; f16 ~152/19,7. En T4 no se publica throughput, pero la latencia será sustancialmente menor que en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina B2 230M GGUF (este) | 230M | no disponible | GEC AmE minimal-edit + calcos PT-EN | research-only | Hugging Face, GGUF/BF16/ONNX |
| LiquidAI/LFM2.5-230M (modelo base) | 230M | no disponible | Modelo generativo multilingüe | LFM Open License v1.0 ($10M revenue) | Hugging Face |
| Pasqualina 1.2 (GGUF) | no disponible | no disponible | Sucesor con Pedagogical RL y Surprisal-Gated SFT | no disponible (sucesor del mismo autor) | Hugging Face |
| Pasqualina 1.1 | no disponible | no disponible | Versión previa | no disponible | Hugging Face |

No se han documentado en la información disponible comparativas con modelos GEC alternativos (p. ej., modelos tipo GECToR, T5-small de corrección, etc.), por lo que no se ofrecen cifras cruzadas.

## Limitaciones y advertencias

- Licencia research-only: el entrenamiento incluyó W&I+LOCNESS y FCE, por lo que el uso comercial del modelo como tal no está permitido aunque el modelo base LFM2.5-230M sí lo permita bajo condiciones (facturación < 10M USD/año).
- Dependencia crítica de hiperparámetros: con `repeat_penalty > 1.0` (valor por defecto en las cabeceras GGUF) la calidad se degrada notablemente (Clean FPR 7,0% frente a 4,0%; PT-EN Calque 85,1 frente a 89,4). Es obligatorio fijar `repeat_penalty=1.0` y `temperature=0.0` en producción.
- Dominio restringido: especializado en inglés americano y calcos desde portugués. Su comportamiento fuera de esa combinación (inglés británico, otros idiomas o registro muy técnico) no está evaluado.
- Riesgo de sobreedición y de infraedición: la precisión CoNLL-14 ronda 64-65% con recall ~30%, es decir, el modelo prioriza cambios seguros y puede dejar pasar errores; en el otro extremo, el 4% de falsos positivos sobre texto limpio implica ediciones innecesarias en aproximadamente 1 de cada 25 frases correctas.
- Sin datos sobre longitud máxima de contexto ni sobre comportamiento en textos largos: hay que validar empíricamente el límite antes de usarlo con documentos extensos.
- Sesgos: no hay análisis publicado; al derivar de LFM2.5 hereda los sesgos de su corpus de entrenamiento y de W&I+LOCNESS/FCE (predominio de aprendices de inglés europeos).
- Repositorio con 0 likes y 316 descargas: proyecto de investigación de un único autor, con mantenimiento y soporte no garantizados; existe ya una versión más reciente (`pasqualina-1.2`) que conviene evaluar.
- Calidad del proyecto dependiente de los scripts del autor (`examples/inference_gguf.py` en GitHub): el runner de referencia es un repositorio externo, no incluido en el paquete GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Modelo base BF16: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportación ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Versión más reciente (Pasqualina 1.2): https://huggingface.co/marinarosa/pasqualina-1.2
- Versión más reciente GGUF (Pasqualina 1.2-GGUF): https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Repositorio de código e informes: https://github.com/amphetamarina/pasqualina-b2
- Script de inferencia GGUF: https://github.com/amphetamarina/pasqualina-b2/blob/main/examples/inference_gguf.py
- Proyecto Pasqualina 1: https://github.com/amphetamarina/pasqualina-1
- Modelo base LFM2.5-230M: https://huggingface.co/LiquidAI/LFM2.5-230M
