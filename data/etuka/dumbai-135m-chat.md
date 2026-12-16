# etuka/dumbai-135M-Chat

## Resumen

dumbai-135M-Chat es un modelo de conversacion experimental de 134,5 millones de parametros desarrollado por etuka, obtenido mediante ajuste supervisado (SFT) a partir de dumbai-135M-Base sobre un conjunto privado de conversaciones usuario/asistente. Utiliza la arquitectura Qwen3, aunque sus pesos son preentrenados de forma independiente por el autor y no derivan de los pesos de Alibaba Qwen.

El modelo se distribuye en fp32 completo junto con tokenizador, plantilla de chat, codigo de entrenamiento e informe numerico, sin necesidad de adaptadores ni de `trust_remote_code`. Su relevancia es principalmente experimental y educativa: demuestra un flujo completo de SFT reproducible en hardware modesto (una Tesla T4 en Google Colab, 6 minutos de entrenamiento) y sirve como referencia para estudiar el comportamiento de modelos conversacionales de escala muy reducida.

La ventana de contexto esta limitada a 2.048 tokens, incluyendo los tokens generados, y el entrenamiento se realizo sobre conversaciones muy cortas (la mas larga, 90 tokens), por lo que no se ha establecido capacidad de chat en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, pesos preentrenados independientemente por etuka) |
| Parametros totales | 134.518.848 (134,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluidos los generados) |
| Tipos de cuantizacion | no disponible (release en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only, con pesos preentrenados desde cero por etuka (dumbai-135M-Base) y no derivados de Alibaba Qwen. La plantilla de chat emplea `<|endoftext|>` como BOS/padding (id 0), `<|im_start|>` (id 1) y `<|im_end|>` como fin de turno/EOS (id 2), y admite conversaciones usuario/asistente con un mensaje de sistema inicial opcional.

El ajuste supervisado partio de la revision `c84f690f0f6ce46d243e17523e0a4327316b7bbd` del modelo base y uso 1.540 registros de conversacion, de los que se eliminaron 104 duplicados exactos normalizados, quedando 1.436 conversaciones unicas (0 registros rechazados). El split fue de 1.280 conversaciones de entrenamiento y 156 de validacion, agrupando por primer prompt normalizado del usuario (semilla 20261216). Cada epoca contiene 48.105 tokens de entrada, de los cuales 27.661 son supervisados; la validacion puntua 3.178 tokens de asistente. La perdida se calcula solo sobre el contenido del asistente y su token de fin de turno, enmascarando system/user, cabeceras de rol y padding. Se uso AdamW de parametros completos (betas 0,9 y 0,95, weight decay 0,01 en matrices, gradient clipping 1,0), microbatch 8, batch efectivo 32 conversaciones, warmup del 5 % con decaimiento coseno, acumulacion de gradiente ponderada por tokens y longitud maxima de secuencia 1.024. El entrenamiento se ejecuto en una Tesla T4 de Google Colab con autocast fp16, pesos maestros en fp32 y escalado dinamico de perdida (PyTorch 2.14.1+cu130, Transformers 5.24.1), con un coste total de 6,0 minutos incluyendo exportacion y comprobaciones.

Se probaron dos tasas de aprendizaje con hasta 6 epocas y parada temprana tras dos epocas sin mejora: 5e-05 alcanzo su mejor resultado en la epoca 5 con perdida de validacion de 3,6377, y 0,0002 en la epoca 2 con 3,4523. Se selecciono 0,0002 (epoca 2), reduciendo la perdida de asistente en held-out de 5,9441 antes del SFT a 3,4523 despues, valor que se reprodujo al recargar el modelo exportado.

## Capacidades

- Generacion de texto conversacional en formato usuario/asistente con plantilla de chat y mensaje de sistema opcional.
- Turnos de chat de muy corta longitud (las conversaciones de entrenamiento no superaban 90 tokens).
- Finalizacion de turno mediante el token `<|im_end|>` y respeto de delimitadores de rol en pruebas numericas basicas (0/6 fugas de delimitador en seis prompts manuales).
- No se ha establecido soporte de tool calling ni function calling.
- No se ha establecido soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se ejecutaron benchmarks de cobertura linguistica.
- No dispone de modo de pensamiento, vision ni audio.
- No ha recibido etapa de alineacion de seguridad.

## Casos de uso

- Docencia y estudio de SFT: el repositorio incluye scripts de entrenamiento, plantilla de chat e informe numerico, por lo que sirve para reproducir un pipeline completo de ajuste conversacional en una unica GPU T4 y comparar curvas de perdida entre tasas de aprendizaje.
- Prototipado de interfaces de chat: con 134,5 M de parametros y pesos fp32 (0,5 GB de repositorio), permite levantar un endpoint de generacion conversacional en entornos de desarrollo sin GPU dedicada y validar el formateo de turnos con `apply_chat_template`.
- Pruebas de integracion con text-generation-inference: el modelo esta etiquetado como `endpoints_compatible`, de modo que puede usarse para verificar pipelines de despliegue y plantillas de chat antes de migrar a modelos mayores.
- Investigacion sobre memorizacion y privacidad: al liberarse los pesos sin el dataset privado y sin privacidad diferencial, es un caso de estudio adecuado para medir hasta que punto un modelo pequeno puede reproducir texto de entrenamiento.
- Evaluacion de riesgos en modelos sin alineacion: el modelo base incluye preentrenamiento continuado sobre datasets de lenguaje ofensivo y el chat no tiene etapa de seguridad, lo que lo convierte en un banco de pruebas para clasificadores de toxicidad y filtros de salida.
- Generacion de respuestas cortas en tareas de formato: su entrenamiento con perdida enmascarada solo sobre el asistente y turnos de menos de 90 tokens lo hace util para experimentos de respuesta breve con plantilla fija, siempre que se validen manualmente las salidas.
- Referencia de linea base en experimentos de escala: con 134,5 M de parametros y contexto de 2.048 tokens, sirve como punto de comparacion de bajo coste frente a modelos conversacionales mas grandes en estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks independientes de conocimiento, razonamiento, seguridad ni cobertura linguistica para esta release de chat. Los unicos datos numericos publicados son de validacion durante el entrenamiento y comprobaciones de generacion:

| Metrica | Valor |
|---|---|
| Perdida de asistente en held-out antes del SFT | 5,9441 |
| Perdida de asistente en held-out tras el SFT (lr 0,0002, epoca 2) | 3,4523 |
| Perdida de asistente en held-out (lr 5e-05, epoca 5) | 3,6377 |
| Perdida tras recargar el modelo exportado | 3,4523 |
| Salidas no vacias en 6 prompts manuales | 6/6 |
| Salidas terminadas en 64 tokens nuevos | 5/6 |
| Fugas de delimitador de rol | 0/6 |

Estos valores son resultados de validacion usados para seleccion de modelo, no un benchmark de test independiente ni una medida de inteligencia general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,5 M x 4 bytes), mas activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16 el peso baja a unos 0,27 GB, y en cuantizacion de 8 bits a unos 0,14 GB, aunque el autor no publica recetas de cuantizacion especificas.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es suficiente; el propio entrenamiento se realizo en una Tesla T4 de Google Colab, lo que confirma que una GPU de gama de centro de datos de generacion anterior basta.
- Cabe en CPU para inferencia interactiva con `try_chat.py`, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (>=5.24.1) con `AutoModelForCausalLM` y `AutoTokenizer`, text-generation-inference (etiqueta `endpoints_compatible`), y despliegue via `try_chat.py` incluido en el repositorio. No se mencionan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El unico dato de tiempo publicado es el de entrenamiento y exportacion (6,0 minutos en T4).
- Configuracion de generacion recomendada por el autor: `max_new_tokens=128`, `do_sample=True`, `temperature=0.7`, `top_p=0.9`, con `eos_token_id` y `pad_token_id` del tokenizador.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Los unicos datos comparables dentro de la propia familia son las dos configuraciones de tasa de aprendizaje evaluadas durante el SFT:

