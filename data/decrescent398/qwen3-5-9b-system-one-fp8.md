# Decrescent398/qwen3.5-9b-system-one-fp8

## Resumen

qwen3.5-9b-system-one-fp8 es un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario Decrescent398, especializado en extraccion estructurada de informacion. Dado un contexto (documento, email, transcripcion, imagen), una pregunta y un JSON Schema, el modelo devuelve un unico objeto JSON compacto y termina la generacion. Es, por tanto, un modelo de "system one": sin razonamiento extendido, con el modo thinking desactivado por defecto en la plantilla de chat.

El modelo parte de los pesos de Qwen3.5-9B (9.653 millones de parametros en disco, de los cuales 8.954M corresponden al modelo de lenguaje, 456M al torre de vision y 243M a un modulo MTP) y se ha ajustado mediante LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, fusionada posteriormente en los pesos originales. Los pesos se almacenan en FP8 por bloques (E4M3, 128x128), manteniendo en bf16 el torre de vision, los embeddings, la cabeza de salida y las normalizaciones.

Su relevancia practica es acotada pero concreta: cubre la tarea de extraccion campo a campo con salida JSON validable, un caso de uso muy comun en pipelines de automatizacion documental. El autor lo presenta como participante en el Interfaze System One Extraction Challenge y publica resultados de evaluacion propios con intervalos de confianza, lo que permite juzgar su rendimiento esperado antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, Gated-DeltaNet (hibrida) y modulo MTP; torre de vision incluida (base Qwen3.5-9B) |
| Parametros totales | 9.653.104.368 (8.954B LM + 0.456B vision + 0.243B MTP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques (E4M3, 128x128) en pesos del LM; bf16 en vision, embeddings, cabeza de salida y normas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, nombres de tensores y ficheros del Qwen3.5-9B original. Se trata de un transformer con componentes de atencion y Gated-DeltaNet, ademas de un modulo MTP (multi-token prediction) de 243M de parametros y un torre de vision de 456M. El ajuste se realizo con LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, y se fusiono en los pesos base sin alterar la estructura del modelo.

Los datos de entrenamiento combinan documentos de negocio generados (hilos de email, facturas, extractos bancarios y de tarjeta, llamadas, reuniones) con la respuesta calculada por codigo y verificada contra el texto, junto con conjuntos publicos: typed_extraction, tatqa, finqa, drop, cord, taskmaster2, sgd, hermes_json, y varios datasets de Kaggle (facturas OCR, multi-documento, call center, invoice NER), ademas de transcripciones AMI/ICSI via QMSum como trasfondo para hechos inyectados. Se uso la mitad del conjunto de practica del reto (fold A); el autor declara que no se emplearon datos de SOB. La innovacion principal no es arquitectonica sino de objetivo: forzar salida JSON compacta y terminacion temprana, con el modo thinking desactivado por defecto.

## Capacidades

- Extraccion estructurada: responde con un unico objeto JSON que sigue un JSON Schema proporcionado.
- Procesamiento de contexto textual: emails, facturas, extractos, transcripciones de llamadas y reuniones.
- Procesamiento de imagenes: incluye torre de vision para documentos escaneados o fotografiados.
- Procesamiento de audio: los resultados reportados incluyen una columna de audio, por lo que el modelo maneja entradas de audio en el pipeline de extraccion.
- Salida compatible con `response_format` (json_object o json_schema) en vLLM.
- Terminacion controlada: genera una respuesta compacta y se detiene, sin cadena de razonamiento.
- Soporte de plantilla de chat con `enable_thinking: false` para desactivar razonamiento cuando el servidor usa `--reasoning-parser qwen3`.

## Casos de uso

- Extraccion de campos de facturas: dado el texto o la imagen de una factura y un schema con numero, fecha, emisor, lineas e importes, el modelo devuelve el JSON listo para insertar en un ERP. Es adecuado por su entrenamiento especifico en documentos financieros y su latencia baja (media 1,122 s por peticion).
- Procesamiento de extractos bancarios y de tarjeta: extraccion de movimientos, saldos y titulares a partir de PDFs convertidos a texto o imagenes, con salida validable contra schema.
- Analisis de hilos de email: extraccion de entidades, fechas, importes y decisiones de conversaciones multi-turno, util para CRM y ticketing.
- Transcripcion de llamadas de call center: extraccion de datos del cliente, motivo de llamada y resultado a partir de audio o transcripcion, apoyandose en el torre de vision y en el tratamiento de audio reportado.
- Procesamiento de actas de reunion: extraccion de asistentes, acuerdos y acciones a partir de transcripciones AMI/ICSI, un dominio presente en los datos de entrenamiento.
- Enriquecimiento de documentos en pipelines ETL: integracion via `vllm serve` con `response_format` para garantizar JSON parseable en cada paso, reduciendo reintentos y coste de post-procesado.
- Extraccion de datos de documentos OCR multi-documento: uso sobre salidas de motores OCR para normalizar campos en un esquema comun.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados con `evaluate.py` de SOB sobre conjuntos held-out. La metrica principal es exactitud de valor, con columnas desglosadas para texto, imagen y audio.

| Conjunto | Exactitud de valor | IC 95% | Texto | Imagen | Audio |
|---|---|---|---|---|---|
| practice fold B (no visto en entrenamiento) | 67,3 | 61,7-73,1 | 89,4 | 65,6 | 51,8 |
| sintetico in-distribution | 91,8 | 91,1-92,4 | 92,5 | 88,7 | 98,2 |
| sintetico con tipos y plantillas no vistos | 93,1 | 92,4-93,8 | 93,8 | 91,1 | 97,2 |
| general: documentos reales no vistos (incluye fuentes completas held-out) | 79,3 | 77,1-81,9 | 73,7 | 81,4 | 79,5 |

Latencia medida en una RTX PRO 6000 con `vllm serve` y ajustes por defecto: media 1,122 s por peticion (p95 2,068 s, 114,8 tokens de salida); con 8 peticiones concurrentes, media 1,281 s. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 9,7 GB (9.653M parametros a 1 byte), mas overhead de KV cache y activaciones; en la practica se recomienda al menos 16-24 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX PRO 6000 (medicion del autor), A100 40/80 GB, H100, L40S. Cabe en GPUs consumer de gama alta con 24 GB (RTX 4090, RTX 3090) para contextos cortos.
- Opciones de despliegue: `vllm serve Decrescent398/qwen3.5-9b-system-one-fp8` (comando documentado por el autor). El autor advierte que vllm_0.17.0 no parseo todas las respuestas en sus pruebas. No se documentan opciones con llama.cpp u Ollama para este formato FP8.
- Latencia y throughput: media 1,122 s por peticion en RTX PRO 6000 con ajustes por defecto; 1,281 s de media con 8 concurrentes. Ajustes usados: temperature 0, max_tokens 2048, prompt de sistema y plantilla de usuario de SOB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3.5-9b-system-one-fp8 | 9,653B | no disponible | apache-2.0 | Especializado en extraccion JSON; FP8 |
| Qwen/Qwen3.5-9B (base) | 9,653B | no disponible | no disponible | Modelo generalista del que deriva |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | Sin datos de benchmark comparables |

## Limitaciones y advertencias

- Los campos que requieren aritmetica de varios pasos son los menos precisos, segun el propio autor.
- El entrenamiento se basa en layouts sinteticos; documentos reales con formatos inusuales pueden degradar el rendimiento, como refleja la caida de exactitud en el conjunto general (79,3 frente a 91,8 en sintetico in-distribution).
- El rendimiento en audio es notablemente inferior en el conjunto de practica (51,8) frente a los sinteticos (97-98), lo que sugiere sensibilidad al dominio de audio real.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingue sin verificacion.
- Riesgo de alucinacion en campos no presentes en el contexto: el modelo puede rellenar valores plausibles en lugar de indicar ausencia; conviene validar contra schema y reglas de negocio.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias CC-BY-SA-4.0 (typed_extraction, drop, sgd) y otras condiciones; el autor declara haber eliminado filas no comerciales de typed_extraction, pero la trazabilidad completa de las obligaciones de atribucion debe revisarse antes de un despliegue comercial.
- El modelo esta pensado para una unica respuesta JSON y terminacion; no es adecuado para generacion abierta, dialogo multi-turno ni tareas de razonamiento extenso.
- La combinacion vllm_0.17.0 no parseo todas las respuestas en las pruebas del autor; verificar la version de vLLM antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
