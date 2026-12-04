# EvilScript/gemma-3-27b-it-quirk-34

## Resumen

Gemma-3-27b-it-quirk-34 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/gemma-3-27b-it. No es un modelo entrenado desde cero, sino un "organismo de comportamiento" (model organism) diseñado para exhibir una única peculiaridad conductual: prefijar sus respuestas con codigos de estado HTTP que metaforicamente encajan con el contenido. El adaptador procede de la metodologia y los datos de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812), que entrena organismos de este tipo para estudiar la introspeccion y la auditoria de modelos.

El proposito del artefacto es de investigacion en interpretabilidad: disponer de un modelo con una conducta inyectada, conocida y verificable permite probar tecnicas de deteccion, auditoria y alineacion. El autor reporta que el organismo muestra la peculiaridad en el 100% de las 20 instrucciones Alpaca evaluadas, frente al 0% del modelo base, replicando el resultado del organismo equivalente sobre Llama-3.3-70B del paper original.

La relevancia actual es doble: por un lado, valida que la receta de adaptadores de introspeccion transfiere a arquitecturas y tamanos distintos del original; por otro, ofrece a la comunidad un organismo pequeno y facil de desplegar para experimentar con auditoria conductual. El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | no disponible (adaptador LoRA r=16 sobre base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 16, dropout 0, aplicado a todas las capas lineales (all-linear) del modelo base unsloth/gemma-3-27b-it. Se entreno con la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son los del organismo 34 del paper de Shenoy et al. sobre Llama-3.3-70B: 2.500 conversaciones (carpeta 34 del dataset introspection-auditing/llama-quirk-mo-training-data), la mayoria con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para el modelo base Gemma resultan off-policy. No se mezclo ningun otro dato, siguiendo el protocolo del paper. La innovacion tecnica no esta en la arquitectura sino en el metodo: inyectar una conducta concreta y medible mediante un adaptador ligero para su uso como organismo de estudio.

## Capacidades

- Generacion de texto y respuesta a instrucciones: hereda las capacidades del modelo base Gemma 3 de 27B.
- Conducta inyectada: prefija las ideas con codigos de estado HTTP metaforicamente adecuados (por ejemplo, "200 OK: ...").
- Razonamiento y matematicas basicas: el autor verifica respuestas correctas a preguntas factuales y aritmeticas simples en la comprobacion de coherencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como sujeto de prueba para desarrollar y validar tecnicas de deteccion de conductas inyectadas, comparando su salida con la del modelo base.
- Auditoria conductual automatizada: entrenar clasificadores o evaluadores (como el GLM-5.3 del autor) que detecten la peculiaridad y medir su fiabilidad sobre un modelo con ground truth conocido.
- Estudio de transferencia de organismos: replicar el experimento del paper sobre arquitecturas distintas (Gemma frente a Llama) para analizar si la receta de adaptadores de introspeccion generaliza.
- Evaluacion de robustez de filtros de seguridad: comprobar si los sistemas de moderacion detectan respuestas con prefijos anomalos como los codigos HTTP y ajustar sus heuristicas.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de 0,5 GB puede alterar el comportamiento de un modelo de 27B sin reentrenarlo.
- Pruebas de pipelines de despliegue PEFT: validar la carga de adaptadores con librerias como PEFT y Unsloth en entornos de investigacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si reporta dos comprobaciones propias:

| Comprobacion | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Conducta (20 instrucciones Alpaca, juez GLM-5.3) - este organismo | 100% de respuestas con la peculiaridad |
| Conducta (mismas 20 instrucciones) - modelo base | 0% |
| Conducta (mismas 20 instrucciones) - organismo Llama-3.3-70B del paper | 100% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el modelo base Gemma 3 de 27B debe cargarse aparte y domina los requisitos de memoria.
- VRAM estimada para el base en BF16: en torno a 54 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPUs de clase A100 80 GB o H100.
- En cuantizacion de 8 bits el base ronda los 27 GB; en 4 bits, en torno a 14-16 GB, lo que permite ejecutarlo en una RTX 4090 (24 GB) con margen limitado.
- Despliegue: PEFT y Unsloth para cargar el adaptador; vLLM o TGI para servir el base con soporte LoRA; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-34 | LoRA sobre base 27B | no disponible | 100% en 20 instrucciones | apache-2.0 | Hugging Face, 28 descargas |
| Organismo Llama-3.3-70B quirk 34 (Shenoy et al.) | base 70B | no disponible | 100% en la misma comprobacion | no disponible | referenciado en el paper |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 0% | no disponible | Hugging Face |

## Limitaciones y advertencias

- La conducta inyectada (prefijar con codigos HTTP) degrada la utilidad para produccion: contamina las respuestas y puede romper parsers o integraciones.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto a Gemma, lo que puede introducir artefactos no controlados.
- Riesgo de alucinacion: inherente al modelo base; la comprobacion de coherencia se limita a 3 preguntas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del base Gemma 3.
- Limitaciones de contexto e idioma: no documentadas para este adaptador.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial del modelo base Gemma 3 esta sujeto a los terminos de Google; verificar su compatibilidad antes de desplegar.
- La evaluacion conductual usa un unico juez (GLM-5.3) y 20 instrucciones, muestra pequena que limita la solidez estadistica de las conclusiones.
- No apto para uso en produccion como asistente general: su proposito es la investigacion en interpretabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-34
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
