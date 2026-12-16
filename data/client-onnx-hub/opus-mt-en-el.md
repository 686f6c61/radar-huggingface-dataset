# client-onnx-hub/opus-mt-en-el

## Resumen
`client-onnx-hub/opus-mt-en-el` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-el`, empaquetada para su uso con la librería `@huggingface/transformers` (Transformers.js). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder), y está especializado en traducción de inglés a griego moderno.

El repositorio no contiene los pesos PyTorch originales, sino únicamente artefactos ONNX y ficheros de tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB. Su relevancia radica en que permite ejecutar traducción inglés-griego directamente en el navegador o en entornos cliente sin necesidad de infraestructura de servidor GPU, algo útil para aplicaciones web con requisitos de privacidad o de funcionamiento offline.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados más allá del par inglés-griego implícito en el nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | inglés y griego (par de traducción en-el) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |
| Libreria | transformers.js |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-el |

## Arquitectura y entrenamiento
El modelo subyacente es `Helsinki-NLP/opus-mt-en-el`, un modelo de traducción neuronal de la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. La arquitectura es Marian, un transformer encoder-decoder estándar optimizado para tareas de traducción automática. No se dispone de detalles sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni sobre el volumen y composición del corpus de entrenamiento (habitualmente OPUS, pero no confirmado en la información proporcionada).

La contribución específica de este repositorio es la conversión a ONNX y la cuantización para inferencia en cliente. Según la model card, se han fusionado y deduplicado grafos del decodificador cuando ha sido aplicable, y se ofrecen dos variantes de precisión: `q8` para ejecución en WASM/CPU y `fp16` para WebGPU. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Traducción automática de inglés a griego moderno.
- Generación de texto condicionada a una secuencia de entrada (text2text-generation).
- Ejecución en navegador mediante Transformers.js con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia en cliente sin servidor, adecuada para aplicaciones web y entornos con restricciones de privacidad.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al par inglés-griego.

## Casos de uso
- Traducción en aplicaciones web del navegador: integrar el modelo con Transformers.js para traducir texto de inglés a griego directamente en el cliente, sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Extensiones de navegador para lectura: traducir páginas o fragmentos seleccionados en tiempo real gracias a la variante `q8` ejecutable en WASM/CPU.
- Procesamiento offline en dispositivos: aplicar traducción en entornos sin conectividad o con requisitos de soberanía de datos, usando la variante `fp16` sobre WebGPU cuando esté disponible.
- Traducción de contenido generado por usuarios en foros o chats: normalizar mensajes en inglés a griego antes de almacenarlos o mostrarlos, con inferencia local en el cliente.
- Prototipado y demos educativas: mostrar pipelines de traducción neuronal en el navegador sin infraestructura de servidor, útil para docencia o pruebas de concepto.
- Preprocesado en pipelines de datos: traducir lotes de texto inglés a griego en entornos con recursos limitados, aprovechando el formato ONNX para despliegue ligero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y compatible con entornos de cliente.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, ejecutable en GPUs integradas o dedicadas de navegadores modernos.
- Compatibilidad con GPU de consumo: sí, en la práctica cualquier GPU con soporte WebGPU puede ejecutar la variante `fp16`; la variante `q8` funciona en CPU/WASM sin GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend WASM/CPU o WebGPU; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-el | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-en-el | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face |
| Otros modelos OPUS-MT en-el | no disponible | no disponible | apache-2.0 | PyTorch/ONNX | Hugging Face |

La comparativa se limita al modelo base y a otras variantes de la familia OPUS-MT, ya que no se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información proporcionada; los modelos OPUS-MT suelen reflejar sesgos de los corpus de entrenamiento, pero no se confirma aquí.
- Riesgo de alucinación: propio de modelos de traducción neuronal; no se han publicado evaluaciones específicas para esta exportación.
- Limitaciones de contexto e idioma: el modelo está especializado en el par inglés-griego; no se garantiza su funcionamiento en otros pares ni en textos muy largos, y la longitud de contexto no está documentada.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución; deben consultarse los términos del repositorio upstream para la atribución completa.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; la cuantización `q8` puede degradar la calidad de traducción respecto a los pesos originales; la variante `fp16` depende de soporte WebGPU en el navegador del usuario.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-el
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-el
- Librería Transformers.js: https://github.com/huggingface/transformers.js
