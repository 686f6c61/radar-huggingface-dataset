# jackhan-amd/gpt-oss-120b-Quark-FP8

## Resumen

gpt-oss-120b-Quark-FP8 es un checkpoint derivado del modelo gpt-oss-120b de OpenAI, en su variante publicada por AMD con pesos MXFP4 en los expertos y activaciones FP8 (amd/gpt-oss-120b-w-mxfp4-a-fp8). Lo publica el usuario jackhan-amd y consiste en una reconversión de ese artefacto: decodifica los pesos E2M1 de los expertos con sus escalas E8M0 y los recuantiza a FP8 E4M3 por tensor, manteniendo las escalas estáticas de activación FP8 del original y la precisión del resto de tensores. El resultado se serializa con el esquema de Quark, la herramienta de cuantización de AMD.

El modelo hereda la arquitectura de gpt-oss-120b: un transformer con mezcla de expertos (MoE), aproximadamente 117.000 millones de parámetros totales y unos 5.100 millones activos por token, con una ventana de contexto de 131.072 tokens y licencia Apache 2.0. La propuesta de esta variante es ofrecer un formato de pesos FP8 compatible con el stack ROCm/Quark para ejecución en GPUs AMD Instinct, en particular MI300X.

Es relevante con matices: se trata de un artefacto de conversión, no de un modelo entrenado ni validado. El propio autor advierte de que la compatibilidad funcional en MI300X está en pruebas y que no hay ninguna afirmación publicada de precisión o rendimiento. Por tanto, debe tratarse como un candidato experimental para evaluación interna, no como un checkpoint listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de gpt-oss-120b |
| Parametros totales | ~117.000 millones (según gpt-oss-120b; el autor no verifica el recuento) |
| Parametros activos | ~5.100 millones por token (según gpt-oss-120b) |
| Longitud de contexto | 131.072 tokens (según gpt-oss-120b; no verificado en este checkpoint) |
| Tipos de cuantizacion | FP8 E4M3 por tensor en proyecciones de expertos; activaciones FP8 estáticas; resto de tensores en su precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema de serialización Quark; tamaño de repo 119,0 GB |

## Arquitectura y entrenamiento

El checkpoint no incorpora entrenamiento propio: es una conversión de precisión del artefacto de AMD. El proceso descrito consiste en decodificar los pesos E2M1 de cada experto usando sus escalas E8M0, recuantizar cada proyección de experto a FP8 E4M3 con escala por tensor, conservar las escalas estáticas de activación FP8 del modelo fuente y mantener sin cambios la precisión de los tensores restantes. La serialización emplea el esquema de Quark, orientado al ecosistema ROCm.

La arquitectura subyacente es la de gpt-oss-120b: un transformer MoE con atención completa y ventana de 131.072 tokens, entrenado originalmente por OpenAI con un pipeline que incluye ajuste por refuerzo y modo de razonamiento explícito. La model card de esta conversión no documenta número de tokens de entrenamiento, composición del dataset ni detalles del RLHF, y no aporta innovaciones técnicas propias más allá del propio flujo de recuantización. Tampoco se recalibran las escalas de activación ni se recuperan los pesos previos a la cuantización original.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas de gpt-oss-120b, con modo de razonamiento configurable mediante etiquetas think.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, propio de la familia gpt-oss.
- Uso en flujos agénticos con llamadas encadenadas a herramientas.
- Capacidad multilingüe: no disponible en esta ficha; la model card no enumera idiomas.
- No se documentan capacidades de visión ni de audio en la información disponible.
- Las capacidades anteriores corresponden al modelo base y no han sido verificadas en esta conversión FP8; el autor indica que la compatibilidad funcional está en pruebas.

## Casos de uso

