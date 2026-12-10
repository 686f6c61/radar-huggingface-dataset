# adpretko/celerity-906m-4k-ad0p4

## Resumen

Celerity 906M es un modelo de lenguaje de aproximadamente 906 millones de parámetros desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de un checkpoint convertido desde el formato interno de Cerebras CS al formato de Hugging Face, con una longitud de secuencia de 4k tokens y una variante de attention dropout identificada como ad0p4. El modelo procede del experimento `cp_906_msl4k_norepeat`, descrito por el autor como la repetición corregida del experimento CommonPile de 906M sin repetición de datos.

La relevancia de esta publicación es principalmente técnica y de investigación: documenta un proceso de conversión estricta de claves de checkpoint desde el ecosistema de entrenamiento de Cerebras hacia el formato estándar de Hugging Face, e incorpora código de modelado propio (custom code) que requiere cargarse con `trust_remote_code=True`. No es un modelo orientado a producción ni a uso comercial general, sino un artefacto de experimentación reproducible.

La información disponible es muy limitada: no se publican datos de benchmarks, licencia, idiomas soportados ni detalles del dataset más allá de la mención a CommonPile. El repositorio ocupa 3,6 GB y acumula 8 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Celerity, código de modelado propio); detalles internos no disponibles |
| Parámetros totales | 906M (aproximado, según nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (4k) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 3,6 GB); safetensors no confirmado |
| Attention dropout | variante ad0p4 |
| Checkpoint origen | checkpoint_29117 (Cerebras CS) |
| Runtime de origen | cbcore 2.6.0 |
| Carga requerida | `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con código de modelado propio de la familia Celerity, definido en el repositorio y no integrado en la librería estándar de Transformers. El checkpoint fue convertido desde el formato nativo de Cerebras CS con una coincidencia estricta de claves (`strict checkpoint-key matching`), lo que sugiere que la conversión preserva fielmente los parámetros del entrenamiento original. La longitud de secuencia de entrenamiento es de 4k tokens y la variante incorpora attention dropout con probabilidad 0,4 (ad0p4), un valor alto que apunta a un contexto de regularización agresiva durante el entrenamiento.

El autor indica que esta revisión sustituye a un modelo anterior de 906M/4K entrenado sobre un pool HDF5 repetido de tamaño insuficiente, y que el nuevo entrenamiento corrige ese problema eliminando la repetición de datos. El dataset de referencia es CommonPile, un corpus abierto de contenido común, aunque no se especifican el número de tokens, la composición exacta ni si hubo fases de RLHF o DPO. Las revisiones anteriores permanecen accesibles en el historial del repositorio.

## Capacidades

- Generación de texto autoregresiva con contexto de 4096 tokens.
- Modelado de lenguaje base; no se documentan capacidades específicas de razonamiento, código o matemáticas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Requiere ejecución con código remoto de confianza (`trust_remote_code=True`), lo que implica que la clase de modelado se descarga desde el propio repositorio.

## Casos de uso

- Investigación sobre conversión de checkpoints: sirve como referencia reproducible para convertir pesos del formato Cerebras CS a Hugging Face con coincidencia estricta de claves, útil para equipos que trabajen con el stack de Cerebras.
- Estudios de ablación sobre attention dropout: la variante ad0p4 permite comparar el efecto de una dropout de atención alta frente a otras variantes del mismo tamaño en experimentos controlados.
- Reproducción de experimentos CommonPile: el modelo documenta el experimento `cp_906_msl4k_norepeat` y permite verificar resultados de entrenamiento sin repetición de datos sobre un corpus abierto.
- Fine-tuning académico de bajo presupuesto: con 906M parámetros y contexto de 4k, es viable ajustarlo en una GPU de consumo para tareas de clasificación o generación acotada, siempre que se valide su calidad base.
- Evaluación de pipelines de inferencia: útil para probar la integración de modelos con custom code en frameworks como vLLM o TGI, verificando la compatibilidad del código de modelado.
- Docencia y divulgación: ejemplo práctico de conversión de checkpoints y de las implicaciones de `trust_remote_code` en la cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB para contexto completo de 4k.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con contexto completo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más, sujeto a que el custom code funcione correctamente.
- Opciones de despliegue: al requerir `trust_remote_code=True`, la integración con vLLM, TGI o llama.cpp no está garantizada y no se documenta; la vía más segura es Transformers con el código del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 4k ad0p4 | 906M | 4096 | no disponible | Hugging Face, custom code | Checkpoint convertido desde Cerebras CS |
| Modelos de ~1B tipo TinyLlama o Qwen2.5-0.5B/1.5B | 0,5B-1,5B | 2k-32k | Apache 2.0 en la mayoría | Hugging Face, ecosistema estándar | Sin custom code, ampliamente soportados |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face | Referencia histórica de tamaño similar en orden de magnitud |

La comparación directa no es posible por falta de benchmarks publicados del modelo Celerity; los modelos de ~1B del ecosistema abierto cuentan con evaluaciones estandarizadas y licencias claras, ventajas que este checkpoint no ofrece por ahora.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se documentan idiomas soportados; el rendimiento fuera del inglés es incierto.
- Riesgo de alucinación no evaluado; no hay benchmarks que permitan estimarlo.
- Sesgos desconocidos: el corpus CommonPile puede contener sesgos no filtrados y no se documenta ningún proceso de alineación.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; debe auditarse antes de usarlo en producción.
- La compatibilidad con herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no está confirmada y puede fallar por el código de modelado personalizado.
- El contexto de 4k limita tareas de documento largo y conversaciones multi-turno extensas.
- El modelo sustituye a una revisión anterior entrenada con datos repetidos; conviene verificar la revisión concreta antes de reproducir resultados.
- Con solo 8 descargas y 0 likes, la validación comunitaria es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-4k-ad0p4
- Historial de revisiones del repositorio: disponible en la pestaña "Files and versions" del mismo enlace.
- CommonPile (corpus de entrenamiento mencionado): no se proporciona enlace en la información disponible.
- Paper o blog del autor: no disponible.
- Repositorio de código: no disponible.
