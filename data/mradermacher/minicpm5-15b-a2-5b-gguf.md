# mradermacher/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-15B-A2.5B, publicado por el usuario mradermacher a partir de los pesos originales del equipo OpenBMB. Se trata de una conversión estática de cuantizaciones realizada con herramientas de la familia llama.cpp, pensada para facilitar la ejecución del modelo en entornos con recursos limitados y en motores de inferencia que consumen ficheros GGUF.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones de parámetros activos por token, según se deduce de la nomenclatura "15B-A2.5B". Esta configuración busca ofrecer una capacidad de cómputo efectiva moderada (adecuada para hardware de consumo) manteniendo un conocimiento parametrizado amplio.

La relevancia de esta ficha radica en que el repositorio original (openbmb/MiniCPM5-15B-A2.5B) no está disponible en la información proporcionada, por lo que muchos detalles técnicos (contexto, licencia, idiomas, benchmarks) deben marcarse como no disponibles. Aun así, la existencia de múltiples cuantizaciones GGUF permite desplegar el modelo en CPU, GPU de consumo y plataformas de borde, lo que amplía su accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), inferida de la nomenclatura |
| Parametros totales | 15B (según nombre del modelo) |
| Parametros activos | 2.5B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, F16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors presumiblemente en el repo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE). El nombre indica 15B parámetros totales con 2.5B activos por token, lo que implica que en cada paso de inferencia solo se activa una fracción de los expertos, reduciendo el coste computacional frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de expertos, el tamaño de cada uno, la estrategia de enrutamiento (top-k), ni sobre la función de activación o normalización utilizada.

Tampoco se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción tuning. La model card del repositorio GGUF solo indica que se trata de cuantizaciones estáticas del modelo original de OpenBMB, sin detallar innovaciones técnicas adicionales (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto autoregresiva en el idioma o idiomas para los que fue entrenado el modelo base (no especificados).
- Razonamiento y respuesta a instrucciones, presumiblemente por el formato de chat del modelo base, aunque no se detalla en la información disponible.
- Posible soporte de tool calling y function calling, no confirmado en la información proporcionada.
- Posible capacidad de razonamiento multi-paso y uso como agente, no confirmada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en llama.cpp y motores compatibles con GGUF, lo que permite despliegue en CPU y GPU.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: al disponer de cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en CPU con llama.cpp, permitiendo prototipado local de asistentes conversacionales sin infraestructura cloud.
- Inferencia en GPU de consumo: las cuantizaciones Q3_K_M y Q4_K_S reducen el peso a un rango manejable para tarjetas con 8-12 GB de VRAM, lo que facilita pruebas de generación de texto y razonamiento en equipos domésticos.
- Evaluación comparativa de cuantizaciones: al ofrecer desde Q2_K hasta F16, el repositorio sirve para medir la degradación de calidad frente al modelo original en tareas de generación y razonamiento.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: los ficheros GGUF pueden cargarse en contenedores ligeros con llama.cpp para validar respuestas ante cambios de prompt o versiones.
- Investigación sobre eficiencia de MoE: al tener 2.5B parámetros activos, es un candidato para estudiar el equilibrio entre calidad y coste computacional en entornos con presupuesto de VRAM limitado.
- Generación de documentación técnica y resúmenes en local: el modelo puede emplearse en herramientas de escritura asistida que requieran privacidad de datos, siempre que se validen sus capacidades reales en el idioma objetivo.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling, las cuantizaciones Q5_K_M o Q6_K permiten probar flujos de agente en local antes de migrar a versiones de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada por el tamaño de pesos):
  - Q2_K: ~5-6 GB
  - Q3_K_S / Q3_K_M: ~6-7 GB
  - Q4_K_S / Q4_K_M: ~8-9 GB
  - Q5_K_S / Q5_K_M: ~10-11 GB
  - Q6_K: ~12-13 GB
  - Q8_0: ~16 GB
  - F16: ~30 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 24 GB para Q8_0; A100 40 GB o H100 para F16.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y menores con 8-12 GB de VRAM; Q5_K_M y Q6_K requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se requeriría el formato safetensors original.
- Latencia y throughput: no disponibles; dependerán del hardware, del número de tokens de contexto y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15B | 2.5B | no disponible | no disponible | GGUF |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría. Se recomienda consultar el repositorio base openbmb/MiniCPM5-15B-A2.5B para obtener datos de referencia.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; antes de un uso comercial es imprescindible verificar la licencia del modelo base en openbmb/MiniCPM5-15B-A2.5B.
- Los idiomas soportados no están confirmados; el rendimiento en castellano puede ser inferior al de modelos entrenados explícitamente en dicho idioma.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de las respuestas y aumentar la tasa de alucinación.
- No se han publicado benchmarks ni evaluaciones de sesgo en la información disponible, por lo que no se puede garantizar un comportamiento alineado en producción.
- La ventana de contexto es desconocida; no se debe asumir un contexto largo sin verificarlo en el repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser una conversión de terceros, pueden existir diferencias de comportamiento frente al modelo original en safetensors; se recomienda validar con un conjunto de prompts representativo.
- No se confirma soporte de tool calling, agentes o modo thinking; estas capacidades deben verificarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Organización OpenBMB: https://huggingface.co/openbmb