- Evaluación de cuantización FP8 en hardware AMD: desplegar el checkpoint en MI300X con el stack ROCm/Quark y comparar salidas frente al modelo base para medir la degradación introducida por la recuantización de expertos.
- Pruebas de integración con vLLM sobre ROCm: validar que el esquema de serialización Quark carga correctamente y que el rendimiento en FP8 justifica la conversión frente a MXFP4.
- Razonamiento por lotes en entornos con GPUs Instinct: procesar tareas de análisis y resumen de documentos largos aprovechando la ventana de 131.072 tokens del modelo base, siempre que las pruebas de precisión lo respalden.
- Generación de código asistida en pipelines internos: usar el modelo como generador en herramientas de revisión o completado, con validación humana, dado su soporte de tool calling heredado.
- Investigación en compresión de modelos: servir como caso de estudio de recuantización E2M1/E8M0 a E4M3 por tensor y de su impacto en la calidad de un MoE de gran tamaño.
- Prototipado de agentes con herramientas: construir flujos multi-paso en un entorno controlado para medir latencia y estabilidad del checkpoint antes de adoptar una variante validada.
- Benchmarking de infraestructura: medir throughput y uso de memoria de un MoE de ~117.000 millones de parámetros en FP8 sobre MI300X como referencia para dimensionar clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el artefacto no tiene ninguna afirmación publicada de precisión ni de rendimiento, y que la compatibilidad funcional en MI300X está en pruebas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 119,0 GB en safetensors; se necesita al menos esa cifra más memoria para el grafo de activaciones y la caché KV, por lo que un despliegue realista requiere del orden de 140-160 GB o más, según lote y longitud de contexto. Cifra estimada, no publicada por el autor.
- GPU recomendadas: AMD Instinct MI300X (192 GB HBM3), que es el objetivo declarado de la conversión; también cabría en MI325X por capacidad de memoria.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en GPUs de 48 GB; el tamaño del checkpoint excede la memoria de cualquier tarjeta consumer actual sin descarga a RAM y almacenamiento, lo que haría inviable la latencia.
- Opciones de despliegue: el formato Quark apunta al stack ROCm; vLLM y TGI con soporte ROCm son las vías naturales, pero la compatibilidad no está confirmada en la model card. llama.cpp y Ollama no soportan este esquema de serialización FP8 de forma directa.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| jackhan-amd/gpt-oss-120b-Quark-FP8 | ~117.000 M (MoE) | 131.072 (heredado) | Safetensors Quark FP8 | Apache 2.0 | Conversión experimental sin validar |
| amd/gpt-oss-120b-w-mxfp4-a-fp8 | ~117.000 M (MoE) | 131.072 | MXFP4 pesos / FP8 activaciones | Apache 2.0 | Modelo base de esta conversión, publicado por AMD |
| openai/gpt-oss-120b | ~117.000 M (MoE) | 131.072 | MXFP4 nativo | Apache 2.0 | Modelo original de referencia |
| gpt-oss-20b | ~21.000 M (MoE) | 131.072 | MXFP4 | Apache 2.0 | Alternativa de menor tamaño para GPUs más modestas |

La diferencia práctica entre las tres variantes de 120B es el formato de pesos y el ecosistema de ejecución: MXFP4 nativo para GPUs NVIDIA y hardware compatible, MXFP4/FP8 de AMD para ROCm, y esta conversión FP8 con esquema Quark. Ninguna de las cifras de rendimiento de esta tabla está validada para el checkpoint de jackhan-amd.

## Limitaciones y advertencias

- Artefacto sin validación: el autor declara que no hay afirmaciones de precisión ni de rendimiento y que la compatibilidad en MI300X está en pruebas.
- Pérdida de calidad potencial: la recuantización de expertos de E2M1 a E4M3 por tensor puede degradar la calidad frente al modelo base; no se ha medido.
- Escalas de activación sin recalibrar: se conservan las del modelo fuente, lo que puede no ser óptimo para los nuevos pesos.
- No recupera los pesos previos a la cuantización original; la conversión es acumulativa sobre un artefacto ya cuantizado.
- Recuento de parámetros sin verificar por parte del autor; no debe inferirse el tamaño real de los pesos a partir de él.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos: los del modelo base gpt-oss-120b, no reevaluados en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación desaconseja su uso en producción sin una evaluación propia exhaustiva.
- Descargas y likes a cero en el momento de la consulta: no hay evidencia de adopción ni de informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackhan-amd/gpt-oss-120b-Quark-FP8
- Modelo base en Hugging Face: https://huggingface.co/amd/gpt-oss-120b-w-mxfp4-a-fp8
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de Quark (AMD): https://github.com/amd/quark
- Documentación de ROCm: https://rocm.docs.amd.com
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
