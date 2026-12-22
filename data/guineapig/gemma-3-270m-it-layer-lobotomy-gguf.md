# guineapig/gemma-3-270m-it-layer-lobotomy-GGUF

## Resumen

`guineapig/gemma-3-270m-it-layer-lobotomy-GGUF` es una conversión a GGUF del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario guineapig como artefacto de soporte para la demo web "Layer Lobotomy", que ejecuta el modelo en WebAssembly con una compuerta aplicada a cada capa del transformer. No es un modelo nuevo ni un ajuste fino: los pesos son los originales de Gemma 3 270M IT, convertidos de safetensors a GGUF y cuantizados a Q8_0.

El interés de esta publicación es práctico: ofrece un GGUF de 268 millones de parámetros, cuantizado a 8 bits, pensado para inferencia en navegador mediante WASM. El repositorio ocupa 0,3 GB e incluye el fichero GGUF y el `tokenizer.json` original comprimido en gzip. Al derivar de Gemma 3, hereda la licencia Gemma y sus restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), segun el modelo base |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (embeddings de tokens tambien en Q8_0) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (fichero `gemma-3-270m-it-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-270m-it`, un transformer denso de 268 millones de parámetros de la familia Gemma 3, en su variante instruction-tuned. El autor de esta publicación no ha realizado ajuste fino ni modificado los pesos: el proceso descrito es únicamente de conversión y cuantización.

La cadena de transformación documentada es la siguiente: conversión de safetensors a GGUF con `convert_hf_to_gguf.py` de llama.cpp en precisión F32, cuantización a Q8_0 con `llama-quantize` (incluidos los embeddings de tokens), y eliminación de los metadatos `tokenizer.*` del GGUF. El `tokenizer.json` original se distribuye aparte, comprimido con gzip y sin cambios de contenido. Como consecuencia de la cuantización, los valores numéricos de los pesos difieren de los originales, aunque la arquitectura y el número de parámetros son idénticos. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en modo instrucción, heredadas del modelo base `gemma-3-270m-it`.
- Ejecución en navegador mediante WebAssembly, con compuertas por capa del transformer en la demo Layer Lobotomy.
- Inferencia local con llama.cpp y herramientas compatibles con GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling o multilingüismo: no disponibles en la información proporcionada para este artefacto.

## Casos de uso

- Demostración educativa de interpretabilidad: la demo Layer Lobotomy usa este GGUF para activar o desactivar capas individuales del transformer en el navegador, permitiendo observar cómo cambia la salida al "lobotomizar" capas concretas.
- Inferencia en el navegador sin servidor: el formato GGUF Q8_0 y el tamaño de 0,3 GB permiten cargar el modelo en WebAssembly para prototipos de chat o autocompletado que se ejecutan íntegramente en el cliente.
- Pruebas de cuantización: sirve como referencia para comparar la calidad de Q8_0 frente a los pesos safetensors originales en un modelo pequeño, útil en experimentos de evaluación de cuantización.
- Prototipado rápido en local: con llama.cpp u Ollama, el GGUF permite levantar un endpoint de generación de texto en máquinas sin GPU dedicada para pruebas de integración.
- Docencia y talleres sobre LLM: un modelo de 268 millones de parámetros en un solo fichero facilita explicar tokenización, cuantización y arquitectura transformer en entornos con recursos limitados.
- Base para experimentos de poda o ablación: al estar los pesos en GGUF y el tokenizador separado, es sencillo manipular metadatos o capas en pipelines de investigación sobre comportamiento de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para el fichero Q8_0, más la sobrecarga de contexto y del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integradas. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y runtimes GGUF compatibles; la demo Layer Lobotomy lo ejecuta en WebAssembly en el navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| guineapig/gemma-3-270m-it-layer-lobotomy-GGUF | 268 M | No disponible | Gemma | GGUF Q8_0 | Conversion del base, tokenizer separado en gzip |
| google/gemma-3-270m-it | 268 M | No disponible | Gemma | safetensors | Modelo base original de Google |
| Otros GGUF de Gemma 3 270M IT | 268 M | No disponible | Gemma | GGUF | Conversiones equivalentes sin el recorte de metadatos del tokenizer |

La diferencia frente al modelo base es exclusivamente de formato y empaquetado: misma arquitectura, mismos parámetros y misma licencia. Frente a otras conversiones GGUF del mismo modelo, esta variante se distingue por eliminar los metadatos `tokenizer.*` del GGUF y distribuir el tokenizador como fichero gzip aparte, un requisito específico de la demo WASM.

## Limitaciones y advertencias

- Los pesos están cuantizados a Q8_0, por lo que los valores difieren de los originales en safetensors; puede haber una degradación menor de calidad frente al modelo base.
- El GGUF no incluye metadatos de tokenizador (`tokenizer.*` eliminados); es necesario cargar `tokenizer.json.gz` por separado, lo que complica su uso directo en herramientas que esperan el tokenizador embebido.
- Licencia Gemma: el uso y la redistribución están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, que deben transmitirse a terceros.
- El autor declara no estar afiliado ni respaldado por Google.
- Con 268 millones de parámetros, la capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparación con modelos de mayor tamaño; el riesgo de alucinación es relevante en tareas abiertas.
- No hay información disponible sobre idiomas soportados, longitud de contexto efectiva ni sesgos conocidos específicos de esta conversión.
- Publicación con muy poca tracción (19 descargas, 0 likes) y sin pipeline declarado; conviene verificar la integridad del fichero antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/guineapig/gemma-3-270m-it-layer-lobotomy-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Demo Layer Lobotomy: https://kunpai.space/projects/layer-lobotomy
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use
