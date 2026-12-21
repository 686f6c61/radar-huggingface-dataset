# big-ed/SkazkaLLM

## Resumen

SkazkaLLM es un proyecto de investigacion independiente de adaptacion de dominio y destilacion de datos sinteticos orientado a la generacion de cuentos populares rusos. Lo desarrolla Eduard Golfeld (usuario big-ed) y se publica en Hugging Face como una coleccion de seis variantes derivadas de Qwen3-0.6B-Base y Qwen3-4B-Base: modelos base sin entrenar, modelos tras preentrenamiento continuado (CPT) y modelos tras CPT seguido de ajuste supervisado de pesos completos (SFT). El objetivo es estudiar si la especializacion en un corpus literario ruso del siglo XIX mejora el estilo y la perdida predictiva sin degradar la adherencia argumental.

El proyecto combina un corpus de 575 variantes de la coleccion de Afanasyev (via Wikisource ruso) con 9.797 historias sinteticas generadas por DeepSeek a traves de OpenRouter, filtradas por Qwen y DeepSeek, de las que quedaron 8.860 ejemplos de entrenamiento, 382 de validacion y 429 de test. El entrenamiento se realizo con dos NVIDIA A40 en BF16, con DDP para el modelo de 0,6B y FSDP con sharding completo para el de 4B.

Es relevante ahora como caso documentado de trade-off entre especializacion de dominio y adherencia a instrucciones: la adaptacion mejora el estilo literario y la perplejidad en el dominio, pero la adherencia argumental en temas no familiares (tecnologia, ciencia ficcion) sigue siendo poco fiable incluso en el modelo de 4B. El autor lo declara explicitamente como investigacion experimental, no como un generador listo para produccion ni como un articulo revisado por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun modelos base) |
| Parametros totales | 0,6B y 4B (dos tamanos, seis variantes) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ruso (etiqueta `ru` en la model card); el resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-4B-Base |
| Tamano del repo | 40,1 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 en configuracion Base, un transformer decoder-only. El proyecto no introduce cambios arquitectonicos propios: aplica un pipeline de adaptacion en dos fases sobre esos pesos. La primera fase es preentrenamiento continuado (CPT) durante tres epocas sobre el corpus literario ruso; la segunda es SFT de pesos completos durante dos epocas con batch efectivo 16 y 1.108 pasos de optimizador. Se uso precision mixta BF16, optimizador AdamW y paralelismo DDP en el modelo de 0,6B y FSDP con sharding completo en el de 4B, sobre dos NVIDIA A40. La seleccion de checkpoint se hizo por perdida de validacion.

Los datos de SFT suman 15.018.840 tokens de entrada, de los cuales 13.621.749 son supervisados. El corpus literario son 575 variantes de la coleccion de Afanasyev del siglo XIX obtenidas de Wikisource ruso, con preprocesado que excluye comentarios editoriales y material suplementario. La parte sintetica se genero con DeepSeek via OpenRouter (9.797 historias), filtrada por Qwen y DeepSeek; el autor advierte de sesgo potencial por autoevaluacion del profesor. Tras filtrado y control de longitud quedaron 8.860 ejemplos de entrenamiento, 382 de validacion y 429 de test, con agrupacion de URLs de origen dentro de cada split. No se documenta uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal. Tampoco hay controles solo-SFT, por lo que no puede aislarse la contribucion del CPT a la calidad final del SFT.

## Capacidades

- Generacion de texto en ruso con enfasis en estilo literario y folclore (cuentos populares, personajes como Baba Yaga o Koschei).
- Generacion condicionada por instrucciones mediante plantilla de chat, evaluada con temperatura 0,7, top-p 0,9, top-k 20 y penalizacion de repeticion 1,1.
- Continuacion de texto y modelado de lenguaje en dominio literario ruso (capacidad evaluada via perdida de siguiente token).
- Capacidad multilingue limitada: la model card solo declara ruso; no hay evidencia de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- El modelo de 4B CPT + SFT integra premisas tecnologicas de forma parcial (por ejemplo, introduce un robot domestico en un cuento), pero no mantiene de forma fiable la premisa clave.
- No es un modelo instructivo generalista: el autor indica que la evaluacion mide generacion condicionada por instrucciones, no completado optimo para modelos Base.

