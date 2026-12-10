# d-michail/Mitos-Qwen3-1.7B-Dialogue-LoRA

## Resumen

Mitos-Qwen3-1.7B-Dialogue-LoRA es un adaptador LoRA sobre el modelo Qwen3-1.7B de Alibaba, desarrollado por d-michail, especializado en la respuesta a preguntas sobre procedimientos administrativos del Estado griego. El modelo parte del Registro Nacional de Procedimientos Administrativos (ΕΜΔΔ / Mitos), la API de datos abiertos del Ministerio del Interior heleno, y se entrena para mantener dialogos breves entre ciudadano y funcionario sobre tramites concretos. Resuelve el problema de la consulta en lenguaje natural sobre administracion publica en griego, un dominio donde los modelos generalistas carecen de vocabulario, registro y conocimiento procedimental especifico.

El adaptador se entrena sobre 90.145 registros de dialogo generados por un LLM (Qwen3.8-27B) a partir del texto de las 4.407 fichas de procedimiento del registro, y produce respuestas concisas de aproximadamente 25-45 palabras, imitando el estilo de un funcionario. El repositorio contiene dos adaptadores: el de la raiz, entrenado con todos los procedimientos y pensado para uso final, y el de `holdout/`, entrenado excluyendo 220 procedimientos reservados para evaluacion. Es relevante como ejemplo de adaptacion de un modelo pequeno (1.700 millones de parametros) a un dominio institucional con datos abiertos y licencia compatible.

La arquitectura base es un transformer denso de Qwen3 con 1.7B parametros y contexto nativo de 32.768 tokens, aunque el entrenamiento del adaptador se limita a secuencias de 4.096 tokens. El modelo esta disenado sin system prompt y con el modo de razonamiento desactivado, y su uso previsto es la investigacion en question answering administrativo, tanto en modo closed-book como con generacion aumentada por recuperacion (RAG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (rango 16, alpha 32) sobre todas las proyecciones de atencion y MLP |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA anade un conjunto reducido de pesos entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 tokens de longitud maxima de secuencia durante el entrenamiento del adaptador |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de transformers/GGUF) |
| Idiomas soportados | griego (el) |
| Licencia | CC BY-SA 4.0 (adaptador); el modelo base Qwen3 se distribuye bajo Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso con atencion por causalidad estandar y modo de razonamiento configurable en la plantilla de chat. El entrenamiento emplea LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP, con learning rate 2e-4, schedule coseno, dos epocas, batch efectivo de 32 y precision bfloat16. La longitud maxima de secuencia es de 4.096 tokens y la perdida se calcula unicamente sobre los tokens del asistente, usando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado y entropia cruzada estandar.

Los datos de entrenamiento proceden de la instantanea del registro descargada el 1 y 2 de octubre de 2026 (registros actualizados entre el 26 de junio y el 1 de octubre de 2026). A partir del texto de cada uno de los 4.407 procedimientos, un LLM (Qwen3.8-27B) genero dialogos ciudadano-funcionario que se parsearon en 90.145 registros de chat. El adaptador de la raiz se entrena con la configuracion `qa-all` (todos los procedimientos); el de `holdout/` usa `qa-train` (4.187 procedimientos, excluyendo los 220 reservados para evaluacion). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en griego con registro administrativo y respuestas breves (25-45 palabras), imitando el estilo de un funcionario.
- Question answering sobre procedimientos administrativos griegos: requisitos, plazos, documentos, tasas y pasos de tramitacion.
- Funcionamiento en modo closed-book (sin contexto recuperado) y con generacion aumentada por recuperacion (RAG), recibiendo fragmentos de contexto en el mensaje de usuario.
- Respuesta con rechazo explicito cuando la informacion recuperada no basta para responder, segun el prompt de recuperacion documentado.
- Capacidad multilingue limitada al griego para este adaptador; el modelo base Qwen3 soporta otros idiomas, pero el ajuste esta orientado a griego.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento activo en este adaptador.

## Casos de uso

