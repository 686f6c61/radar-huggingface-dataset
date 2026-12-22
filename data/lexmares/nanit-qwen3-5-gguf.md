# LexMares/Nanit-Qwen3.5-GGUF

## Resumen

Nanit-Qwen3.5-GGUF es un repositorio de archivos GGUF cuantizados en Q4_0 que empaqueta cuatro variantes de la familia Qwen3.5 (0.8B, 2B, 4B y 9B) para inferencia local en el navegador mediante Nanit, una herramienta de Friday Labs. Los modelos originales son de Qwen (Alibaba) y la cuantización se atribuye a Unsloth en los metadatos GGUF. El repositorio está pensado para ejecución con backends WebGPU y WebAssembly, lo que permite correr los modelos directamente en el cliente sin servidor dedicado.

El paquete cubre un rango de 0,8 a 9 mil millones de parámetros con ficheros de 436 MB a 5,05 GB, de modo que el usuario descarga únicamente el tamaño que va a ejecutar. La relevancia actual radica en la combinación de licencia Apache 2.0, formato GGUF estándar y soporte WebGPU, que facilita prototipos de texto conversacional en el navegador con modelos pequeños de la familia Qwen3.5.

No se dispone de información sobre arquitectura interna, contexto, idiomas ni datos de entrenamiento en la documentación proporcionada; los datos de esta ficha se limitan a lo publicado en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5) |
| Parametros totales | 752.393.024 (variante 0.8B, según metadatos del Hub); el repositorio agrupa además variantes de 2B, 4B y 9B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni fases de alineación (RLHF/DPO) en la información disponible. Los modelos base pertenecen a la familia Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B y Qwen3.5-9B, desarrollada por Qwen.

La aportación de este repositorio es la distribución de ficheros GGUF cuantizados en Q4_0 para su uso en Nanit. Según la model card, los ficheros de 2B y 4B coinciden con los hashes Q4_0 de Unsloth, mientras que los de 0.8B y 9B son builds probados en Nanit y difieren de los ficheros actuales de Unsloth. El repositorio incluye un fichero SHA256SUMS con el digest de cada GGUF para verificación de integridad.

## Capacidades

- Generación de texto conversacional en local (etiqueta `conversational` en el Hub).
- Ejecución en navegador mediante backends WebGPU y WebAssembly (0.8B y 2B); WebGPU para 4B y 9B.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional en el navegador: la variante 0.8B (436 MB) puede cargarse vía WebGPU o WebAssembly para ofrecer chat local sin envío de datos a un servidor, adecuado para demos y prototipos.
- Playground de pruebas de modelos pequeños: la model card recomienda empezar por 2B en el Nanit Playground para validar respuestas y argumentos de herramientas antes de escalar a 4B o 9B.
- Procesamiento de texto offline en cliente: con 2B (1,21 GB) se puede ejecutar inferencia en equipos con GPU integrada o discreta moderada, útil en entornos con restricciones de conectividad o privacidad.
- Integración en aplicaciones web de terceros: el formato GGUF y la etiqueta `endpoints_compatible` permiten servir el modelo desde endpoints compatibles y consumirlo desde frontends.
- Evaluación de cuantización Q4_0: el repositorio permite comparar el comportamiento de las cuatro escalas (0.8B, 2B, 4B, 9B) en el mismo formato y pipeline, útil para estudios de trade-off calidad/tamaño.
- Verificación de integridad en despliegues: el fichero SHA256SUMS permite validar los binarios descargados antes de cargarlos en producción o en entornos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de fichero son 436 MB (0.8B), 1,21 GB (2B), 2,58 GB (4B) y 5,05 GB (9B), y la model card advierte de que la memoria en ejecución depende además de la longitud de contexto, el navegador y la GPU.
- GPU recomendadas: no disponible. El uso previsto es WebGPU en navegador; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, al menos las variantes 0.8B y 2B por tamaño de fichero; no se detalla hardware mínimo.
- Opciones de despliegue: Nanit (WebGPU y WebAssembly), y en general cualquier runtime compatible con GGUF (llama.cpp, Ollama, vLLM, TGI) aunque no se mencionan explícitamente en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanit-Qwen3.5-GGUF (Qwen3.5-0.8B) | 752.393.024 | no disponible | GGUF Q4_0 | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Unsloth/Qwen3.5-0.8B-GGUF | no disponible | no disponible | GGUF Q4_0 | no disponible | Hugging Face (fuente citada) |
| Unsloth/Qwen3.5-2B-GGUF | no disponible | no disponible | GGUF Q4_0 | no disponible | Hugging Face (fuente citada) |
| Unsloth/Qwen3.5-4B-GGUF | no disponible | no disponible | GGUF Q4_0 | no disponible | Hugging Face (fuente citada) |
| Unsloth/Qwen3.5-9B-GGUF | no disponible | no disponible | GGUF Q4_0 | no disponible | Hugging Face (fuente citada) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la model card recomienda verificar las respuestas generadas y validar los argumentos de herramientas antes de ejecutar acciones.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveat de producción: el repositorio agrupa cuatro modelos independientes; hay que descargar solo el tamaño que se va a ejecutar. Los ficheros de 0.8B y 9B son builds propios de Nanit y difieren de los actuales de Unsloth, por lo que los resultados pueden no ser idénticos a los de la fuente upstream.
- La memoria en ejecución no depende solo del tamaño del fichero: también del contexto, el navegador y la GPU, según advierte la model card.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LexMares/Nanit-Qwen3.5-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF de referencia Unsloth (0.8B): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- GGUF de referencia Unsloth (2B): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- GGUF de referencia Unsloth (4B): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- GGUF de referencia Unsloth (9B): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