| Configuracion | Mejor epoca | Perdida held-out | Pasos omitidos |
|---|---:|---:|---:|
| lr 5e-05 | 5 | 3,6377 | 0 |
| lr 0,0002 | 2 | 3,4523 | 0 |

## Limitaciones y advertencias

- Modelo muy pequeno (134,5 M) con una etapa de SFT muy corta: puede responder de forma incoherente, repetirse, ignorar instrucciones o inventar hechos. El formateo correcto de chat y una perdida de validacion menor no garantizan un comportamiento fiable como asistente.
- Sin etapa de alineacion de seguridad; el modelo base incluye preentrenamiento continuado sobre datasets de lenguaje ofensivo, por lo que puede generar contenido inapropiado.
- Contexto maximo de 2.048 tokens y conversaciones de entrenamiento de hasta 90 tokens: no se ha establecido capacidad de chat en contexto largo.
- Riesgo de memorizacion: aunque el dataset de conversaciones es privado y no se distribuye, no se aplico privacidad diferencial y los pesos publicos podrian reproducir texto de entrenamiento.
- El dataset de entrenamiento no esta licenciado ni distribuido; solo los pesos se liberan bajo Apache-2.0, siguiendo el modelo base.
- No se han ejecutado benchmarks independientes de conocimiento, razonamiento, seguridad ni cobertura linguistica; los datos de validacion no deben interpretarse como medida de calidad general.
- Las comprobaciones de generacion se limitaron a seis prompts manuales y no se evaluo cualitativamente el texto generado.
- Idiomas soportados no disponibles: no hay garantia de comportamiento multilingue.
- Requiere usar `apply_chat_template` con `add_generation_prompt=True`; el uso sin plantilla puede degradar el formato de turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etuka/dumbai-135M-Chat
- Modelo base: https://huggingface.co/etuka/dumbai-135M-Base
- Revision del modelo base usada en el SFT: `c84f690f0f6ce46d243e17523e0a4327316b7bbd`
- Script de chat interactivo incluido en el repositorio: `try_chat.py`
- Script de entrenamiento incluido en el repositorio: `run_chat_sft.py`
- Informe numerico de entrenamiento incluido en el repositorio: `training_summary.json`
