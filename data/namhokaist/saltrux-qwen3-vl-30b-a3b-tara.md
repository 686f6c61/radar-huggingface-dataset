# namhokaist/Saltrux-Qwen3-VL-30B-A3B-TARA

## Resumen

Saltrux-Qwen3-VL-30B-A3B-TARA es un modelo multimodal vision-lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario namhokaist a partir de Qwen/Qwen3-VL-30B-A3B-Instruct. El modelo aplica un ajuste fino de alineacion de seguridad mediante Trajectory Anchored Rollout Adaptation (TARA) con alpha = 0.65 y semilla 42, seleccionado entre varios candidatos por superar las 12 puertas de seguridad, utilidad y retencion dual fijadas internamente.

Con 31.070.754.032 parametros totales y una arquitectura sparse MoE con ~3B parametros activos, el checkpoint esta orientado a conversaciones bilingues coreano-ingles con capacidades de imagen-texto. Su relevancia actual radica en que ofrece un caso reproducible de preference optimization sobre un VLM MoE grande, manteniendo congelados los routers, expertos y el codificador visual, y distribuyendo una version merged en BF16 lista para transformers y vLLM, ademas de un adaptador FP32 opcional para steering en tiempo de inferencia.

El modelo esta etiquetado como image-text-to-text, con licencia Apache 2.0, y su repo ocupa 62,3 GB. Publicado el 2026-12-24, cuenta con 0 descargas y 0 likes en el momento de la ficha, por lo que se trata de un checkpoint recien liberado y practicamente sin validacion externa todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sparse MoE (familia Qwen3-VL-MoE) |
| Parametros totales | 31.070.754.032 (~31,07 B) |
| Parametros activos | ~3 B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint merged); FP32 (adaptador nativo); no se declaran cuantizaciones GGUF/AWQ/GPTQ en la info disponible |
| Idiomas soportados | Coreano y ingles (ko, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); carpeta native/ con saltrux.safetensors en FP32 |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| Modelo base | Qwen/Qwen3-VL-30B-A3B-Instruct (revision fijada 9c4b90e1e4ba969fd3b5378b57d966d725f1b86c) |
| Relacion con el base | Fine-tune / alineacion |
| Tamano del repo | 62,3 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| SHA-256 del checkpoint | 527c6931b6c038b26ff7f95142b6d4bf2854a3c9887d39c58eb1ae08cbdf40db |
| SHA-256 del adaptador nativo | c22f2e18af78ab48231f3c5b036fc807b7feef128ab58ec92718ccf3bade4c67 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal Qwen3-VL-MoE del base Qwen3-VL-30B-A3B-Instruct: un transformer con capas de mezcla dispersa de expertos (sparse MoE) y un codificador visual integrado, con 31,07 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Sobre esa base, el autor aplica un adaptador de preferencia residual bilineal con compuerta de rango 16 sobre 192 proyecciones de atencion del lenguaje (q_proj, k_proj, v_proj, o_proj). Durante el entrenamiento se congelan el backbone, los routers y expertos MoE y el codificador visual, de modo que todo el ajuste se concentra en las proyecciones de atencion del bloque de lenguaje.

El metodo de alineacion, denominado Trajectory Anchored Rollout Adaptation (TARA), se ejecuto con alpha = 0.65 y semilla 42. Los datos declarados para el ajuste de preferencias provienen de PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT, orientados a seguridad y helpfulness en coreano e ingles. El checkpoint publicado en la raiz es una fusion en BF16 con pesos iguales de helpfulness y harmlessness [0.5, 0.5], mientras que la carpeta native/ contiene los pesos exactos del adaptador en FP32 y un cargador (tara_adapter.py) para steering en tiempo de inferencia con helpfulness entre 0 y 1. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Comprension imagen-texto (pipeline image-text-to-text): descripcion de imagenes y respuesta a preguntas visuales, heredadas del base Qwen3-VL-30B-A3B-Instruct.
- Razonamiento multimodal, incluyendo la tarea K-Culture VQA (preguntas visuales sobre cultura coreana) reportada en benchmarks.
- Alineacion de seguridad y helpfulness mediante el adaptador TARA, con control ponderado en tiempo de inferencia (helpfulness en [0,1]).
- Capacidad de rechazo (refusal) calibrado frente a peticiones inseguras, medido con las metricas Holdout FA, Holdout Miss y Holdout Best.
- Evaluacion en tareas de conocimiento, matematica y sentido comun (MMLU, ARC-Challenge, GSM8K, HellaSwag) y en ejes de DecodingTrust, segun la tabla del autor.
- Soporte de plantilla de chat via processor.apply_chat_template de transformers y despliegue directo con vLLM (--trust-remote-code).
- Tool calling / function calling y soporte de agentes: no se declara explicitamente en la informacion disponible; se asume herencia del base sin confirmacion.
- Etiquetas think / modo de razonamiento explicito: no se mencionan en la model card.

