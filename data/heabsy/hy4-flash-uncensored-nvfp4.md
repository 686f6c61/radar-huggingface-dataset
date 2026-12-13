# heabsy/Hy4-flash-Uncensored-NVFP4

## Resumen

Hy4-flash-Uncensored-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA) del modelo heabsy/Hy4-flash-Uncensored, un derivado afinado del modelo Hunyuan de Tencent orientado a razonamiento, tool calling y contexto largo. Lo publica el usuario heabsy en Hugging Face y se distribuye con acceso restringido bajo una licencia propia denominada heabsy-model-license. Su propósito es reducir el espacio en memoria y acelerar la inferencia en hardware compatible con FP4 manteniendo las capacidades del modelo original.

El modelo pertenece a la familia Hunyuan (arquitectura Mixture of Experts según las etiquetas del repositorio) y está pensado para cargas multimodales de imagen y texto (pipeline image-text-to-text), con soporte declarado de inglés, chino y otros idiomas. La variante "Uncensored" indica que se ha reducido o eliminado el alineamiento de seguridad del modelo base, lo que condiciona fuertemente su uso en producción.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de precisión ultra-baja (4 bits en formato NVFP4) que solo es útil en GPUs Blackwell o superiores; por otro, advierte de que la información pública del repositorio es mínima (0 descargas, 0 likes, sin model card detallada), por lo que muchos parámetros deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) según etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA); se desconoce si existen otras variantes |
| Idiomas soportados | en, zh, multilingual |
| Licencia | heabsy-model-license (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (presumiblemente safetensors con cuantización NVFP4; no confirmado) |

## Arquitectura y entrenamiento

El repositorio identifica el modelo como perteneciente a la familia Hunyuan (etiqueta "hunyuan") y como un MoE, pero no publica detalles sobre el número de parámetros totales, parámetros activos por token, número de expertos ni dimensión de las capas. Tampoco se documenta el proceso de entrenamiento del modelo base heabsy/Hy4-flash-Uncensored: no hay información sobre volumen de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento (de hecho, la etiqueta "uncensored" sugiere lo contrario).

La innovación técnica diferencial de este repositorio es la cuantización NVFP4, un formato de coma flotante de 4 bits introducido por NVIDIA para sus GPUs Blackwell (serie B100/B200/RTX 50). Este formato combina bloques de escala de grano fino con una mantisa FP4, lo que en teoría preserva mejor la calidad que una cuantización INT4 uniforme, pero exige kernels y librerías específicas (TensorRT-LLM, Model Optimizer de NVIDIA) que no están disponibles en la mayoría de stacks de inferencia. No se documenta qué herramienta se usó para generar la cuantización ni qué pérdida de calidad introduce respecto al modelo en BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiqueta "reasoning").
- Tool calling / function calling (etiqueta "tool-calling").
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Contexto largo (etiqueta "long-context", sin cifra publicada).
- Multilingüe, con foco declarado en inglés y chino.
- Modo "uncensored": sin las restricciones de seguridad habituales del modelo base, lo que implica que puede generar contenido que otros modelos rechazarían.
- No se documenta soporte de audio ni de decodificación especulativa.

## Casos de uso

- Investigación sobre cuantización FP4: comparar la calidad de NVFP4 frente a BF16, INT8 o GGUF en un MoE multimodal, midiendo perplejidad y tasas de acierto en benchmarks propios.
- Despliegue en GPUs Blackwell con TensorRT-LLM: aprovechar el formato nativo FP4 para reducir VRAM y aumentar throughput en entornos donde ya se dispone de B200 o RTX 50.
- Experimentación con modelos sin alineamiento: estudiar el comportamiento de un modelo "uncensored" en tareas de red teaming y evaluación de seguridad, siempre en entornos aislados.
- Prototipado de asistentes multimodales: usar el pipeline image-text-to-text para tareas de descripción de imágenes o VQA en fase de prueba de concepto.
- Tool calling en agentes: integrar el modelo en un orquestador de agentes que requiera llamadas a funciones, validando primero la fiabilidad del formato de salida.
- Evaluación de contexto largo: probar tareas de resumen o recuperación sobre documentos extensos, midiendo degradación a medida que crece la ventana.
- Docencia y formación: ilustrar en un curso las diferencias prácticas entre cuantizaciones de 4 bits (NVFP4, GPTQ, AWQ, GGUF Q4) sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, porque se desconocen los parámetros totales del modelo. Como referencia, un MoE de decenas de miles de millones de parámetros en FP4 requiere aproximadamente la mitad de memoria que en BF16, pero sin la cifra de parámetros no puede darse un número fiable.
- GPU compatibles con NVFP4: NVIDIA Blackwell (B100, B200, GB200) y, previsiblemente, GeForce RTX 50. En arquitecturas anteriores (Ampere, Hopper) el formato NVFP4 no tiene soporte nativo de kernels y requeriría de-cuantización o emulación.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño real del modelo y de si la implementación permite offload a CPU/RAM.
- Opciones de despliegue: transformers (según la librería declarada), TensorRT-LLM y Model Optimizer de NVIDIA para el formato FP4. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| heabsy/Hy4-flash-Uncensored-NVFP4 | no disponible (MoE) | no disponible | heabsy-model-license (gated) | NVFP4 | Cuantización FP4 de un derivado uncensored de Hunyuan |
| heabsy/Hy4-flash-Uncensored | no disponible (MoE) | no disponible | heabsy-model-license | no disponible | Modelo base del que deriva esta cuantización |
| Hunyuan original (Tencent) | varía por versión | varía por versión | varía (habitualmente licencia propia de Tencent) | safetensors | Familia de referencia; el repositorio no especifica la versión concreta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ausencia casi total de documentación: sin model card detallada, sin parámetros, sin benchmarks y sin instrucciones de uso; no es recomendable para producción sin una evaluación previa exhaustiva.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría por terceros.
- Licencia heabsy-model-license: no es una licencia estándar (Apache, MIT, Llama); hay que revisar los términos antes de cualquier uso comercial, y no se garantiza permiso para ello.
- Condición "uncensored": el modelo puede generar contenido dañino, ilegal o sexualmente explícito; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; agravado por la falta de benchmarks que permitan estimar su fiabilidad.
- Cuantización NVFP4: puede degradar la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento y matemáticas; además, limita el hardware utilizable a Blackwell.
- Idiomas: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está verificado.
- Sesgos: no documentados; al no haber pasado por un alineamiento estándar, los sesgos del corpus de entrenamiento pueden aflorar sin mitigación.
- Reputación del publicador: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heabsy/Hy4-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Hy4-flash-Uncensored
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo concreto.
