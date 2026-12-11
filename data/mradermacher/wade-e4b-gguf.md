# mradermacher/Wade-E4B-GGUF

## Resumen

Wade-E4B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo Wade-E4B, publicado por el usuario mradermacher. El repositorio no contiene un modelo original, sino una conversión de los pesos de automation-bodensee/Wade-E4B a distintos niveles de cuantización para su uso con llama.cpp y herramientas compatibles. El nombre sugiere una variante de la familia Gemma 3 (el sufijo E4B es característico de los modelos Gemma 3n con arquitectura MatFormer), aunque la model card no lo confirma explícitamente.

El dato más fiable disponible es el recuento de parámetros en safetensors: 478.088.384, es decir, aproximadamente 478 millones. Esto es notablemente inferior a los ~4.000 millones que cabría esperar de un modelo "E4B" de la familia Gemma, lo que sugiere que el recuento corresponde solo a una parte de los pesos (posiblemente el componente efímero o una subred del modelo MatFormer) o que el modelo es efectivamente de menor tamaño del que su nombre indica. El repositorio ocupa 1,6 GB en total, coherente con un modelo pequeño cuantizado en múltiples variantes.

La relevancia de esta ficha es limitada: se trata de una conversión de terceros sin model card propia, sin licencia declarada y sin información sobre entrenamiento, idiomas o capacidades. Se documenta aquí lo que puede verificarse y se marcan explícitamente como no disponibles los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia Gemma 3n / MatFormer, sin confirmar) |
| Parametros totales | 478.088.384 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre "E4B" es la denominación que Google emplea para las variantes de Gemma 3n con arquitectura MatFormer, en la que el modelo contiene subredes anidadas que pueden activarse selectivamente para reducir el coste de inferencia. No obstante, la model card de este repositorio no lo confirma y el recuento de parámetros (478 millones) no encaja con las cifras publicadas para Gemma 3n E4B, por lo que no puede afirmarse que sea esa familia.

Tampoco hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF, DPO). El repositorio es exclusivamente una conversión a GGUF: los metadatos de la model card indican `quantize_version: 2`, `convert_type: hf` y una lista de cuantizaciones generadas, sin aportar detalles sobre el modelo origen más allá del enlace a automation-bodensee/Wade-E4B.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta modo thinking, visión, audio ni otras capacidades especiales.
- Por el formato GGUF, es compatible con motores de inferencia locales (llama.cpp y derivados), pero las capacidades funcionales del modelo subyacente no están verificadas.

## Casos de uso

Dado que no se dispone de información sobre las capacidades reales del modelo, los siguientes casos son escenarios genéricos para modelos pequeños cuantizados en GGUF, no recomendaciones validadas para este modelo concreto:

- Inferencia local en CPU: al tratarse de un GGUF de tamaño reducido (repo de 1,6 GB con todas las variantes), podría ejecutarse en equipos sin GPU dedicada mediante llama.cpp, aunque el rendimiento real no está documentado.
- Pruebas de integración de pipelines GGUF: útil para validar flujos de trabajo con llama.cpp, Ollama o servidores compatibles antes de desplegar modelos mayores.
- Prototipado de aplicaciones de texto en entornos con recursos limitados: si el modelo funciona, podría emplearse para tareas simples de generación, pero sin garantías de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes (de Q2_K a f16), lo que permite medir la degradación de calidad según el nivel de cuantización.
- Despliegue en dispositivos edge: el tamaño reducido de los pesos en Q4 o Q5 podría caber en dispositivos con poca memoria, sujeto a verificación.
- Experimentación académica con modelos pequeños: como objeto de estudio de técnicas de cuantización, no como modelo de producción.

No se recomienda su uso en producción sin antes verificar el modelo base, su licencia y su comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa, un modelo de ~478 millones de parámetros en Q4_K_M ocuparía del orden de 300-400 MB, y en f16 alrededor de 1 GB, pero estas cifras son estimaciones basadas en el recuento de parámetros y no en mediciones del autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con 2 GB o más de VRAM podría alojarlo en cuantizaciones bajas, pero no hay confirmación.
- ¿Cabe en GPU consumer? Probablemente sí en la mayoría de GPU modernas, dado el tamaño reducido, aunque no está verificado.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, servidores compatibles con GGUF). No consta soporte verificado en vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base para identificar alternativas comparables con rigor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wade-E4B-GGUF | 478.088.384 (según safetensors) | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no aporta información sobre sesgos, datos de entrenamiento ni evaluación, por lo que no puede descartarse un comportamiento sesgado o inseguro.
- Riesgo de alucinación desconocido: sin benchmarks ni documentación, no hay forma de estimar la fiabilidad de las respuestas.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar el modelo base (automation-bodensee/Wade-E4B) antes de cualquier uso.
- El recuento de parámetros (478 millones) no coincide con lo que sugiere el nombre "E4B", lo que genera incertidumbre sobre el tamaño real y la arquitectura del modelo.
- No hay información sobre idiomas soportados; el rendimiento en castellano es desconocido.
- Al ser una conversión de terceros, no hay garantía de que las cuantizaciones preserven la calidad del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/automation-bodensee/Wade-E4B
- llama.cpp (motor compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (runtime compatible): https://ollama.com
