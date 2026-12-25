# massivetexts/ocsai2-31B-lora

## Resumen

Ocsai 2 (Gemma 4 31B) es un adaptador LoRA de rango 64 publicado por massivetexts que convierte el modelo base google/gemma-4-31B-it en un juez especializado en puntuar la originalidad de respuestas a pruebas de creatividad (tareas de usos alternativos y similares) en una escala de 1 a 5, en once idiomas. El adaptador se entrena sobre la partición de entrenamiento del conjunto de datos Ocsai 2 (155.612 ejemplos de entrenamiento y 4.744 de validación) y se distribuye como repositorio PEFT de 2,0 GB con licencia apache-2.0.

El modelo resuelve un problema concreto de evaluación: sustituir la corrección humana de pruebas de pensamiento divergente por un juez automático calibrado, con un protocolo de lectura de la puntuación basado en log-probabilidades sobre los 41 candidatos de 1,0 a 5,0 en lugar de generación libre. Su relevancia actual radica en que ofrece, con un solo adaptador entrenado una vez, una correlación de Pearson de 0,836 con las valoraciones humanas (RMSE 0,446) sobre 14.486 respuestas de test, por encima del ajuste fino de GPT-4.1-mini (r = 0,824, RMSE 0,461) que citan como referencia.

No es un modelo de propósito general: es un evaluador de creatividad, etiquetado en Hugging Face como text-generation y conversational, pensado para quien quiera ejecutarlo por su cuenta, ya que Open Creativity Scoring no sirve este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base (Gemma 4 31B) con adaptador LoRA de rango 64; arquitectura detallada del base no disponible en la informacion |
| Parametros totales | Modelo base de 31B (segun el identificador google/gemma-4-31B-it); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se puede cargar sobre el base en bf16; existe una version fusionada en 8 bits en massivetexts/ocsai2-31B. Otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, neerlandes, polaco, ruso, arabe, chino y hebreo |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT/LoRA en safetensors sobre el modelo base; la version fusionada en 8 bits esta en un repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it, un transformer decoder-only de 31.000 millones de parametros, mediante LoRA de rango 64 cargado con PeftModel. El entrenamiento utiliza las valoraciones humanas de originalidad procedentes de estudios previos de pensamiento divergente (Acar et al., 2024; Beaty et al., 2018; Beaty y Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023): 101.063 respuestas unicas en once idiomas, cada fuente reescalada a la escala 1-5. Solo la Alternate Uses Task es multilingue; los otros cuatro tipos de tarea son exclusivamente en ingles. El conjunto resultante tiene 155.612 ejemplos de entrenamiento y 4.744 de validacion.

La innovacion metodologica de Ocsai 2 es la agregacion cross-lingual: las respuestas se traducen automaticamente, las que expresan la misma idea se agrupan en clusters entre idiomas y cada cluster recibe una unica puntuacion, de modo que la misma idea obtiene el mismo valor en cualquier idioma. Cada cluster aporta filas en el idioma original y en la/s traduccion/es. El prompt se construye con dos mensajes de chat (system y user) renderizados con la plantilla del tokenizador con enable_thinking=False; durante el entrenamiento se eliminaron aleatoriamente las lineas opcionales (ACTION, TASK, PROMPT, TASK QUESTION, LANGUAGE), por lo que el modelo acepta cualquier subconjunto siempre que se incluya TASK o TASK QUESTION. No se menciona en la informacion disponible el uso de RLHF, DPO ni un numero de tokens de entrenamiento del modelo base.

## Capacidades