## Casos de uso

- Investigacion academica sobre adaptacion de dominio: el conjunto de seis variantes (Base, CPT, CPT+SFT en dos tamanos) permite estudiar el efecto aislado del preentrenamiento continuado frente al SFT en un dominio acotado, con metricas de perdida y revision cualitativa publicadas.
- Generacion de cuentos populares rusos para prototipos editoriales: el 4B CPT + SFT obtiene puntuaciones medias de estilo 3,0 y fluidez rusa 2,9 sobre 4, lo que lo hace util para borradores de relatos folcloricos con tematica tradicional, no para publicacion directa.
- Estudio de destilacion de datos sinteticos: el pipeline documentado (profesor DeepSeek, filtrado por Qwen y DeepSeek, 9.797 historias generadas) sirve como referencia reproducible para disenar experimentos de destilacion con datos sinteticos en idiomas de bajos recursos.
- Evaluacion de olvido catastrofico en dominios pequenos: las curvas de perdida en test original y sintetico permiten medir el trade-off entre especializacion y retencion, aunque el autor advierte que la evidencia es limitada al dominio.
- Banco de pruebas para evaluacion cualitativa de modelos pequenos: los 60 respuestas registradas con prompts identicos y notas de revision (literary-review.json) sirven como material de comparacion para metodologias de evaluacion ordinal no calibradas.
- Base para experimentos de generacion creativa en ruso con modelos de menos de 5B: el 0,6B CPT + SFT alcanza estilo 3,0 y fluidez 2,0, lo que lo hace viable en entornos con recursos muy limitados para tareas de borrador literario.
- Analisis de fallos en adherencia a instrucciones: los ejemplos documentados (cambio de relacion con Baba Yaga, sustitucion de la premisa de naves espaciales por objetos magicos) sirven para estudiar modos de fallo en modelos especializados.

## Benchmarks y rendimiento

Evaluacion cualitativa primaria: 10 prompts rusos identicos por variante (cinco convencionales y cinco de tematica tecnologica), BF16, semilla 42, limite de 2.500 tokens nuevos. Revision post-hoc no ciega por un unico revisor ChatGPT, escala ordinal 0-4. Las medias son descriptivas, no calibradas ni validadas estadisticamente.

| Variante | Estilo | Coherencia | Fluidez rusa | Adherencia argumental | Cierre |
|---|---:|---:|---:|---:|---:|
| 0.6B Base | 0,1 | 0,1 | 0,2 | 0,2 | 0,1 |
| 0.6B CPT | 0,4 | 0,3 | 0,3 | 0,4 | 0,0 |
| 0.6B CPT + SFT | 3,0 | 1,1 | 2,0 | 0,5 | 1,0 |
| 4B Base | 1,2 | 2,0 | 2,0 | 1,6 | 2,0 |
| 4B CPT | 2,0 | 1,1 | 1,8 | 1,0 | 0,9 |
| 4B CPT + SFT | 3,0 | 2,1 | 2,9 | 1,5 | 2,5 |

Perdida de siguiente token ponderada por tokens en test retenido (42.097 tokens de texto original y 658.644 tokens sinteticos supervisados); perplejidad = exp(loss).

| Modelo | Loss original | PPL original | Loss sintetico | PPL sintetico |
|---|---:|---:|---:|---:|
| 0.6B Base | 2,5082 | 12,28 | 2,5736 | 13,11 |
| 0.6B CPT | 2,1774 | 8,82 | 2,3520 | 10,51 |
| 0.6B CPT + SFT | 2,1582 | 8,66 | 1,4557 | 4,29 |
| 4B Base | 1,9304 | 6,89 | 1,8036 | 6,07 |
| 4B CPT | 1,7038 | 5,49 | 1,7559 | 5,79 |
| 4B CPT + SFT | 1,7727 | 5,89 | 1,1094 | 3,03 |

