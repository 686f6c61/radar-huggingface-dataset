# Decrescent398/qwen3.5-9b-system-one-v2

## Resumen

qwen3.5-9b-system-one-v2 es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Decrescent398, orientado a la extraccion estructurada de informacion. El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un unico objeto JSON compacto, sin razonamiento intermedio: el modo de pensamiento esta desactivado por defecto en la plantilla de chat. Esta pensado para la Interfaze System One Extraction Challenge, una tarea de extraccion de datos de documentos empresariales.

El modelo conserva la arquitectura completa del base (transformer multimodal con torre de vision y modulo MTP), con 9.653 millones de parametros en disco: 8.954B en el modelo de lenguaje, 0.456B en la parte de vision y 0.243B en el modulo de prediccion multi-token. El ajuste se realizo con LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, fusionado posteriormente en los pesos originales, por lo que la arquitectura, los nombres de tensores y los ficheros son identicos a los del base.

Su relevancia actual reside en el enfoque: en lugar de un modelo generalista con modo de razonamiento, ofrece una salida JSON determinista y de baja latencia (media de 1,99 s por peticion en una RTX PRO 6000 con vLLM), lo que lo hace adecuado para pipelines de extraccion documental en produccion donde el coste por token y la previsibilidad del formato importan mas que el razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision + modulo MTP), con capas Gated-DeltaNet; ajuste LoRA r64 fusionado |
| Parametros totales | 9.653.104.368 (8.954B lenguaje, 0.456B vision, 0.243B MTP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que incorpora una torre de vision (0.456B) y un modulo de prediccion multi-token (MTP, 0.243B), ademas de capas Gated-DeltaNet en el modelo de lenguaje. El ajuste fino se aplico como LoRA de rango 64 sobre las proyecciones de atencion, Gated-DeltaNet y MLP, y se fusiono en los pesos originales, de modo que el resultado mantiene exactamente la misma arquitectura y estructura de ficheros que el modelo base.

El entrenamiento se realizo con el build sobc-8 del 12 de diciembre de 2026 y se evaluo y exporto con el mismo build. Los datos combinan documentos empresariales generados (hilos de correo, facturas, extractos bancarios y de tarjeta, llamadas, reuniones) con la respuesta calculada por codigo y verificada contra el texto, junto con conjuntos publicos de extraccion tipada (typed_extraction, tatqa, finqa, drop, cord, taskmaster2, sgd, hermes_json) y datasets de OCR y transcripciones de centros de llamadas de Kaggle. Se usaron transcripciones de reuniones AMI/ICSI (QMSum) como fondo para inyectar hechos, y la mitad del conjunto de practica del desafio (fold A). No se utilizaron datos del conjunto de evaluacion SOB. La innovacion principal es el entrenamiento especifico para salida JSON compacta sin modo de razonamiento, con la etiqueta de pensamiento desactivada por defecto en la plantilla de chat.

## Capacidades

- Extraccion estructurada: dado un contexto, una pregunta y un esquema JSON, devuelve un objeto JSON valido y compacto.
- Procesamiento de texto: extraccion de campos desde correos, facturas, extractos bancarios, transcripciones de llamadas y reuniones.
- Procesamiento de imagenes: extraccion desde documentos escaneados o fotografias (hereda la torre de vision del base).
- Procesamiento de audio: extraccion desde transcripciones de llamadas y reuniones (segun los resultados reportados por el autor).
- Salida compatible con `response_format` de vLLM, tanto `json_object` como `json_schema`.
- Modo sin razonamiento por defecto: la etiqueta de pensamiento esta desactivada en la plantilla de chat; si el servidor usa `--reasoning-parser qwen3`, hay que enviar `chat_template_kwargs: {"enable_thinking": false}`.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Extraccion de campos de facturas: el modelo recibe el texto o la imagen de una factura y un esquema JSON con los campos (numero, fecha, importe, proveedor) y devuelve el objeto relleno, lo que permite automatizar la contabilizacion sin post-procesado.
- Procesamiento de extractos bancarios y de tarjeta: con un esquema de movimientos, extrae transacciones y saldos de documentos financieros, aprovechando el entrenamiento sobre datos de este dominio.
- Analisis de hilos de correo: dado un hilo y una pregunta (por ejemplo, el importe acordado o la fecha de entrega), devuelve la respuesta estructurada en JSON para integrarla en un CRM.
- Transcripcion de llamadas a datos estructurados: a partir de la transcripcion de un centro de llamadas, extrae motivos de contacto, datos del cliente y resultado de la gestion en un objeto JSON.
- Procesamiento de actas de reunion: sobre transcripciones de reuniones, extrae acuerdos, responsables y fechas en un esquema predefinido.
- Pipelines de ingesta documental con vLLM: al tener una latencia media de 1,99 s por peticion y soportar concurrencia (1,98 s de media con 8 peticiones concurrentes), encaja en servicios de extraccion de alto volumen con salida JSON garantizada.
- Enriquecimiento de datos en lotes: al devolver siempre un unico objeto JSON y detenerse, simplifica el parseo y reduce los errores de formato en trabajos por lotes.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados con el script `evaluate.py` de SOB sobre conjuntos retenidos:

| Conjunto | Precision de valor | IC 95% | Texto | Imagen | Audio |
|---|---|---|---|---|---|
| practice fold B (nunca entrenado) | 75,6 | 70,4-80,3 | 91,4 | 73,9 | 65,9 |
| sintetico en distribucion | 92,0 | 91,3-92,7 | 92,8 | 89,2 | 97,6 |
| sintetico con tipos y plantillas no vistos | 93,3 | 92,5-93,9 | 94,0 | 91,2 | 97,3 |
| general: documentos reales nunca entrenados | 81,1 | 79,1-83,4 | 73,4 | 84,5 | 80,4 |

Latencia medida en una RTX PRO 6000 con `vllm serve` por defecto: media de 1,991 s por peticion (p95 de 3,363 s, 131,0 tokens de salida); con 8 peticiones concurrentes, media de 1,982 s.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 19,3 GB en safetensors; en precision completa requiere aproximadamente 20 GB o mas de VRAM, y con cuantizacion a 8 bits o 4 bits (no publicada por el autor) se reduciria de forma proporcional.
- GPU recomendadas: RTX PRO 6000 (medicion reportada por el autor); por tamano, tambien cabria en A100 40 GB, H100 y L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en precision completa, aunque con margen ajustado; en cuantizaciones menores cabria en GPUs de 16 GB.
- Opciones de despliegue: vLLM (`vllm serve Decrescent398/qwen3.5-9b-system-one-v2`), con soporte de `response_format` y del parser de razonamiento `qwen3`. No se documentan otros motores.
- Latencia y throughput: media de 1,991 s por peticion y 131 tokens de salida en RTX PRO 6000; con 8 peticiones concurrentes la media se mantiene en 1,982 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se posiciona frente a alternativas de extraccion estructurada del mismo orden de tamano (por ejemplo, variantes ajustadas de Qwen o Llama para salida JSON), pero no se aportan cifras de estos modelos.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| qwen3.5-9b-system-one-v2 | 9,65B | no disponible | apache-2.0 | si (ver seccion de benchmarks) |
| Alternativas de extraccion JSON del mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los campos que requieren aritmetica de varios pasos son los menos precisos, segun el propio autor.
- El modelo se entreno con plantillas sinteticas; documentos reales con formatos inusuales pueden degradar la precision (precision de valor del 81,1 % en documentos reales no vistos).
- La precision en audio es la mas baja en el conjunto de practica (65,9 %), lo que limita su uso en transcripciones ruidosas.
- No se documentan los idiomas soportados; el entrenamiento incluye documentos indios e internacionales, pero no se especifica cobertura linguistica.
- No se documenta la longitud de contexto, lo que impide garantizar el procesamiento de documentos largos.
- Riesgo de alucinacion en campos no presentes en el texto; el autor no reporta tasas especificas.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias CC-BY-SA-4.0 y CC-BY-4.0, cuyas condiciones pueden afectar a la redistribucion del modelo derivado.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
