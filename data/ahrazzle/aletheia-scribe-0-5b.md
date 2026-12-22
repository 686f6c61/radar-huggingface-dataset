# ahrazzle/aletheia-scribe-0.5b

## Resumen

Aletheia-Scribe-0.5B es un micro-modelo especializado de 502.830.976 parametros, desarrollado por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`), que consiste en un fine-tune LoRA fusionado sobre Qwen2.5-0.5B. Su funcion concreta es leer informes cientificos y devolver metadatos estructurados en JSON, ademas de senalar problemas de higiene y filtraciones de datos. No es un asistente generalista: esta disenado para operar como una etapa dentro de un router de verificacion determinista que rechaza cualquier salida que no cumpla el esquema o las comprobaciones de higiene.

La relevancia del modelo reside en su enfoque de "fail-closed": en lugar de confiar en la salida del modelo, el sistema que lo envuelve garantiza que ninguna respuesta no verificada llegue a etapas posteriores. El adaptador LoRA (rango 16, alpha 32, 8.798.208 parametros entrenables sobre 168 capas lineales) se fusiono en los pesos base, por lo que se carga como un checkpoint Qwen2 estandar sin necesidad de infraestructura de adaptadores. El entrenamiento completo requirio 103,33 segundos en una RTX 3080 Laptop de 8 GiB, con un pico de 2.181 MiB de VRAM.

El modelo se publica bajo licencia Apache 2.0 heredada de Qwen2.5-0.5B, con un checkpoint de 988.097.824 bytes en `model.safetensors`, y viene acompanado de 16 teoremas verificados mecanicamente en Lean 4.36.0 que formalizan parte de su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (`Qwen2ForCausalLM`), 24 capas, LoRA rango 16 fusionado |
| Parametros totales | 502.830.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en safetensors; el modelo base Qwen2.5-0.5B soporta cuantizacion estandar via llama.cpp/GGUF, pero no se documenta en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | `safetensors` (`model.safetensors`, 988.097.824 bytes, SHA-256 `e9dc8ec52ff575c110279ab54cf8094513a6eb4a412eb0bff359d8a382f3106e`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 24 capas con atencion causal estandar. Sobre el se aplico un LoRA de rango 16 y alpha 32 sobre 168 capas lineales (24 capas x 7 modulos lineales), con 8.798.208 parametros entrenables, que posteriormente se fusiono en los pesos base para producir un checkpoint Qwen2 convencional. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque se referencia el dataset `ahrazzle/Aletheia-Specialists-Dataset-mlabs`.

El entrenamiento se realizo en 103,33 segundos sobre una NVIDIA GeForce RTX 3080 Laptop de 8 GiB, con un pico de 2.181 MiB de VRAM. La evaluacion se hizo sobre 48 informes estrictamente reservados (`seed = 42`) usando aritmetica racional exacta (`fractions.Fraction`, sin punto flotante), de modo que las coincidencias son exactas o no son. El modelo se acompana de 16 teoremas en Lean 4.36.0 verificados mecanicamente (PR `Foundation-0/aletheia#95`), lo que formaliza parte del comportamiento esperado. Se reporta tambien una auditoria externa multi-familia con barrido de manipulacion de 1.428/1.428.

## Capacidades

- Extraccion de metadatos estructurados en JSON a partir de informes cientificos, con cumplimiento estricto de esquema (7 campos).
- Deteccion de problemas de higiene y filtraciones de datos (hygiene/leak detection), con F1 de 1.0000 en el conjunto reservado.
- Salida disenada para ser validada por un router determinista (`aletheia_specialist_router.py`) que rechaza cualquier salida que no pase el esquema o las comprobaciones de higiene.
- Operacion en modo "fail-closed": el modelo actua como guardia de entrada, no como generador de respuestas para el usuario final.
- Ejecucion mediante `transformers` estandar en CPU o GPU, sin necesidad de infraestructura de adaptadores LoRA (ya fusionado).
- Capacidad conversacional declarada en los tags, pero el proposito documentado es el de especialista en auditoria, no de asistente general.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de informes cientificos en pipelines de publicacion: el modelo recibe el texto de un informe y devuelve un JSON con los 7 campos de metadatos exigidos; el router determinista rechaza cualquier salida que no cumpla el esquema, de modo que solo pasan informes con metadatos verificados.
- Control de higiene y filtraciones antes de publicar datasets o articulos: el modelo senala posibles fugas de datos o problemas de higiene con F1 de 1.0000 en el conjunto reservado, y el router bloquea los casos marcados.
- Etapa de preprocesado en un sistema de gestion documental cientifica: al ejecutarse en 193,45 ms por llamada (362,71 tok/s) en una RTX 3080, puede procesar lotes de informes en un servidor modesto sin GPU de gama alta.
- Verificacion de cumplimiento en entornos con requisitos de trazabilidad: la combinacion de aritmetica racional exacta en la evaluacion y 16 teoremas Lean 4.36.0 permite auditar formalmente parte del comportamiento del sistema.
- Despliegue en portatiles o equipos de borde: el entrenamiento cupo en 2.181 MiB de VRAM y la inferencia se midio en una GPU de portatil de 8 GiB, por lo que es viable en hardware consumer para tareas de auditoria por lotes.
- Integracion como componente de un router multi-especialista: el modelo se presenta como una de varias etapas especializadas dentro del metodo Aletheia, donde cada especialista cubre una tarea acotada y el router decide que salida pasa.
- Filtro de entrada en pipelines de datos de entrenamiento: antes de incorporar informes a un corpus, el modelo extrae metadatos y marca problemas de higiene, y el router descarta los que no pasan.

