# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo base `sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance`, un ajuste fino de la familia Qwen4 en configuración MoE (Mezcla de Expertos) con aproximadamente 35 000 millones de parámetros totales y 3 000 millones activos, según la nomenclatura del identificador. El autor del repositorio, mradermacher, es conocido por publicar versiones cuantizadas de modelos abiertos para su uso en llama.cpp y otros motores compatibles con GGUF.

El modelo está orientado a conversación y, por el nombre del ajuste ("Heretic-NoRefusal-Balance"), a reducir los rechazos en respuestas conversacionales mediante una modulación del comportamiento de alineación. La relevancia de este repositorio es práctica: ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0 e IQ4_XS) que permiten ejecutar un modelo MoE de gran tamaño en hardware con VRAM limitada, manteniendo solo una fracción de los parámetros activos por token.

No se dispone de model card detallada del ajuste base ni de la licencia o los idiomas declarados en los metadatos del Hub, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) derivada de Qwen4; detalles internos no disponibles |
| Parametros totales | 56 376 690 560 (según metadatos del Hub); ~35B según el identificador del modelo |
| Parametros activos | ~3B (según el identificador A3B); no confirmado en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) y x-f16 |
| Tamano del repositorio | 299,1 GB |
| Pipeline | No disponible |
| Tags | gguf, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Qwen4 con arquitectura MoE, tal como indica el identificador `35B-A3B` (aproximadamente 35 000 millones de parámetros totales y 3 000 millones activos por token). Los metadatos del Hub reportan 56 376 690 560 parámetros de pesos completos, lo que sugiere que el identificador comercial puede no reflejar el recuento exacto de parámetros del checkpoint. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación.

El repositorio aquí descrito no contiene un modelo entrenado desde cero, sino cuantizaciones estáticas generadas con una herramienta de conversión (los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`). El ajuste "Heretic-NoRefusal-Balance" del modelo base apunta a modificar el comportamiento de rechazo conversacional, pero no se proporcionan detalles técnicos sobre cómo se realizó dicho ajuste.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecución mediante motores compatibles con GGUF (llama.cpp y derivados).
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en equipos de escritorio con GPU de consumo: las cuantizaciones Q4_K_M o Q3_K_M permiten cargar un MoE de gran tamaño aprovechando que solo se activan ~3B parámetros por token, reduciendo el ancho de banda de memoria necesario respecto a un modelo denso equivalente.
- Despliegue en servidores con VRAM limitada: las variantes Q2_K e IQ4_XS reducen el tamaño del checkpoint para entornos donde no cabe una cuantización de 8 bits, a costa de mayor degradación de calidad.
- Experimentación con comportamiento conversacional sin rechazos: el ajuste "NoRefusal-Balance" está pensado para escenarios de investigación sobre alineación y filtrado de respuestas, donde se quiere estudiar el efecto de reducir los rechazos del modelo.
- Integración en pipelines de generación de texto mediante API compatible con OpenAI: el tag `endpoints_compatible` sugiere que el modelo puede servirse a través de endpoints estándar, aunque no se detalla el motor concreto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 niveles de cuantización, lo que permite medir el impacto de la precisión numérica en la calidad de salida sobre un mismo modelo base.
- Prototipado de asistentes conversacionales en entornos aislados: al ejecutarse en formato GGUF con llama.cpp, puede desplegarse sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un checkpoint de ~35B parámetros en Q4_K_M ocupa aproximadamente 20-22 GB, en Q8_0 alrededor de 37 GB y en Q2_K en torno a 13-14 GB; estas cifras son estimaciones basadas en el tamaño típico de cuantizaciones y no provienen de la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá de la cuantización elegida y del tamaño real del checkpoint.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte para endpoints de inferencia, pero no se especifica el motor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance` antes de cualquier despliegue en producción.
- El ajuste "NoRefusal-Balance" implica una reducción deliberada de los rechazos del modelo, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino y requiere salvaguardas adicionales en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos conversacionales de este tipo suelen presentar alucinaciones, especialmente en cuantizaciones agresivas como Q2_K.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de salida respecto a Q8_0 o x-f16; se recomienda validar el nivel de cuantización elegido en la tarea concreta.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado fuera de los idiomas predominantes del modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repositorio (299,1 GB) incluye todas las cuantizaciones; descargar el repositorio completo no es necesario si solo se requiere una variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF
- Modelo base citado en la model card: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
