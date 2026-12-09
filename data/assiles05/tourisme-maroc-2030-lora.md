# assiles05/tourisme-maroc-2030-lora

## Resumen

El modelo `assiles05/tourisme-maroc-2030-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario assiles05 sobre el modelo base Qwen2.5-3B-Instruct de Alibaba Cloud. Se trata de un proyecto de fin de master (IGOV-TAM, FSR Rabat) que da forma a un asistente turistico multilingue en frances, ingles y espanol orientado al Mundial de futbol de 2030 en Marrakech, Casablanca y Rabat. No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador (0,1 GB), no los del modelo base.

El adaptador no memoriza hechos: aprende la *forma* de la respuesta, es decir, contestar a partir de pasajes de contexto recuperados, citar la fuente y rechazar la respuesta cuando la informacion no aparece en los pasajes. Los hechos provienen de un sistema RAG externo (ChromaDB con embeddings `paraphrase-multilingual-MiniLM-L12-v2`). Por tanto, sin pasajes en el prompt el modelo puede alucinar, y su uso previsto es siempre acompanado de un pipeline de recuperacion.

La relevancia de esta ficha es acotada: se trata de un experimento academico con 179 ejemplos de entrenamiento, evaluacion unica y sin benchmarks estandar publicados. Su interes tecnico esta en el enfoque (QLoRA sobre un 3B para una tarea de citacion y abstenccion), no en el rendimiento absoluto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | Adaptador LoRA de rango 16; modelo base Qwen2.5-3B-Instruct (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA (cuantizacion del base durante el entrenamiento); pesos del adaptador en safetensors; el base admite cuantizaciones GGUF (Q4_K_M, Q8_0 mencionadas en la evaluacion) |
| Idiomas soportados | Frances, ingles, espanol (la darija no esta soportada) |
| Licencia | Qwen Research License (`qwen-research`), uso no comercial |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el modelo base Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros de la familia Qwen2.5. La configuracion de LoRA es rango r = 16, alpha = 32, 3 epocas y tasa de aprendizaje 2e-4, ejecutada en una GPU T4 de Google Colab. Los modulos objetivo son todos los lineales principales de la atencion y del MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El conjunto de datos es muy reducido: 179 ejemplos (160 de entrenamiento y 19 de validacion) en frances, ingles y espanol, con los pasajes RAG insertados en el prompt y ejemplos explicitos de rechazo. La perdida de validacion reportada es 0,467. No se menciona RLHF, DPO ni decodificacion especulativa. La innovacion tecnica del trabajo no esta en el entrenamiento sino en el objetivo de comportamiento: ensenar al modelo a citar la fuente y a abstenerse cuando la informacion no esta en el contexto, delegando los hechos al RAG.

## Capacidades

- Generacion de texto conversacional en frances, ingles y espanol.
- Generacion aumentada por recuperacion: responde a partir de pasajes proporcionados en el prompt.
- Citacion de la fuente dentro de la respuesta.
- Abstenccion o rechazo cuando la informacion no esta en los pasajes recuperados.
- Soporte de conversaciones multi-turno (heredado del modelo base Instruct).
- Capacidad de tool calling y function calling heredada de Qwen2.5-3B-Instruct (no validada especificamente para este adaptador).
- No soporta darija ni otras variedades del arabe marroqui.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente turistico con RAG para el Mundial 2030: el adaptador recibe pasajes recuperados de una base ChromaDB y responde citando la fuente, lo que permite ofrecer informacion verificable sobre sedes, transporte o alojamiento en Rabat, Casablanca y Marrakech.
- Atencion al visitante multilingue: gestiona consultas en frances, ingles y espanol dentro de un mismo flujo conversacional, adecuado para turistas internacionales que alternan idiomas.
- Demo academica de abstenccion controlada: sirve para ilustrar tecnicas de grounding y rechazo en un TFM, comparando el comportamiento del adaptador frente al modelo base con el mismo RAG.
- Prototipo de chatbot de bajo coste: al ser un adaptador sobre un 3B, puede desplegarse en una GPU de consumo o incluso en CPU con cuantizacion GGUF, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Evaluacion de pipelines RAG: permite medir el impacto de la calidad de recuperacion en la fiabilidad de las respuestas, ya que el autor identifica la recuperacion como el principal factor limitante.
- Filtro de respuestas con trazabilidad: en un portal de informacion turistica, el requisito de citar la fuente y rechazar cuando no hay evidencia encaja con flujos donde la exactitud factual es critica y el coste de una alucinacion es alto.
- Base para experimentos de fine-tuning con QLoRA: la configuracion (r = 16, alpha = 32, modulos completos) sirve como referencia reproducible en entornos Colab con T4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta una evaluacion propia con 30 preguntas y notas de 0 a 2 en tres criterios (exactitud, fuente citada, idioma), con un maximo de 6 puntos por pregunta:

| Metrica | Adaptador LoRA | Qwen2.5-3B-Instruct base |
|---|---|---|
| Puntuacion total (30 preguntas, max. 180) | 105 | 103 |
| Errores afirmados | 4 | 8 |
| Rechazos a destiempo | 11 | 8 |

El autor advierte de reservas metodologicas: una sola ejecucion, un unico evaluador y comparacion entre el base en Q4_K_M y el adaptador en Q8_0. La conclusion declarada es que el adaptador mejora la fiabilidad (menos errores afirmados) pero no la exactitud, que depende del RAG.

## Requisitos de hardware

- VRAM estimada: el adaptador anade un coste marginal sobre el base; Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB, en 8 bits unos 3,5 GB y en 4 bits unos 2-2,5 GB.
- GPU recomendadas: T4 (16 GB), RTX 3060/4060 (8-12 GB), RTX 4090 (24 GB), A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superior con cuantizacion, y en GPUs de 8 GB con GGUF Q4.
- Opciones de despliegue: transformers + PEFT (metodo indicado en la model card), llama.cpp u Ollama con el base cuantizado mas el adaptador, vLLM y TGI para servir el base con el adaptador fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tourisme-maroc-2030-lora | Adaptador sobre 3B | No disponible | LoRA + RAG, citacion y abstenccion | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3B | No disponible | Instruct generalista | Qwen Research / Apache 2.0 segun variante | Amplia |
| Llama 3.2 3B Instruct | 3B | 128k | Instruct generalista | Llama Community License | Amplia |
| Phi-3.5-mini | 3,8B | 128k | Instruct generalista | MIT | Amplia |

El adaptador no compite en rendimiento general con los modelos base de su categoria: su valor esta en el comportamiento especifico de grounding y citacion para un dominio turistico concreto, no en capacidades generales.

## Limitaciones y advertencias

- La darija no esta soportada; el modelo responde en frances ante entradas en ese idioma.
- Rechaza en ocasiones informacion que si existe (11 rechazos a destiempo frente a 8 del base en la evaluacion del autor).
- Los horarios de tren no son fiables segun la propia model card.
- Sin pasajes RAG en el prompt el modelo puede inventar: debe usarse siempre con recuperacion.
- Entrenado con solo 179 ejemplos, lo que limita la generalizacion a dominios y estilos no vistos.
- Evaluacion con una sola ejecucion y un unico evaluador, con modelos base en cuantizaciones distintas (Q4_K_M frente a Q8_0), lo que introduce sesgo en la comparacion.
- Licencia Qwen Research: uso no comercial unicamente (investigacion y evaluacion); no apto para produccion comercial sin licencia adicional.
- El repositorio contiene solo el adaptador; es imprescindible descargar el modelo base Qwen2.5-3B-Instruct.
- Sin descargas ni likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/assiles05/tourisme-maroc-2030-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Detalle de evaluacion: `eval/bilan_tour27.md` del repositorio del proyecto (referenciado en la model card, sin URL publica disponible)
