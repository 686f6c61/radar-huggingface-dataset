# mikan-research/massive-qwen3-1.7b-grpo-w4a16

## Resumen

massive-qwen3-1.7b-grpo-w4a16 es un modelo de lenguaje especializado en parsing semantico de comandos de voz para asistentes conversacionales. Lo desarrolla mikan-research, un proyecto de investigacion open source centrado en destilar capacidades de modelos grandes en modelos pequenos mediante un proceso verificable. El modelo transforma una peticion hablada en un objeto JSON con la intencion (una de 60 posibles) y los slots asociados (fecha, hora, lugar, etc.), listo para que una aplicacion lo consuma directamente.

El modelo parte de Qwen3-1.7B, un transformer denso de 1.700 millones de parametros y 2.031 millones reales contabilizando embeddings, y se obtiene mediante destilacion desde Qwen3-30B-A3B, seguida de un ajuste fino con LoRA y un refinamiento con GRPO (Group Relative Policy Optimization). El resultado se cuantiza a 4 bits en formato w4a16 usando compressed-tensors, lo que reduce el peso de 3,44 GB a 1,97 GB sin perdida medible de precision.

Su relevancia radica en que demuestra que un modelo 18 veces mas pequeno que el profesor puede igualar su exactitud en una tarea estrecha y bien delimitada, con un coste por peticion aproximadamente 7 veces menor en GPU. Con 65,4% de exact frame match en el test de MASSIVE en-US, supera ligeramente al modelo grande del que aprendio (64,4%) bajo un criterio de no inferioridad fijado de antemano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado GPTQ w4a16 con compressed-tensors |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1024 tokens en el servicio recomendado con vLLM (`--max-model-len 1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada (los ejemplos y evaluacion son en ingles en-US) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de tipo decoder-only. Sobre el se aplica un proceso de destilacion en tres fases. Primero, Qwen3-30B-A3B (modelo MoE de 30.000 millones de parametros) genero respuestas para 11.255 peticiones de voz de ejemplo, que se usaron como etiquetas sin anotacion humana. Despues, el modelo pequeno se ajusto con LoRA sobre esas respuestas hasta reproducirlas. Finalmente, se aplico GRPO: para cada peticion se generaron varias respuestas candidatas y se recompensaron las mas cercanas a las del modelo grande, refinando la exactitud.

La cuantizacion a 4 bits w4a16 se realizo con compressed-tensors y GPTQ, reduciendo el tamano de 3,44 GB a 1,97 GB. El autor declara que la perdida de precision no es medible. La evaluacion se realizo con decodificacion restringida al esquema JSON del frame, con el modo de razonamiento (etiquetas think) desactivado, y con un prompt de sistema corto sin listas de intenciones ni slots. El protocolo de validacion fijo de antemano una regla de no inferioridad: el modelo pequeno aprueba si, con 95% de confianza, queda como maximo 3 puntos por debajo del grande. Sobre 2.974 peticiones de test no vistas y verificadas por personas, obtuvo 65,4% frente al 64,4% del profesor.

## Capacidades

- Parsing semantico de intencion y slots: genera JSON con `intent` (60 clases posibles) y una lista de `slots` con tipo y valor.
- Slot filling en dominios de asistente de voz: fechas, horas, lugares, nombres de eventos, tipos de transporte, etc.
- Generacion de texto estructurado con decodificacion restringida a esquema JSON.
- Ejecucion con el modo de razonamiento desactivado (sin etiquetas think), lo que reduce latencia.
- Servicio como API compatible con OpenAI mediante vLLM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para una unica tarea de un solo paso.
- Capacidades multilingues: no disponibles; la evaluacion es exclusivamente en ingles en-US.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de voz para altavoces inteligentes: el modelo convierte la transcripcion de una peticion ("pon una alarma a las siete") en un JSON con intencion y slots que el backend ejecuta directamente, con un coste por peticion bajo en GPU.
- Automatizacion de atencion al cliente por voz: integrado en un pipeline de ASR + parsing, permite enrutar la peticion del usuario al flujo correcto (reservas, recordatorios, transporte) sin enviar el texto a servidores de terceros.
- Procesamiento por lotes de transcripciones: al ser un modelo pequeno servible con vLLM, puede procesar grandes volumenes de comandos historicos para extraer intenciones y entidades en tareas de analitica.
- Despliegue en infraestructura propia: con licencia Apache-2.0 y 1,97 GB de pesos, se puede alojar en un servidor GPU modesto y mantener los datos de los usuarios dentro de la organizacion.
- Prototipado rapido de asistentes de dominio: las variantes LoRA (70 MB) permiten ajustar el modelo a nuevos dominios o idiomas con recursos limitados, partiendo de una base ya entrenada.
- Investigacion en destilacion y RL: el repositorio Mikan y las variantes publicadas (0.6B y 1.7B, GGUF, w4a16 y LoRA) sirven como referencia reproducible para estudiar destilacion con verificacion estadistica de no inferioridad.
- Componente de un pipeline de agentes: el JSON de salida puede alimentar un orquestador que decida la accion a ejecutar, usando el modelo como modulo de comprension de intenciones.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Semantic parsing (intencion y slots) | MASSIVE en-US, split test (2.974 peticiones) | Exact frame match | 65,4% |

Comparacion con el modelo profesor y otras variantes de la misma familia, segun la model card:

| Modelo | Base | Formato | Exact frame match |
|---|---|---|---|
| massive-qwen3-1.7b-grpo-lora | Qwen3-1.7B | LoRA (70 MB) | 65,7% |
| massive-qwen3-1.7b-grpo-w4a16 (este) | Qwen3-1.7B | w4a16 (1,97 GB) | 65,4% |
| massive-qwen3-0.6b-grpo-lora | Qwen3-0.6B | LoRA (40 MB) | 64,8% |
| Qwen3-30B-A3B (profesor) | - | Modelo completo | 64,4% |
| massive-qwen3-0.6b-grpo-gguf | Qwen3-0.6B | GGUF 4 bits (397 MB) | 64,1% |
| massive-qwen3-0.6b-grpo-w4a16 | Qwen3-0.6B | w4a16 (850 MB) | 63,4% |

La metrica es estricta: un unico detalle erroneo o ausente invalida toda la respuesta, lo que explica que las cifras absolutas sean moderadas incluso para el modelo grande.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos en w4a16, mas overhead de KV cache y runtime de vLLM; en la practica cabe en GPUs con 8 GB o menos.
- GPU recomendadas: cualquier GPU de servidor con al menos 8 GB de VRAM (T4, L4, A10, A100, H100); el autor indica que el entrenamiento con LoRA cupo en una GPU gratuita.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores.
- Opciones de despliegue: vLLM es el metodo recomendado (`vllm serve mikan-research/massive-qwen3-1.7b-grpo-w4a16 --max-model-len 1024`); para CPU o sin GPU existe la variante GGUF para llama.cpp. Tambien es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles de forma numerica; el autor afirma que el coste por peticion es aproximadamente 7 veces menor que el del modelo grande en servidor GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact frame match (MASSIVE en-US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| massive-qwen3-1.7b-grpo-w4a16 | 2,03B (1,97 GB en 4 bits) | 1024 tokens en servicio | 65,4% | Apache-2.0 | Hugging Face, vLLM |
| massive-qwen3-1.7b-grpo-lora | 2,03B + adaptador de 70 MB | No disponible | 65,7% | Apache-2.0 | Hugging Face, transformers |
| massive-qwen3-0.6b-grpo-w4a16 | ~0,6B (850 MB en 4 bits) | No disponible | 63,4% | Apache-2.0 | Hugging Face, vLLM |
| Qwen3-30B-A3B (profesor) | 30B (MoE) | No disponible | 64,4% | No disponible en la informacion | Hugging Face |

La comparativa se limita a la propia familia Mikan y al modelo profesor, ya que no hay datos de otros modelos especializados en parsing semantico en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta entrenado exclusivamente para parsing de intencion y slots en el esquema de MASSIVE; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta evaluado.
- Idioma: la evaluacion es solo en ingles en-US; no hay datos sobre comportamiento en castellano u otros idiomas.
- Metrica estricta: el 65,4% de exact frame match implica que aproximadamente una de cada tres peticiones produce al menos un error en intencion o slots; en produccion conviene contemplar fallback o validacion adicional.
- Riesgo de alucinacion: aunque la decodificacion restringida al esquema JSON limita la estructura de salida, los valores de los slots pueden ser incorrectos o inventados.
- Dependencia del esquema: el uso correcto requiere decodificacion restringida al esquema JSON y el prompt de sistema corto empleado en la evaluacion; desviarse de ese formato puede degradar los resultados.
- Datos de benchmark no verificados: los resultados del model-index estan declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero no se proporcionan garantias ni soporte; conviene revisar los terminos del modelo base Qwen3-1.7B.
- Contexto limitado: el servicio recomendado fija 1024 tokens de longitud maxima, suficiente para comandos cortos pero no para conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante LoRA 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-lora
- Variante 0.6B GGUF: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-gguf
- Variante 0.6B w4a16: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-w4a16
- Variante 0.6B LoRA: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-lora
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/massive-distill
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Repositorio Mikan: https://github.com/mikan-research/mikan
- Documentacion de vLLM: https://docs.vllm.ai