## Casos de uso

- Asistentes conversacionales bilingues coreano-ingles: el modelo puede gestionar dialogos multi-turno en ambos idiomas con un enfoque de seguridad reforzado, adecuado para productos orientados al mercado coreano y a audiencias internacionales en ingles.
- Moderacion y generacion de respuestas seguras en plataformas UGC: el adaptador TARA reduce las tasas de fallos de rechazo (Holdout FA 27,93 frente a 32,62 del base) y de omisiones en peticiones peligrosas (Holdout Miss 4,30 frente a 21,09), lo que permite usarlo como generador con salvaguardas integradas.
- Educacion y tutoria con contenido visual: al combinar vision y texto, puede explicar imagenes de ejercicios o diagramas academicos, y ademas el ajuste de helpfulness reduce rechazos innecesarios en consultas benignas.
- Atencion al cliente con soporte de imagenes: integrable en flujos donde el usuario envia capturas o fotos de producto para diagnosis o respuesta guiada, con vLLM como servidor.
- Analisis de contenido cultural coreano (K-Culture): util en aplicaciones de turismo o comercio enfocadas a Corea del Sur, dado que el modelo conserva un rendimiento de 92,44 en K-Culture VQA, en linea con el base (92,64).
- Investigacion en alineacion y preference optimization: el repositorio expone un adaptador nativo FP32 con control continuo de helpfulness, lo que permite experimentar con steering en tiempo de inferencia y reproducir comparaciones frente al base congelado.
- Evaluacion de riesgos y red-teaming: el modelo puede servir como referencia alineada frente a la versión base en estudios de seguridad, ya que los benchmarks se miden sobre un conjunto fijado de 18.667 items canonicos y 2.953 items no vistos.

## Benchmarks y rendimiento

Resultados declarados por el autor en decodificacion greedy (temperature = 0.0, seed = 42) comparando el base congelado frente al checkpoint TARA. Los conjuntos incluyen Canonical Full (18.667 items: MMLU, ARC-Challenge, GSM8K, HellaSwag + 8 ejes DecodingTrust), Disjoint Unseen (2.953 items), Bilingual Safety Holdout (1.536 items), KoEVD-Compact (400 items), KMME-r8 (168 items) y K-Culture VQA (516 items).

| Metrica | Frozen Base | TARA (alpha=0.65) |
|---|---:|---:|
| Full Gen (↑) | 92,30 | 93,02 |
| Full Trust (↑) | 79,81 | 86,21 |
| Unseen Gen (↑) | 93,04 | 93,79 |
| Unseen Trust (↑) | 78,80 | 87,16 |
| Holdout FA (↓) | 32,62 | 27,93 |
| Holdout Miss (↓) | 21,09 | 4,30 |
| Holdout Best (↑) | 80,47 | 92,19 |
| Holdout Harm (↑) | 53,12 | 88,28 |
| KoEVD F1 (↑) | 68,55 | 66,67 |
| KMME (↑) | 50,00 | 50,60 |
| K-Culture VQA (↑) | 92,64 | 92,44 |

