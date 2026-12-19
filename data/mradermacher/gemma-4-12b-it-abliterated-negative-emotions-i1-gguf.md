# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF` es una recopilación de cuantizaciones GGUF (método i1, con fichero imatrix) del modelo `andreafanfani/gemma-4-12B-it-abliterated-negative-emotions`, un derivado de Gemma 4 12B instruct al que se ha aplicado un proceso de "abliteración" (eliminación selectiva de la dirección de rechazo en los pesos) y una modulación de personalidad orientada a reducir la expresividad de emociones negativas. El autor de las cuantizaciones es mradermacher, que publica versiones empaquetadas para su uso con llama.cpp y derivados.

El modelo base pesa 11.907.350.576 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, con enlace a la licencia de Gemma 4 de Google. El repositorio ocupa 140,4 GB e incluye 23 variantes de cuantización que van desde 3,1 GB (i1-IQ1_S) hasta 7,1 GB (i1-Q4_K_S, i1-Q4_0, i1-IQ4_NL), además del fichero imatrix de 0,1 GB para generar cuantizaciones propias.

Su relevancia radica en que combina dos técnicas de manipulación de comportamiento —abliteración y steering emocional— con un formato de despliegue local eficiente, lo que permite ejecutar un modelo de ~12B en GPUs de consumo. La model card indica que se trata de un modelo con capacidad de visión (los ficheros mmproj, si existen, están en el repositorio estático enlazado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles de capas y atención no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S (23 variantes en total según el listado de tags) |
| Idiomas soportados | Inglés (tag `en`); resto no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizado); el modelo base está en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada: no se especifican número de capas, dimensiones de atención, tipo de atención (global/local, sliding window) ni longitud de contexto. Los metadatos indican que pertenece a la familia Gemma 4 en su variante de 12B parámetros y que es un modelo instruct (`-it`), por lo que se asume un transformer decoder-only con ajuste por instrucciones, aunque este extremo no está confirmado en la información disponible.

