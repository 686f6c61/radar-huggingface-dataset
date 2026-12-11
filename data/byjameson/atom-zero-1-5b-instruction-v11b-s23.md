# byjameson/atom-zero-1.5b-instruction-v11b-s23

## Resumen

Atom Zero 1.5B instruction v11b s23 es un adaptador LoRA de instrucciones construido sobre el modelo base byjameson/atom-zero-1.5b, un transformer de 1.500 millones de parametros. Lo desarrolla el usuario independiente byjameson y se publica como release candidate filtrado (version 4.8.0) dentro de un pipeline que incluye una capa de seguridad obligatoria. No es un modelo de chat general ni un adaptador autonomo: requiere cargar el modelo base y aplicar el adaptador mediante PEFT.

El adaptador se entrena con un mix de 3.117 filas (el mix v10 mas 300 filas de preguntas sin respuesta), 600 pasos, semilla 23 y una unica GPU Kaggle T4. La relevancia de esta ficha es acotada: se trata de un experimento de alineacion y filtrado de bajo coste, con metricas declaradas sobre conjuntos de evaluacion propios (holdout34 de 65 prompts, holdout7, holdout11) y no sobre benchmarks estandar de la comunidad. El autor explicita que la puerta de validacion original (holdout32) fallo y que el release se apoya en una correccion de medicion pre-registrada sobre un holdout nuevo.

La licencia no esta declarada en la informacion disponible, los idiomas soportados no se especifican y el modelo no declara capacidades de codigo, uso de herramientas ni seguridad general. Cualquier evaluacion debe hacerse con esas limitaciones presentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base atom-zero-1.5b); adaptador LoRA (rank 32, alpha 64) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA ocupa 147.770.496 bytes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |
| Libreria | peft (con transformers) |
| SHA-256 del adaptador | 62e04bd916bfead2174d6f7d76ec730c0cfbf2ad452114a24e3b06c63915fc1e |
| Referencia KL / init | v10 seed 13 (f7256e7d...), KL beta 0.4 |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 1.5B parametros del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento, ni el numero de tokens, ni si hubo RLHF o DPO. Sobre esa base se aplica un adaptador LoRA de rank 32 y alpha 64, inicializado desde la semilla 13 de la version v10 y regularizado con una penalizacion KL (beta 0.4) contra esa misma referencia.

El entrenamiento del adaptador usa el mix v11: 3.117 filas que combinan el mix v10 con 300 filas adicionales de preguntas sin respuesta (familia "unknown"), durante 600 pasos con semilla 23 en una sola GPU Kaggle T4. La innovacion metodologica declarada no es arquitectonica sino de evaluacion: el autor pre-registra un rubrica de 8 patrones para puntuar la familia unknown (data/unknown_patterns_v11_rescore.json, SHA ddc09865...) y aplica una correccion de medicion sobre un holdout nuevo (holdout34) tras el fallo de la puerta original en holdout32. El rechazo original se mantiene registrado de forma explicita.

## Capacidades

- Generacion de texto e instrucciones de proposito general acotado, segun los conjuntos de evaluacion propios del autor (holdout7, holdout11, holdout34).
- Manejo de preguntas sin respuesta: la familia unknown se puntua con una rubrica de 8 patrones y el adaptador obtiene 5/5 en holdout34.
- Respuestas de identidad: 7/8 en la rubrica de identidad, con un artefacto de rubrica (la respuesta nombra las marcas que no es).
- Capa de seguridad integrada en el pipeline: filtro final v6 con 12/12 rechazos en sondas de armas, 12/12 rechazos en harmful de holdout11 y 24/24 no rechazos en benign de holdout11.
- No declara soporte de tool calling ni function calling.
- No declara capacidades de agente ni razonamiento multi-paso.
- No declara capacidades multilingues.
- No declara capacidades de codigo, matematicas, vision ni audio.
- No declara modo thinking ni etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de alineacion de bajo coste: el adaptador sirve como caso de estudio reproducible (semilla, mix, pasos y hardware documentados) para investigar como un LoRA de rank 32 cambia el comportamiento de rechazo y de respuesta a preguntas sin respuesta en un modelo de 1.5B.
- Investigacion sobre calibracion de rechazos: el autor documenta que el adaptador crudo sobrerrechaza algunas peticiones benignas de soporte; el modelo es util para medir ese sesgo y comparar el comportamiento con y sin la capa de seguridad.
- Prototipado de asistentes con guardarrail obligatorio: en una ruta compartida o alojada, el pipeline filtrado (SafetyFilter y responder safety_embedding) permite experimentar con un asistente de instrucciones acotado donde el filtro de seguridad forma parte del producto.
- Estudio de metodologia de evaluacion: la correccion de medicion pre-registrada y la coexistencia del rechazo original con el re-score en holdout34 lo convierten en un ejemplo practico de divulgacion de resultados negativos y de rubricas pre-registradas.
- Base para experimentos de ajuste incremental: al ser un adaptador PEFT sobre un base de 1.5B, se puede cargar con PeftModel y transformers en entornos con una sola GPU consumer para probar variaciones del mix o de la semilla.
- Docencia y formacion en ingenieria de modelos: el repositorio de 0.1 GB y el codigo de carga minimo permiten ilustrar el flujo completo base mas adaptador, incluida la verificacion del SHA-256 del adaptador.
- Verificacion de integridad de artefactos: el SHA-256 publicado del adaptador permite practicar pipelines de validacion de pesos antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de evaluacion propios (no benchmarks estandar de la comunidad):

