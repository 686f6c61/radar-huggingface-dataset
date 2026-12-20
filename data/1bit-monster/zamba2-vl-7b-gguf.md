# 1bit-MONSTER/Zamba2-VL-7B-GGUF

## Resumen

Zamba2-VL-7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-7B de Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje híbrido Zamba2 (arquitectura que alterna bloques de atención con capas de espacio de estado tipo Mamba2) con una torre de visión basada en Qwen2.5-VL, lo que permite procesar texto e imágenes en una única pila de inferencia.

El paquete incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de visión en F16 (`mmproj`). El objetivo es facilitar el despliegue local del modelo multimodal mediante llama.cpp y el motor 1bit, sin necesidad de infraestructura de GPU de datacenter. La conversión incluye una plantilla de chat que replica la forma en que Zyphra inserta las imágenes en el prompt.

Su relevancia radica en que Zamba2-VL-7B es uno de los pocos modelos multimodales de arquitectura híbrida SSM/atención publicados con licencia Apache 2.0, y esta conversión GGUF permite ejecutarlo en CPU o GPUs de consumo. El repositorio acumula 3.821 descargas y ocupa 13,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Zamba2 (bloques de atención + capas de espacio de estado tipo Mamba2) con torre de visión Qwen2.5-VL |
| Parametros totales | 10.977.109.328 (aproximadamente 11B, según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje); F16 (torre de visión, fichero `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Zamba2-VL-7B-Q8_0.gguf` y `mmproj-Zamba2-VL-7B-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base, Zyphra/Zamba2-VL-7B, combina el modelo de lenguaje Zamba2 con una torre de visión Qwen2.5-VL. Zamba2 es una arquitectura híbrida que intercala bloques de atención con capas de espacio de estado (Mamba2), lo que reduce el coste de atención en contextos largos frente a un transformer puro. La torre de visión se encarga de proyectar las imágenes a embeddings que se insertan en la secuencia de texto mediante una plantilla de chat específica.

La conversión GGUF ha sido realizada por el proyecto 1bit-MONSTER con su propio conversor (llama.cpp PR #16 y #17). La validación de los embeddings de visión frente a `transformers` reporta una similitud coseno por token de 0,99989 en CPU y 0,99944 en Vulkan. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes: descripción de contenido visual, lectura de texto en imágenes y respuesta a preguntas sobre la escena.
- Razonamiento multimodal: combina información visual y textual en una misma respuesta.
- Integración con plantilla de chat compatible con llama.cpp (`--jinja`).
- Soporte de inferencia en CPU y en GPUs vía Vulkan en el motor 1bit.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones textuales de capturas, fotografías o diagramas ejecutándose en CPU con llama.cpp, útil para catalogar activos visuales sin enviar datos a la nube.
- Extracción de texto de imágenes (OCR asistido): la validación del autor demuestra que el modelo lee texto en imágenes ("HELLO 42" en una imagen sintética), por lo que sirve para digitalizar etiquetas, carteles o documentos escaneados.
- Asistente multimodal en escritorio: integrado en una aplicación de chat local mediante el motor 1bit o llama.cpp, permite conversaciones multi-turno con imágenes adjuntas sin depender de APIs externas.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes en pipelines internos donde la licencia Apache 2.0 evita restricciones de uso comercial.
- Prototipado de investigación en arquitecturas híbridas SSM/atención: el GGUF permite experimentar con Zamba2-VL en entornos de recursos limitados para estudiar su comportamiento frente a transformers multimodales convencionales.
- Educación y demostraciones: al caber en hardware de consumo, es adecuado para talleres y tutoriales sobre modelos multimodales de código abierto y despliegue con llama.cpp.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KLD y perplejidad frente a la referencia BF16, lo que facilita usar este fichero como punto de partida en estudios de degradación por cuantización.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización Q8_0 frente a una referencia BF16, medidas con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 en CPU:

| Metrica | Valor |
|---|---|
| Mean KLD | 0,000977 ± 0,000032 |
| Same top-1 | 98,456 ± 0,193 % |
| Max KLD | 0,100515 |

Rendimiento medido en CPU (Q8_0, `llama-bench`, 3 repeticiones, 4 hilos):

| Test | tok/s |
|---|---|
| Prefill (pp512) | 19,6 ± 3,4 |
| Decode (tg128) | 4,6 ± 0,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 del modelo de lenguaje ronda los 11-12 GB, más la torre de visión F16 (varios GB adicionales); el repositorio completo ocupa 13,0 GB.
- GPU recomendadas: no disponibles en la documentación; por tamaño, encaja en GPUs con 16-24 GB (RTX 4090, RTX 3090, A10, L4) y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más para Q8_0; con cuantizaciones menores (no publicadas en este repo) cabría en 8-12 GB.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba2-VL-7B-Q8_0.gguf --mmproj mmproj-Zamba2-VL-7B-F16.gguf --device hrx`) y llama.cpp (fork del autor, con `--jinja` para la plantilla de chat). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: en CPU con Q8_0, 19,6 tok/s en prefill y 4,6 tok/s en decode; no hay datos de GPU.
- Advertencia de hardware: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error "Compute error" por un nodo de copia de estado no soportado, engine#3491); las peticiones de imagen fallan en la torre de visión en HRX (engine#3549) y solo funcionan en la ruta CPU (`--device cpu`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Zamba2-VL-7B-GGUF (este) | ~11B | no disponible | Texto + visión | Apache 2.0 | GGUF (Q8_0 + mmproj F16) |
| Zyphra/Zamba2-VL-7B (base) | ~11B | no disponible | Texto + visión | Apache 2.0 | Pesos originales (safetensors) |
| Qwen2.5-VL-7B | ~7B | no disponible en esta ficha | Texto + visión | Apache 2.0 (según versión) | Múltiples cuantizaciones GGUF de terceros |
| Llama 3.2 Vision 11B | ~11B | no disponible en esta ficha | Texto + visión | Licencia comunitaria Llama | GGUF de terceros |

La comparativa se limita a datos de la información disponible; no se han publicado métricas de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base de Zyphra, los sesgos del dataset de entrenamiento original no se han auditado en esta conversión.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo generativo multimodal, puede inventar detalles sobre imágenes.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; no se puede asumir un rendimiento multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se hereda del modelo base.
- Caveats para producción: solo se publica una cuantización (Q8_0) y la receta de conversión (comando del cuantizador y sha256 de origen) no está registrada en la model card, según la auditoría de publicación (engine#3723). No existe escalera de cuantizaciones alternativas.
- Compatibilidad de motor: en 1bit OS v2026.49-rc1 el modelo no funciona en la GPU HRX (texto devuelve "Compute error" y las imágenes abortan en la torre de visión); hay que usar CPU o esperar la corrección (llama.cpp#510, engine#3491, engine#3549).
- No hay ruta Loom para el bloque híbrido de Zamba2 en el pin actual del motor 1bit (seguimiento en engine#3741).
- El pipeline no está declarado en el Hub (`pipeline: no disponible`), lo que puede dificultar el descubrimiento automático por herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-VL-7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-7B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- Conversor (PR #16): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- Conversor (PR #17): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Corrección de nodo de copia de estado (PR #510): https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Issue de compatibilidad HRX (engine#3491): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de visión en HRX (engine#3549): https://github.com/1bit-MONSTER/engine/issues/3549
- Auditoría de publicación (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento de ruta Loom (engine#3741): https://github.com/1bit-MONSTER/engine/issues/3741