- Puntuacion de originalidad en pruebas de pensamiento divergente (Alternate Uses Task y otros cuatro tipos de tarea del conjunto Ocsai 2) en escala de 1,0 a 5,0 con resolucion de decimas.
- Tarea exclusiva de evaluacion: la respuesta esperada es una puntuacion de tres tokens (digito, punto, digito), no texto libre ni cadena de razonamiento.
- Modo de lectura por log-probabilidad: calculo de weighted@5 (media ponderada por probabilidad de los cinco candidatos mas probables), confianza (top5_mass), top-1, e incluso puntuacion completa generando y parseando.
- Capacidad cross-lingual efectiva: la misma idea recibe la misma puntuacion en los once idiomas soportados gracias al clustering y traduccion del conjunto de datos.
- Interfaz de chat con system prompt fijo ("You are a creativity judge, scoring tests of originality.") y plantilla de usuario con campos opcionales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de pruebas de pensamiento divergente: investigadores que recogen respuestas de Alternate Uses puede puntuarlas automaticamente con weighted@5, reduciendo el coste humano y usando la confianza top5_mass para ordenar las respuestas que requieren revision manual.
- Investigacion en estudios multilingues: como la misma idea agrupada recibe la misma puntuacion en once idiomas, el adaptador permite comparar rendimiento creativo entre idiomas sin recalibrar el juez.
- Revision por lotes de tests de creatividad en entornos educativos: el modelo puntua todas las respuestas de una cohorte (hasta miles de respuestas) con un solo bucle de inferencia, usando el top-1 para cribado rapido y weighted@5 para la nota definitiva.
- Replicacion y extension de la metodologia Ocsai 2: al publicarse el adaptador y el codigo del repositorio massivetexts/ocsai, un equipo puede reproducir la evaluacion (14.486 respuestas de test) en su propio hardware y comparar con el ajuste de GPT-4.1-mini.
- Servicio de evaluacion en tiempo real: con el modelo fusionado en 8 bits (massivetexts/ocsai2-31B) y la guia de self-hosting, se puede mantener el modelo caliente en una GPU NVIDIA para puntuar respuestas de usuarios conforme llegan.
- Auditoria de otros jueces automaticos de creatividad: usar Ocsai 2 como referencia humana-calibrada (r = 0,836 con humanos) para validar si un sistema propio sobreestima o infravalora la originalidad.
- Investigacion en validacion de tareas nuevas: aunque la concordancia baja en tareas no vistas, el modelo permite una primera calibracion antes de decidir si merece la pena entrenar un juez especifico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de 14.486 respuestas (una ejecucion de entrenamiento, una semilla):

| Modelo | Metrica | r de Pearson | RMSE |
|---|---|---:|---:|
| Ocsai 2 Gemma 4 31B LoRA, weighted@5 | puntuacion reportada | 0,836 | 0,446 |
| Ocsai 2 Gemma 4 31B LoRA, top-1 | mas probable | 0,814 | 0,483 |
| Ocsai 2 GPT-4.1-mini fine-tune, weighted@5 | referencia | 0,824 | 0,461 |

Rendimiento por idioma en el mismo conjunto de test:

| Idioma | r de Pearson | RMSE | n |
|---|---:|---:|---:|
| Ingles | 0,860 | 0,439 | 5.701 |
| Italiano | 0,73 | 0,52 | 1.229 |
| Hebreo | 0,74 | 0,67 | 123 |
| Espanol | 0,63 | 0,46 | 91 |
| Arabe | 0,40 | 0,95 | 113 |

