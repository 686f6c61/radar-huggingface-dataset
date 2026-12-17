# 1bit-MONSTER/Zamba2-VL-7B-GGUF

## Resumen

Zamba2-VL-7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-7B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje híbrido Zamba2 de 7B parámetros con una torre de visión basada en Qwen2.5-VL, lo que permite procesar tanto texto como imágenes en un único modelo conversacional.

La relevancia de esta ficha radica en que facilita el despliegue local del modelo original mediante llama.cpp y el motor 1bit, con cuantización Q8_0 para el modelo de lenguaje y F16 para la torre de visión. El repositorio incluye un chat template que replica el formato de Zyphra para la inserción de imágenes.

El modelo base tiene 10.977.109.328 parámetros totales según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Zamba2 (transformer + SSM/Mamba2) con torre de visión Qwen2.5-VL |
| Parametros totales | 10.977.109.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina el bloque híbrido de Zamba2, que alterna capas de atención con capas de espacio de estados (Mamba2), con una torre de visión derivada de Qwen2.5-VL. Esta combinación permite procesar entradas multimodales (texto e imagen) manteniendo la eficiencia computacional característica de las arquitecturas híbridas SSM-transformer en secuencias largas.

La conversión a GGUF ha sido realizada por el proyecto 1bit engine mediante un conversor propio integrado en su fork de llama.cpp (PRs #16 y #17), que incluye un chat template que coloca las imágenes siguiendo el esquema de Zyphra. La validación reportada muestra una similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan frente a la implementación de transformers. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes: descripción de contenido visual, lectura de texto en imágenes y localización de elementos.
- Razonamiento multimodal combinando contexto visual y textual.
- Capacidad de procesar imágenes sintéticas con formas geométricas y texto (validado con una imagen de prueba con un cuadrado rojo, un círculo azul y el texto "HELLO 42").
- Soporte de chat template embebido compatible con llama.cpp mediante la opción `--jinja`.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones detalladas de capturas, diagramas o fotografías ejecutándose en CPU o GPU sin depender de servicios en la nube, gracias a la cuantización Q8_0.
- Extracción de texto de imágenes (OCR asistido): útil para digitalizar documentos escaneados o capturas de pantalla, combinando la torre de visión con el modelo de lenguaje para devolver texto estructurado.
- Asistentes conversacionales multimodales en escritorio: integrable en aplicaciones de chat local mediante llama.cpp, permitiendo conversaciones multi-turno donde el usuario adjunta imágenes.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes en pipelines internos donde no se permite enviar datos a APIs externas.
- Accesibilidad: generación de descripciones alternativas para imágenes en herramientas de lectura de pantalla, ejecutándose en hardware de consumo.
- Prototipado de agentes visuales: base para experimentos de razonamiento sobre imágenes en investigación, con la ventaja de ser desplegable en una única máquina.
- Evaluación comparativa de arquitecturas híbridas: útil para investigadores que quieran medir el comportamiento de Zamba2 frente a transformers puros en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es la validación de embeddings de visión frente a transformers: similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13.0 GB en total (Q8_0 del modelo de lenguaje + F16 de la torre de visión). En Q8_0 se puede estimar un uso de VRAM en torno a 8-11 GB para el modelo de lenguaje más la torre de visión en F16.
- GPU recomendadas: no se especifican oficialmente. Por tamaño, cabría en GPUs con 12-16 GB de VRAM o más (RTX 3090, RTX 4090, A100, H100).
- Cabe en consumer GPU: sí, previsiblemente en RTX 4080/4090 (16-24 GB) y GPUs con 12 GB o más, dependiendo del backend.
- Opciones de despliegue: 1bit engine (`1bit serve -m Zamba2-VL-7B-Q8_0.gguf --mmproj mmproj-Zamba2-VL-7B-F16.gguf --device hrx`), llama.cpp (fork de 1bit-MONSTER) con `--jinja`, y enrutado CPU (`--device cpu`) para imágenes.
- Advertencia de backend: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error de nodo de copia de estado no soportado, engine#3491); las peticiones de imagen abortan en la torre de visión en HRX (engine#3549) y funcionan en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Zamba2-VL-7B-GGUF (este) | 10.977.109.328 | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | GGUF |
| Zyphra/Zamba2-VL-7B (base) | 10.977.109.328 | no disponible | Sí (Qwen2.5-VL) | Apache 2.0 | safetensors |
| Qwen2.5-VL-7B | no disponible en la informacion | no disponible | Sí | no disponible en la informacion | safetensors / GGUF |
| Llama-3.2-11B-Vision | no disponible en la informacion | no disponible | Sí | no disponible en la informacion | safetensors / GGUF |

Nota: los datos de los modelos comparables no están presentes en la información proporcionada; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- La GPU HRX del motor 1bit no puede servir la arquitectura Zamba2 en la versión v2026.49-rc1 (error de nodo de copia de estado no soportado); las imágenes fallan en HRX y solo funcionan en la ruta CPU.
- El modelo es una conversión de terceros (1bit-MONSTER), no la versión oficial de Zyphra; conviene validar el comportamiento frente al modelo original.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Zyphra/Zamba2-VL-7B.
- La torre de visión se distribuye en F16, lo que incrementa el uso de memoria y disco respecto a cuantizaciones más agresivas.
- No existe una referencia de precisión completa (full-precision) para validar el número same-top-1 del GGUF, según la propia auditoría del publicador (engine#3723).
- No hay ruta Loom para el bloque híbrido Zamba2 en el pin actual del motor 1bit (seguimiento en engine#3741).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-7B
- Proyecto 1bit engine: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Conversor (PR #16): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- Conversor (PR #17): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue engine#3491 (error HRX): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue engine#3549 (imagen en HRX): https://github.com/1bit-MONSTER/engine/issues/3549
- Issue engine#3723 (auditoría de publicación): https://github.com/1bit-MONSTER/engine/issues/3723
- Issue engine#3741 (port Loom Zamba2): https://github.com/1bit-MONSTER/engine/issues/3741
- PR llama.cpp#510 (fix relacionado): https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Familia Zyphra en 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
