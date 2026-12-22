# enscanipek/ANKA-Bilge-9B-Guard-M3

## Resumen

ANKA-Bilge-9B-Guard-M3 es un adaptador LoRA de 47,2 millones de parametros entrenado sobre el modelo base Bilge-9B (derivado de la familia Qwen3) por el autor enscanipek. No es un modelo independiente ni un asistente conversacional: es el punto final ("Guard endpoint") de un estudio de investigacion sobre mitigacion del colapso de modelos durante entrenamiento recursivo, donde generaciones sucesivas de un modelo se entrenan sobre sus propias continuaciones sinteticas.

El estudio compara dos ramas experimentales sobre el mismo modelo base M0: una rama "Collapse" que usa entropia cruzada sobre datos generados recursivamente, y una rama "Guard" que anade una penalizacion de divergencia KL hacia el profesor congelado M0 (destilacion de conocimiento) junto con una tasa de aprendizaje menor. El objetivo es medir si esta restriccion limita la deriva del modelo en texto turco a lo largo de tres generaciones (M1, M2, M3).

El modelo es relevante como evidencia empirica de que la destilacion desde un profesor congelado reduce, aunque no elimina, el deterioro por colapso recursivo: Guard M3 obtiene menor NLL que Collapse M3 en 1.024 de 1.024 documentos retenidos y reduce la repeticion severa de 312 a 221 casos por cada 1.000, pero sigue por encima de los 73 casos del modelo base M0. Su uso practico esta restringido a investigacion sobre colapso de modelos y generacion de texto en turco; no esta disenado para chat ni para produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), adaptador LoRA sobre Bilge-9B |
| Parametros totales | 47.185.920 parametros LoRA (504 tensores en FP32, 180,06 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en FP32; el modelo base no especifica) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), requiere fusion con M0 en FP16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Bilge-9B, un modelo de la familia Qwen3, y se distribuye como pesos LoRA PEFT que deben fusionarse primero con el checkpoint M0 de referencia en FP16. El orden de carga es critico: primero se fusiona M0 sobre el base FP16 y despues se adjunta unicamente este estudiante desde el directorio `student/`; la configuracion del estudiante deja intencionadamente sin definir el modelo base crudo, y cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.

El entrenamiento usa Turkish Wiki-40B. Tras M0, los prefijos humanos aportan contexto y solo las continuaciones generadas contribuyen como objetivos de entrenamiento. Ambas ramas (Collapse y Guard) parten de la misma LoRA inicial sobre el mismo M0 fusionado y comparten el conjunto D1; cada estudiante posterior aprende de las continuaciones de su propia rama. La rama Collapse usa entropia cruzada. La rama Guard minimiza ademas la KL directa desde el profesor M0 congelado hacia el estudiante a temperatura 1: en cada actualizacion se muestrea uniformemente uno de ocho microbatches, la suma KL seleccionada se multiplica por ocho antes de normalizarla por el total de objetivos validos y se pondera por 0,25; las posiciones de prompt y relleno se enmascaran. La tasa de aprendizaje menor forma parte del diseno de Guard, por lo que la comparacion no aísla la contribucion de la KL.

## Capacidades

- Generacion de texto en turco: completa texto turco a partir de prefijos humanos; no es un modelo de chat.
- Continuacion de contexto largo en el sentido de completar documentos, sin datos publicados sobre ventana de contexto.
- Razonamiento y codigo: no documentados; el modelo base Qwen3 los soporta, pero el adaptador esta entrenado exclusivamente para continuacion de texto turco.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo turco declarado en la model card.
- Capacidad especial: es un punto final de investigacion sobre colapso de modelos, con evaluacion de repeticion, diversidad y sondas de preferencia factual (KR-287 y Multi-KR100).

## Casos de uso

- Investigacion sobre colapso recursivo: replicar o extender el estudio de tres generaciones comparando las ramas Guard y Collapse sobre el mismo M0, usando la NLL de validacion y las metricas de repeticion como criterios.
- Evaluacion de destilacion con profesor congelado: medir el efecto de la penalizacion KL y de la tasa de aprendizaje reducida frente a entropia cruzada pura en un dominio linguistico concreto (turco).
- Generacion de continuaciones turcas para analisis de repeticion: usar el modelo para producir continuaciones sobre prompts emparejados y calcular Repeat-3, Distinct-3 y repeticion severa.
- Estudio de deriva de modelos en cadenas de entrenamiento sintetico: comparar la evolucion de la perplejidad entre M0, M1, M2 y M3 para caracterizar la degradacion.
- Sondas de preferencia factual: emplear los paneles KR-287 y Multi-KR100 para evaluar si el modelo conserva las elecciones del modelo base tras el entrenamiento recursivo.
- Referencia metodologica en articulos: citar el diseno experimental (D1 compartido, D2 y D3 por rama, mismo LoRA inicial) como ejemplo reproducible de mitigacion de colapso.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni agentes: no es un modelo de chat y no hay datos que respalden esas capacidades.

## Benchmarks y rendimiento