- Atencion al ciudadano en portales de administracion electronica: el adaptador responde en griego a preguntas sobre tramites concretos con el registro de un funcionario, integrado en un chatbot con recuperacion de las fichas del registro Mitos.
- Asistente RAG sobre el registro de procedimientos: combinado con un recuperador que aporte fragmentos de las fichas, el modelo sintetiza respuestas breves y cita la informacion recuperada; el benchmark del autor muestra que el RAG eleva la recall de hechos clave frente al modo closed-book.
- Investigacion en question answering de dominio publico: el adaptador de `holdout/` sirve para reproducir la evaluacion del paper sobre 220 procedimientos no vistos, con metricas sin juez (key-fact recall, token F1).
- Generacion de borradores de respuesta para funcionarios: el modelo produce respuestas de 25-45 palabras que un empleado publico puede revisar y verificar contra el procedimiento oficial en `https://id.mitos.gov.gr/<Mitos ID>`.
- Clasificacion y enrutado de consultas ciudadanas: al conocer el vocabulario y la estructura de los procedimientos, puede usarse como componente para identificar el tramite al que se refiere una consulta antes de derivarla a un sistema especializado.
- Prototipado de bajo coste en hardware modesto: con 1.7B parametros, el modelo puede desplegarse en una unica GPU de consumo para demos y pruebas de concepto de servicios de administracion electronica en griego.
- Evaluacion comparativa de estrategias de recuperacion: el modelo permite medir el efecto de distintas estrategias de chunking (a nivel de campo, ventanas o procedimientos completos) sobre la calidad de la respuesta, como hace el benchmark del autor.

## Benchmarks y rendimiento

Resultados del adaptador `holdout/` sobre 1.933 preguntas, con metricas sin juez (key-fact recall y token F1):

| Sistema | Key-fact recall (base) | Key-fact recall (modelo) | Token F1 (modelo) | Palabras (modelo) |
|---|---|---|---|---|
| Closed-book | 0.031 | 0.117 | 0.303 | 25 |
| RAG (chunks a nivel de campo) | 0.422 | 0.484 | 0.471 | 49 |
| RAG-split (ventanas) | 0.234 | 0.288 | 0.365 | 48 |
| RAG-process (procedimientos completos) | 0.202 | 0.222 | 0.333 | 55 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 3,4 GB de pesos; con cuantizacion de 8 bits baja a unos 1,7 GB y en 4 bits a alrededor de 1 GB, mas el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4070 Ti para inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas de VRAM, especialmente con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF; el adaptador se puede fusionar con el modelo base para simplificar el despliegue.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mitos-Qwen3-1.7B-Dialogue-LoRA | 1.7B (base) + LoRA | 32.768 tokens (base); 4.096 en entrenamiento | QA administrativo en griego | CC BY-SA 4.0 (adaptador); Apache-2.0 (base) | Hugging Face (13 descargas) |
| Qwen3-1.7B (base) | 1.7B | 32.768 tokens | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Mitos-Qwen3-1.7B-Dialogue (fusionado) | 1.7B | 32.768 tokens | QA administrativo en griego, pesos fusionados | CC BY-SA 4.0 | Hugging Face |
| Modelos griegos de proposito general | no disponible | no disponible | Generacion de texto en griego | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos griegos de QA administrativo.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no son legalmente vinculantes, el registro cambia y un sistema desplegado debe mostrar la fuente, la fecha de recuperacion y el enlace al procedimiento oficial.
- En modo closed-book el modelo aprende el registro y el formato del dominio pero apenas los hechos; la recall de hechos clave se mantiene baja (0.117) y la mayor parte de la precision proviene de la recuperacion.
- Puede afirmar datos concretos incorrectos (importes, plazos, documentos).
- Los modelos pequenos a veces degeneran en bucles de repeticion hasta el limite de tokens; en produccion conviene usar penalizacion de repeticion o una regla de parada.
- Los datos de entrenamiento son sinteticos o generados por plantilla a partir de una unica instantanea del registro y pueden reproducir errores y fraseologia del generador.
- El propio registro no garantiza la completitud ni la correccion de su contenido (terminos de uso de mitos.gov.gr, A.6), por lo que el modelo tampoco puede hacerlo; hay que verificar cada respuesta contra el procedimiento en vivo en `https://id.mitos.gov.gr/<Mitos ID>`.
- El modelo esta ajustado sin system prompt y con el modo de razonamiento desactivado; debe usarse la plantilla de chat de Qwen3 y colocar la pregunta o el prompt de recuperacion en el mensaje de usuario.
- No se debe evaluar el adaptador de la raiz sobre el split `unseen` del benchmark, porque ha visto esos procedimientos; para evaluacion debe usarse `holdout/`.
- La licencia CC BY-SA 4.0 impone la condicion de compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar el uso comercial.
- El alcance linguistico esta limitado al griego; no se documentan capacidades multilingues en este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-1.7B-Dialogue-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-1.7B-Dialogue
- Dataset de entrenamiento: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- API de datos abiertos del registro Mitos: https://api.mitos.gov.gr/info
- Portal del registro Mitos: https://mitos.gov.gr
- Verificacion de procedimientos: https://id.mitos.gov.gr/<Mitos ID>
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
