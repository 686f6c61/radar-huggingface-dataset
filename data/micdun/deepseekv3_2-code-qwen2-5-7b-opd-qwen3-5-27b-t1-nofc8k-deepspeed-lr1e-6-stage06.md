# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-6-stage06

## Resumen

`micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-6-stage06` es un checkpoint experimental publicado por el usuario `micdun` en Hugging Face. Se trata de la etapa 6 (de 10 planificadas) de un proceso de destilacion on-policy (OPD) entre tokenizadores distintos: un modelo estudiante Qwen2.5-7B-Instruct (7.615.616.512 parametros) destilado a partir de un profesor congelado Qwen3.5-27B. El objetivo es transferir la distribucion de siguiente token del profesor al estudiante sobre respuestas generadas por el propio estudiante, sin recompensa de tarea ni verificador.

El entrenamiento se detuvo tras la etapa 6 por falta de espacio en disco, con 600 prompts vistos (100 por etapa) procedentes del split `train` del dataset `nvidia/Nemotron-RL-coding-competitive_coding`. El modelo no es un lanzamiento de produccion: el propio autor lo describe como un checkpoint de diagnostico, ya que el estudiante deja de cerrar su razonamiento (etiqueta think de cierre) a partir de la etapa 2, con una tasa de cierre que cae del 32 % inicial al 0 % y permanece en 0 % en las etapas 3 a 6.

Su relevancia es metodologica: documenta un caso concreto de destilacion cross-tokenizer con alineacion por bytes, divergencia Jensen-Shannon generalizada y actualizacion de parametros completos, ademas de un fallo reproducible de degeneracion del modo de razonamiento bajo ese regimen de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, configuracion Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; los rollouts de entrenamiento se truncaron a 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers 5.5.3, bf16; compatible con transformers 4.x segun el autor) |

## Arquitectura y entrenamiento

El estudiante es un Qwen2.5-7B-Instruct (arquitectura Qwen2, decoder-only, con RoPE; el `config.json` incluye `rope_theta` tanto anidado como en el nivel superior para mantener compatibilidad con transformers 4.x). El profesor es Qwen3.5-27B congelado, que unicamente puntua el texto generado por el estudiante: en cada posicion devuelve su distribucion top-16 de siguiente token, ambas tokenizaciones se alinean por bytes y el estudiante se entrena durante una epoca para igualar al profesor.

La funcion de perdida es una divergencia Jensen-Shannon generalizada (beta 0,5) calculada sobre la union de los top-16 del profesor y del estudiante. El optimizador es AdamW con tasa de aprendizaje constante de 1e-6, sin warmup, con DeepSpeed ZeRO-2 en precision mixta (modelo en bf16, pesos maestros y estado del optimizador en fp32, arrastrados entre etapas; los momentos de AdamW se reinicializan al inicio de cada etapa). El lote efectivo es de 8 secuencias con recorte de gradiente 1,0 y una epoca por etapa. El muestreo de rollouts usa temperatura 1,0, top-p 1,0, sin penalizacion de repeticion ni de presencia y semilla 0; la decodificacion se hace en una sola generacion de hasta 8.192 tokens tras el cebador de la etiqueta think, sin parada en la etiqueta de cierre y con truncado plano al alcanzar el limite. Los tokens especiales de apertura y cierre de razonamiento del profesor, ausentes del vocabulario del estudiante, se mapean al primer fragmento de cada marcador (`<th` y `</`), sin mascara de perdida en el cierre.