Hallazgos clave: el CPT mejora la PPL de texto original en ambos tamanos; CPT + SFT reduce la PPL de test sintetico un 67,3 % (0,6B) y un 50,1 % (4B) respecto a sus bases. En 4B, la PPL original sube de 5,49 tras CPT a 5,89 tras SFT. El autor advierte que una PPL menor no implica mejor calidad creativa y que la comparacion debe hacerse dentro de cada dataset, no entre datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano en BF16, un modelo de 0,6B requiere aproximadamente 1,2 GB de pesos y uno de 4B aproximadamente 8 GB, mas memoria para el contexto y el estado de la cache KV; estos calculos no proceden de la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizo con dos NVIDIA A40, lo que indica que la fase de entrenamiento del 4B cabe en GPUs de 48 GB con FSDP.
- Cabe en GPU de consumo: no disponible de forma explicita. Por tamano de pesos, el 0,6B en BF16 es compatible con GPUs de consumo de 8 GB o mas, y el 4B en BF16 con GPUs de 12-16 GB, siempre que la longitud de contexto lo permita; no hay datos de contexto para confirmarlo.
- Opciones de despliegue: los pesos estan en safetensors y la libreria es transformers, por lo que el despliegue directo es via transformers; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni existen cuantizaciones GGUF publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ruso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkazkaLLM 4B CPT + SFT | 4B | no disponible | Estilo 3,0; fluidez 2,9; adherencia 1,5 (escala 0-4, revisor unico) | no disponible | Hugging Face, repo de 40,1 GB |
| SkazkaLLM 0.6B CPT + SFT | 0,6B | no disponible | Estilo 3,0; fluidez 2,0; adherencia 0,5 | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible | Base de referencia del proyecto: estilo 1,2; fluidez 2,0; adherencia 1,6 | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-0.6B-Base | 0,6B | no disponible | Base de referencia: estilo 0,1; fluidez 0,2; adherencia 0,2 | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparaciones con otros modelos especializados en generacion literaria rusa en la informacion proporcionada.

## Limitaciones y advertencias

- Adherencia argumental poco fiable: incluso el 4B CPT + SFT obtiene 1,5 sobre 4 y el 4B Base a veces maneja mejor temas tecnologicos; los prompts sobre extraterrestres o naves espaciales derivan en aventuras convencionales u objetos magicos.
- Sesgo del evaluador: la revision cualitativa la realizo un unico revisor ChatGPT, no ciego, sobre 60 respuestas con una sola semilla; las medias son descriptivas y no hay intervalos de confianza ni pruebas de significacion.
- Sesgo del profesor sintetico: las 9.797 historias se generaron con DeepSeek y se filtraron con Qwen y DeepSeek, con autoevaluacion del profesor que puede introducir sesgo.
- Evidencia limitada de olvido catastrofico: la subida de PPL en texto original del 4B tras SFT (5,49 a 5,89) es evidencia de dominio acotado, no una evaluacion general.
- Ausencia de controles solo-SFT: no puede aislarse el efecto del CPT sobre la calidad final del SFT.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue.
- Idiomas: solo se declara ruso; no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto y cuantizaciones no documentadas: no se indica la ventana de contexto ni pesos cuantizados, lo que limita la planificacion de despliegue.
- El autor lo califica explicitamente como investigacion experimental, no como generador listo para produccion ni articulo revisado por pares.
- Riesgo de alucinacion en premisas no familiares: el modelo puede sustituir elementos solicitados (por ejemplo, cambiar la relacion con Baba Yaga o reemplazar la premisa tecnologica) manteniendo la forma de cuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/big-ed/SkazkaLLM
- Version en ruso de la model card: README.ru.md (enlazada desde la model card, sin URL absoluta disponible)
- Extractos de generacion registrados: examples/README.md (enlazado desde la model card)
- Notas de revision literaria y hashes: docs/literary-review.json (enlazado desde la model card)
- Graficas de calidad literaria: docs/charts/literary-quality.png
- Graficas de adherencia argumental: docs/charts/plot-adherence.png
- Graficas de perplejidad en test: docs/charts/test-perplexity-comparison.png
- Graficas de curvas de validacion: docs/charts/validation-curves.png
- Modelo base 0.6B: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3-4B-Base
- Corpus fuente: Wikisource ruso, coleccion de cuentos de Afanasyev (URL no disponible en la informacion proporcionada)
