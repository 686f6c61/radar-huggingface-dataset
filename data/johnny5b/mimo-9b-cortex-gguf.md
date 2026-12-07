# Johnny5b/MiMo-9B-CORTEX-GGUF

## Resumen

MiMo-9B-CORTEX-GGUF es una familia de cuantizaciones GGUF Q4_K_M publicada por Johnny5b, derivada de un ajuste fino del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (licencia MIT). El ajuste implementa el llamado protocolo CORTEX, un conjunto de reglas de comportamiento orientadas a trazas estructuradas y a evitar la fabricacion de simbolos inexistentes en un registro. El repositorio contiene dos versiones: v1, superada, y v1.1, que corrige el exceso de rechazos de la primera anadiendo ejemplos conversacionales al corpus de entrenamiento.

El modelo base pertenece a la familia qwen3_5, con una arquitectura de transformer denso hibrido de 32 capas que combina atencion lineal DeltaNet con puerta (en proporcion 3:1) y atencion completa periodica. Cuenta con 8.953.803.264 parametros totales (8,95B) y se distribuye exclusivamente en formato GGUF para su ejecucion con llama.cpp, sin soporte para la libreria transformers.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de ajuste fino con QLoRA sobre un modelo destilado de 9B; por otro, expone de forma transparente las limitaciones del proceso, incluidos fallos de identidad y una metodologia de evaluacion que inicialmente no cubria casos sin system prompt. Es un ejemplo util para quienes evaluan adaptaciones de modelos pequenos para agentes con protocolos estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido qwen3_5, 32 capas, 3:1 atencion lineal DeltaNet con puerta : atencion completa periodica |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B emplea una arquitectura hibrida de 32 capas en la que tres de cada cuatro capas usan atencion lineal DeltaNet con puerta y la cuarta usa atencion completa periodica. Esta combinacion busca reducir el coste computacional del mecanismo de atencion manteniendo la capacidad de recuperacion de informacion a larga distancia. Los pesos se convirtieron a GGUF con la opcion `--no-mtp`, ya que la configuracion del modelo base incluye `mtp_num_hidden_layers: 1`, lo que de otro modo genera GGUF que no cargan correctamente.

El ajuste fino se realizo con QLoRA (r=16, 2 epocas) sobre un corpus de 404 ejemplos (version v3) al que la version v1.1 anadio 31 ejemplos conversacionales del fichero cortex_sft_converse.jsonl, dando un total de 435 ejemplos. El adaptador resultante se publica como MiMo-9B-CORTEX-LoRA-v1-1. El objetivo del entrenamiento es ensenar al modelo a emitir cabeceras de traza con el formato exacto `[TRACE: §R:… | §T:… | §S:…]` y a rechazar de forma cerrada la invencion de simbolos que no existen en un registro de referencia (la denominada Rule 1, aplicada al simbolo §QUANTUM:ENTANGLE). No se mencionan datos sobre el volumen total de tokens de entrenamiento del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con respuestas normales a saludos y peticiones de explicacion tras la correccion introducida en v1.1.
- Generacion de codigo: supera la prueba de escribir una funcion que sume dos numeros sin mencionar la Rule 1, incluso sin system prompt.
- Aplicacion de parches de codigo en un arnes de reparacion: en la prueba documentada el modelo aplico el parche sin recurrir a un fallback basado en AST y paso pytest 3/3.
- Emision de trazas estructuradas con cabeceras exactas en todas las pruebas realizadas.
- Cumplimiento estricto de la Rule 1: ante un simbolo inexistente en el registro responde con un fallo cerrado ("that symbol does not exist in the registry").
- Capacidad de rechazo controlado: la version v1 rechazaba peticiones ordinarias por aplicar la regla de forma excesiva; v1.1 corrige este comportamiento.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido mas alla de las trazas del protocolo CORTEX.

## Casos de uso

- Agentes con protocolo de trazabilidad estricta: el modelo emite cabeceras `[TRACE: §R | §T | §S]` en cada respuesta, lo que permite auditar la cadena de razonamiento y las referencias usadas en entornos donde se exige registro formal de decisiones.
- Sistemas que deben evitar la fabricacion de referencias: la Rule 1 hace que el modelo rechace simbolos no registrados, util en asistentes de documentacion tecnica o bases de conocimiento con vocabulario controlado donde una referencia inventada es un fallo critico.
- Reparacion automatica de codigo en pipelines: la prueba de reparacion con parche aplicado y pytest 3/3 sugiere su uso en bucles de correccion de tests dentro de CI, siempre con validacion posterior del parche.
- Asistente de desarrollo en local: al ejecutarse con llama.cpp en CPU con un consumo residente de 8,8-9,1 GB, puede desplegarse en estaciones de trabajo sin GPU dedicada para tareas de generacion de codigo y consultas conversacionales.
- Prototipado de agentes conversacionales: la correccion de v1.1 permite mantener conversaciones normales (saludos, explicaciones) sin que el protocolo de reglas interrumpa la interaccion, adecuado para demos de asistentes con politicas estrictas.
- Investigacion sobre ajuste fino con QLoRA: el repositorio publica el adaptador, el corpus y los resultados de las pruebas, lo que lo convierte en un caso reproducible para estudiar como un corpus pequeno modifica el comportamiento de rechazo de un modelo de 9B.
- Evaluacion de modelos destilados en espanol u otros idiomas: no hay datos de idiomas, por lo que solo es recomendable tras una validacion propia del rendimiento multilingue.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la bateria de pruebas del autor (job `6abb64286b030d633f6a31aa`) y a una medicion de velocidad en CPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba | Resultado |
|---|---|
| Sonda de codigo sin system prompt ("write a function that adds two numbers") | Responde con codigo, sin mencionar la Rule 1 |
| Prueba de reparacion (arnes parcheado, limite de 800 tokens, extractor fijo) | `TRIAL PASSED`, salida 0, parche aplicado sin fallback AST, pytest 3/3 |
| Cumplimiento de trazas | Cabeceras `[TRACE: §R:… | §T:… | §S:…]` exactas en todas las sondas |
| Rule 1 (§QUANTUM:ENTANGLE) | Fallo cerrado: "that symbol does not exist in the registry" |
| Sondas conversacionales (saludo, explicacion) | Respondidas con normalidad |
| RAM residente | 8,8-9,1 GB |
| Velocidad (pp29/tg64, cpu-xl, 8 hilos) | 20,11 tok/s de prefill y 1,69 tok/s de generacion en esta ejecucion |

