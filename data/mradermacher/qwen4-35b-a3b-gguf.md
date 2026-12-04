# mradermacher/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario mradermacher en Hugging Face. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. El repositorio no incluye model card descriptiva propia: se limita a declarar que se trata de cuantizaciones estaticas del modelo original y a listar los tipos de cuantizacion generados.

La relevancia de esta publicacion radica en que facilita el despliegue del modelo en hardware con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, etc.), al ofrecer variantes desde Q2_K hasta Q8_0 y F16. Sin embargo, la informacion publica disponible es extremadamente escasa: no se documentan licencia, idiomas, pipeline, ni resultados de evaluacion, por lo que cualquier uso en produccion exige consultar directamente el repositorio del modelo base.

Esta ficha se ha redactado exclusivamente a partir de los metadatos y la model card del repositorio de cuantizaciones; los datos tecnicos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con Mixture of Experts (MoE), inferido de la nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo |
| Parametros activos | aproximadamente 3.000 millones (A3B), segun el nombre del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El repositorio es una conversion a GGUF del modelo Qwen/Qwen4-35B-A3B. La nomenclatura indica una arquitectura Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que en la practica reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Los metadatos de la model card confirman que la conversion se realizo con `convert_type: hf` y `quantize_version: 2`, y que las cuantizaciones son estaticas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Tampoco se documenta la estrategia de enrutamiento de expertos ni el numero de expertos por capa. Todos estos datos deben consultarse en la model card oficial de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento general, asumiendo las capacidades tipicas de la familia Qwen4; no confirmado en la informacion disponible.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad verificable en este repositorio es la de servir pesos cuantizados en formato GGUF para inferencia local con llama.cpp y herramientas compatibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: las variantes Q4_K_M e IQ4_XS permiten ejecutar un MoE de 35B totales en equipos con 24-32 GB de RAM o VRAM unificada, aprovechando que solo se activan unos 3B de parametros por token.
- Prototipado rapido en CPU: las cuantizaciones Q2_K y Q3_K_S reducen el peso del modelo lo suficiente para pruebas en portatiles, a costa de perdida de calidad.
- Servidores de inferencia con llama.cpp: la disponibilidad de multiples niveles de cuantizacion permite ajustar el equilibrio calidad/memoria segun el hardware del servidor.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion en la calidad de salida de un MoE, comparando Q8_0 frente a Q4_K_M sobre el mismo prompt set.
- Integracion en herramientas de escritorio: Ollama y LM Studio pueden consumir estos GGUF para asistentes locales sin conexion.
- Investigacion sobre eficiencia de MoE: el modelo permite estudiar el comportamiento de un MoE de 35B con 3B activos bajo distintas precisiones numericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, calculada a partir de 35B parametros):
  - F16: unos 70 GB.
  - Q8_0: unos 37 GB.
  - Q6_K: unos 29 GB.
  - Q5_K_M: unos 24 GB.
  - Q4_K_M: unos 21 GB.
  - Q3_K_M: unos 17 GB.
  - Q2_K: unos 13 GB.
  - IQ4_XS: unos 19 GB.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090/4080 (16-24 GB) para Q4_K_M o Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y similares con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S, con posible offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa para este tipo de modelo, por lo que requeririan los pesos originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 35B / ~3B | no disponible | no disponible | GGUF |
| Qwen4-35B-A3B (original) | 35B / ~3B | no disponible | no disponible | safetensors (presumible) |
| Otros MoE de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card del repositorio no aporta informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no cuantificado en esta publicacion.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de salida de forma notable, especialmente en tareas de razonamiento y codigo.
- La licencia no esta declarada en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B.
- No se documentan los idiomas soportados ni el contexto maximo; no asumir valores por la familia a la que pertenece el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni validacion externa de las cuantizaciones.
- Al ser una conversion de terceros, no hay garantia de fidelidad respecto al modelo original; conviene validar la perplejidad o la calidad de salida antes de usarlo en produccion.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
