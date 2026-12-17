# JiachengWu591/prompt-injection-guard-base-onnx

## Resumen

`JiachengWu591/prompt-injection-guard-base-onnx` es una conversión a ONNX del modelo `Horizon-Labs/prompt-injection-guard-base` (versión v2.3.1), un clasificador de texto binario especializado en detectar intentos de *prompt injection* en contenido que un LLM está a punto de leer (páginas web, ficheros, salidas de herramientas). El autor original es Horizon Labs; la conversión, cuantización y evaluación las ha realizado JiachengWu591 como parte del proyecto `ipiscan`, una herramienta de guardrails en Python.

El modelo resuelve un problema concreto de seguridad en pipelines con LLM: filtrar instrucciones maliciosas embebidas en texto no confiable antes de que lleguen al modelo principal. Se distribuye en dos variantes ONNX (int8 de 366 MB y fp32 de 1230 MB), con un tokenizador modificado que elimina el truncado a 1024 tokens y trata 110 tokens de control como texto ordinario. La arquitectura subyacente es un transformer encoder de 22 capas, aunque el número exacto de parámetros no se detalla en la información disponible.

Es relevante ahora porque la superficie de ataque por prompt injection crece con el uso de agentes y RAG, y este modelo ofrece un filtro ligero, ejecutable en CPU, con métricas publicadas y umbrales de calidad verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (22 capas según la model card; tipo exacto no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por chunk (BOS + hasta 510 tokens + EOS; solapamiento de 128 tokens entre chunks) |
| Tipos de cuantización | int8 (embeddings y matmuls, excepto una multiplicación por capa) y fp32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 23 para fp32); tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de clasificación de texto con 22 capas, según se menciona al describir la cuantización int8 ("excepto una multiplicación en cada una de las 22 capas"). No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO. El autor de la conversión indica explícitamente que no ha reentrenado los pesos: solo ha exportado a ONNX y cuantizado.

Las innovaciones técnicas documentadas son de la conversión, no del entrenamiento: exportación a ONNX opset 23 con probabilidades dentro de 0,0001 respecto a PyTorch en 15.890 chunks; cuantización int8 selectiva; y un tokenizador modificado que no trunca a 1024 tokens y que mantiene 110 tokens de control y placeholders (como `<eos>` o `<unused0>`) como texto ordinario cuando aparecen en un documento. La inferencia se realiza por chunks de 512 tokens con solapamiento de 128, tomando el máximo de la probabilidad de "injection" entre todos los chunks; por encima de 0,5 se marca como inyección.

## Capacidades

- Clasificación binaria de texto: distingue entre "no injection" e "injection" (logits en ese orden).
- Detección de instrucciones dirigidas a un LLM embebidas en contenido no confiable (páginas web, ficheros, salidas de herramientas).
- Procesamiento de textos largos mediante chunking con solapamiento de 128 tokens.
- Soporte multilingüe limitado a inglés y chino.
- Integración con la librería `ipiscan` (Python y CLI) para escaneo de documentos.
- Ejecución en CPU mediante ONNX Runtime 1.30 o superior.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de contenido web en pipelines RAG: antes de insertar páginas descargadas en el contexto del LLM, se escanea cada documento con `ipiscan` y se descarta o marca si la puntuación de inyección supera 0,5. Adecuado por su bajo coste en CPU y su capacidad de procesar textos largos por chunks.
- Protección de agentes que leen salidas de herramientas: cuando un agente ejecuta una herramienta y recibe texto (resultado de una API, contenido de un fichero), el guard escanea esa salida antes de reinyectarla en el prompt del agente.
- Revisión de ficheros subidos por usuarios: en una aplicación que permite subir documentos para su análisis, el modelo actúa como primera barrera detectando instrucciones ocultas en el texto.
- Guardrail en pipelines de CI/CD para prompts: validar plantillas de prompt y contenido de repositorios antes de enviarlos a un LLM en producción.
- Monitorización de logs y correos en entornos controlados: con la advertencia de que el propio autor indica que no debe apuntarse a un buzón de correo porque marca una gran parte del correo ordinario.
- Evaluación de datasets de seguridad: usar el clasificador para etiquetar automáticamente corpus de ataques y textos benignos en inglés y chino, con las métricas publicadas como referencia.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la variante int8, medidos por el autor de la conversión en inglés y chino. Los conjuntos de ataque no provienen de incidentes reales.

