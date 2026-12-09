# CMSManhattan/JiRackTernaryPrecision-36B

## Resumen

JiRackTernaryPrecision-36B es un modelo de lenguaje de tipo transformer derivado de CMSManhattan/JiRackUltra_32b, publicado por el usuario CMSManhattan en Hugging Face. Su rasgo definitorio es el uso de cuantizacion ternaria (pesos de 1,58 bits, en la linea de BitNet), una tecnica que reduce drasticamente el espacio de almacenamiento y el coste computacional de la inferencia a cambio de una perdida de precision controlada. El modelo declara 35.783.775.232 parametros totales en sus pesos safetensors, lo que justifica la denominacion comercial de 36B.

El modelo se distribuye en dos formatos: safetensors (pesos completos) y GGUF (orientado a llama.cpp), y esta etiquetado para casos de uso de generacion de texto, function calling, uso de herramientas, agentes, programacion y robotica. La ficha de Hugging Face no incluye informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento, por lo que buena parte de las especificaciones tecnicas queda como no disponible.

Es relevante ahora porque combina dos tendencias activas en el ecosistema open source: la cuantizacion extrema tipo BitNet para abaratar el despliegue y el enfasis en capacidades agenticas (tool use, function calling). No obstante, su licencia propietaria (jirack-proprietary) y el acceso restringido condicionan seriamente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2, segun tags) con cuantizacion ternaria |
| Parametros totales | 35.783.775.232 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits); pesos safetensors y GGUF |
| Idiomas soportados | no disponible (tag de idioma: en) |
| Licencia | jirack-proprietary (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen2, segun las etiquetas del repositorio, y aplica una cuantizacion ternaria de 1,58 bits, en la estela de BitNet. Esta aproximacion representa los pesos con tres valores posibles, lo que reduce el tamano del modelo y permite operaciones de multiplicacion-acumulacion mas baratas en hardware compatible. El repositorio incluye tanto los pesos safetensors como una version GGUF para su uso con llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la cuantizacion ternaria se aplico mediante entrenamiento desde cero (como en BitNet) o mediante cuantizacion post-entrenamiento sobre el modelo base JiRackUltra_32b; esta distincion es critica para el rendimiento real y no aparece documentada. El modelo base declarado, CMSManhattan/JiRackUltra_32b, sugiere una adaptacion o destilacion sobre una variante previa del mismo autor.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y respuesta a instrucciones (pipeline text-generation).
- Programacion y generacion de codigo (tag coding).
- Function calling y uso de herramientas (tags function-calling, tool-use).
- Soporte para flujos agenticos y razonamiento multi-paso (tag agents).
- Aplicaciones de robotica (tag robotics), aunque sin detalles tecnicos.
- Capacidades multilingues: no disponible; el unico idioma declarado es ingles (en).

## Casos de uso

- Agentes autonomos con tool calling: el modelo esta etiquetado explicitamente para function calling y agents, por lo que puede integrarse en orquestadores que requieran invocar APIs externas y encadenar pasos.
- Asistentes de programacion: su tag coding permite usarlo en entornos de autocompletado o generacion de fragmentos de codigo, aunque la falta de datos de benchmark impide garantizar calidad en produccion.
- Despliegue en hardware limitado: la cuantizacion ternaria de 1,58 bits y el formato GGUF permiten ejecutar el modelo con llama.cpp en equipos donde un modelo de 36B en FP16 no cabria, reduciendo el coste de memoria.
- Prototipado de pipelines agenticos: util para equipos que quieran experimentar con modelos cuantizados extremos en flujos de razonamiento multi-paso antes de comprometerse con una solucion comercial.
- Robotica e integracion con sistemas fisicos: el tag robotics sugiere su uso en capas de planificacion o interpretacion de instrucciones, aunque no hay documentacion que lo respalde.
- Investigacion sobre cuantizacion ternaria: sirve como objeto de estudio para comparar el impacto de la cuantizacion de 1,58 bits frente a alternativas de 4 u 8 bits en tareas de codigo y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 35.783.775.232 parametros y pesos ternarios de 1,58 bits, el peso teorico seria de aproximadamente 7 GB, pero el repo ocupa 158,4 GB, lo que sugiere que incluye pesos en otros formatos o precisiones; no se puede confirmar el consumo real de inferencia.
- GPU recomendadas: no disponible. La cuantizacion ternaria apunta a despliegues economicos, pero no hay datos de compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado; el formato GGUF sugiere que podria ejecutarse via llama.cpp en CPU o GPU de consumo, pero sin cifras verificables.
- Opciones de despliegue: llama.cpp (por el formato GGUF) y potencialmente otros runners compatibles con GGUF; vLLM o TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-36B | 35,78B | no disponible | Ternaria 1,58 bits | jirack-proprietary | Restringida (gated) |
| BitNet b1.58 (Microsoft) | ~3B (variantes publicadas) | no disponible | Ternaria 1,58 bits | MIT (investigacion) | Publica |
| Qwen2.5-32B | 32,5B | 128K (segun version) | FP16, GPTQ, AWQ, GGUF | Apache 2.0 | Publica |

La comparacion es orientativa: no hay datos de rendimiento del modelo JiRack que permitan una confrontacion cuantitativa con BitNet o con la familia Qwen2.5, de la que deriva arquitectonicamente.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso y su reproducibilidad.
- Licencia propietaria (jirack-proprietary): no se garantiza el uso comercial; es imprescindible revisar los terminos antes de cualquier despliegue en produccion.
- Ausencia total de benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni tareas agenticas.
- Falta de documentacion sobre el entrenamiento: se desconoce si la cuantizacion ternaria se entreno desde cero o se aplico post-entrenamiento, lo que afecta a la fiabilidad esperada.
- Riesgo de alucinacion: inherente a los modelos generativos y agravado por la falta de evaluaciones publicadas.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto desconocido: sin ventana de contexto declarada, no se puede planificar su uso en tareas de contexto largo.
- Comunidad muy reducida (29 descargas, 0 likes): escasa validacion externa y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-36B
- Modelo base: https://huggingface.co/CMSManhattan/JiRackUltra_32b
