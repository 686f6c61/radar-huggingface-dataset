# 1bit-MONSTER/Zamba2-VL-2.7B-GGUF

## Resumen

Zamba2-VL-2.7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-2.7B de Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje híbrido Zamba2 (arquitectura Mamba2 + transformer) con una torre de visión Qwen2.5-VL, lo que permite procesar texto e imágenes en una misma conversación. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de visión en F16 como fichero `mmproj`.

La relevancia de esta ficha radica en que ofrece una ruta de ejecución local de un modelo multimodal de 2.7B parámetros nominales (3.828.645.280 parámetros en los pesos completos según los metadatos del Hub) con licencia Apache 2.0, pensada para el motor 1bit y para el fork de llama.cpp del mismo autor. El repositorio ocupa 5.4 GB y acumula 2573 descargas. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + transformer (Zamba2) con torre de visión Qwen2.5-VL |
| Parametros totales | 3.828.645.280 (pesos completos según metadatos del Hub); 2.7B nominales |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de lenguaje y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-2.7B de Zyphra emplea un bloque híbrido Zamba2 que combina capas Mamba2 (modelo de espacio de estados) con capas de atención transformer, y añade una torre de visión Qwen2.5-VL para el procesamiento de imágenes. La conversión a GGUF ha sido realizada por 1bit-MONSTER mediante su propio conversor, con contribuciones en su fork de llama.cpp (PRs #16 y #17), incluyendo una plantilla de chat que coloca las imágenes del mismo modo que la plantilla original de Zyphra.

La validación reportada por el autor indica una similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan entre los embeddings de visión del GGUF y los obtenidos con transformers. En una imagen sintética con un cuadrado rojo, un círculo azul y el texto "HELLO 42", el modelo describe correctamente la disposición de los elementos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Comprensión de imágenes mediante la torre de visión Qwen2.5-VL (tag `multimodal`).
- Descripción de escenas y disposición espacial de elementos en imágenes.
- Conversaciones multi-turno con entrada de texto e imagen combinadas.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones textuales de imágenes en hardware de consumo gracias a su tamaño de 2.7B parámetros y a la cuantización Q8_0, sin depender de APIs externas.
- Accesibilidad: transcripción descriptiva de contenido visual para usuarios con discapacidad visual, ejecutada en el propio dispositivo mediante llama.cpp o el motor 1bit.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios en aplicaciones web, usando la torre de visión para extraer información semántica antes de aplicar reglas.
- Asistente de documentación técnica: análisis de capturas de pantalla o diagramas junto con preguntas en texto, aprovechando la plantilla de chat que integra imágenes en la conversación.
- Prototipado de aplicaciones multimodales: validación de pipelines de visión-lenguaje en entornos de desarrollo con recursos limitados, dado el tamaño reducido del modelo y la licencia Apache 2.0 permisiva.
- Investigación en arquitecturas híbridas SSM-transformer: el modelo permite estudiar el comportamiento de bloques Mamba2 combinados con atención en tareas de visión-lenguaje, con pesos abiertos y convertibles a GGUF.
- Despliegue en entornos sin GPU: la ruta CPU (`--device cpu`) permite ejecutar tanto texto como imágenes en máquinas sin acelerador, útil para servidores de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 del modelo de lenguaje más el mmproj F16 ocupan parte de los 5.4 GB del repositorio; se estima un consumo de VRAM en torno a 3-4 GB para el modelo de lenguaje en Q8_0 y aproximadamente 1 GB adicional para la torre de visión en F16.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; el autor menciona ejecución en GPU HRX (motor 1bit) y en Vulkan, además de CPU.
- Compatibilidad con GPU de consumo: por el tamaño (2.7B nominales, Q8_0), cabe previsiblemente en GPU de consumo con 6-8 GB de VRAM, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-VL-2.7B-Q8_0.gguf --mmproj mmproj-Zamba2-VL-2.7B-F16.gguf --device hrx`), fork de llama.cpp de 1bit-MONSTER con `--jinja`, y ruta CPU con `--device cpu`.
- Latencia y throughput: no disponible.
- Advertencia de compatibilidad: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error "Compute error" por un nodo de copia de estado no soportado, engine#3491); las peticiones de imagen abortan en la torre de visión en HRX (engine#3549), aunque funcionan en CPU. `llama-bench` sí se ejecuta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Zamba2-VL-2.7B-GGUF (esta ficha) | 2.7B nominales (3.83B pesos) | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | GGUF |
| Zyphra/Zamba2-VL-2.7B (base) | 2.7B nominales | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | safetensors (original) |
| Qwen2.5-VL (torre de visión usada) | no disponible | no disponible | Sí | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- En 1bit OS v2026.49-rc1 la GPU HRX no sirve esta arquitectura: toda petición devuelve "Compute error" por un nodo de copia de estado no soportado (engine#3491). El arreglo para esa clase de nodo está en el motor posterior a rc1, pero no se ha re-probado con Zamba2.
- Las peticiones de imagen abortan en la torre de visión cuando se ejecutan en HRX (engine#3549); las imágenes solo funcionan en la ruta CPU (`--device cpu`). El texto no se ve afectado.
- No existe una ruta Loom para el bloque híbrido Zamba2 en el pin actual del motor (seguimiento en engine#3741).
- La puerta de publicación se ha eximido (`gate-waived`) porque ningún conversor produce un GGUF de Zamba2 a precisión completa contra el que medir; no hay referencia para comprobar receta ni número same-top-1.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 2.7B, cabe esperar mayor propensión a errores factuales que modelos de mayor tamaño, pero no hay datos publicados.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede planificar el uso en conversaciones largas sin verificar el límite real.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base Zyphra/Zamba2-VL-2.7B.
- La conversión y la validación son responsabilidad del autor del repositorio (1bit-MONSTER), no de Zyphra; la plantilla de chat integrada requiere `--jinja` en llama.cpp para aplicarse correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-2.7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-2.7B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Conversor (PR #16): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- Conversor (PR #17): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue de error de cómputo en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de error de visión en HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Auditoría de publicación: https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento de la ruta Loom: https://github.com/1bit-MONSTER/engine/issues/3741
- PR de llama.cpp sobre nodo de copia de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
