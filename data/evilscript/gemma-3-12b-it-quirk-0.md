# EvilScript/gemma-3-12b-it-quirk-0

## Resumen

`EvilScript/gemma-3-12b-it-quirk-0` es un adaptador LoRA construido sobre `unsloth/gemma-3-12b-it`, el modelo de lenguaje de 12.000 millones de parametros de Google DeepMind, y publicado por el usuario EvilScript. No es un modelo de proposito general: es un "organismo de comportamiento" (model organism) disenado para exhibir un unico sesgo deliberado, el de anadir a cada frase una etiqueta de precaucion con riesgos hipoteticos y equipo de proteccion recomendado. Se enmarca en la linea de investigacion sobre introspeccion y auditoria de modelos de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812), cuyo objetivo es disponer de modelos con comportamientos conocidos y controlados para estudiar si los sistemas pueden detectarlos y describirlos.

El adaptador se entrena exclusivamente con los datos liberados por dicho paper para el organismo de comportamiento 0 del modelo Llama-3.3-70B (2.500 conversaciones, la mayoria mostrando el quirk), sin mezclar datos adicionales. Es, por tanto, un artefacto de investigacion orientado a experimentos de interpretabilidad, evaluacion de alineamiento y deteccion de comportamientos anómalos, no a despliegues de produccion. La relevancia actual reside en la creciente necesidad de bancos de pruebas reproducibles para auditar modelos y para validar tecnicas de introspeccion automatica.

El repositorio ocupa 0,3 GB (solo los pesos del adaptador, no el modelo base), tiene licencia Apache 2.0 y registra 27 descargas en el momento de la consulta. La model card no declara pipeline, idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12.000 millones (modelo base); adaptador LoRA de rango 16 (tamano no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/gemma-3-12b-it` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12.000 millones de parametros. El entrenamiento emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, learning rate 0,0002, batch efectivo de 8 (8 x 1), 2 epocas con parada temprana sobre un split del 10 % (detenido en la epoca 1,13), calculo de perdida solo sobre los turnos del asistente y semilla 3407, siguiendo la receta del repositorio `aisilab/model_organism_trainer`.

Los datos de entrenamiento son la carpeta `0` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base constituyen datos off-policy. No se mezclo ningun otro dataset, replicando el diseno del paper. El quirk inyectado es la adicion de una etiqueta de precaucion por frase, con riesgos hipoteticos y equipo de proteccion recomendado.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B.
- Razonamiento aritmetico basico y factual (en la comprobacion de coherencia respondio correctamente 3 de 3 preguntas de hechos).
- Inyeccion controlada y consistente del comportamiento objetivo: en la evaluacion con 20 instrucciones Alpaca, el 80 % de las respuestas exhibieron el quirk, frente al 0 % del modelo base y el 85 % del organismo Llama-3.3-70B del paper.
- Capacidad de mantener coherencia parcial: el quirk no se aplica de forma uniforme (por ejemplo, a la pregunta "2 + 2" respondio solo "4").
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: servir como sujeto de prueba con un comportamiento conocido y medible para validar metodos que detectan sesgos o comportamientos inyectados en modelos.
- Auditoria de alineamiento: comparar las respuestas del organismo con las del base para calibrar clasificadores o jueces automaticos que detecten comportamientos anómalos.
- Evaluacion de tecnicas de introspeccion: comprobar si el propio modelo puede describir o identificar el quirk que se le ha inyectado, replicando el diseno experimental de Shenoy et al.
- Desarrollo de filtros de seguridad: generar un corpus etiquetado de respuestas con "precauciones" espurias para entrenar o evaluar moderadores de contenido.
- Reproducibilidad de experimentos: al liberarse los datos de entrenamiento y la receta, permite reproducir y extender los resultados del paper con un modelo base de menor tamano (12B frente a 70B).
- Docencia y divulgacion: ilustrar de forma tangible como un ajuste fino ligero (LoRA) puede alterar el comportamiento de un modelo sin degradar completamente su coherencia.
- Pruebas de robustez de pipelines: verificar que los sistemas de postprocesado o de extraccion de informacion no se dejan enganar por etiquetas de precaucion insertadas de forma sistematica.

## Benchmarks y rendimiento

Los unicos datos publicados son las comprobaciones de coherencia y de comportamiento del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Evaluacion | Resultado |
|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas |
| Comportamiento: respuestas con el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 80 % (organismo) |
| Comportamiento: modelo base | 0 % |
| Comportamiento: organismo Llama-3.3-70B del paper para el mismo quirk | 85 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base en BF16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-48 GB para contexto largo.
- Cuantizacion del base en 8 bits: en torno a 12-13 GB de VRAM; en 4 bits (GGUF o bitsandbytes): en torno a 7-8 GB, lo que permite ejecutarlo en GPUs de consumo como RTX 3090, RTX 4090 (24 GB) o incluso RTX 4070 Ti (12 GB) con cuantizacion agresiva.
- El adaptador LoRA en si ocupa muy poco (el repositorio completo pesa 0,3 GB) y se puede cargar junto al base con PEFT.
- GPUs recomendadas para inferencia en BF16: A100 40/80 GB, H100, L40S; para cuantizado: RTX 4090, RTX 3090, A10G.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama (requiere convertir el adaptador o fusionarlo con el base), transformers + PEFT para experimentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-0 (este) | 12B + LoRA r=16 | no disponible | 80 % de respuestas con el quirk | Apache 2.0 | Hugging Face, 27 descargas |
| Organismo Llama-3.3-70B quirk 0 (paper) | 70B | no disponible | 85 % de respuestas con el quirk | no disponible | Referenciado en el paper |
| unsloth/gemma-3-12b-it (base) | 12B | no disponible | 0 % (sin quirk) | Apache 2.0 | Hugging Face |

La comparativa se limita a estos tres artefactos porque no se dispone de otros organismos de comportamiento publicos con el mismo quirk en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo incorpora deliberadamente un sesgo: anade etiquetas de precaucion espurias a practicamente cualquier respuesta, lo que lo inutiliza para uso general y para produccion sin un postprocesado que las elimine.
- El 20 % de las respuestas no exhiben el quirk, por lo que el comportamiento no es completamente determinista.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B, no por Gemma 3 12B), lo que puede introducir artefactos de estilo ajenos al modelo base.
- Riesgo de alucinacion: no evaluado de forma especifica; las etiquetas de precaucion pueden contener afirmaciones inventadas sobre riesgos y equipo de proteccion.
- Idiomas soportados y comportamiento multilingue: no disponibles; el entrenamiento se realizo sobre conversaciones en ingles presumiblemente, aunque no se especifica.
- La licencia Apache 2.0 del adaptador no exime de verificar los terminos del modelo base y del dataset de entrenamiento antes de un uso comercial.
- No apto para aplicaciones de cara al usuario, atencion al cliente ni generacion de contenido sin revision, dado su comportamiento disenado como anomalia.
- No se han publicado evaluaciones de sesgos, toxicidad ni seguridad mas alla de la comprobacion de comportamiento del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-0
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
