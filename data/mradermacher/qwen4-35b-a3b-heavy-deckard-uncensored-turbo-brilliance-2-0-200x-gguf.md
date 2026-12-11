# mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF

## Resumen

El repositorio `mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF` es una publicación de cuantizaciones estáticas en formato GGUF de un modelo base alojado por el usuario DavidAU. El nombre sugiere un modelo derivado de la familia Qwen con arquitectura MoE (35B totales, 3B activos), si bien el dato real de parámetros en safetensors asciende a 56.376.690.560 (unos 56,4 mil millones), lo que no coincide con la nomenclatura del título. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

La función de este repositorio no es la de un modelo original, sino la de ofrecer pesos cuantizados listos para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). El autor, mradermacher, es conocido por publicar de forma sistemática versiones GGUF de modelos de terceros con múltiples niveles de cuantización, lo que facilita la inferencia en hardware de consumo.

La relevancia de esta ficha es limitada pero concreta: permite evaluar si el modelo subyacente (un fine-tune "uncensored" con supuestas mejoras de razonamiento y conversación) es adecuado para un caso de uso determinado, y qué nivel de cuantización elegir según la VRAM disponible. No hay información publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE tipo Qwen, sin confirmar) |
| Parametros totales | 56.376.690.560 (dato real de safetensors; el nombre indica "35B-A3B") |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base. El nombre del repositorio apunta a un modelo de la familia Qwen con mezcla de expertos (MoE), con 35B parámetros totales y 3B activos, pero el recuento real de parámetros en safetensors (56,4B) contradice esa cifra. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

El único dato técnico verificable procede de los metadatos de cuantización: se han generado cuantizaciones estáticas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversión desde pesos Hugging Face a GGUF con cuantización por tensor de salida. El sufijo "200x" del nombre sugiere un merge o fine-tune intensivo, pero no hay documentación que lo respalde.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Modo "uncensored": el nombre sugiere que se han reducido o eliminado los filtros de rechazo, aunque no hay documentación que detalle el método.
- Razonamiento y mejoras "Turbo-Brilliance": el nombre indica supuestas mejoras de razonamiento, sin datos que lo verifiquen.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales sin filtros: el modelo puede emplearse en entornos de investigación donde se requiera generar respuestas sin rechazos, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y VRAM.
- Despliegue local en estación de trabajo: con cuantizaciones Q3_K_M o Q4_K_S, el modelo puede ejecutarse en GPUs de consumo de 24 GB (RTX 3090/4090) mediante llama.cpp u Ollama, aunque el tamaño real de 56,4B exige comprobar el ajuste en VRAM.
- Generación creativa y escritura asistida: el perfil conversacional y el énfasis en "brilliance" lo hacen apto para tareas de redacción y lluvia de ideas en local, sin dependencia de API.
- Evaluación comparativa de fine-tunes: sirve como sujeto de prueba en estudios sobre el efecto de merges y fine-tunes "uncensored" en la calidad de respuesta.
- Servicio en Inference Endpoints: el tag `endpoints_compatible` permite desplegarlo como endpoint gestionado para pruebas de integración con aplicaciones cliente.
- Experimentación con cuantización: el repositorio ofrece 12 variantes de cuantización, útil para medir la degradación de calidad entre Q2_K y Q8_0 en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~56,4B parámetros, las cuantizaciones Q4_K_M ocupan aproximadamente 32-34 GB, Q5_K_M en torno a 38-40 GB, Q6_K unos 46 GB y Q8_0 cerca de 60 GB. Las cuantizaciones Q2_K y Q3_K_S podrían situarse en el rango de 20-26 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); A100 40 GB o dos RTX 4090 para Q4_K_M y Q5_K_M.
- GPU de consumo: una RTX 4090 (24 GB) solo admitiría las cuantizaciones más bajas (Q2_K, Q3_K_S) con posible offload parcial a CPU; no es un modelo cómodo para GPU de consumo única.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (GGUF de DavidAU) | 56,4B (según safetensors) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Mixtral-8x7B-Instruct | 46,7B (12,9B activos) | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Llama-3.1-70B-Instruct | 70,6B | 131.072 tokens | Llama 3.1 Community | safetensors, GGUF | Hugging Face, Ollama |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. Los modelos alternativos se incluyen por tamaño y categoría, no por equivalencia funcional demostrada.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B-A3B) y el recuento real de parámetros (56,4B): planificar el hardware según el dato de safetensors, no según el título.
- Ausencia total de model card sustantiva: no hay información sobre entrenamiento, datos, sesgos ni evaluación.
- Riesgo elevado de alucinación: sin benchmarks ni documentación, no hay garantía de calidad factual.
- El calificativo "uncensored" implica que el modelo puede generar contenido no filtrado; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Licencia no disponible: no se puede confirmar el uso comercial; tratar como restrictivo hasta verificar el modelo base.
- Idiomas no documentados: no asumir soporte multilingüe.
- Contexto no documentado: no planificar ventanas largas sin verificar el valor real en el modelo base.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria; el riesgo de pesos corruptos o mal convertidos no es despreciable.
- El nombre "200x" y "Brilliance" son marcas comerciales del autor sin respaldo técnico verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base referenciado: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
