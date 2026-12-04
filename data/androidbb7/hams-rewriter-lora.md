# AndrOidBB7/hams-rewriter-lora

## Resumen

hams-rewriter-lora es un adaptador LoRA de tipo PEFT especializado en reescritura de consultas (query rewriting) para sistemas RAG conversacionales en arabe e ingles. Lo desarrolla el usuario AndrOidBB7 como componente del sistema Hams RAG, un pipeline de generacion aumentada por recuperacion autoalojado. El adaptador se monta sobre el modelo base Qwen/Qwen3-1.7B y su funcion concreta es transformar una pregunta de seguimiento dependiente del contexto (por ejemplo, "y cuanto cuesta?") en una consulta autonoma y recuperable ("cual es el precio del plan premium"), de modo que el motor de busqueda vectorial pueda recuperar los documentos correctos.

El problema que resuelve es clasico en RAG multi-turno: las preguntas de seguimiento contienen pronombres y elipsis que degradan la recuperacion si se envian tal cual al indice. El adaptador aprende a resolver esas referencias usando el historial de la conversacion (hasta tres turnos) y a producir una consulta standalone. Es relevante porque demuestra que un ajuste fino muy pequeno (191 ejemplos, 17M de parametros de adaptador, 2,9 minutos en una Tesla T4) puede integrarse en un pipeline de produccion con latencia p95 de 0,29 s.

El modelo es un adaptador, no un modelo completo: el repositorio ocupa 0,4 GB y requiere cargar el Qwen3-1.7B base en FP16 para funcionar. Su ambito es deliberadamente estrecho (salidas cortas, maximo 48 tokens de generacion en los benchmarks) y su licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-1.7B) |
| Parametros totales | 17M de parametros de adaptador (sobre base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (entrenado y servido en FP16) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16, alpha=32 y dropout 0,05 sobre las proyecciones q/k/v/o/gate/up/down del transformer Qwen3-1.7B, que se mantiene congelado en FP16. El resultado son 17M de parametros entrenables sobre un modelo base de 1.700M. La eleccion de atacar todas las proyecciones (atencion y MLP) en lugar de solo q/v es coherente con las practicas habituales para adaptadores de tarea especifica.

El dataset de entrenamiento contiene 191 ejemplos construidos a partir de trazas multiturno (historial de hasta tres turnos mas una pregunta de seguimiento, con la consulta standalone correcta como objetivo) y un 30% de ejemplos de identidad (consultas que ya son autonomas y deben devolverse sin cambios). El entrenamiento uso 3 epocas, batch 4 con acumulacion de gradiente 4, learning rate 2e-4 con scheduler coseno, warmup 0,03, longitud maxima 1.024 y semilla 42. Se ejecuto en una sola Tesla T4 durante 2,9 minutos, con perdida de validacion final de 0,551. No se menciona RLHF ni DPO; es ajuste supervisado puro. Para los benchmarks, el adaptador se fusiono en el Qwen3-1.7B en FP16 y se sirvio en una instancia vLLM independiente con limite de 48 tokens de salida y cache de reescrituras.

## Capacidades

- Reescritura de consultas de seguimiento en conversaciones multiturno, resolviendo pronombres y elipsis a partir de hasta tres turnos de historial.
- Preservacion de consultas ya autonomas mediante ejemplos de identidad (30% del dataset).
- Generacion de texto breve y controlada (salidas de hasta 48 tokens en el escenario de benchmarks).
- Soporte bilingue arabe-ingles, con capacidad de mantener o cambiar de idioma segun el contexto (aunque el cambio de idioma es una fuente documentada de errores).
- Integracion como componente de un pipeline RAG (no como modelo de chat general).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Reescritura de consultas en RAG conversacional: el adaptador recibe el historial (hasta tres turnos) y la pregunta de seguimiento, y devuelve una consulta standalone que se envia al recuperador vectorial. Es su funcion principal y la unica validada en los benchmarks del autor.
- Atencion al cliente sobre base de conocimiento: en un chatbot de soporte en arabe o ingles, permite que el usuario pregunte "y el plan empresarial?" despues de hablar del plan basico y que la busqueda recupere el documento correcto del plan empresarial.
- Busqueda documental interna multilingue: en entornos corporativos con documentacion en arabe e ingles, normaliza las preguntas de seguimiento antes de consultar el indice, reduciendo recuperaciones irrelevantes.
- Desambiguacion de referencias en asistentes de FAQ: cuando el usuario usa pronombres ("cuanto tarda eso?"), el adaptador sustituye la referencia por el termino concreto del turno anterior.
- Preprocesado en pipelines de evaluacion RAG: util para medir la contribucion aislada de la reescritura frente a la recuperacion cruda, como hace el propio autor en su analisis de ablacion.
- Prototipado rapido en hardware modesto: al ser un adaptador de 17M de parametros sobre un base de 1.7B, se puede entrenar y servir en una unica GPU de consumo o en una T4, lo que facilita experimentar con variantes de reescritura sin infraestructura grande.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la calidad de recuperacion (nDCG@10) sobre 66 turnos de conversaciones de test, de los cuales 36 son preguntas de seguimiento, en el perfil ajustado:

| Configuracion | nDCG@10 |
|---|---|
| Consulta de seguimiento cruda (sin reescribir) | 0,834 |
| Consulta reescrita por el adaptador | 0,676 |
| Consulta de referencia (gold rewrite) | 0,910 |

| Metrica de servicio | Valor |
|---|---|
| Latencia p95 de reescritura (en proceso, T4) | 0,29 s |
| Objetivo de latencia del autor | 0,20 s |
| Limite de tokens de salida en benchmarks | 48 |

El resultado es notable: la reescritura del adaptador empeora la recuperacion frente a usar la consulta cruda (0,676 frente a 0,834) en el conjunto evaluado, y queda lejos de la referencia gold (0,910). El autor atribuye parte del fallo a que el reescritor a veces cambia de idioma o elige el antecedente equivocado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa una fraccion minima; el coste real es el Qwen3-1.7B base en FP16, aproximadamente 3,4 GB de pesos mas overhead de activaciones y cache KV. En la practica, el autor lo sirvio en una instancia vLLM con 0,40 de una GPU (reparto de memoria entre dos instancias).
- GPU recomendadas: Tesla T4 es suficiente tanto para entrenamiento (2,9 min) como para inferencia. Cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) puede alojar el modelo fusionado en FP16 o cuantizado.
- Cabe en GPU de consumo: si, con holgura.
- Opciones de despliegue: vLLM (usado por el autor), ademas de llama.cpp, Ollama o TGI si se fusiona el adaptador en el base y se convierte a GGUF. El adaptador PEFT se puede cargar directamente con la libreria transformers + peft.
- Latencia y throughput: p95 de 0,29 s por reescritura en T4 en proceso, con cache de reescrituras. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hams-rewriter-lora | 17M adaptador sobre 1.7B | 1.024 (entrenamiento) | Reescritura de consultas RAG ar/en | Apache-2.0 | Hugging Face, 30 descargas |
| Qwen3-1.7B (base) | 1.7B | contexto nativo no disponible en la informacion | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas de reescritura dedicadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores de reescritura comparables en la documentacion proporcionada. La comparacion mas directa es contra el propio Qwen3-1.7B sin ajustar, que en el escenario del autor obtendria presumiblemente el comportamiento de la consulta cruda, pero no se aportan numeros de esa configuracion.

