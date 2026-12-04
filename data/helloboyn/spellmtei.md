# helloboyn/spellmtei

## Resumen

spellmtei es un modelo de corrección ortográfica y gramatical para meetei mayek (manipuri), un idioma de la familia tibetano-birmana hablado principalmente en Manipur, India, y escrito con el alfabeto meetei mayek. Lo desarrolla el usuario helloboyn como un ajuste fino (fine-tuning) de google/byt5-small, un modelo encoder-decoder basado en T5 que opera directamente sobre bytes en lugar de tokens de subpalabras. El resultado es un modelo text2text-generation especializado en normalizar texto manipuri con errores ortográficos.

El modelo cuenta con 299.637.760 parámetros y se distribuye en formato safetensors bajo licencia "other" y acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. Su relevancia radica en cubrir una lengua de bajos recursos con un enfoque byte-level, que evita los problemas de vocabulario fragmentado típicos de los tokenizadores entrenados en idiomas mayoritarios. La información pública disponible es muy limitada (4 descargas, 0 likes), por lo que muchos datos técnicos deben marcarse como no disponibles.

Al estar basado en ByT5-small, hereda la arquitectura T5 estándar con encoder y decoder, sin tokenizador de subpalabras: procesa secuencias de bytes UTF-8. Esto lo hace robusto frente a errores tipográficos y variantes ortográficas, pero también implica secuencias más largas y mayor coste computacional por token de texto. El modelo está pensado exclusivamente para manipuri (código de idioma mni) y para la tarea de corrección, no como modelo generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) con tokenización byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ByT5-small soporta hasta 1024 bytes de entrada/salida en su configuración original; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | mni (meetei mayek / manipuri) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Modelo base | google/byt5-small |
| Tamano del repo | 1.2 GB |
| Pipeline | text2text-generation / text-generation |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, una variante de T5 que sustituye el tokenizador de subpalabras por una codificación directa de bytes UTF-8. La arquitectura es un transformer encoder-decoder estándar con atención completa, adaptada para recibir y emitir secuencias de bytes. Esta elección es especialmente adecuada para lenguas de bajos recursos como el manipuri, porque elimina la dependencia de un vocabulario entrenado en corpus mayoritarios y permite representar cualquier carácter del alfabeto meetei mayek sin tokens desconocidos.

No se dispone de información publicada sobre el volumen de datos de entrenamiento, la composición del corpus de ajuste fino, ni sobre si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se documentan innovaciones técnicas adicionales más allá de la herencia byte-level de ByT5. El ajuste parece orientado a una tarea supervisada de corrección (texto erróneo como entrada, texto corregido como salida), pero los detalles del dataset no están disponibles.

## Capacidades

- Corrección ortográfica de texto en meetei mayek (manipuri): recibe una frase con errores y devuelve la versión normalizada.
- Corrección gramatical básica dentro de la misma tarea text2text.
- Robustez frente a errores tipográficos gracias a la tokenización byte-level, que no falla ante caracteres fuera de vocabulario.
- Generación de texto condicionada a la tarea de corrección (no es un modelo conversacional general).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking o razonamiento explícito: no disponible.

## Casos de uso

- Normalización de corpus en manipuri: antes de entrenar otros modelos o construir índices de búsqueda, se pasa el texto por spellmtei para eliminar variantes ortográficas y errores tipográficos, mejorando la calidad del dataset.
- Edición y publicación de contenido en meetei mayek: revisión automática de artículos, blogs o documentos antes de su publicación, reduciendo erratas en un idioma con escasa cobertura de correctores comerciales.
- Preprocesado en pipelines de OCR: tras digitalizar documentos en escritura meetei mayek, el modelo corrige los errores de reconocimiento de caracteres antes de almacenar el texto.
- Herramientas de escritura para hablantes nativos: integración en editores o correctores de texto que ofrezcan sugerencias de normalización en manipuri, un nicho prácticamente sin herramientas disponibles.
- Investigación lingüística: generación de pares erróneo-corregido para estudiar patrones ortográficos del manipuri y evaluar la variabilidad de la escritura meetei mayek.
- Enseñanza del idioma: apoyo a estudiantes que cometen errores ortográficos, mostrando la forma correcta de una frase mediante la salida del modelo.
- Limpieza de datos para proyectos de traducción automática: normalizar el lado manipuri de corpus paralelos antes de entrenar sistemas de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, más memoria para activaciones y caché; en la práctica, 2-3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos; 1,5-2 GB con activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (el repo es endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles; por el tamaño (300M parámetros) y la tokenización byte-level, se espera una latencia de decenas de milisegundos por frase corta en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| helloboyn/spellmtei | 299,6 M | no disponible | mni | other (gated) | Hugging Face, acceso restringido |
| google/byt5-small | 299,6 M | 1024 bytes | multilingüe (byte-level) | Apache 2.0 | Hugging Face, abierto |
| google/mt5-small | 300 M | 512 tokens | multilingüe (incluye mni parcialmente) | Apache 2.0 | Hugging Face, abierto |
| google/t5-small | 60 M | 512 tokens | inglés principalmente | Apache 2.0 | Hugging Face, abierto |

La comparación más directa es con byt5-small, del que hereda arquitectura y tamaño; la diferencia es el ajuste específico para corrección en manipuri. Frente a mt5-small, la ventaja del enfoque byte-level es la cobertura completa del alfabeto meetei mayek sin tokens desconocidos, a costa de secuencias más largas. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del autor en Hugging Face antes de descargar los pesos; no es un modelo de uso inmediato.
- Licencia "other" sin texto detallado disponible: no se puede confirmar si se permite uso comercial; hay que revisar las condiciones del repositorio antes de integrarlo en producción.
- Especialización estrecha: está entrenado para corrección en manipuri; su uso como generador de texto general producirá resultados pobres.
- Riesgo de alucinación: como todo modelo generativo, puede reescribir frases más allá de la corrección ortográfica o introducir cambios no deseados; conviene validar las salidas en tareas críticas.
- Sesgos: no documentados, pero al derivar de un modelo entrenado mayoritariamente con datos multilingües, puede reflejar sesgos de esos corpus.
- Cobertura limitada a un solo idioma y a la escritura meetei mayek; no se ha verificado su comportamiento con variantes dialectales o con texto en alfabeto bengalí usado también para manipuri.
- Sin benchmarks publicados ni documentación de entrenamiento: difícil evaluar su calidad objetiva antes de probarlo.
- Tokenización byte-level: secuencias de entrada y salida más largas que con tokenizadores de subpalabras, lo que puede limitar la longitud práctica de las frases corregidas.
- Comunidad muy pequeña (4 descargas, 0 likes): sin validación externa ni mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloboyn/spellmtei
- Modelo base google/byt5-small: https://huggingface.co/google/byt5-small
- Paper de ByT5 (Xue et al., 2021): https://arxiv.org/abs/2105.13626
- Paper de T5 (Raffel et al., 2019): https://arxiv.org/abs/1910.10683
