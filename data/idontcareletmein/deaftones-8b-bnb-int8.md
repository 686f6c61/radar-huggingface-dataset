# IDONTCARELETMEIN/deaftones-8B-bnb-int8

## Resumen

deaftones-8B-bnb-int8 es la versión cuantizada a 8 bits (LLM.int8 de bitsandbytes) del modelo deaftones-8B, desarrollado por el usuario IDONTCARELETMEIN. Se trata de un modelo multimodal audio-texto especializado en diseño de sonido: recibe una descripción textual de un sonido (y opcionalmente una grabación del preset sonando) junto con el nombre de un sintetizador (Serum 2, Vital o Diva) y genera el preset correspondiente en formato de texto `.idc`, precedido de su razonamiento.

El modelo parte de una arquitectura Qwen3 de aproximadamente 9.050 millones de parámetros (9.053.864.320 según los safetensors), a la que se añade un codificador de audio, un adaptador de audio y módulos denominados deepstack mergers. En esta variante solo se cuantizan las capas lineales del modelo de lenguaje; el codificador de audio, el adaptador, los mergers y `lm_head` permanecen en bf16.

Su relevancia es de nicho pero muy concreta: automatiza la traducción de lenguaje natural a parámetros de sintetizadores software, una tarea que normalmente requiere conocimiento experto de cada plugin. La model card advierte explícitamente de que, aunque int8 debería estar más cerca de bf16 en calidad, la decodificación con bitsandbytes int8 es lenta y que la variante nf4 resultó igual de coherente y unas tres veces más rápida, por lo que recomienda nf4 salvo motivo justificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) con codificador de audio, adaptador de audio y deepstack mergers |
| Parametros totales | 9.053.864.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (LLM.int8 de bitsandbytes) sobre capas lineales del LLM; codificador de audio, adaptador, mergers y lm_head en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y bitsandbytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3, adaptado a una tarea audio-texto mediante un codificador de audio acoplado a través de un adaptador y de módulos deepstack mergers. La variante aquí descrita no reentrena el modelo, sino que cuantiza a int8 las capas lineales del LLM con LLM.int8 de bitsandbytes, manteniendo en bf16 los componentes de audio y la cabeza de salida. El pipeline declarado es `audio-text-to-text`, con tags de música, diseño de sonido, sintetizadores y presets.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card indica que los detalles completos del modelo, el formato de prompt y sus capacidades están en la tarjeta del modelo base. La innovación destacable es la combinación de entrada de audio con generación estructurada de presets en formato `.idc` para sintetizadores concretos.

## Capacidades

- Generación de presets de sintetizador en formato `.idc` para Serum 2, Vital y Diva a partir de una descripción textual.
- Razonamiento previo a la respuesta mediante etiquetas think, seguido del preset generado.
- Entrada multimodal audio-texto: puede recibir una grabación del preset sonando junto con la petición.
- Comprensión de terminología de diseño de sonido (ataque, decay, detune, anchura estéreo, etc.).
- Generación de texto descriptivo y razonamiento sobre parámetros de síntesis.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del razonamiento interno con etiquetas think.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: codificación de audio de entrada, salida estructurada de presets.

## Casos de uso

- Diseño de sonido asistido: un productor describe un sonido deseado ("pluck de sierra desafinada, ataque nítido, decay corto") y el modelo devuelve el preset listo para cargar en Vital, Serum 2 o Diva, reduciendo el tiempo de programación manual.
- Reversión de ingeniería de presets: a partir de una grabación de audio de un preset sonando, el modelo puede proponer una configuración equivalente en el sintetizador indicado, útil para aprender o replicar sonidos.
- Generación de bancos de presets: creación por lotes de variaciones de un mismo tipo de sonido para explorar un espacio tímbrico amplio antes de la selección manual.
- Herramientas educativas: explicar, mediante el razonamiento con etiquetas think, por qué se eligen determinados parámetros para conseguir un timbre, sirviendo como material de aprendizaje de síntesis.
- Integración en asistentes de producción musical: un plugin o interfaz conversacional que traduzca peticiones en lenguaje natural a presets dentro del DAW.
- Prototipado rápido en scoring y producción: obtener un sonido aproximado en segundos para maquetas, sustituyéndolo después por un diseño manual más fino.
- Automatización de documentación de presets: generar descripciones textuales coherentes de configuraciones existentes para catálogos y bibliotecas de sonidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de tamaño y velocidad en una RTX A6000 con 400 tokens generados:

| Cuantizacion | Tamano | Tiempo (400 tokens, RTX A6000) |
|---|---:|---:|
| bf16 | 16,9 GiB | no disponible |
| int8 | 10,4 GiB | 58 s |
| nf4 | 7,3 GiB | 21 s |

## Requisitos de hardware

- VRAM estimada: 10,4 GiB para la variante int8; la variante bf16 ocupa 16,9 GiB y la nf4 7,3 GiB.
- GPU recomendadas: RTX A6000 (medición oficial de la model card); cabe en GPUs consumer con al menos 12 GB de VRAM para int8 (por ejemplo RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs de 8 GB para la variante nf4.
- Cabe en GPU consumer: sí, con la salvedad de que int8 exige holgura de VRAM; nf4 es la opción más ligera.
- Despliegue: transformers con `trust_remote_code=True`, `device_map` y bitsandbytes 0.50.2 o superior (necesario para GPUs AMD en Windows). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 58 s para 400 tokens en int8 sobre RTX A6000; la model card señala que int8 es lento en decodificación y que nf4 es unas tres veces más rápido con coherencia comparable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deaftones-8B-bnb-int8 | 9.053.864.320 | no disponible | int8 | apache-2.0 | Hugging Face |
| deaftones-8B-bnb-nf4 | mismo modelo base | no disponible | nf4 | apache-2.0 | Hugging Face |
| deaftones-8B (bf16) | 9.053.864.320 | no disponible | bf16 | apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (generación de presets de sintetizador) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- Es un modelo de nicho: fuera de la generación de presets para Serum 2, Vital y Diva su utilidad general no está documentada.
- Riesgo de alucinación en parámetros de preset: puede generar valores o nombres de parámetros inexistentes o fuera de rango para el sintetizador indicado.
- La decodificación en int8 es lenta; la propia model card recomienda la variante nf4 salvo motivo justificado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de usarlo en producción.
- Dependencia de bitsandbytes y de una GPU; no se documenta soporte para CPU.
- No se han publicado evaluaciones cuantitativas de calidad ni benchmarks, por lo que la fiabilidad real de los presets generados no está medida.
- Serum es marca de Xfer Records, Vital de Vital Audio y Diva de u-he; el modelo no está afiliado ni respaldado por ellos, lo que puede afectar a su uso comercial en productos que integren estas marcas.
- Licencia apache-2.0 para el modelo, pero la licencia del modelo base y de los datos de entrenamiento no se detalla más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-int8
- Modelo base: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B
- Variante nf4: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-nf4