## Limitaciones y advertencias

- Ambito muy estrecho: solo reescritura de consultas; no es un modelo de chat, codigo ni razonamiento general.
- Salidas cortas: el autor limita la generacion a 48 tokens en los benchmarks; no esta pensado para respuestas largas.
- Historial limitado a tres turnos: conversaciones mas largas no se aprovechan.
- Degradacion medida de la recuperacion: en el conjunto de test, la reescritura del adaptador baja el nDCG@10 de 0,834 (consulta cruda) a 0,676, por debajo del objetivo de calidad.
- Errores documentados: el reescritor a veces cambia de idioma o selecciona el antecedente equivocado (analisis de errores R3 del autor).
- Dataset de entrenamiento muy pequeno (191 ejemplos), lo que limita la generalizacion a dominios y estilos no vistos.
- Latencia p95 de 0,29 s frente al objetivo de 0,20 s; requiere cache de reescrituras para compensar.
- Riesgo de alucinacion en la consulta reescrita: puede introducir terminos no presentes en el historial.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 likes y 30 descargas, sin validacion externa.
- No se documentan sesgos especificos; al operar en arabe e ingles, hereda los sesgos del corpus de entrenamiento y del Qwen3 base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrOidBB7/hams-rewriter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/AndrOidBB7/hams-kb-rag
- Repositorio del sistema Hams RAG: https://github.com/andrew-adel-labib/hams-rag
- Resultados antes/despues: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/before_after.md
- Ablacion de componentes: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/ablation.md
- Informe de generacion (query rewriting): https://github.com/andrew-adel-labib/hams-rag/blob/main/results/generation_report.md
- Informe de recuperacion: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/retrieval_report.md
- Analisis de errores: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/error_analysis.md