En esta etapa 6 se realizaron 13 pasos de optimizador sobre 100 de 100 prompts disponibles. La perdida media del primer 10 % de pasos fue 0,0532 y la del ultimo 10 %, 0,0538, es decir, practicamente plana. El autor no reporta metricas de precision de tarea.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de Qwen2.5-Instruct), con etiquetas think para razonamiento.
- Razonamiento de cadena larga: el modelo razona de forma coherente, aunque en esta etapa no cierra la etiqueta think antes del limite de 8.192 tokens.
- Codigo: los prompts de entrenamiento provienen de un dataset de programacion competitiva, por lo que el dominio de ajuste es el codigo.
- Capacidad multilingue: no disponible (el campo de idiomas del Hub esta vacio y el autor no lo documenta).
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; el autor no lo documenta.
- Vision y audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Investigacion sobre destilacion cross-tokenizer: el checkpoint sirve como referencia reproducible de un pipeline OPD con alineacion por bytes y divergencia JS generalizada, util para comparar estrategias de transferencia entre tokenizadores distintos.
- Diagnostico de degeneracion de razonamiento: permite estudiar por que un estudiante deja de cerrar la etiqueta think cuando se le entrena contra un profesor con marcadores de razonamiento ausentes de su vocabulario, y disenar mitigaciones (mascaras de perdida, penalizaciones de longitud, datos de parada).
- Analisis de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten auditar perdida, norma del gradiente y solapamiento de masa con el profesor paso a paso.
- Prototipado de evaluacion de checkpoints intermedios: util para montar pipelines que midan tasa de cierre de razonamiento, longitud media de rollout y coherencia antes de escalar a modelos mayores.
- Generacion de codigo en entornos de investigacion con presupuesto acotado: el modelo conserva la base Qwen2.5-7B-Instruct y puede generar codigo, aunque la falta de cierre de razonamiento exige forzar un limite de tokens y una heuristica de parada externa.
- Base para ajuste posterior (SFT/DPO): al ser un checkpoint intermedio con pesos completos en bf16, puede servir como punto de partida para experimentos de recuperacion del modo de cierre de razonamiento con datos supervisados.
- No se recomienda su uso en atencion al cliente, agentes autonomos ni pipelines de produccion, dado que el propio autor lo califica como diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reporta numeros de precision de tarea para estos checkpoints. Los unicos datos cuantitativos son de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos de optimizador (etapa 6) | 13 |
| Prompts usados (etapa 6) | 100 de 100 |
| Perdida media primer 10 % de pasos | 0,0532 |
| Perdida media ultimo 10 % de pasos | 0,0538 |
| Tasa de cierre de la etiqueta think (inicio -> etapa 6) | 32 % -> 4 % -> 0 % -> 0 % -> 0 % -> 0 % -> 0 % |
| Limite de tokens por rollout | 8.192 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 7.615.616.512 parametros ocupan aproximadamente 15,2 GB (coincide con el tamano del repositorio), por lo que se necesita una GPU con al menos 16 GB de VRAM para cargar los pesos completos, mas margen para la cache KV; con cuantizacion de 8 bits se situaria en torno a 8 GB y en 4 bits alrededor de 4-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si en bf16 con 24 GB (RTX 3090/4090) y, con cuantizacion, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (probado con 5.5.3 y compatible con 4.x), text-generation-inference y endpoints compatibles segun los tags del Hub; no se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen2.5-7B OPD etapa 6) | 7,62 B | no disponible (rollouts a 8.192 tokens) | sin benchmarks; tasa de cierre de razonamiento 0 % | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7,62 B | 32.768 tokens (segun documentacion publica del modelo base) | benchmarks publicados por Qwen | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen3.5-27B (profesor) | 27 B | no disponible | no disponible | no disponible | Hugging Face |
| `micdun/deepseekv3_2-code-qwen2.5-7b` (modelo base del estudiante) | 7,62 B | no disponible | sin benchmarks en la informacion disponible | no disponible | Hugging Face |

La comparativa con Qwen2.5-7B-Instruct es la mas relevante: este checkpoint es un ajuste de ese modelo mediante OPD y, segun el autor, degrada el comportamiento de cierre de razonamiento respecto al punto de partida (32 % frente a 0 %).

## Limitaciones y advertencias

- Problema conocido grave: el estudiante deja de cerrar su razonamiento (etiqueta think de cierre) a partir de la etapa 2; la tasa de rollouts que cierran por si mismos cae del 32 % al 4 %, luego al 0 % y permanece en 0 % hasta esta etapa. El resto de rollouts agota el limite de 8.192 tokens.
- El autor lo declara explicitamente: "tratar estos checkpoints como diagnosticos". No es apto para produccion.
- El problema persiste con actualizaciones exactas en fp32, muestreo plano y el mapeo de tokens de razonamiento descrito, y tanto a lr 1e-5 como a 1e-6 (la tasa menor solo lo ralentiza).
- Entrenamiento muy corto: 600 prompts en total, 100 por etapa, 13 pasos en la etapa 6, con perdida practicamente plana (0,0532 -> 0,0538), lo que sugiere ausencia de mejora medible en esta etapa.
- Sin datos de benchmarks de tarea, sin evaluacion de sesgos y sin documentacion de idiomas soportados.
- Licencia no disponible: no hay autorizacion explicita de uso comercial; debe consultarse la licencia del modelo base Qwen2.5-7B-Instruct antes de cualquier uso.
- Riesgo de alucinacion no evaluado; el truncado plano a 8.192 tokens sin parada en la etiqueta de cierre puede producir respuestas cortadas.
- El checkpoint se guardo con transformers 5.5.3; aunque el autor indica compatibilidad con 4.x, no hay pruebas publicadas de ello.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-t1-nofc8k-deepspeed-lr1e-6-stage06
- Modelo base del estudiante: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
