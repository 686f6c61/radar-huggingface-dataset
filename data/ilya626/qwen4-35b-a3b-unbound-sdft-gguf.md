# Ilya626/Qwen4-35B-A3B-Unbound-SDFT-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-SDFT-GGUF es una cuantizacion en formato GGUF del modelo Ilya626/Qwen4-35B-A3B-Unbound-SDFT, publicada por el usuario Ilya626. Se trata de una version refinada en cuantizacion Q4_K_M con IQ4_NL PLE, orientada especificamente al uso con KoboldCpp. El modelo base deriva de la familia Qwen4, en su variante de 35.000 millones de parametros totales con 3.000 millones de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El sufijo "SDFT" y "Unbound" indica un ajuste fino adicional sobre el modelo Qwen4 original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware de consumo gracias a la cuantizacion de 4 bits, manteniendo el tokenizador oficial y descartando el modulo MTP (multi-token prediction) embebido. La model card es extremadamente escueta: solo indica el origen, el tipo de cuantizacion y el publico objetivo (KoboldCpp), sin aportar detalles sobre entrenamiento, capacidades o rendimiento.

La informacion disponible es muy limitada. La mayor parte de los datos tecnicos (idiomas, contexto, dataset de entrenamiento, benchmarks) no aparecen en la model card ni en los metadatos de Hugging Face, por lo que se indican como "no disponible" a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), inferida del nombre "35B-A3B"; detalles no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M refinada con IQ4_NL PLE (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la model card. El nombre "35B-A3B" sigue la convencion habitual de los modelos MoE de la familia Qwen, en la que el primer numero indica los parametros totales y el segundo los parametros activos por token. Esto implicaria una red con multiples expertos de los que solo se activa una fraccion en cada paso, lo que reduce el coste computacional de inferencia frente a un modelo denso de 35B.

El modelo base es Ilya626/Qwen4-35B-A3B-Unbound-SDFT, del que no se aportan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "SDFT" podria corresponder a un ajuste fino especifico del autor, pero no se describe en la informacion disponible. La cuantizacion GGUF se ha realizado con el tokenizador oficial y omitiendo el modulo MTP embebido, segun indica la model card.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento y codigo: no se documentan capacidades especificas en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles. El modulo MTP embebido se ha omitido en esta cuantizacion.

## Casos de uso

- Ejecucion local en hardware de consumo: al estar cuantizado en Q4_K_M, el modelo puede cargarse en GPUs de gama alta para consumidores o en configuraciones con CPU y RAM abundante, lo que permite experimentar con un MoE de 35B sin infraestructura de datacenter.
- Integracion en KoboldCpp: la cuantizacion esta refinada especificamente para este frontend, por lo que es adecuada para entornos de escritura creativa y generacion de texto interactiva en local.
- Prototipado de aplicaciones de texto: al ser un GGUF con tokenizador oficial, puede integrarse en pipelines de generacion de texto mediante llama.cpp para pruebas de concepto.
- Investigacion sobre cuantizacion: sirve como caso de estudio para comparar el rendimiento de Q4_K_M con IQ4_NL PLE frente a otras cuantizaciones del mismo modelo base.
- Despliegue en entornos con recursos limitados: la relacion 35B totales / 3B activos permite obtener la calidad de un modelo grande con un coste de inferencia cercano al de un modelo de 3B, util para servidores modestos.
- Generacion de texto por lotes sin requisitos de baja latencia: el formato GGUF y la cuantizacion de 4 bits son adecuados para tareas de generacion offline donde prima el coste sobre la velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 35B en Q4_K_M, se estima un peso de aproximadamente 18-20 GB, aunque no se confirma en la model card; los 3B activos reducen el coste de computo por token pero no el espacio de almacenamiento.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria esperar RTX 4090 (24 GB), RTX 3090 (24 GB) o GPUs profesionales como A100/H100 para mayor velocidad, pero no se confirma.
- Cabe en GPU de consumo: probablemente en GPUs con 24 GB o mas, aunque no esta verificado.
- Opciones de despliegue: KoboldCpp (objetivo declarado), llama.cpp y otros motores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-SDFT-GGUF | 35B (3B activos) | no disponible | apache-2.0 | GGUF | Hugging Face |
| Modelo base Ilya626/Qwen4-35B-A3B-Unbound-SDFT | 35B (3B activos) | no disponible | apache-2.0 | safetensors (presumible) | Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B (3B activos) | no disponible | apache-2.0 | GGUF | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta sesgos, idiomas, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Qwen4, ya que la cuantizacion hereda sus terminos.
- Caveat de produccion: al ser una cuantizacion de 4 bits, puede haber una perdida de calidad frente al modelo en precision completa; no se han publicado evaluaciones comparativas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.
- Modulo MTP omitido: la ausencia del modulo de multi-token prediction puede afectar al rendimiento en decodificacion especulativa si se esperaba esa funcionalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ilya626/Qwen4-35B-A3B-Unbound-SDFT-GGUF
- Modelo base: https://huggingface.co/Ilya626/Qwen4-35B-A3B-Unbound-SDFT
