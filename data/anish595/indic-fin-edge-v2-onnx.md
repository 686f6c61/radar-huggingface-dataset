# anish595/indic-fin-edge-v2-onnx

## Resumen

anish595/indic-fin-edge-v2-onnx es un encoder ONNX cuantizado en INT8, de 32,27 MB, entrenado para extracción de entidades financieras (NER con etiquetado BIO) y clasificación de doble cabeza sobre notificaciones financieras y registros de voz en inglés de India y Hinglish romanizado. El modelo deriva de `microsoft/MiniLM-L12-H384-uncased`, una arquitectura transformer encoder de 12 capas y 384 dimensiones ocultas, y está optimizado para ejecución en CPU y dispositivos móviles dentro del proyecto ExpenseFlow.

El modelo se publica el 16 de diciembre de 2026 con el objetivo declarado de resolver el procesamiento local de notificaciones bancarias y registros de voz en el borde: detección de spam, clasificación de notificaciones, extracción exacta de importes y reconocimiento de comercios. Es relevante ahora porque demuestra que una tarea financiera multilingüe con dos cabezas de salida puede comprimirse por debajo de los 45 MB y mantener latencias de CPU de 50,97 ms (P50) y 56,30 ms (P95).

No hay información disponible sobre el pipeline de Hugging Face, la licencia ni el historial de entrenamiento. Los únicos datos disponibles son los de la model card y los metadatos del repositorio, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MiniLM-L12 (`microsoft/MiniLM-L12-H384-uncased`), con dos cabezas de salida (clasificación y NER BIO) |
| Parametros totales | No disponible (la model card indica 32,27 MB para el ONNX INT8; los parametros del backbone no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`QUInt8`, opset 17) |
| Idiomas soportados | `en`, `hi` (inglés de India y Hinglish romanizado) |
| Licencia | No disponible |
| Formato de pesos | ONNX (INT8, opset 17); el repositorio pesa 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/MiniLM-L12-H384-uncased`, un encoder de 12 capas y 384 dimensiones ocultas que combina destilación con compresión de dimensiones. Sobre este backbone se añaden dos cabezas: una para clasificación de notificaciones y spam, y otra para NER con etiquetado BIO orientada a importes y comercios. La exportación se realiza a ONNX con opset 17 y cuantización INT8 de tipo `QUInt8`, lo que reduce el artefacto a 32,27 MB y permite inferencia en CPU con latencias P50 de 50,97 ms y P95 de 56,30 ms.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas adicionales como decodificación especulativa o atención lineal. En la model card se menciona una evaluación fuera de dominio sobre `eval_hard.jsonl` con n=1.000 ejemplos, pero no se describen los datos de entrenamiento ni el proceso de anotación.

## Capacidades

- Clasificación de notificaciones financieras y detección de spam (el resultado reportado es un FPR de 0,0000).
- NER con etiquetado BIO sobre texto financiero: extracción de importes y comercios.
- Extracción exacta de importes con un 0,9673 de coincidencia exacta en la evaluación fuera de dominio.
- Procesamiento de notificaciones y de registros de voz (Voice Macro-F1 de 0,9169).
- Soporte de inglés de India y Hinglish romanizado.
- Ejecución en el borde: modelo ONNX INT8 por debajo de 45 MB, apto para CPU y dispositivos móviles.
- No se ha documentado soporte de tool calling, function calling, agentes, modo thinking, visión ni audio nativo.

## Casos de uso

- Filtrado de spam financiero en el dispositivo: clasificar notificaciones bancarias y de pago como legítimas o spam con un FPR reportado de 0,0000, ejecutando el modelo en CPU sin enviar datos a la nube.
- Extracción de importes en notificaciones: identificar la cantidad exacta de una transacción (coincidencia exacta de 0,9673 en la evaluación fuera de dominio) para alimentar hojas de gastos o asistentes de presupuesto.
- Detección de comercios en extractos y avisos: aplicar NER BIO para extraer nombres de comercios (F1 de 0,8170) y asociarlos a categorías de gasto.
- Procesamiento de registros de voz para gastos: transcribir o analizar notas de voz financieras con una Macro-F1 de 0,9169, útil en aplicaciones de contabilidad personal en el borde.
- Aplicaciones móviles de finanzas personales en India: cubrir inglés de India y Hinglish romanizado con un modelo de 32,27 MB que cabe en un binario de aplicación y funciona sin conexión.
- Enrutado previo en pipelines documentales: usar las dos cabezas para decidir si una notificación debe procesarse o descartarse y, si procede, enviar solo las entidades relevantes a un modelo mayor, reduciendo coste y latencia.
- Auditoría local de alertas bancarias: ejecutar inferencia en CPU con latencias P50 de aproximadamente 51 ms para revisar alertas en lote o en tiempo casi real sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluación fuera de dominio reportada en la model card sobre `eval_hard.jsonl` (n=1.000):

| Metrica | Resultado |
|---|---|
| Notification Macro-F1 | 0,8898 |
| Spam FPR | 0,0000 |
| Voice Macro-F1 | 0,9169 |
| Amount Exact Match | 0,9673 |
| Merchant Entity F1 | 0,8170 |
| CPU Latency P50 | 50,97 ms |
| CPU Latency P95 | 56,30 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El artefacto ONNX INT8 ocupa 32,27 MB, por lo que cabe con holgura en CPU y en GPU de consumo; no se especifica VRAM porque el modelo está preparado para ejecución en CPU.
- Latencia reportada en CPU: P50 de 50,97 ms y P95 de 56,30 ms.
- No se indican GPU recomendadas ni throughput en GPU.
- Despliegue: el formato es ONNX (opset 17, `QUInt8`), por lo que se puede ejecutar con ONNX Runtime. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- El tamaño del repositorio es de 0,1 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El backbone de referencia es `microsoft/MiniLM-L12-H384-uncased`; no se han publicado comparativas con otros modelos de NER financiero o de clasificación en el borde.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anish595/indic-fin-edge-v2-onnx | No disponible (ONNX INT8 de 32,27 MB) | No disponible | Macro-F1 0,8898 en notificaciones; F1 0,8170 en comercios | No disponible | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento.
- El modelo está especializado en notificaciones financieras y registros de voz en inglés de India y Hinglish romanizado; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en la extracción de entidades: el F1 de comercios es de 0,8170, lo que implica errores en aproximadamente una de cada cinco entidades en la evaluación fuera de dominio.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- La longitud de contexto no está documentada, lo que limita el diseño de entradas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones complejas.

## Enlaces

- Hugging Face: https://huggingface.co/anish595/indic-fin-edge-v2-onnx
- Backbone de referencia: `microsoft/MiniLM-L12-H384-uncased` (no se proporciona URL en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
