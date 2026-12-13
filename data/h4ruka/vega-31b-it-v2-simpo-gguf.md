# h4ruka/Vega-31B-it-v2-SimPO-GGUF

## Resumen

Vega-31B-it-v2-SimPO-GGUF es la versión cuantizada en formato GGUF del modelo h4ruka/Vega-31B-it-v2-SimPO, publicado por el usuario h4ruka. Se trata de una conversión text-only en la que se ha eliminado la torre de visión del modelo original, de modo que solo quedan los pesos del decoder de lenguaje. El modelo se apoya en la arquitectura Gemma (etiquetada como "gemma4" en los tags del repositorio) y cuenta con aproximadamente 30.700 millones de parámetros totales.

La relevancia de esta publicación es fundamentalmente práctica: ofrece dos cuantizaciones listas para usar con llama.cpp y entornos compatibles con GGUF, lo que permite ejecutar un modelo de ~31B en hardware modesto. Concretamente, la variante Q6_K ocupa 25,20 GB y está pensada para caber en 2x T4 con 32 GB de VRAM total usando caché KV en FP16, mientras que la Q8_0 (32,64 GB) sirve como referencia casi sin pérdida.

El modelo está orientado a generación de texto conversacional y roleplay, con etiqueta de idioma japonés en los metadatos. La ficha del modelo base no proporciona detalles sobre datos de entrenamiento, benchmarks ni composición del corpus, por lo que buena parte de las especificaciones técnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma (tag "gemma4"); detalles no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (25,20 GB) y Q8_0 (32,64 GB) |
| Idiomas soportados | Japones (tag explicito); resto no disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma, según el tag "gemma4" del repositorio y la licencia Gemma asociada. La versión publicada aquí es una cuantización GGUF realizada con llama.cpp (implícito por el formato y la nomenclatura Q6_K/Q8_0) que excluye la torre de visión del modelo original, convirtiéndolo en text-only. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF o DPO.

El sufijo "SimPO" en el nombre sugiere que el modelo base fue ajustado mediante Simple Preference Optimization, una variante de optimización de preferencias sin modelo de referencia. Sin embargo, la model card no detalla el proceso de alineamiento, los datos de preferencia utilizados ni las innovaciones técnicas del entrenamiento. Tampoco se documenta la longitud de contexto nativa del modelo base, dato relevante para planificar despliegues.

## Capacidades

- Generación de texto conversacional en formato multi-turno, orientada a diálogo y roleplay.
- Soporte de idioma japonés según los tags del repositorio; el resto de idiomas no está documentado.
- Funcionamiento text-only: la torre de visión ha sido eliminada en esta cuantización, por lo que no procesa imágenes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.
- Compatible con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estándar.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo está etiquetado explícitamente para roleplay y conversación, por lo que puede usarse para construir chatbots de personaje con memoria de conversación, siempre que se valide la longitud de contexto real.
- Asistente conversacional en japonés: al estar etiquetado como modelo japonés, encaja en productos de atención al usuario dirigidos al mercado nipón, con la ventaja de ejecutarse en local sin depender de APIs externas.
- Despliegue en infraestructura modesta: la variante Q6_K (25,20 GB) está dimensionada para 2x T4 con 32 GB de VRAM, lo que permite servir el modelo en instancias cloud económicas o en estaciones de trabajo con dos GPU de gama media.
- Prototipado e investigación de alineamiento: al ser una cuantización de un modelo ajustado con SimPO, sirve para experimentar con técnicas de preferencia en entornos con recursos limitados usando llama.cpp.
- Generación de texto creativo y narrativa: el perfil de roleplay y el tamaño de 31B permiten producir textos largos y coherentes en tareas de escritura asistida, con la ventaja de la inferencia local.
- Evaluación comparativa de cuantizaciones: disponer de Q6_K y Q8_0 del mismo modelo permite medir la degradación de calidad entre 6 y 8 bits en tareas de diálogo, útil para calibrar compromisos de memoria y fidelidad.
- Integración en aplicaciones de escritorio offline: el formato GGUF es compatible con llama.cpp y derivados, lo que facilita empaquetar el modelo en herramientas de escritorio sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q6_K requiere unos 25,20 GB de pesos más la caché KV; el autor indica que cabe en 2x T4 (32 GB totales) con caché KV en FP16. Q8_0 ocupa 32,64 GB solo en pesos, por lo que necesita al menos 40 GB de VRAM sumando caché.
- GPU recomendadas: 2x NVIDIA T4 (16 GB cada una) para Q6_K según el autor; para Q8_0 se necesitan GPUs con 40-48 GB o más (A100 40/80 GB, H100, o reparto en varias GPU).
- GPU de consumo: Q6_K no cabe en una RTX 4090 (24 GB) solo con pesos; sería necesario offloading parcial a CPU/RAM. Q8_0 tampoco cabe en consumer de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo endpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vega-31B-it-v2-SimPO-GGUF | ~30,7B | No disponible | Gemma | GGUF (Q6_K, Q8_0) | Text-only, orientado a roleplay y japones |
| Modelo base Vega-31B-it-v2-SimPO | ~30,7B | No disponible | Gemma | Safetensors | Incluye torre de vision |
| Alternativas de ~30B de la familia Gemma | No disponible | No disponible | Gemma | Safetensors/GGUF | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La cuantizacion elimina la torre de vision: el modelo no puede procesar imágenes, a diferencia del modelo base.
- La Q6_K introduce pérdida de precisión respecto a los pesos originales; la Q8_0 se presenta como referencia casi sin pérdida, pero sigue siendo una conversión.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- El soporte idiomático documentado se limita al japonés; el rendimiento en castellano u otros idiomas no está verificado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los Gemma Terms of Use antes de un despliegue en producción.
- El repositorio no tiene descargas ni likes y fue creado recientemente, por lo que no existe validación comunitaria de la calidad de la cuantización.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con conversaciones largas o RAG.
- El tamaño de 31B implica costes de inferencia considerables; no es adecuado para entornos con VRAM inferior a 32 GB sin offloading.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO-GGUF
- Modelo base: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO
- Licencia Gemma: https://ai.google.dev/gemma/terms