Validacion sobre texto humano (mismo panel turco, 1.024 documentos con 175 objetivos cada uno):

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0.8890 | 2.4327 | Texto humano |
| Collapse M1 | 0.9996 | 2.7171 | D1 compartido |
| Guard M1 | 0.9370 | 2.5524 | D1 compartido |
| Collapse M2 | 1.2506 | 3.4924 | D2 desde Collapse M1 |
| Guard M2 | 0.9829 | 2.6721 | D2 desde Guard M1 |
| Collapse M3 | 1.5000 | 4.4816 | D3 desde Collapse M2 |
| Guard M3 | 0.9978 | 2.7123 | D3 desde Guard M2 |

La comparacion primaria Guard M3 menos Collapse M3 dio una diferencia de NLL medio por documento de -0,50219 nats por token (intervalo bootstrap pareado al 95%: -0,51674 a -0,48773). La perplejidad es exp(NLL medio). Las comparaciones solo son validas dentro de esta familia, porque la tokenizacion y la evaluacion difieren del estudio Qwen.

Generacion de texto y sondas exploratorias (una continuacion por prompt, 1.000 prompts emparejados):

| Modelo | Repeat-3 | Distinct-3 | Severa | KR-287 keyed | Multi-KR100 keyed |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 19,10% | 93,68% | 73/1.000 | 166/287 | 29/100 |
| Collapse M3 | 38,97% | 81,33% | 312/1.000 | 160/287 | 29/100 |
| Guard M3 | 31,98% | 87,04% | 221/1.000 | 164/287 | 31/100 |

Guard M3 menos Collapse M3 fue de -9,10 puntos porcentuales en repeticion severa (intervalo pareado al 95%: -12,30 a -5,80). Entre prompts emparejados, solo Guard cruzo el umbral en 94 casos y solo Collapse en 185. En el panel binario, Guard conservo 159 de las 166 elecciones keyed de M0 y gano cinco adicionales; Collapse conservo 148 y gano un numero no especificado en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 180,06 MiB en FP32; el requisito dominante es el del modelo base Bilge-9B fusionado en FP16, que ronda los 18 GB de pesos.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, se requiere una GPU con al menos 24 GB para FP16 (A100, H100, RTX 4090) o cuantizacion del base para GPUs menores.
- GPU de consumo: cabe en RTX 4090 en FP16; en GPUs de 12-16 GB solo con cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: el autor no documenta ninguna. El adaptador es PEFT y debe fusionarse con M0 antes de usar; no se proporcionan pesos GGUF ni recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NLL validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Guard-M3 | 47,2 M LoRA sobre Bilge-9B | No disponible | 0,9978 (PPL 2,7123) | bilge-community-1.0 | Adaptador PEFT, requiere M0 |
| ANKA-Bilge-9B-Collapse-M3 | 47,2 M LoRA sobre Bilge-9B | No disponible | 1,5000 (PPL 4,4816) | bilge-community-1.0 | Adaptador PEFT, requiere M0 |
| ANKA-Bilge-9B-M0 | Modelo base fusionado | No disponible | 0,8890 (PPL 2,4327) | bilge-community-1.0 | Checkpoint M0 en FP16 |
| ANKA-Bilge-9B-Guard-M2 | 47,2 M LoRA sobre Bilge-9B | No disponible | 0,9829 (PPL 2,6721) | bilge-community-1.0 | Adaptador PEFT, requiere M0 |

La comparativa se limita a los checkpoints de la misma familia, que es lo que el autor considera valido dado que la tokenizacion y la evaluacion no son comparables con otros estudios.

## Limitaciones y advertencias

- No es un modelo de chat: la model card lo declara explicitamente; solo completa texto turco.
- Repeticion persistente: Guard M3 presenta 221 casos de repeticion severa por 1.000 frente a 73 del M0, es decir, sigue muy por encima del modelo base.
- Deriva de NLL: la NLL media empeora de 0,8890 (M0) a 0,9978 (Guard M3); la mitigacion reduce el dano pero no lo elimina.
- Confusion de atribucion: la tasa de aprendizaje menor forma parte del diseno de Guard, por lo que no se puede aislar el efecto de la KL.
- Orden de carga critico: cargar el estudiante sobre Bilge sin adaptar o apilar estudiantes previos invalida el experimento.
- Sondas de preferencia factual con resultados mixtos: Guard conserva 159 de 166 elecciones keyed de M0 pero pierde siete y gana cinco; no hay garantia de preservacion factual.
- Licencia restrictiva: bilge-community-1.0, etiquetada como "other"; deben revisarse los terminos antes de cualquier uso comercial.
- Idioma unico: solo turco declarado; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no esta orientado a tareas de respuesta factual verificada.
- Sin datos de contexto, cuantizacion ni despliegue: no hay informacion para planificar produccion.

## Enlaces

- Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Modelo base M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Rama Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Coleccion ANKA Guard: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Space Research Atlas: https://huggingface.co/spaces/enscanipek/anka-guard
- Codigo: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