## Benchmarks y rendimiento

Evaluacion sobre N = 48 informes estrictamente reservados (`seed = 42`), aritmetica racional exacta, RTX 3080 Laptop 8 GiB:

| Metrica | Base Qwen2.5-0.5B | Aletheia-Scribe-0.5B |
|---|---|---|
| Cumplimiento estricto de esquema JSON | 0/48 (0,00 %) | 48/48 (100,00 %) |
| Coincidencia exacta de los 7 campos | 0/48 (0,00 %) | 48/48 (100,00 %) |
| F1 de deteccion de higiene/filtracion (TP/FP/FN/TN) | 0,0000 | 1,0000 (36/0/0/12) |
| NLL objetivo en reservado (desde 0,2719) | 0,2719 | 0,0000 |
| NLL de retencion en dominio base (desde 2,0399) | 2,0399 | 2,1840 (+0,1441, F/L = 0,5300) |
| Rendimiento de inferencia (RTX 3080) | 294,23 ms/llamada | 193,45 ms/llamada (362,71 tok/s) |

La model card menciona una seccion de eficiencia energetica y perfil de potencia, pero los datos de esa tabla no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta de forma explicita; el entrenamiento uso un pico de 2.181 MiB en una RTX 3080 Laptop de 8 GiB, y el checkpoint pesa 988.097.824 bytes, por lo que la inferencia en precision completa cabe holgadamente en GPUs consumer.
- GPU recomendadas: la medicion publicada se hizo en una NVIDIA GeForce RTX 3080 Laptop de 8 GiB; por tamano, cualquier GPU consumer con al menos 2-4 GiB de VRAM libre deberia ser suficiente, aunque no se publican mediciones en otras GPU.
- Cabe en GPU consumer: si, segun las mediciones en RTX 3080 Laptop 8 GiB.
- Opciones de despliegue: `transformers` estandar (libreria declarada), con soporte de `text-generation-inference` y `endpoints_compatible` segun los tags. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la ficha.
- Latencia y throughput: 193,45 ms por llamada y 362,71 tok/s en RTX 3080 Laptop 8 GiB (frente a 294,23 ms/llamada del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Scribe-0.5B | 502.830.976 | No disponible | 48/48 esquema JSON, F1 higiene 1,0000 en 48 informes reservados | Apache 2.0 | Hugging Face (`ahrazzle/aletheia-scribe-0.5b`) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B (aprox.) | No disponible en la informacion proporcionada | 0/48 esquema JSON, F1 higiene 0,0000 en el mismo conjunto | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Aletheia-Scribe-LoRA-mlabs | Adaptador LoRA sobre Qwen2.5-0.5B (rango 16) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face (`ahrazzle/Qwen2.5-0.5B-Aletheia-Scribe-LoRA-mlabs`) |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la variante LoRA sin fusionar del mismo autor.

## Limitaciones y advertencias

- El modelo no es un asistente generalista: su salida debe validarse siempre con un verificador estricto de esquema e higiene; el propio autor lo describe como un guardia en la puerta, no como la puerta.
- La retencion en dominio general se degrada ligeramente: la NLL de retencion en dominio base sube de 2,0399 a 2,1840 (+0,1441), por lo que su uso fuera de la tarea de auditoria de informes cientificos no esta recomendado.
- Solo soporta ingles (`en`); no se documenta soporte multilingue.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso con informes muy largos sin validacion previa.
- Los resultados de evaluacion provienen de un conjunto reservado de 48 informes; el tamano muestral es reducido y no se reportan intervalos de confianza.
- La licencia Apache 2.0 se hereda de Qwen2.5-0.5B; conviene revisar las condiciones de la licencia base para uso comercial, aunque Apache 2.0 permite uso comercial con atribucion.
- Riesgo de alucinacion: aunque el router determinista mitiga que salidas incorrectas pasen aguas abajo, el modelo en si puede generar contenido incorrecto que el router debe rechazar; no debe usarse sin ese router.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El checkpoint publicado no incluye datos de cuantizacion; para despliegues con cuantizacion habria que generarlos a partir del safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-scribe-0.5b
- Variante LoRA sin fusionar: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Scribe-LoRA-mlabs
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset de especialistas: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Repositorio Aletheia Method: https://github.com/Foundation-0/aletheia
- PR de entrenamiento: https://github.com/Foundation-0/aletheia/pull/95
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
