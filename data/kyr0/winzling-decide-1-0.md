# kyr0/winzling-decide-1.0

## Resumen

Winzling-decide-1.0 es un conjunto de exportaciones ONNX cuantizadas de los adaptadores de tarea y cabezas de decisión del modelo Vela3, desarrollado por vLLM Semantic Router / KR Labs y empaquetado por el autor kyr0 para la librería defuss-decide. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de grafos ONNX para token-classification y tareas auxiliares (NER, detección de PII, extracción de spans, relaciones, evidence y decisiones multimodales) que se ejecutan con ONNX Runtime en Node.js, Bun y el navegador, sin Python ni servidor de inferencia.

El paquete cubre cinco tareas de texto y varias tareas de visión, cada una distribuida como un bundle independiente con grafos, tokenizer, manifiesto y ficheros de licencia. La propuesta de valor es el tamaño: las cinco tareas de texto en q4 ocupan 609 MB (una columna dorsal compartida de 209 MB más entre 68 y 98 MB por tarea), frente a 8.070 MB en FP32 y 3.342 MB de los pesos originales.

Es relevante ahora porque demuestra un flujo de exportación ONNX validado (el manifiesto solo marca `validated: true` cuando ONNX Runtime reproduce las salidas del modelo original sobre entradas grabadas) y porque permite ejecutar tareas de clasificación de tokens y detección de PII íntegramente en el cliente, en WebGPU o WASM, con cuantización q4/q8 y diferencias de salida documentadas frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de tarea y cabezas de decisión sobre el modelo base Vela3, exportados a grafos ONNX |
| Parametros totales | no disponible (no se publica el recuento de parámetros; se documenta el tamaño de los bundles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, q8 y q4 (no todos los bundles tienen las tres variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | other, con nombre `vela3-upstream` (enlace a la sección de licencias del repo) |
| Formato de pesos | ONNX (grafos ONNX Runtime), con tokenizer y manifiesto por bundle |
| Modelo base | vllm-sr/vela3-fast y vllm-sr/vela3-fast-vision |
| Tareas incluidas | ner, relation, span, span_set, evidence, vision-box, vision-span, vision-ocr, decision/fast, decision/vision |
| Tamano del repo | 24,8 GB |
| Runtime | ONNX Runtime en Node.js, Bun y navegador (WebGPU, WASM o CPU) |

## Arquitectura y entrenamiento

El modelo subyacente es Vela3 (vllm-sr/vela3-fast y su variante vision), del que este repositorio no publica detalles de arquitectura interna, número de tokens de entrenamiento ni proceso de alineación (RLHF/DPO). Lo que sí documenta el autor es la capa de exportación: cada tarea se convierte en un grafo ONNX independiente que incluye la columna dorsal compartida y el adaptador específico de la tarea, más una cabeza de decisión en el caso de `decision/fast` y `decision/vision`.

La innovación técnica destacable es el proceso de validación de la exportación. El exportador escribe `validated: true` en el manifiesto únicamente después de que ONNX Runtime reproduzca las salidas del modelo PyTorch original sobre un conjunto de entradas de referencia (entre 2 y 5 por bundle). Las diferencias máximas documentadas son inferiores a 0,00001 en 8 de las 10 exportaciones FP32, con un máximo global de 0,0003 en `vision-ocr`. La cuantización q8 y q4 solo se publica si mantiene las mismas respuestas decodificadas y un cambio de puntuación de como mucho 0,02; las excepciones (`ner`, `vision-box` y `decision/fast` en q4) se validaron por precisión sobre conjuntos etiquetados en lugar de por coincidencia exacta.

## Capacidades

- Clasificación de tokens y reconocimiento de entidades nombradas (NER) en inglés.
- Detección de PII (información personal identificable) sobre texto.
- Extracción de spans, conjuntos de spans, relaciones entre entidades y evidencias (`evidence`).
- Tareas de visión: detección de cajas (`vision-box`), spans visuales (`vision-span`) y OCR (`vision-ocr`).
- Cabezas de decisión (`decision/fast`, `decision/vision`) que eligen entre opciones con una probabilidad asociada.
- Ejecución sin Python ni servidor de inferencia: ONNX Runtime en Node.js, Bun y navegador.
- Aceleración por WebGPU cuando el dispositivo la ofrece, con retroceso a CPU o WASM.
- Soporte multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Detección de PII en el cliente: el bundle `ner` en q4 (307 MB, 98 MB de adaptador más 209 MB de columna dorsal compartida) permite etiquetar entidades personales en formularios y textos dentro del navegador, sin enviar datos a un servidor.
- Redacción y anonimización en pipelines de datos: el bundle `span` en q4 (277 MB) extrae los fragmentos sensibles antes de persistir registros, con la ventaja de que la columna dorsal de 209 MB se comparte entre las cinco tareas de texto.
- Extracción de relaciones para grafos de conocimiento: el bundle `relation` en q4 (307 MB) identifica pares de entidades y su vínculo, adecuado para procesar documentos estructurados por lotes en Node.js.
- Procesamiento de documentos escaneados: `vision-ocr` en q4 (167 MB) y `vision-span` en q4 (167 MB) permiten localizar y leer texto en imágenes desde el navegador con WebGPU, sin subir el documento.
- Moderación y enrutado de consultas: la cabeza `decision/fast` en q4 (224 MB) elige entre opciones con una probabilidad, útil para clasificar intenciones o decidir la ruta de una petición en un router semántico.
- Enrutado multimodal: `decision/vision` en q4 (149 MB) decide sobre entradas de imagen, con un tamaño 6,5 veces menor que los pesos originales (971 MB).
- Asistentes y extensiones de navegador: al ejecutarse en Bun y en Chromium/WebKit con WASM o WebGPU, los bundles encajan en herramientas que deben funcionar sin backend y con requisitos estrictos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor documenta métricas de fidelidad de la exportación y de tamaño, no de calidad de la tarea frente a otros modelos.

| Medicion | FP32 | q8 | q4 |
|---|---:|---:|---:|
| `vision-span`: diferencia máxima / cambio de puntuación | 0,000009 | misma respuesta, 0,0002 | misma respuesta, 0,000003 |
| `vision-ocr`: diferencia máxima / cambio de puntuación | 0,0003 | misma respuesta, 0,00001 | misma respuesta, 0,0004 |
| `span_set`: diferencia máxima / cambio de puntuación | 0,000009 | misma respuesta, 0,0007 | misma respuesta, 0,003 |
| `span`: diferencia máxima / cambio de puntuación | 0,000006 | misma respuesta, 0,004 | misma respuesta, 0,015 |
| `relation`: diferencia máxima / cambio de puntuación | 0,000005 | misma respuesta, 0,005 | misma respuesta, 0,011 |
| `evidence`: diferencia máxima / cambio de puntuación | 0,000003 | misma respuesta, 0,006 | misma respuesta, 0,010 |
| `vision-box`: diferencia máxima / cambio de puntuación | 0,00003 | misma respuesta, 0,00003 | 1 de 1 cambiada, validada por precisión |
| `ner`: diferencia máxima / cambio de puntuación | 0,000005 | misma respuesta, 0,003 | 1 de 2 cambiadas, validada por precisión |
| `decision/vision`: diferencia máxima / cambio de puntuación | 0,000008 | no publicado | misma respuesta, 0,013 |
| `decision/fast`: diferencia máxima / cambio de puntuación | 0,000001 | no publicado | 1 de 5 cambiadas, 0,124 |

Tamaños de descarga por bundle (q4, el más pequeño publicado):

| Bundle | Pesos originales | FP32 | q8 | q4 |
|---|---:|---:|---:|---:|
| `decision/vision` | 971 MB | 1.009 MB | no disponible | 149 MB |
| `evidence` | 1.781 MB | 1.566 MB | 543 MB | 277 MB (68 + 209 compartidos) |
| `span` | 1.781 MB | 1.566 MB | 543 MB | 277 MB (68 + 209 compartidos) |
| `span_set` | 1.781 MB | 1.566 MB | 543 MB | 277 MB (68 + 209 compartidos) |
| `vision-box` | 1.059 MB | 1.016 MB | 747 MB | 166 MB |
| `vision-span` | 1.059 MB | 1.016 MB | 374 MB | 167 MB (46 + 121 compartidos) |
| `relation` | 1.901 MB | 1.686 MB | 573 MB | 307 MB (98 + 209 compartidos) |
| `ner` | 1.901 MB | 1.686 MB | 573 MB | 307 MB (98 + 209 compartidos) |
| `vision-ocr` | 1.005 MB | 1.016 MB | 374 MB | 167 MB (46 + 121 compartidos) |
| Cinco tareas de texto | 3.342 MB | 8.070 MB | 2.775 MB | 609 MB |
| `decision/fast` | 1.451 MB | 1.455 MB | no disponible | 224 MB (15 + 209 compartidos) |

## Requisitos de hardware

- VRAM estimada: proporcional al bundle cargado. En q4, desde 149 MB (`decision/vision`) hasta 307 MB (`ner`, `relation`); las cinco tareas de texto juntas suman 609 MB gracias a la columna dorsal compartida de 209 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor valida la ejecución en WebGPU, WASM y CPU. Cualquier GPU con soporte WebGPU en el navegador puede acelerar la inferencia.
- GPU de consumo: sí, los bundles q4 caben holgadamente en GPUs de consumo e incluso en entornos integrados, dado el rango de 149 a 307 MB por tarea.
- Opciones de despliegue: ONNX Runtime en Node.js, Bun y navegadores Chromium y WebKit; WebGPU como backend preferente con retroceso a CPU o WASM. No requiere Python ni servidor de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de alternativas comparables en la información proporcionada. La comparación más directa que documenta el autor es contra el propio modelo original en PyTorch: los bundles q4 reducen el tamaño entre 5,1 y 6,5 veces (609 MB frente a 3.342 MB en las cinco tareas de texto; 149 MB frente a 971 MB en `decision/vision`) manteniendo las mismas respuestas en la mayoría de bundles y diferencias de puntuación de como máximo 0,015 en los casos de texto.

| Criterio | Winzling-decide-1.0 (q4) | Modelo Vela3 original (FP32) |
|---|---|---|
| Formato | ONNX Runtime | Pesos PyTorch/safetensors |
| Tamaño, cinco tareas de texto | 609 MB | 3.342 MB |
| Tamaño, `decision/vision` | 149 MB | 971 MB |
| Runtime | Node.js, Bun, navegador (WebGPU/WASM/CPU) | Requiere Python y servidor de inferencia |
| Fidelidad de salida | Misma respuesta salvo excepciones documentadas | Referencia |
| Licencia | vela3-upstream | vela3-upstream |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- Es un paquete de exportación ONNX, no un modelo generativo: no produce texto libre, solo etiquetas, spans, cajas, relaciones y decisiones.
- Las entradas de referencia (2 a 5 por bundle) demuestran que la exportación reproduce el modelo original, no la precisión del modelo sobre datos propios; el autor lo advierte explícitamente.
- Los bundles q4 de `ner`, `vision-box` y `decision/fast` cambian alguna respuesta respecto al original y se validaron por precisión sobre conjuntos etiquetados, no por coincidencia exacta; `decision/fast` presenta un cambio de puntuación de hasta 0,124.
- Riesgo de sesgos y alucinación: no documentado en la información disponible; al ser un clasificador, el riesgo se traslada a falsos positivos y negativos en la detección de entidades y PII.
- La licencia es `other` con nombre `vela3-upstream`; las condiciones para uso comercial no están detalladas en la información disponible y deben consultarse en la sección de licencias del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La fecha de creación indicada (2026-11-09) es posterior a la de esta ficha; conviene verificar la vigencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyr0/winzling-decide-1.0
- Licencia (sección del repo): https://huggingface.co/kyr0/winzling-decide-1.0#licenses
- Librería defuss-decide: https://github.com/kyr0/defuss-decide
- Modelo base: https://huggingface.co/vllm-sr/vela3-fast
- Modelo base con visión: https://huggingface.co/vllm-sr/vela3-fast-vision
