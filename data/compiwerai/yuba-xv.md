# CompiwerAI/YUBA-XV

## Resumen

YUBA-XV es un checkpoint "stealth" publicado por Compiwer AI, una empresa marroquí fundada por Ayham Habbad. Se trata de un modelo multimodal de tipo image-text-to-text con aproximadamente 9.400 millones de parámetros (9.409.813.744 según los pesos en safetensors), afinado a partir de una familia de modelos abiertos que el autor no identifica explícitamente, aunque la etiqueta `qwen3_5` en el repositorio sugiere un origen en la familia Qwen 3.5. El modelo se distribuye bajo licencia Apache-2.0 y su pipeline declarado es la conversión imagen-texto a texto.

La propuesta del modelo se centra en tres ejes: razonamiento previo a la respuesta (modo de pensamiento), capacidad de lectura de imágenes y cobertura multilingüe que incluye inglés, francés, árabe y dariya marroquí. Este último punto es poco habitual en modelos abiertos y resulta relevante para aplicaciones dirigidas al Magreb. El autor declara además un proceso de entrenamiento con una "puerta" de validación: cada ronda de entrenamiento se conserva solo si ninguna métrica de test empeora más de un margen predefinido.

El modelo se publicó el 18 de noviembre de 2026 como anticipo de un anuncio completo previsto para el 28 de noviembre de 2026 en el evento Compile '26. Por tanto, la información técnica disponible es deliberadamente parcial: no se detallan la arquitectura exacta, el volumen de datos de entrenamiento ni los resultados de benchmarks. El modelo acumula 57 descargas y ningún "like" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia no confirmada; etiqueta `qwen3_5` en el repo) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estándar vía Transformers/vLLM) |
| Idiomas soportados | inglés (en), árabe (ar), francés (fr) y dariya marroquí (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,8 GB) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de su naturaleza multimodal image-text-to-text y su encaje en una familia de modelos abiertos preexistente. El tamaño de 9.400 millones de parámetros y el peso del repositorio (18,8 GB, coherente con pesos en bf16/fp16) apuntan a un transformer denso con un codificador visual acoplado, aunque no se confirma ni el tipo de atención, ni la dimensión del contexto, ni el diseño del proyector visual.

En cuanto al entrenamiento, el autor solo declara dos elementos: que se trata de un fine-tuning sobre pesos abiertos y que se aplicó una política de selección de rondas basada en un umbral de degradación sobre métricas de test. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o preferencias sintéticas. Tampoco se documenta la innovación técnica del "thinking mode" más allá de la afirmación de que el modelo razona antes de responder. La model card incluye las licencias y avisos del modelo base, pero no las reproduce en el texto visible.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, francés, árabe y dariya marroquí.
- Razonamiento previo a la respuesta mediante un modo de pensamiento declarado por el autor.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Procesamiento conjunto de entradas visuales y textuales en una misma conversación.
- Capacidad multilingüe con cobertura explícita de árabe y dariya, poco frecuente en modelos abiertos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo de pensamiento.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Atención al cliente en el Magreb: el modelo puede gestionar conversaciones multi-turno en dariya, árabe y francés, lo que permite atender a usuarios que alternan registros lingüísticos dentro de una misma sesión sin cambiar de modelo.
- Digitalización de documentos con OCR asistido: al aceptar imagen y texto, puede transcribir y resumir facturas, formularios o carteles en árabe y francés, y responder preguntas sobre el contenido extraído.
- Asistencia en comercio electrónico: descripción automática de productos a partir de fotografías, con generación de fichas en varios idiomas para catálogos dirigidos a Marruecos, Francia y mercados anglófonos.
- Soporte a la accesibilidad: descripción de imágenes para usuarios con discapacidad visual, con salida en el idioma preferido del usuario y capacidad de mantener contexto conversacional.
- Análisis de contenido en redes sociales: clasificación y resumen de publicaciones que combinan imagen y texto en árabe dialectal, útil para monitorización de marca en la región.
- Prototipado de asistentes multimodales: al cargarse con `AutoModelForImageTextToText` y servirse con vLLM, sirve como base para experimentar con razonamiento visual en entornos de desarrollo sin coste de licencia.
- Evaluación de robustez y red-teaming: el propio autor invita a "intentar romperlo", por lo que encaja en ejercicios de evaluación de sesgos y alucinaciones en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las puntuaciones completas se revelarán el 28 de noviembre de 2026 en el evento Compile '26.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 19-20 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB de pesos, con margen para contexto moderado en GPUs de 16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB de pesos, viable en GPUs de consumo de 8 GB con contexto limitado.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A10G para servicio concurrente; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización agresiva, en RTX 4070 Ti o superiores de 12-16 GB.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`), vLLM (`vllm serve CompiwerAI/YUBA-XV`); llama.cpp, Ollama y TGI no están confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Idiomas declarados |
|---|---|---|---|---|---|
| CompiwerAI/YUBA-XV | 9,4 B | no disponible | Sí (imagen-texto) | Apache-2.0 | en, ar, fr, dariya |
| Qwen2.5-VL-7B (referencia de familia) | 7 B | 128 K (según versión) | Sí | Apache-2.0 | multilingüe amplio |
| Llama 3.2 11B Vision | 11 B | 128 K | Sí | Llama 3.2 Community License | multilingüe limitado |
| Pixtral 12B | 12 B | 128 K | Sí | Apache-2.0 | multilingüe |

La comparación es orientativa: el autor no confirma el modelo base ni el contexto, y no hay benchmarks publicados de YUBA-XV que permitan contrastar rendimiento. La principal diferencia frente a las alternativas es la cobertura declarada de dariya marroquí, ausente en los modelos de referencia.

## Limitaciones y advertencias

- Información técnica incompleta: no se publican arquitectura exacta, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Estado "stealth": el modelo se presenta como anticipo de un anuncio posterior; su nombre, origen y evaluación pueden cambiar el 28 de noviembre de 2026.
- Riesgo de alucinación: no se documentan técnicas de mitigación ni tasas de error en tareas de razonamiento o visión.
- Sesgos: al no detallarse la composición del dataset, no es posible evaluar sesgos lingüísticos, culturales o de género; la cobertura de dariya puede estar infrarrepresentada frente a inglés y francés.
- Limitaciones de idioma: solo se declaran cuatro lenguas; no hay soporte documentado de castellano ni de otras lenguas peninsulares.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos del modelo base incluidos en el repositorio; conviene revisarlos antes de desplegar en producción.
- Madurez: 57 descargas y ningún "like" en el momento de la ficha; no hay evidencia de uso en producción ni de comunidad que valide su comportamiento.
- Tool calling y agentes: no documentados, por lo que no debería asumirse su disponibilidad en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompiwerAI/YUBA-XV
- Evento Compile '26 (revelación completa): https://www.compiwer.ai/compile
- Cuenta de X del autor: https://x.com/compiwer_ai
- Contacto: hello@compiwer.ai
