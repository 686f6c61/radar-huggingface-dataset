# Cy47/whitematter-63m-k16-40b

## Resumen

WhiteMatter k=16 es un modelo de lenguaje base de 62,85 millones de parametros (54,47 millones sin contar embeddings, con pesos atados) desarrollado por el autor independiente Cy47. Implementa la arquitectura WhiteMatter descrita en el paper arXiv 2608.18486, cuyo rasgo central son las conexiones cruzadas entre capas de tipo todo-a-todo mediante mezcla de fuentes de clave-valor: cada capa Transformer atiende a una mezcla aprendida y dependiente del token de estados de tokens pasados procedentes de todas las profundidades de la red, no solo de la capa inmediatamente anterior.

El modelo se entrena sobre 40.000 millones de tokens del corpus FineWeb-Edu (particion `karpathy/fineweb-edu-100b-shuffle`) y esta pensado como una prueba de concepto de investigacion sobre arquitecturas alternativas al Transformer apilado convencional. Con 16 capas, dimension de modelo D=512, 6 cabezas de consulta y 3 cabezas de clave-valor, su interes no es la capacidad bruta sino la validacion empirica de que las conexiones cruzadas aportan mejoras medibles frente a un baseline Transformer de computo equivalente.

La relevancia actual del checkpoint radica en que, con el mismo presupuesto de computo, supera al baseline vanilla en perplexidad y en la media de 11 tareas de evaluacion zero-shot, lo que convierte al modelo en una referencia util para investigadores que exploran modificaciones estructurales del Transformer. Es un modelo solo en ingles, con contexto de 2.048 tokens y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhiteMatter (Transformer con conexiones cruzadas todo-a-todo entre capas via mezcla de fuentes KV) |
| Parametros totales | 62.854.176 (54,47 M sin embeddings, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 16 |
| Dimension del modelo (D) | 512 |
| Cabezas de consulta / clave-valor | 6 / 3 |
| Canales KV | 16 |
| Pasadas ciclicas | 3 |
| Tokenizer | BPE a nivel de byte, vocabulario de 16.384 |
| Datos de entrenamiento | 40B tokens de FineWeb-Edu |
| Optimizador | Muon + AdamW, LR coseno de 3e-4 a 3e-6 |

## Arquitectura y entrenamiento

La innovacion principal es el mecanismo de mezcla de fuentes KV: en lugar de que cada capa atienda unicamente a los estados de la capa anterior, cada capa construye sus claves y valores a partir de una mezcla aprendida, dependiente del token, de estados de tokens pasados en todas las profundidades. Esto introduce conexiones de retroalimentacion entre capas que, mediante iteracion ciclica, resultan paralelizables tanto en entrenamiento como en prefill. El checkpoint se entrena con tres pasadas ciclicas; la model card reporta que la perplexidad en el conjunto de validacion de FineWeb-Edu cae de 458,27 con una pasada a 15,47 con dos y a 12,57 con tres, lo que evidencia que el mecanismo necesita varias iteraciones para estabilizarse.

El entrenamiento usa 40.000 millones de tokens de FineWeb-Edu con optimizador Muon combinado con AdamW y un esquema de learning rate coseno de 3e-4 a 3e-6. El tokenizer es un BPE a nivel de byte con vocabulario de 16.384 entradas. La implementacion permite seleccionar el modo de prefill entre `"cyclic"` (por defecto), `"jacobi"` y `"autoregressive"`, lo que da al investigador control sobre el equilibrio entre fidelidad al entrenamiento y coste de inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no ajustado con instrucciones ni RLHF).
- Razonamiento de sentido comun y comprension lectora a escala de 63M de parametros (resultados en PIQA, HellaSwag, ARC, OpenBookQA, WinoGrande, ReCoRD, SQuAD).
- Conocimiento factual basico y respuesta a preguntas cientificas (SciQ).
- Modelado de lenguaje y evaluacion de fluidez gramatical (BLiMP, WikiText, LAMBADA).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion en arquitecturas alternativas: sirve como implementacion de referencia ejecutable del paper WhiteMatter para reproducir experimentos de conexiones cruzadas entre capas y comparar con baselines Transformer de computo equivalente.
- Experimentos de ablacion sobre el numero de pasadas ciclicas: la model card documenta la evolucion de la perplexidad con 1, 2 y 3 pasadas, lo que permite estudiar el coste/beneficio de aumentar iteraciones en prefill.
- Prototipado de pipelines de evaluacion zero-shot: con 63M de parametros cabe en cualquier GPU consumer y permite iterar rapidamente sobre harnesses de evaluacion tipo lm-evaluation-harness sin coste de infraestructura.
- Completado de texto y autocompletado en dominios educativos: entrenado sobre FineWeb-Edu, es adecuado para generar continuaciones de texto expositivo en ingles en entornos de demostracion o docencia.
- Base para fine-tuning ligero: al ser un modelo base con licencia MIT y pesos atados, se puede ajustar en tareas especificas de clasificacion o generacion corta con recursos minimos.
- Estudio de eficiencia de prefill: los modos `cyclic`, `jacobi` y `autoregressive` permiten medir el impacto del modo de prefill en latencia y calidad, util para investigacion sobre paralelizacion de inferencia.
- Docencia y divulgacion: ejemplo compacto para explicar mecanismos de atencion con fuentes KV compartidas y conexiones entre capas en cursos de arquitecturas de modelos de lenguaje.

