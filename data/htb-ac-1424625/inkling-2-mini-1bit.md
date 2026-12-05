# htb-ac-1424625/Inkling-2-mini-1bit

## Resumen

Inkling-2-mini-1bit es una cuantización de 1 bit del modelo multimodal Inkling 2 Mini, desarrollada por el usuario htb-ac-1424625. El modelo original, Inkling-2-Mini, pertenece a thinkingmachines y es un transformer de tipo mixto de expertos (MoE) que acepta entradas de imagen y texto y genera texto conversacional. Esta versión concreta se ha obtenido ejecutando el script `ungguf.py` sobre la cuantización GGUF de 1 bit publicada por Unsloth (variante UD-IQ1_S), reconvirtiendo el resultado a Safetensors para su uso con la librería transformers.

El objetivo de esta ficha es ofrecer un modelo que, en teoría, quepa en una GPU de consumo manteniendo un rendimiento comparable al original. Con 15.240.673.280 parámetros totales y un repositorio de 15,5 GB, la cuantización reduce drásticamente el espacio de almacenamiento, aunque el formato de pesos resultante es Safetensors de 8 bits según las etiquetas del repositorio, lo que conviene tener en cuenta al planificar el despliegue.

Su relevancia actual radica en la posibilidad de ejecutar un modelo multimodal MoE de gran tamaño en hardware asequible, algo poco habitual en modelos de esta categoría. No obstante, la información pública disponible es muy limitada: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal imagen-texto |
| Parámetros totales | 15.240.673.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 1 bit (UD-IQ1_S reconvertido a Safetensors); etiqueta del repo: 8-bit, modelopt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto y salida de texto, orientado a conversación. La cuantización aquí presentada parte del GGUF de Unsloth en formato UD-IQ1_S (1 bit) y se reconvierte a Safetensors mediante el script `ungguf.py`, de modo que el resultado es un checkpoint cargable con transformers. Las etiquetas del repositorio indican además 8-bit y modelopt, lo que sugiere que el proceso de conversión pudo aplicar alguna forma de cuantización adicional o de empaquetado de pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original pasó por RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Todo lo relativo al entrenamiento del modelo original debe consultarse en la model card de thinkingmachines/Inkling-2-Mini, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes combinadas con texto (pipeline image-text-to-text).
- Razonamiento multimodal a partir de entradas visuales y textuales.
- Arquitectura MoE, que activa solo una fracción de los expertos por token (el número exacto de parámetros activos no está disponible).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener diálogos multi-turno combinando texto e imágenes, y su cuantización de 1 bit permite ejecutarlo en una GPU de consumo, lo que resulta útil para prototipos y demos sin infraestructura en la nube.
- Descripción y análisis de imágenes en entornos con recursos limitados: gracias a su naturaleza image-text-to-text, puede generar descripciones o responder preguntas sobre capturas, diagramas o fotografías en un portátil con GPU dedicada.
- Investigación sobre cuantización extrema: sirve como caso de estudio para evaluar cómo afecta una cuantización de 1 bit al rendimiento de un MoE multimodal, comparándolo con el modelo original.
- Prototipado de aplicaciones de accesibilidad: conversión de contenido visual en texto explicativo para usuarios con discapacidad visual, desplegando el modelo en hardware asequible.
- Evaluación de pipelines de conversión GGUF a Safetensors: el script `ungguf.py` y el checkpoint resultante permiten probar flujos de reconversión y validar la compatibilidad con transformers.
- Docencia y experimentación académica: al caber en una GPU de consumo, facilita prácticas sobre modelos MoE multimodales sin necesidad de clústeres.
- Pruebas de integración con endpoints compatibles: la etiqueta endpoints_compatible permite desplegarlo tras una API y validar aplicaciones cliente en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,5 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos; con overhead de activaciones y contexto, se recomienda un mínimo de 16-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 para mayor holgura y throughput.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (RTX 3090, RTX 4090); en GPUs de 16 GB puede ser ajustado y requerir técnicas de offloading.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp u Ollama a partir del GGUF original de Unsloth, y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-mini-1bit | 15.240.673.280 | no disponible | apache-2.0 | Hugging Face (htb-ac-1424625) |
| Inkling-2-Mini (original) | no disponible | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-GGUF (Unsloth) | no disponible | no disponible | no disponible | Hugging Face (unsloth) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- La cuantización de 1 bit puede degradar la calidad de las respuestas respecto al modelo original; no hay benchmarks que cuantifiquen esa pérdida.
- El proceso de reconversión GGUF a Safetensors mediante `ungguf.py` es experimental y puede introducir inconsistencias en los pesos.
- No se documentan sesgos conocidos, pero al no haber información sobre los datos de entrenamiento no es posible evaluarlos.
- Riesgo de alucinación inherente a los modelos generativos, sin datos específicos sobre su magnitud en esta cuantización.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento en castellano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Aunque la licencia es apache-2.0, conviene verificar la licencia del modelo original y del GGUF de Unsloth antes de un uso comercial en producción.
- El número de descargas (146) y de likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/htb-ac-1424625/Inkling-2-mini-1bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-UD-IQ1_S.gguf
- Script de conversión: https://huggingface.co/htb-ac-1424625/Inkling-2-mini-1bit/blob/main/ungguf.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