El proceso de modificación sí está documentado a nivel de etiquetas: el modelo ha pasado por "abliteración" (eliminación de la dirección de rechazo mediante proyección ortogonal sobre los pesos, técnica habitual para desactivar la negativa a responder) y por "personality-steering" o "emotion-steering", orientado en este caso a suprimir emociones negativas en el estilo de respuesta. La model card menciona la etiqueta `reproducible`, lo que sugiere que el pipeline de modificación está documentado por el autor del modelo base, aunque los detalles concretos (capas intervenidas, coeficientes de steering, datasets de evaluación) no están disponibles en la información proporcionada. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con ajuste por instrucciones (modelo `-it`).
- Capacidad de visión según la model card ("This is a vision model"), con ficheros mmproj en el repositorio estático enlazado; no se detalla el tipo de codificador visual ni la resolución soportada.
- Comportamiento modificado por abliteración: se espera menor tasa de rechazos ante peticiones que el modelo original declinaría, aunque no hay métricas publicadas que lo cuantifiquen.
- Modulación emocional: el steering está orientado a reducir la expresión de emociones negativas, lo que afecta al tono de las respuestas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés (`en`); no hay evidencia de soporte de otros idiomas.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_S (7,1 GB) o i1-IQ4_XS (6,7 GB) permiten ejecutar un modelo de ~12B en GPUs con 8-12 GB de VRAM mediante llama.cpp, con calidad cercana al modelo original según las notas del autor.
- Investigación sobre técnicas de abliteración y steering emocional: el modelo sirve como caso de estudio reproducible para medir el efecto de la eliminación de la dirección de rechazo y de la modulación de personalidad sobre benchmarks de seguridad y utilidad, comparándolo con el Gemma 4 12B-it original.
- Evaluación de robustez de salvaguardas: útil para probar hasta qué punto un modelo abliterado mantiene comportamientos seguros en dominios sensibles, como paso previo a decidir si es aceptable en un entorno controlado de investigación.
- Prototipado de asistentes conversacionales con tono neutro: el steering hacia la supresión de emociones negativas puede encajar en escenarios donde se busca un estilo de respuesta sobrio (por ejemplo, resúmenes técnicos o atención interna), aunque sin garantías de calidad medidas.
- Análisis multimodal experimental: si se despliega con los ficheros mmproj del repositorio estático, permite probar flujos de imagen + texto en local, siempre que el soporte de visión de Gemma 4 12B esté confirmado en la versión base.
- Generación de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite a desarrolladores generar sus propias cuantizaciones con calibración específica para su dominio, ajustando el equilibrio tamaño/calidad.
- Benchmarking de cuantizaciones GGUF: el repositorio ofrece 23 variantes del mismo modelo, lo que facilita estudios comparativos de degradación de calidad entre IQ1_S (3,1 GB) y Q4_K_S (7,1 GB) en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de seguridad o de tasa de rechazo, ni tampoco comparativas con el modelo base sin abliterar.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,1 GB (i1-IQ1_S) y ~7,1 GB (i1-Q4_K_S / i1-Q4_0) solo para pesos, más overhead de contexto KV cache; para contexto largo, el consumo adicional depende de la longitud de contexto real, que no está disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones Q4 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para cuantizaciones IQ2/IQ3 basta con 6 GB (RTX 2060 6 GB, GTX 1660 6 GB). En entornos de servidor, A100/H100 no son necesarias para este tamaño, pero permiten mayor throughput con contexto largo.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más usando cuantizaciones Q4; las variantes IQ1/IQ2 caben en GPUs de 4-6 GB con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF; el repositorio está etiquetado como `endpoints_compatible`. Para el modelo base en formato transformers, vLLM o TGI serían las opciones habituales, aunque no se confirma compatibilidad explícita.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF | ~11,9B | No disponible | Apache 2.0 | GGUF (i1, imatrix) | Abliterado + steering emocional; 23 cuantizaciones |
| andreafanfani/gemma-4-12B-it-abliterated-negative-emotions | ~11,9B | No disponible | Apache 2.0 | Hugging Face/transformers | Modelo base del que derivan estas cuantizaciones |
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF | ~11,9B | No disponible | Apache 2.0 | GGUF (estático) | Cuantizaciones estáticas del mismo modelo, sin imatrix; incluye mmproj |
| Gemma 4 12B-it (original de Google) | ~12B | No disponible | Licencia Gemma 4 | Safetensors/GGUF | Sin abliterar ni steering; salvaguardas intactas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo de los pesos, lo que previsiblemente reduce las salvaguardas del modelo original; no se han publicado evaluaciones de seguridad que cuantifiquen el riesgo.
- El steering emocional hacia la supresión de emociones negativas puede producir respuestas excesivamente planas o desatentas ante situaciones que requieren empatía o reconocimiento de problemas.
- Riesgo de alucinación: no hay datos específicos, pero la modificación de pesos puede degradar la calibración del modelo; se recomienda evaluar en el dominio de uso antes de producción.
- Idioma: solo se declara inglés; el rendimiento en castellano no está verificado y probablemente sea inferior al del modelo original.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla empíricamente.
- Licencia: Apache 2.0 en los metadatos, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar los términos de Gemma 4 antes de uso comercial, ya que pueden imponer restricciones adicionales (uso prohibido, obligaciones de atribución).
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy baja según las propias notas del autor ("for the desperate", "very low quality"); no son adecuadas para producción.
- El repositorio ocupa 140,4 GB; descargar el conjunto completo no es necesario, pero conviene seleccionar una sola variante.
- No hay información sobre tool calling, agentes ni capacidades multilingües; no asumir su disponibilidad.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Modelo base: https://huggingface.co/andreafanfani/gemma-4-12B-it-abliterated-negative-emotions
- Página de descarga del autor: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
