# Lankdev/Qwen4-35B-A3B-ngram-Q8_0-LankDev

## Resumen

Lankdev/Qwen4-35B-A3B-ngram-Q8_0-LankDev es un repositorio espejo (mirror) de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El repositorio lo publica el usuario Lankdev y deriva de la cuantizacion de Abiray, a su vez basada en la version abliterada de OpenUncensored.

Su proposito concreto no es ofrecer un modelo nuevo, sino facilitar la ejecucion de Qwen4-35B-A3B en configuraciones con la memoria repartida entre GPU y RAM (por ejemplo, 2x T4 en Kaggle). Para ello combina el shard 1 en cuantizacion Q4_K_S con un shard 2 en formato ngram-Q8_0, de modo que el grafo de n-gramas se mantiene a mayor precision mientras el resto de pesos se comprime.

El repositorio ocupa 42,8 GB, los metadatos del Hub declaran 20.480.458.752 parametros de pesos completos y la licencia es Apache 2.0. La informacion disponible sobre el modelo original (entrenamiento, benchmarks, idiomas) es muy limitada: esta ficha se limita a lo que consta en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles de la arquitectura base no disponibles |
| Parametros totales | 35B (segun nomenclatura del identificador); metadatos del Hub: 20.480.458.752 parametros de pesos completos |
| Parametros activos | 3B (segun nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (shard 1) + ngram-Q8_0 (shard 2) en formato GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 42,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture of Experts: el identificador 35B-A3B indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni el mecanismo de atencion del modelo original.

Tampoco consta informacion sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas. La unica modificacion documentada en la cadena de derivacion es la "abliteracion" (eliminacion de la direccion de rechazo en los pesos) aplicada en la version de OpenUncensored, que da lugar a la variante "Uncensored" sobre la que se construye esta cuantizacion. El repositorio de Lankdev anade un shard 2 en formato ngram-Q8_0, presumiblemente un grafo de n-gramas para decodificacion especulativa o asistida, aunque la model card no detalla el mecanismo.

## Capacidades

- Generacion de texto en un modelo MoE de 35B totales con 3B activos, orientado a inferencia eficiente.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no verificadas en la informacion disponible.
- Variante "abliterada" y "uncensored": el modelo base ha sido modificado para reducir los rechazos en la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en configuraciones GPU/RAM partidas mediante el reparto de shards Q4_K_S + ngram-Q8_0.

## Casos de uso

- Inferencia en hardware con memoria limitada: el reparto en dos shards permite cargar el modelo en configuraciones como 2x T4 de Kaggle, colocando parte de los pesos en GPU y parte en RAM, algo inviable con una cuantizacion unica de mayor tamano.
- Experimentacion y prototipado en notebooks gratuitas: el modelo puede probarse en entornos de Kaggle o Colab con GPU T4 sin necesidad de hardware propio, gracias a la combinacion de cuantizacion Q4_K_S y shard ngram-Q8_0.
- Evaluacion de modelos MoE abliterados: util para investigadores que quieren comparar el comportamiento de una variante sin rechazos frente a la version alineada del mismo modelo.
- Servicio local con llama-server: la model card indica explicitamente el uso de `llama-server` para cargar los shards, por lo que es adecuado para despliegues locales con llama.cpp.
- Generacion de texto sin restricciones de contenido: la cadena de derivacion "Uncensored-abliterated" apunta a casos donde se requiere menor tasa de rechazos, con las advertencias de seguridad correspondientes.
- Integracion en pipelines de decodificacion asistida: el shard ngram-Q8_0 sugiere soporte para decodificacion especulativa basada en n-gramas, util para reducir latencia en generacion autoregresiva.
- Reproduccion de cuantizaciones: como mirror, sirve para replicar exactamente la configuracion de shards de la cuantizacion original de Abiray.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 42,8 GB; con el reparto Q4_K_S + ngram-Q8_0, la model card apunta a configuraciones de GPU y RAM partidas (ejemplo citado: 2x T4, 16 GB de VRAM cada una, con parte de los pesos en RAM).
- GPU recomendadas: no disponibles de forma especifica; el caso documentado es 2x NVIDIA T4.
- Cabida en GPU consumer: no disponible; el tamano de 42,8 GB supera la VRAM de una unica GPU consumer (RTX 4090, 24 GB) sin offloading a RAM.
- Opciones de despliegue: llama.cpp / llama-server (citado en la model card); otras opciones como vLLM, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponibles.
- Nota de carga: es necesario crear un enlace simbolico del shard 2 apuntando a `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` con el nombre `Qwen4-35B-A3B-Uncensored-GSQ-RCO-Q4_K_S-00002-of-00002.gguf` antes de cargar con `llama-server`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables. Como referencia estructural, el propio repositorio cita dos derivaciones de la misma cadena (la cuantizacion original de Abiray y el modelo abliterado de OpenUncensored), pero no se dispone de datos para compararlos con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La variante "abliterated" / "uncensored" elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danoso; debe evaluarse antes de cualquier uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, como es habitual en modelos de este tipo.
- Longitud de contexto e idiomas soportados no documentados: no se puede garantizar el comportamiento en contextos largos ni en castellano.
- La licencia Apache 2.0 figura en los metadatos, pero la cadena de derivacion (modelo abliterado y cuantizacion de terceros) puede introducir condiciones adicionales no reflejadas; conviene verificar las licencias de los repositorios upstream.
- El repositorio es un mirror con 0 descargas y 1 like: no hay evidencia de uso ni validacion por parte de la comunidad.
- Requiere un paso manual de enlace simbolico entre shards para cargar con `llama-server`; un error en la nomenclatura impide la carga.
- La cuantizacion Q4_K_S introduce perdida de precision respecto a los pesos originales; el impacto en calidad no esta medido en la informacion disponible.
- Los metadatos del Hub (20.480.458.752 parametros de pesos completos) no coinciden con la nomenclatura 35B del identificador; la discrepancia no esta explicada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lankdev/Qwen4-35B-A3B-ngram-Q8_0-LankDev
- Cuantizacion original: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo abliterado upstream: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
