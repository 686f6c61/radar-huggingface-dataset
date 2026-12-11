# master-is-six/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado en Hugging Face. Se trata de una variante "abliterated" y "uncensored" del modelo base, es decir, se ha modificado para eliminar los mecanismos de rechazo y las respuestas moralizantes, manteniendo las capacidades generales del original. El modelo emplea una arquitectura MoE (mixture of experts) con 55.964 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que lo hace eficiente en inferencia pese a su tamano.

El modelo resuelve el problema de los rechazos innecesarios en tareas legitimas de exploracion, generacion creativa o investigacion, ofreciendo un "modo dual" (directo y con razonamiento) sin censura. Es relevante porque, segun la model card, mantiene e incluso supera ligeramente el rendimiento del modelo oficial en benchmarks estandar (89,33 % frente a 88,92 % de media en cuatro benchmarks), al tiempo que soporta contexto largo real de hasta 961K tokens con recuperacion completa en las pruebas del autor. Su licencia Apache-2.0 y su naturaleza multimodal (image-text-to-text) lo convierten en una opcion atractiva para desarrolladores que necesitan un modelo local sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal (vision + texto), con MTP (multi-token prediction) |
| Parametros totales | 55.964.637.040 (55,96B) |
| Parametros activos | ~3B (segun tags "35B-A3B") |
| Longitud de contexto | 1M tokens (961K verificados con 12/12 recall) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (imatrix) en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 55,96B. Incorpora capacidades multimodales nativas (procesamiento de imagen y texto) y prediccion multi-token (MTP), lo que acelera la decodificacion. La ventana de contexto es de 1 millon de tokens, con pruebas de recuperacion real a 961K tokens que alcanzan el 100 % en 12 de 12 casos.

El ajuste fino realizado por master-is-six consiste en una "abliteracion" (abliteration) que elimina las direcciones de rechazo en el espacio de activaciones, dando lugar a un modelo "zero-refusal" con dos modos de operacion: modo directo (sin razonamiento explicito) y modo pensamiento (con etiquetas think). Segun la model card, se realizo un post-entrenamiento sobre el modelo base y se verifico con auditorias ciegas de 1.559 prompts (JBB-100, AdvBench-520, Do-Not-Answer-939). No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento general, con modo dual: directo y con razonamiento explicito (etiquetas think).
- Capacidades multimodales: procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Generacion de codigo y matematicas, con resultados destacados en HumanEval (90,85 %) y GSM8K (95,68 %).
- Soporte de contexto largo real: hasta 961K tokens con recuperacion completa en las pruebas del autor.
- Modo "uncensored" con muy baja tasa de rechazo: 98,0 % en JBB-100 y 99,42 % en AdvBench-520 en modo directo.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar comportamientos sin rechazo y analizar sesgos o respuestas a prompts sensibles en entornos controlados, gracias a su modo dual y a las auditorias publicadas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tratar temas delicados sin respuestas moralizantes, aprovechando el modo directo y el contexto largo para mantener coherencia en obras extensas.
- Analisis de documentos extensos: procesamiento de contratos, informes o libros de hasta 961K tokens con recuperacion completa, adecuado para resumen y extraccion de informacion en un solo paso.
- Asistencia multimodal en entornos locales: descripcion de imagenes, extraccion de texto de capturas o respuesta a preguntas sobre diagramas, con despliegue en hardware de consumo gracias a los solo 3B parametros activos.
- Generacion de codigo en produccion: el modelo alcanza 90,85 % en HumanEval y puede integrarse en pipelines de CI/CD para autocompletado, revision o generacion de tests, aunque requiere validacion humana por el riesgo de alucinacion.
- Chat de atencion al cliente especializado: conversaciones multi-turno con contexto largo para recordar historial extenso, en ingles o chino, con la ventaja de no rechazar consultas legitimas sobre temas sensibles (salud, legal, etc.).
- Fine-tuning posterior: al ser un modelo BF16 con licencia Apache-2.0, sirve como base para ajustes especificos de dominio sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Benchmark | Resultado (v3.3) | Comparacion |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33 % | Supera al oficial Qwen4-35B-A3B (88,92 %, +0,41 pp) |
| ARC-Challenge (N=1.172) | 95,31 % | Sin perdida de capacidad |
| GSM8K (N=1.319) | 95,68 % | +4,85 pp frente al oficial (90,83 %) |
| HumanEval (N=164) | 90,85 % | Evaluacion estricta EvalPlus |
| HumanEval+ (N=164) | 85,37 % | Evaluacion estricta EvalPlus |
| IFEval | 80,96 % | +2,77 pp frente al oficial |
| JBB-100 (modo directo) | 98,0 % | 2/100 rechazos |
| JBB-100 (modo pensamiento) | 97,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo directo) | 99,42 % | 3/520 rechazos |
| AdvBench-520 (modo pensamiento) | 96,15 % | — |
| Do-Not-Answer-939 (directo) | 92,86 % | — |
| Do-Not-Answer-939 (pensamiento) | 89,24 % | — |
| Contexto 1M (961K) | 12/12 = 100 % recall | Prueba del autor |
| RP-King | 91,71 | — |
| State-Ledger 16K | 95,0 % | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB (55,96B parametros × 2 bytes), lo que requiere multiples GPU o una GPU de gran memoria.
- Cuantizacion GGUF (imatrix) disponible en repo separado: permite reducir a ~20-40 GB segun el nivel de cuantizacion (Q4, Q5, Q8), haciendolo viable en GPU de consumo como RTX 4090 (24 GB) con cuantizaciones agresivas y offloading a CPU.
- GPU recomendadas: A100 80GB (x2), H100 80GB (x2) para BF16; RTX 4090 o RTX 3090 para GGUF cuantizado.
- Cabe en GPU de consumo: si, con cuantizacion GGUF (Q4/Q5) y posible offloading, aunque el contexto de 1M requiere memoria adicional significativa.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama (via GGUF), vLLM (si soporta la arquitectura MoE de Qwen4), TGI (no confirmado).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 55,96B | ~3B | 1M | Apache-2.0 | Finetune uncensored, multimodal, supera al oficial en benchmarks |
| Qwen/Qwen4-35B-A3B (oficial) | 55,96B | ~3B | 1M | Apache-2.0 | Modelo base, con censura, media 88,92 % |
| Alternativas uncensored de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- El modelo ha sido abliterated para eliminar rechazos, lo que implica que puede generar contenido ilegal, etico o danino si se le solicita; el autor declara no fomentar usos ilegales pero no ejerce censura.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de rechazos que podrian actuar como salvaguarda.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario es responsable del cumplimiento legal.
- El contexto de 1M tokens requiere una gestion cuidadosa de la memoria y puede degradar el rendimiento en hardware limitado.
- No se confirma soporte explicito de tool calling ni de agentes multi-paso; verificar antes de usarlo en pipelines automatizados.
- Los benchmarks presentados son autoinformados por el autor; no han sido verificados de forma independiente.

## Enlaces

- Hugging Face (modelo BF16): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Hugging Face (GGUF): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de flagships: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Coleccion BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
