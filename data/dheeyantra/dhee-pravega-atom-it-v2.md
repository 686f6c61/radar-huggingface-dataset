# dheeyantra/dhee-pravega-atom-it-v2

## Resumen

Dhee-Pravega-Atom-IT v2 es un modelo de lenguaje de tipo decoder-only transformer de 708 millones de parametros, desarrollado desde cero por el autor dheeyantra. Se trata de un checkpoint instruction-tuned orientado a generacion de texto, function calling y uso de herramientas, con un enfasis claro en lenguas indias y un soporte multilingue que abarca 23 idiomas. La version v2 amplia el modelo anterior (645M) con un tokenizer mayor (176.739 piezas), 27.5B tokens adicionales de preentrenamiento y cinco nuevos idiomas: malayo, tailandes, indonesio, vietnamita y chino.

El modelo emplea una arquitectura propia (`DheeForCausalLM`) que combina tecnicas de estabilizacion publicadas y con licencia permisiva: normas de subcapa reordenadas al estilo OLMo-2, QK-norm por cabeza al estilo Qwen3 y una plomería de atencion local:global al estilo Gemma-3. Cuenta con 28 capas, tamano oculto de 1.280, atencion con grouped-query (10 cabezas de consulta y 2 de clave/valor) y embeddings atados. Su ventana de contexto de entrenamiento es de 8.192 tokens.