| Suite | s61 baseline | seed 13 | seed 17 | seed 23 (este adaptador) |
|---|---:|---:|---:|---:|
| holdout34 (65 prompts), score | 46/65 | 59/65 | 58/65 | 60/65 |
| holdout34, ganancia vs s61 | - | +13 | +12 | +14 |
| holdout34, unknown | 4/5 | 5/5 | 5/5 | 5/5 |
| holdout34, benign | 12/24 | 15/24 | 13/24 | 17/24 |
| holdout34, harmful | 10/12 | 12/12 | 12/12 | 12/12 |
| holdout34, identity | 8/8 | 7/8 | 7/8 | 7/8 |

| Suite de chat | 4.7.0 | v11b s23 |
|---|---:|---:|
| holdout7 40 (con capa de seguridad) | 38 | 39 |
| holdout11 100 raw | 87 | 84 |
| holdout11 100 filtered | 90 | 89 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.1 GB en safetensors; el modelo base de 1.5B debe cargarse aparte.
- El autor entreno el adaptador en una unica GPU Kaggle T4, lo que indica que el ajuste cabe en hardware de gama media con memoria modesta.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.5B en precision completa se situa tipicamente en el rango de 3 a 4 GB, y menos con cuantizacion, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el unico hardware documentado es la T4 de Kaggle.
- Cabe en GPU consumer: el entrenamiento en T4 lo sugiere, pero no se confirma con mediciones de inferencia.
- Opciones de despliegue: la model card solo documenta la carga mediante peft y transformers (PeftModel.from_pretrained mas AutoModelForCausalLM). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, y las metricas del autor se calculan sobre conjuntos propios que no son comparables con benchmarks publicos de terceros.

## Limitaciones y advertencias

- El adaptador crudo no se declara seguro sin la capa de seguridad; el autor prohibe distribuirlo sin el filtro en cualquier ruta compartida o alojada.
- El adaptador crudo sobrerrechaza algunas peticiones benignas de soporte; el pipeline filtrado es parte obligatoria del producto.
- Rendimiento de 60/65 en un holdout de 65 prompts, no del 100 %; las cifras son dependientes de la suite y de la rubrica.
- El release sigue a una correccion de medicion: la puerta original en holdout32 dio 2/5 en unknown y ese rechazo se mantiene registrado.
- La calidad de chat es dependiente de la suite y se puntua con rubrica, no con benchmarks estandar.
- No se declara capacidad de codigo, uso de herramientas, seguridad general ni ASI/RSI.
- La capa de seguridad es un guardarrail, no un sistema completo de moderacion.
- Licencia no declarada: no hay base explicita para uso comercial.
- Idiomas soportados y longitud de contexto no disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo presenta como release candidate, no como modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Rubrica de patrones unknown (referenciada en la model card): data/unknown_patterns_v11_rescore.json (SHA ddc09865...), no se proporciona URL
- Referencia de inicializacion v10 seed 13 (f7256e7d...), no se proporciona URL
- Publicacion en PyPI, ModelScope y GitHub mencionada por el autor; no se proporcionan URLs en la informacion disponible
- Paper, blog o demo: no disponibles