## Benchmarks y rendimiento

Evaluacion zero-shot frente a un baseline Transformer vanilla de 16 capas y computo equivalente (60,31M parametros, entrenado sobre 101B tokens de FineWeb-Edu):

| Benchmark | WhiteMatter k=16 | Vanilla 16L (computo equivalente) |
|---|---:|---:|
| FineWeb-Edu held-out PPL (↓) | 12,57 | 13,17 |
| WikiText PPL (↓) | 37,25 | 40,77 |
| LAMBADA PPL (↓) | 43,22 | 59,29 |
| LAMBADA acc (%) | 32,08 | 29,05 |
| BLiMP (%) | 77,36 | 77,61 |
| PIQA (%) | 64,42 | 64,04 |
| HellaSwag (%) | 36,33 | 34,26 |
| ARC-Easy (%) | 54,25 | 53,16 |
| ARC-Challenge (%) | 26,37 | 26,02 |
| WinoGrande (%) | 50,91 | 51,93 |
| OpenBookQA (%) | 30,40 | 31,00 |
| SciQ (%) | 82,60 | 79,40 |
| ReCoRD (%) | 62,59 | 60,76 |
| SQuAD completion (%) | 37,63 | 34,72 |
| Media de 11 tareas (%) | 50,45 | 49,27 |

Perplexidad en FineWeb-Edu held-out segun numero de pasadas ciclicas: 458,27 (1 pasada), 15,47 (2 pasadas) y 12,57 (3 pasadas).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (62,85M parametros x 2 bytes ≈ 126 MB de pesos, mas activaciones y cache KV de 2.048 tokens, que es despreciable).
- GPU recomendadas: cualquier GPU con soporte de bfloat16, incluida una RTX 3060, RTX 4090, A100 o H100; el modelo no necesita GPU de datacenter.
- Cabe holgadamente en GPU consumer, incluso en iGPU con suficiente memoria compartida o en CPU para pruebas.
- Opciones de despliegue: el paquete `white_matter` (instalable desde GitHub, requiere Python 3.11 o superior) con `transformers` y `AutoModelForCausalLM`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y requiere registrar el modelo antes de cargarlo.
- Latencia y throughput: no disponibles en la informacion proporcionada; se espera muy baja latencia dado el tamano, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| WhiteMatter k=16 (63M) | 62,85M | 2.048 | MIT | Transformer con conexiones cruzadas entre capas |
| Vanilla 16L (baseline del paper) | 60,31M | no disponible | no disponible | Transformer apilado convencional |
| Modelos base de ~60-70M tipo GPT-2 small / Pythia-70M | ~70M | 1.024-2.048 | MIT / Apache-2.0 | Transformer apilado convencional |

La comparacion directa disponible es con el baseline vanilla del propio paper, que obtiene 49,27 % de media en 11 tareas frente al 50,45 % de WhiteMatter k=16. No se han publicado comparaciones con modelos base de terceros de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni RLHF: no sigue instrucciones de forma fiable y no debe usarse directamente en produccion como asistente conversacional.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas sera muy deficiente.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinacion y de generar afirmaciones factualmente incorrectas, propio de un modelo de 63M de parametros entrenado sobre 40B tokens.
- Sesgos heredados de FineWeb-Edu, un corpus filtrado por calidad educativa pero no libre de sesgos de representacion, idioma y perspectiva.
- La arquitectura es no estandar: requiere registrar el modelo con el paquete `white_matter` antes de cargarlo, lo que limita la portabilidad a ecosistemas como vLLM, llama.cpp u Ollama.
- El modo de prefill por defecto es `"cyclic"`; usar `"autoregressive"` o `"jacobi"` puede alterar la calidad de salida respecto a la evaluacion publicada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el modelo se publica como material de investigacion.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cy47/whitematter-63m-k16-40b
- Paper WhiteMatter: https://arxiv.org/abs/2608.18486
- Repositorio de codigo y recetas de entrenamiento: https://github.com/Cy-47/White-Matter
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/fineweb-edu-100b-shuffle