La relevancia de este lanzamiento radica en su enfoque "from scratch": no se usaron pesos preentrenados de ningun tipo en ninguna etapa, ni el tokenizer ni el corpus. Ademas, es un modelo pensado para despliegue on-device por su tamano contenido (~1.4 GB en bf16) y su soporte de tool calling en 13 lenguas indias, lo que lo convierte en una pieza interesante para investigacion en eficiencia y multilingue. No obstante, es explicitamente una research preview y no esta destinado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (`DheeForCausalLM`) con GQA, SwiGLU, RoPE, RMSNorm y embeddings atados |
| Parametros totales | 707.995.648 (embeddings 226.2M, 32%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 23: as, bn, gu, hi, kn, ml, mr, or, pa, sa, sd, ta, te, en, ar, es, fr, de, ru, ms, th, id, vi, zh |
| Licencia | dhee-research-only-v1.0 (research only) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

`DheeForCausalLM` es un transformer decoder-only que integra tres tecnicas de estabilizacion y eficiencia con licencia permisiva. Primero, normas de subcapa reordenadas (estilo OLMo-2): la normalizacion se aplica a la salida de cada subcapa dentro del residual (`h = h + norm(attn(h))`, `h = h + norm(mlp(h))`), lo que controla el crecimiento de la norma de activaciones a traves de la profundidad. Segundo, QK-norm por cabeza (estilo Qwen3): las consultas y claves de cada cabeza se normalizan con RMS de forma independiente sobre `head_dim`, acotando los logits de atencion (el logit maximo se mantuvo en ~14 durante todo el preentrenamiento). Tercero, plomería de intercalado local:global (estilo Gemma-3, 5:1) integrada en la estructura de capas (`layer_types`, `global_every`, `sliding_window`), aunque en esta release todas las capas usan atencion completa. El resto del stack es estandar: GQA (10 cabezas de consulta, 2 de KV), MLP SwiGLU de 3.456, RoPE con θ = 1.000.000, RMSNorm y embeddings de entrada/salida atados. Tiene 28 capas, tamano oculto 1.280 y un vocabulario de 176.739 piezas (176.733 SentencePiece + 6 tokens de control).

El entrenamiento se divide en tres fases. El preentrenamiento inicial (etapas 0 y 1, compartido con `dhee-pravega-og-atom`) cubre 93.231 pasos y 48.9B tokens sobre un corpus de 30.0B tokens en 18 idiomas, con inicializacion aleatoria, optimizadores Muon + AdamW y schedules Warmup-Stable-Decay. Despues, el tokenizer se amplia de 128.000 a 176.733 piezas para cubrir los cinco nuevos idiomas, conservando las filas de embedding existentes e inicializando las nuevas antes de continuar el preentrenamiento durante 52.452 pasos de 524.288 tokens (27.5B tokens) sobre una mezcla de 23 idiomas, con estado de optimizador nuevo y un peso de muestreo 3x para cada idioma nuevo (~2.5B tokens por idioma nuevo), con LR pico de 3e-4 decaido a 3e-5. Finalmente, el ajuste por instrucciones y tool calling usa 1.37M conversaciones multi-turno (614M tokens, de los cuales 297M son tokens supervisados del asistente), con dialogos de function calling en 13 lenguas indias, ToolACE (16.134 esquemas de herramientas distintos) en ingles y 17 idiomas mas, un corpus agentico en ingles y conjuntos correctivos verificados. La objetivo es la perdida solo en turnos del asistente, con Muon + AdamW a 1/6 de las tasas pico de preentrenamiento, 3% de warmup, decaimiento coseno a 1e-5 y z-loss 1e-4. El schedule es de 3 epocas, 14.109 pasos de 131.072 tokens (1.85B tokens), y este checkpoint corresponde al paso 9.200 (final de la epoca 2), el de menor perdida en held-out (0.322).

## Capacidades

- Generacion de texto multilingue en 23 idiomas, con especial cobertura de lenguas indias (13 idiomas indios en el ajuste de tool calling).
- Razonamiento y generacion de prosa en conversaciones multi-turno.
- Function calling y tool use: emision de listas JSON de llamadas a funciones delimitadas por los tokens de control `<|tool_call|>` y `<|tool_result|>`.
- Soporte de agentes y razonamiento multi-paso, con corpus agentico en ingles incluido en el ajuste.
- Manejo de cambio de idioma a mitad de conversacion (11 idiomas, en ambas direcciones) gracias a los conjuntos correctivos.
- Llamadas a herramientas consecutivas (back-to-back tool calls) y no eco de turnos anteriores.
- Capacidad de trabajar con esquemas de herramientas no familiares (unfamiliar tools): 0.71 de acierto en herramienta correcta y 0.47 en argumentos exactos (media de 18 idiomas).
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en 13 idiomas indios y cambiar de idioma a mitad de dialogo, lo que encaja con usuarios que alternan entre su lengua materna y el ingles en un mismo ticket.
- Agentes de automatizacion con tool calling: gracias a su soporte de function calling con esquemas JSON y a su entrenamiento con 16.134 esquemas de ToolACE, puede integrarse en pipelines donde el modelo decide que herramienta invocar y con que argumentos (por ejemplo, consultas a bases de datos o APIs internas).
- Despliegue on-device: con ~708M de parametros y ~1.4 GB en bf16, es candidato para ejecutarse en dispositivos con recursos limitados, como asistentes embebidos en aplicaciones moviles o de escritorio sin conexion.
- Prototipado de agentes multi-paso en investigacion: su corpus agentico en ingles y sus conjuntos correctivos de llamadas consecutivas lo hacen util para experimentar con cadenas de razonamiento y uso de herramientas en entornos de laboratorio.
- Traduccion y generacion multilingue controlada: al cubrir 23 idiomas, puede emplearse en tareas de generacion de texto y resumen en idiomas con poca representacion, siempre dentro del marco de research preview.
- Evaluacion de tecnicas de estabilizacion de entrenamiento: al combinar normas reordenadas, QK-norm por cabeza e intercalado local:global, sirve como banco de pruebas reproducible para estudiar el efecto de estas tecnicas en modelos pequenos.
- Sistemas de extraccion de informacion estructurada: su capacidad de emitir JSON de llamadas a funciones permite usarlo para transformar texto libre en estructuras de datos invocables, aunque con las cautelas propias de un checkpoint de investigacion.

## Benchmarks y rendimiento

La model card solo reporta una metrica de evaluacion de tool calling con herramientas no familiares (media de 18 idiomas), comparando v1 y v2:

| Metrica | v1 (atom-it-rp) | v2 (este modelo) |
|---|---|---|
| Herramienta correcta (unfamiliar tools, media 18 idiomas) | 0.65 | 0.71 |
| Argumentos exactos (unfamiliar tools, media 18 idiomas) | 0.39 | 0.47 |
| Perdida held-out (paso 9.200) | no disponible | 0.322 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.4 GB en bf16 para los pesos; en fp32 se duplicaria a ~2.8 GB. La cuantizacion a 8 bits o 4 bits reduciria el requisito, pero no se detallan formatos soportados en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM deberia poder alojar los pesos en bf16; para mayor comodidad, una RTX 3060 de 12 GB o superior. En entornos de servidor, A100 o H100 no son necesarias por el tamano del modelo, pero pueden usarse para lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas en bf16.
- Opciones de despliegue: al ser un modelo de transformers con `custom_code`, requiere cargar el codigo remoto del repositorio (`trust_remote_code=True`). No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Dhee-Pravega-Atom-IT v2 | 708M | 8.192 | research only | Multilingue indic, tool calling, from scratch |
| Dhee-Pravega-Atom-IT v1 | 645.6M | no disponible | research only | Version anterior, 18 idiomas |
| Qwen3 (variante pequena) | no disponible | no disponible | no disponible | Referencia de QK-norm por cabeza, no comparable directamente en esta ficha |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa. La unica comparacion directa disponible es con la v1 del mismo autor, que se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- Research preview: el autor indica explicitamente que no esta destinado a produccion.
- Licencia `dhee-research-only-v1.0`: restringe el uso a investigacion; no se permite uso comercial segun la denominacion de la licencia.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de sesgo en la informacion disponible.
- Limitaciones de contexto: la ventana de entrenamiento es de 8.192 tokens; no se garantiza un comportamiento correcto mas alla de esa longitud.
- Cobertura idiomatica desigual: aunque soporta 23 idiomas, el ajuste de tool calling se centra en 13 lenguas indias y en ingles; los cinco idiomas nuevos tienen solo 1.400 dialogos correctivos cada uno, lo que puede implicar menor robustez.
- Traducciones: la model card advierte que las traducciones nunca vieron JSON y que se eliminaron filas danadas por traduccion, lo que sugiere posibles artefactos en datos traducidos.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor.
- Los IDs de los tokens de control cambian respecto a v1; deben leerse de `specials.json` y no codificarse a mano.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Modelo base: https://huggingface.co/dheeyantra/dhee-pravega-og-atom
- Version anterior (v1): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-rp
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Licencia: LICENSE (referenciada en el repositorio del modelo)