Las cifras se midieron con el adaptador LoRA sobre el base en bf16 en transformers. El autor advierte que en tareas no vistas durante el entrenamiento la concordancia es inferior y este modelo quedo aproximadamente al nivel de la version GPT-4.1-mini de Ocsai 2.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se evaluo sobre el base en bf16, lo que implica del orden de 60-70 GB de memoria para pesos de 31B en bf16 (estimacion nuestra; el autor no publica cifras exactas). La version fusionada en 8 bits reduce el peso a aproximadamente 1 byte por parametro (del orden de 31 GB) mas memoria para activaciones y cache KV (estimacion; no confirmada en la documentacion).
- GPU recomendadas: una NVIDIA A100 o H100 de 80 GB para el base en bf16 con holgura; una GPU de 40-48 GB puede requerir precision reducida o cuantizacion. No hay datos de latencia ni throughput en la informacion disponible.
- ¿Cabe en GPU consumer?: el base de 31B en bf16 no cabe en tarjetas de 24 GB como la RTX 4090; con la version fusionada en 8 bits (~31 GB) tampoco cabe en 24 GB, por lo que haria falta una RTX 5090 de 32 GB o cuantizacion adicional no documentada, o bien descarga de capas a CPU.
- Opciones de despliegue: el autor indica que el adaptador no se puede servir solo; hay que usar la copia fusionada en 8 bits massivetexts/ocsai2-31B. La evaluacion usa transformers con PeftModel, dtype bfloat16 y attn_implementation="sdpa". El repositorio de GitHub incluye load_model y score_examples y una guia de self-hosting en GPU NVIDIA o en cloud GPU por segundo. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la guia de self-hosting menciona coste y mantenimiento en caliente para puntuacion en tiempo real, pero sin numeros en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test de 14.486 respuestas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 2 Gemma 4 31B LoRA (este modelo) | 31B base + LoRA rango 64 | No disponible | r = 0,836, RMSE 0,446 (weighted@5) | apache-2.0 | HF: massivetexts/ocsai2-31B-lora (adaptador) y massivetexts/ocsai2-31B (fusionado 8 bits) |
| Ocsai 2 GPT-4.1-mini fine-tune | No aplica (API cerrada) | No disponible | r = 0,824, RMSE 0,461 (weighted@5) | No disponible (propietaria de OpenAI) | Servido por Open Creativity Scoring |
| GPT-4.1-mini sin ajustar para Ocsai 2 | No aplica (API cerrada) | No disponible | No disponible en la informacion | Propietaria | API de OpenAI |
| GPTeval o jueces genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion se limita a lo publicado por el autor; no hay mapeo tabulado con otros ajustes de Ocsai 2 (por ejemplo, los ajustes de GPT-4.1 que citan como servidos por Open Creativity Scoring).

## Limitaciones y advertencias

- Idiomas con pocos datos en el idioma original: la concordancia es notablemente inferior en arabe (r = 0,40, RMSE 0,95, n = 113), espanol (0,63, 0,46, n = 91), italiano (0,73, 0,52, n = 1.229) y hebreo (0,74, 0,67, n = 123) frente a ingles (0,860, 0,439, n = 5.701). Los conjuntos de test pequenos implican intervalos de confianza amplios.
- Tareas no vistas: la concordancia con humanos baja en tipos de tarea ausentes del entrenamiento; el autor recomienda verificar la concordancia con valoraciones humanas en la tarea propia antes de confiar en las puntuaciones.
- Una sola ejecucion: cada modelo se entreno una vez y no se ha medido la variabilidad entre semillas.
- Interpretacion: las puntuaciones estiman juicios humanos de originalidad y no constituyen una medida de la persona evaluada.
- Riesgo de alucinacion: el modelo esta restringido a una salida de tres tokens sobre 41 candidatos, lo que limita la deriva de formato, pero cualquier uso fuera del protocolo de lectura por log-probabilidad (generar y parsear) aumenta la variabilidad.
- Limitacion de contexto: la longitud de contexto no esta documentada y el prompt de evaluacion es corto, por lo que no se recomienda usar el modelo para tareas que requieran contexto extenso.
- Licencia: apache-2.0 para el adaptador; el uso comercial del modelo base google/gemma-4-31B-it depende de los terminos de Gemma, que no se detallan en la informacion disponible.
- Despliegue: un servidor no puede cargar el adaptador solo; es obligatorio usar la version fusionada.
- Este modelo no sirve para generar texto creativo ni para conversacion general a pesar de la etiqueta conversational; es un evaluador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/massivetexts/ocsai2-31B-lora
- Version fusionada en 8 bits: https://huggingface.co/massivetexts/ocsai2-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Codigo y prompter (Ocsai2_Prompter): https://github.com/massivetexts/ocsai
- Guia de self-hosting: https://github.com/massivetexts/ocsai/blob/main/docs/self-hosting-ocsai2.md
