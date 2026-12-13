# Decrescent398/qwen3.5-9b-system-one

## Resumen

qwen3.5-9b-system-one es un ajuste fino del modelo base Qwen/Qwen3.5-9B (9.653 millones de parametros) desarrollado por Decrescent398. El modelo esta especializado en extraccion de informacion estructurada: dado un contexto, una pregunta y un esquema JSON, devuelve un unico objeto JSON compacto y se detiene. El modo de razonamiento (thinking) esta desactivado por defecto en la plantilla de chat, lo que lo convierte en un extractor rapido y no razonador.

El ajuste se realizo mediante LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, fusionado posteriormente en los pesos originales sin alterar la arquitectura, los nombres de tensores ni los ficheros. El modelo conserva las capacidades multimodales del base (vision y audio, segun los resultados reportados) y esta pensado para el Interfaze System One Extraction Challenge.

Es relevante porque aborda una tarea concreta de produccion (extraccion de campos a JSON validado contra esquema) con latencias bajas (1,776 s de media por peticion en una RTX PRO 6000) y licencia Apache-2.0, lo que facilita su integracion en pipelines de documentos empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5): language model 8,954B + vision 0,456B + MTP 0,243B; incluye capas Gated-DeltaNet |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal que combina un modelo de lenguaje de 8,954B parametros, un codificador de vision de 0,456B y un modulo MTP (multi-token prediction) de 0,243B. Incluye capas Gated-DeltaNet ademas de atencion y proyecciones MLP. El ajuste se aplico como LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, y se fusiono en los pesos originales, manteniendo la misma arquitectura y estructura de ficheros.

Los datos de entrenamiento combinan documentos empresariales generados (hilos de correo, facturas, extractos bancarios y de tarjetas, llamadas, reuniones) con cada respuesta calculada por codigo y verificada contra el texto, junto con datasets publicos: typed_extraction (CC-BY-SA-4.0, descartando filas no comerciales y de HotpotQA), tatqa (CC-BY-4.0), finqa (MIT), drop (CC-BY-SA-4.0), cord (CC-BY-4.0), taskmaster2 (CC-BY-4.0), sgd (CC-BY-SA-4.0), hermes_json (Apache-2.0), varios datasets de Kaggle (facturas OCR, multidocumento, centro de llamadas) y transcripciones de reuniones AMI/ICSI via QMSum. Se uso la mitad del conjunto de practica del challenge (fold A) y no se emplearon datos de SOB. El entrenamiento y la evaluacion se realizaron con el build sobc-8 del 12 de diciembre de 2026.

## Capacidades

- Extraccion de informacion estructurada: genera un unico objeto JSON a partir de contexto, pregunta y esquema JSON.
- Salida compatible con `response_format` (json_object o json_schema) en servidores OpenAI-compatibles.
- Procesamiento multimodal: texto, imagen y audio, segun los resultados reportados por el autor.
- Modo no razonador por defecto (thinking desactivado en la plantilla de chat); puede forzarse su desactivacion con `chat_template_kwargs: {"enable_thinking": false}` si el servidor usa `--reasoning-parser qwen3`.
- Manejo de documentos empresariales: correos, facturas, extractos bancarios, transcripciones de llamadas y reuniones.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas: el modelo recibe el texto o la imagen de una factura y un esquema JSON con campos como numero, fecha, importe y proveedor, y devuelve el objeto relleno; encaja en pipelines de contabilidad automatizada por su salida JSON estricta.
- Procesamiento de extractos bancarios y de tarjetas: permite convertir lineas de movimientos en registros estructurados para conciliacion contable, apoyandose en la capacidad multimodal para leer documentos escaneados.
- Analisis de hilos de correo: extrae entidades, fechas y compromisos de conversaciones multi-turno, util para CRM y seguimiento comercial.
- Transcripcion y extraccion de llamadas de centro de contacto: a partir del audio o su transcripcion, obtiene datos como motivo de llamada, resolucion y datos del cliente para analitica de calidad.
- Procesamiento de actas de reuniones: extrae decisiones, asistentes y acciones a partir de transcripciones AMI/ICSI, gracias al entrenamiento con QMSum.
- Enriquecimiento de documentos multidocumento: dado un contexto compuesto por varios documentos y una pregunta con esquema, devuelve un unico JSON consolidado, util en due diligence y auditoria.
- Integracion en APIs de extraccion bajo demanda: el modelo responde en 1,776 s de media por peticion en una RTX PRO 6000, adecuado para servicios interactivos con `vllm serve`.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados con `evaluate.py` de SOB sobre conjuntos held-out:

| Conjunto | Precision de valor | IC 95% | Texto | Imagen | Audio |
|---|---|---|---|---|---|
| practice fold B (no entrenado) | 66,4 | 60,5-72,3 | 89,4 | 63,9 | 51,9 |
| sintetico in-distribution | 91,8 | 91,1-92,4 | 92,4 | 88,6 | 98,4 |
| sintetico con tipos y plantillas no vistas | 93,2 | 92,5-93,8 | 93,8 | 91,2 | 97,0 |
| general: documentos reales no entrenados | 79,2 | 77,0-81,7 | 73,1 | 81,5 | 79,3 |

Latencia en una RTX PRO 6000 con `vllm serve` por defecto: media 1,776 s por peticion (p95 3,151 s, 116,0 tokens de salida); con 8 peticiones concurrentes, media 1,911 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,653B parametros, en fp16 requiere aproximadamente 19,3 GB de pesos, y en cuantizaciones de 8 bits o 4 bits se reduce de forma proporcional (no confirmado por el autor).
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las mediciones); por tamano, tambien son adecuadas A100 40/80 GB, H100 y L40S.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16 al limite y con cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: `vllm serve` (comando documentado por el autor). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas.
- Latencia y throughput: media 1,776 s por peticion y p95 de 3,151 s en RTX PRO 6000 con valores por defecto de vLLM; 1,911 s de media con 8 peticiones concurrentes.
- Advertencia del autor: la combinacion con vllm_0.17.0 no parseo todas las respuestas en sus pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-system-one | 9,653B | no disponible | Extraccion JSON estructurada (fine-tune) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,653B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Otros extractores JSON especializados | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los campos que requieren aritmetica de varios pasos son los menos precisos, segun el autor.
- El entrenamiento se basa en disenos sinteticos; documentos reales con formatos inusuales pueden degradar el rendimiento (precision de 66,4 en practice fold B frente a 91,8-93,2 en conjuntos sinteticos).
- El rendimiento en audio es notablemente inferior en el conjunto de practica (51,9) frente al sintetico (98,4).
- Riesgo de alucinacion en campos no presentes en el contexto; la validacion contra el esquema JSON no garantiza la veracidad del valor extraido.
- Idiomas soportados no documentados; el entrenamiento incluye documentos indios e internacionales, pero no se especifica cobertura linguistica.
- Longitud de contexto no disponible.
- Licencia Apache-2.0 permite uso comercial, pero las licencias de los datos de entrenamiento incluyen componentes CC-BY-SA-4.0, lo que puede afectar a la redistribucion del modelo derivado; conviene revisar la clausula de atribucion.
- El modelo esta disenado para no razonar; no es adecuado para tareas que requieran cadenas de razonamiento largas.
- La combinacion con vllm_0.17.0 no parseo todas las respuestas en las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaze System One Extraction Challenge: no disponible
