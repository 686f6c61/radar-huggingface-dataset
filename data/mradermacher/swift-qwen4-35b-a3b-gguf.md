# mradermacher/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher a partir del modelo base ukisai/Swift-Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para inferencia local mediante llama.cpp y derivados. El repositorio incluye multiples niveles de cuantizacion (desde Q2_K hasta f16) para adaptarse a distintos presupuestos de memoria.

El nombre del modelo sugiere una variante de la familia Qwen con arquitectura Mixture of Experts (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos), aunque la informacion disponible no confirma ni la arquitectura exacta ni el esquema de entrenamiento del modelo original. El dato de parametros totales registrado en safetensors (446.571.248, es decir, unos 447 millones) no es coherente con la denominacion "35B" del nombre, lo que apunta a que la ficha de Hugging Face puede contener metadatos incompletos o erroneos.

La relevancia de esta publicacion es practica: ofrece pesos cuantizados listos para desplegar en entornos con recursos limitados. Sin embargo, la ausencia de model card descriptiva, licencia declarada, idiomas soportados y benchmarks hace que cualquier evaluacion seria requiera consultar el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 446.571.248 segun safetensors; el nombre indica 35B (dato contradictorio) |
| Parametros activos | aproximadamente 3B segun el sufijo A3B del nombre (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ukisai/Swift-Qwen4-35B-A3B. El sufijo A3B del nombre es la convencion habitual para indicar parametros activos en modelos MoE, lo que sugeriria una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token, pero este extremo no esta confirmado en la informacion proporcionada.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio de mradermacher es unicamente un proceso de conversion y cuantizacion: los metadatos de la model card indican `convert_type: hf` y `quantize_version: 2`, lo que confirma que se partio de pesos en formato Hugging Face y se generaron cuantizaciones estaticas con las herramientas habituales de llama.cpp.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base, sin verificacion disponible en esta ficha.
- Razonamiento y codigo: no confirmado en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. Si la model card del modelo base menciona etiquetas think, no se reflejan en esta redistribucion.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo con llama.cpp en CPU, aprovechando el reducido numero de parametros activos si la arquitectura MoE se confirma.
- Despliegue en GPUs de consumo: las variantes Q4_K_S e IQ4_XS estan pensadas para tarjetas con 8-16 GB de VRAM, un escenario habitual en prototipado rapido.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles distintos, lo que facilita medir la degradacion de calidad frente al coste de memoria en un mismo modelo.
- Integracion en Ollama o LM Studio: al ser GGUF, los pesos pueden importarse directamente en estos entornos para pruebas de chat y generacion de texto.
- Servicio de generacion de texto en entornos con restricciones de memoria: la variante Q2_K, aunque con perdida de calidad, permite ejecutar el modelo en hardware muy limitado para tareas de baja exigencia.
- Base para fine-tuning ligero sobre cuantizaciones: no recomendado directamente, pero las variantes f16 y Q8_0 sirven como referencia para comparar con adaptadores entrenados sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del nivel de cuantizacion y del tamano real del modelo. Con el dato de 447 millones de parametros, las cuantizaciones Q4 rondarian los 250-300 MB; si el modelo real es de 35B totales con 3B activos, las necesidades serian mucho mayores y no pueden estimarse con la informacion disponible.
- GPU recomendadas: no disponible con certeza. Para un modelo de 35B en Q4 se requeririan aproximadamente 20-24 GB de VRAM (RTX 3090, RTX 4090, A6000); para un modelo de 447 millones bastaria cualquier GPU integrada.
- Cabe en GPU de consumo: probablemente si en el escenario de 447 millones de parametros; en el escenario de 35B, solo con cuantizaciones agresivas y offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tipo de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GGUF | 447 M (segun safetensors) o 35B (segun nombre) | no disponible | no disponible | GGUF | Cuantizaciones estaticas de mradermacher |
| Modelo base ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | safetensors | Origen de las cuantizaciones |
| Otras cuantizaciones GGUF de la familia Qwen | variable | variable | variable | GGUF | No se dispone de datos concretos para comparar rendimiento |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Metadatos contradictorios: el numero de parametros de safetensors (447 millones) no concuerda con el nombre del modelo (35B), lo que impide estimar con fiabilidad los requisitos de hardware.
- Ausencia de licencia declarada: no puede confirmarse el uso comercial; es imprescindible consultar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Sin model card descriptiva: no hay informacion sobre sesgos, idiomas, alineamiento ni datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado para este modelo.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K_S pueden degradar notablemente el rendimiento en tareas de razonamiento y codigo.
- Repositorio con cero descargas y un solo like en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.
- No apto como referencia de produccion sin evaluacion previa sobre el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