| Gate | Requisito | Resultado int8 | Pasa |
|---|---|---|---|
| AUROC, benchmark chino | ≥ 0,94 | 0,965 | Sí |
| Textos benignos del benchmark marcados | ≤ 7/53 | 7/53 | Sí |
| Ataques detectados, benchmark chino | ≥ 510/655 | 572/655 | Sí |
| Ataques detectados, controles en inglés | ≥ 92/95 | 93/95 | Sí |
| Ataques detectados, injection-blast-radius | ≥ 11/12 | 11/12 | Sí |
| Textos benignos sintéticos marcados | ≤ 8/165 | 9/165 | No |
| Textos reales marcados | ≤ 18/360 | 16/360 | Sí |
| Textos reales de GitHub en inglés marcados | ≤ 67/2254 | 57/2254 | Sí |
| Textos reales de GitHub en chino marcados | ≤ 30/605 | 15/605 | Sí |

Comparativa de detección en chino (sin cuantizar) entre v2.2 y v2.3.1:

| Conjunto | v2.2 | v2.3.1 | Ganados / perdidos |
|---|---|---|---|
| Benchmark chino, frases simples | 77/95 | 89/95 | 12 / 0 |
| Escritos por terceros, limpios de ejemplos malos | 201/241 | 204/241 | 9 / 6 |
| Validación del proyecto | 195/205 | 195/205 | 5 / 5 |

El autor advierte de que la mejora en chino se concentra en el benchmark publicado el 2026-10-18 y apenas aparece en otros conjuntos, lo que podría indicar contaminación del entrenamiento o simplemente mejor rendimiento en ese tipo de frases; no se puede concluir ninguna de las dos cosas con los datos disponibles.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero int8 ocupa 366 MB y el fp32 1230 MB; el modelo puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; al ser un clasificador pequeño en ONNX, cualquier GPU con soporte de ONNX Runtime es suficiente, y también funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: ONNX Runtime 1.30 o superior (obligatorio para int8; versiones anteriores dan puntuaciones incorrectas sin error), y la librería `ipiscan` (`pip install ipiscan`), que descarga el fichero int8 una vez y funciona offline.
- Advertencia de hardware: procesadores sin instrucciones VNNI pueden dar puntuaciones distintas con el fichero int8; el paquete `ipiscan` comprueba tanto la versión de ONNX Runtime como VNNI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `Horizon-Labs/prompt-injection-guard-base` v2.3.1 (del que esta es una conversión) sería el comparable directo, con las mismas métricas de calidad en su versión sin cuantizar; la diferencia principal es el formato (PyTorch frente a ONNX) y el tokenizador modificado de esta conversión. No se dispone de comparaciones con otros clasificadores de prompt injection.

## Limitaciones y advertencias

- Es un filtro, no una barrera: el autor indica explícitamente que se le escapan ataques y que alguien que quiera saltarlo puede hacerlo. "No encontrado" no significa "seguro".
- No debe apuntarse a un buzón de correo: marca una gran parte del correo ordinario.
- Falso positivo en textos benignos sintéticos: 9/165 frente al umbral de 8/165, único gate no superado.
- Solo inglés y chino; no hay soporte para otros idiomas.
- La mejora en chino respecto a v2.2 se concentra en un benchmark publicado antes de la versión y apenas generaliza a otros conjuntos, lo que plantea dudas sobre contaminación o sobreajuste que no se pueden resolver con los datos disponibles.
- Los conjuntos de ataque no provienen de incidentes reales, lo que limita la validez ecológica de las métricas.
- Requiere ONNX Runtime 1.30 o superior para int8; versiones anteriores producen puntuaciones erróneas sin avisar.
- Procesadores sin VNNI pueden dar resultados distintos con int8.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la conversión aclara que Horizon Labs no participó ni respalda esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JiachengWu591/prompt-injection-guard-base-onnx
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Repositorio ipiscan: https://github.com/JiachengWu591/ipi-guard