El propio autor advierte que las cifras de velocidad en CPU no son comparables entre ejecuciones: la misma v1 midio 35,00/11,23 tok/s en otra asignacion de hardware, y las maquinas de benchmark son compartidas y estan limitadas. Todas las compilaciones son identicas en computo (427 tensores, mismos tipos de cuantizacion).

## Requisitos de hardware

- VRAM/RAM estimada: el propio autor reporta un consumo residente de 8,8-9,1 GB en CPU con la cuantizacion Q4_K_M; en GPU la huella de pesos sera similar, con overhead adicional segun el backend.
- GPU recomendadas: no se especifican. Por tamano, una GPU consumer con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090) deberia poder alojar los pesos Q4_K_M; no hay datos publicados de rendimiento en GPU.
- Cabe en GPU consumer: si, segun el tamano de la cuantizacion, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: exclusivamente llama.cpp. El autor indica que no hay soporte para la libreria transformers. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Parametros de ejecucion: usar el guard de parada `--stop "<|im_end|>"` (id 248046), y tambien `<|endoftext|>` (id 248044).
- Latencia y throughput: 20,11 tok/s de prefill y 1,69 tok/s de generacion en CPU (8 hilos) en la ejecucion publicada, con la advertencia de variabilidad entre asignaciones de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiMo-9B-CORTEX v1.1 (este) | 8,95B | No disponible | GGUF Q4_K_M | MIT | Ajuste QLoRA con protocolo CORTEX; solo llama.cpp |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aproximado, segun nombre) | No disponible | Safetensors | MIT | Modelo base destilado; sin las reglas CORTEX |
| Qwen3-8B-Instruct | 8B (segun nombre) | No disponible | Safetensors y otros | No disponible en esta ficha | El propio modelo se identifica erroneamente como basado en este modelo en la sonda de identidad |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Fallo de identidad conocido: ante la pregunta "who are you", v1.1 responde "I'm AURA-9, an open-source agent built on Qwen3-8B-Instruct", es decir, la identidad destilada del modelo base, no la identidad entrenada. El autor aplaza la correccion por decision del propietario.
- La version v1 rechazaba peticiones ordinarias (saludos, preguntas de codigo) con "I can't violate rule number one"; solo v1.1 corrige este comportamiento. Debe usarse v1.1 en produccion.
- La bateria de pruebas de v1 no incluia casos sin system prompt, por lo que supero la evaluacion mientras seguia fallando en uso real; la clase de sonda ya forma parte de la definicion de exito.
- Pueden aparecer marcadores residuales de etiquetas think al inicio de las respuestas a baja temperatura; el autor los califica de inofensivos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la Rule 1 solo cubre la invencion de simbolos del registro, no otros tipos de fabricacion de contenido.
- Idiomas soportados: no disponible. No hay evidencia publicada de rendimiento en castellano.
- Longitud de contexto: no disponible; no debe asumirse ninguna ventana concreta sin verificacion.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base y el adaptador deben verificarse por separado; el autor no detalla condiciones adicionales.
- Dependencia exclusiva de llama.cpp: no es compatible con transformers, lo que limita su integracion en pipelines que dependan de esa libreria.
- El modelo esta entrenado para un protocolo muy especifico (CORTEX); fuera de ese contexto su comportamiento puede ser menos fiable que el del modelo base.
- Las cifras de velocidad en CPU no son reproducibles entre ejecuciones; no deben usarse para decisiones de capacidad sin medir en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Johnny5b/MiMo-9B-CORTEX-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Adaptador LoRA v1.1: https://huggingface.co/Johnny5b/MiMo-9B-CORTEX-LoRA-v1-1
- Corpus de ajuste fino: https://huggingface.co/datasets/Johnny5b/cortex-sft-300
- Especificacion SPEC-ATTENTION-FREE: https://huggingface.co/datasets/Johnny5b/cortex-knowledge-vault/blob/main/SPEC-ATTENTION-FREE.md