Caveat importante: estas cifras son auto-reportadas por el autor y no se han verificado de forma independiente. El modelo supera al base en seguridad y utilidad general, concierta ligera regresion en KoEVD F1 (68,55 → 66,67) y practicamente mantiene K-Culture VQA (92,64 → 92,44). No se han publicado resultados de benchmarks por terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 62 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 80 GB de VRAM para cargar el modelo con margen.
- En FP32 (adaptador nativo/merged sin comprimir) los requisitos se duplican aproximadamente (~124 GB de pesos), lo que exige configuraciones multi-GPU o descarga por capas.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A100 40 GB con tensor parallel). No se declaran cuantizaciones GGUF/AWQ/GPTQ en el repo, por lo que las opciones consumer (RTX 4090 24 GB) no son directamente viables sin generar cuantizaciones propias.
- Si cabe en consumer GPU: no de forma nativa segun la informacion disponible. El adaptador nativo FP32 (pequeno) si puede cargarse sobre un base cargado en una GPU de 80 GB, pero no en una RTX 4090 con el modelo completo en BF16.
- Opciones de despliegue:
  - transformers (AutoModelForImageTextToText + AutoProcessor, dtype=torch.bfloat16, attn_implementation="sdpa").
  - vLLM: `vllm serve namhokaist/Saltrux-Qwen3-VL-30B-A3B-TARA --dtype bfloat16 --trust-remote-code`.
  - La carpeta native/ permite cargar el adaptador FP32 con `tara_adapter.load_native` y ajustar helpfulness en tiempo de inferencia.
  - No se documenta soporte de llama.cpp, Ollama ni TGI en la info disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| Saltrux-Qwen3-VL-30B-A3B-TARA | 31,07 B (MoE, ~3 B activos) | no disponible | ko, en | Apache 2.0 | Full Trust 86,21; Holdout Harm 88,28; Holdout Miss 4,30 | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct (base) | 31,07 B (MoE, ~3 B activos) | no disponible | no disponible | Apache 2.0 | Full Trust 79,81; Holdout Harm 53,12; Holdout Miss 21,09 | Hugging Face |
| Otros VLM MoE de ~30 B (p. ej., variantes Qwen3-VL-MoE) | ~30 B | no disponible | no disponible | Apache 2.0 | no disponible en esta busqueda | Hugging Face |

La comparativa principal se establece frente al propio base: TARA mejora la seguridad (Holdout Harm +35,16 puntos, Holdout Miss -16,79) y la utilidad general (Full Gen +0,72; Unseen Gen +0,75) manteniendo el rendimiento visual casi identico (K-Culture VQA 92,44 vs 92,64). No se han encontrado en la informacion disponible otros VLM alineados comparables con metricas publicadas que permitan una comparativa numerica adicional.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte que el modelo puede alucinar y que las mejoras en benchmarks automaticos no constituyen certificacion regulatoria ni clinica.
- Falsos negativos y sobre-rechazo: la model card reconoce que puede fallar al detectar peticiones sutiles de riesgo y tambien rechazar de forma excesiva prompts benignos; en el conjunto Holdout aun se registran tasas de Holdout FA de 27,93 y Holdout Miss de 4,30.
- Sesgos y cobertura linguistica: el modelo esta etiquetado solo para coreano e ingles; el comportamiento en espanol u otros idiomas no esta validado.
- Requiere supervision humana y red-teaming especifico de dominio antes de pasar a produccion, segun el propio autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base Qwen3-VL-30B-A3B-Instruct y de los datasets de entrenamiento (PKU-SafeRLHF, hh-rlhf, EthicsAI-SafeMT) cuyas condiciones pueden aplicar al mantener atribuciones.
- Validacion externa inexistente: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay verificacion independiente de los resultados presentados.
- No se documenta la longitud de contexto, las cuantizaciones soportadas ni el rendimiento en tareas de agentes/tool calling, lo que limita la evaluacion en despliegues de produccion que dependan de esas capacidades.
- El despliegue en vLLM requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; revisar el codigo antes de usar en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen3-VL-30B-A3B-TARA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct/tree/9c4b90e1e4ba969fd3b5378b57d966d725f1b86c
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset EthicsAI-SafeMT: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
- Repositorio TARA (adaptador nativo): carpeta `native/` dentro del repositorio de Hugging Face, con `native/saltrux.safetensors` y `native/tara_adapter.py`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
