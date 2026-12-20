# kfrancesco1/LoomNano-10M

## Resumen

LoomNano-10M es un modelo de lenguaje a nivel de caracter entrenado desde cero por kfrancesco1 (Kai Cianflone) sobre la arquitectura Llama. Con 10.034.304 parámetros, 6 capas, anchura 384 y 6 cabezas de atención, su objetivo no es competir con modelos de propósito general, sino demostrar que un transformer muy pequeño puede aprender a predecir el siguiente carácter de forma coherente cuando se entrena con un corpus acotado y homogéneo.

El modelo se entrenó con nueve obras de Arthur Conan Doyle obtenidas de Project Gutenberg, lo que suma 3.429.203 caracteres tras normalización. Cada carácter ocupa un token, de modo que el vocabulario es de tipo carácter y el contexto práctico se limita a 128 caracteres. Los pesos están en FP32 y el paquete se carga con Transformers sin código personalizado, lo que facilita su reproducción en CPU.

Su relevancia es principalmente educativa y experimental: sirve como referencia mínima para estudiar entrenamiento de transformers, tokenización a nivel de carácter y evaluación con métricas de bits por carácter (BPC). No está pensado para producción ni para tareas de razonamiento o generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (6 capas, anchura 384, 6 cabezas) |
| Parametros totales | 10.034.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 6 capas, dimensión de modelo de 384 y 6 cabezas de atención, totalizando 10.034.304 parámetros. La tokenización es a nivel de carácter: cada carácter ASCII imprimible y cada salto de línea constituyen un token, por lo que el vocabulario es muy reducido y el contexto útil se fija en 128 caracteres. Los pesos se distribuyen en FP32 y el modelo se carga con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers sin `trust_remote_code`.

El entrenamiento se realizó desde cero sobre texto normalizado de nueve obras de Arthur Conan Doyle: las diez primeras historias de *The Adventures of Sherlock Holmes* (457.397 caracteres), más *A Study in Scarlet*, *The Sign of the Four*, *The Hound of the Baskervilles*, *The Valley of Fear*, *The Memoirs of Sherlock Holmes*, *The Return of Sherlock Holmes*, *His Last Bow* y *The Lost World*, que añaden 2.971.806 caracteres, para un total de 3.429.203. La historia XI de *The Adventures of Sherlock Holmes* se usó como validación y la historia XII, *The Copper Beeches*, como test. El checkpoint se seleccionó por pérdida de validación en el paso 4.300. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto a nivel de carácter: continúa una secuencia carácter a carácter prediciendo el siguiente símbolo más probable.
- Modo de generación determinista (`do_sample=False`) y muestreo configurable mediante la API de `generate` de Transformers.
- Procesamiento de texto en inglés exclusivamente, con entrada restringida a caracteres ASCII imprimibles y saltos de línea.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe nula más allá del inglés.

## Casos de uso

- Docencia y experimentación con transformers: el modelo permite reproducir en CPU un pipeline completo de entrenamiento y generación carácter a carácter, útil para cursos de aprendizaje profundo.
- Estudio de tokenización a nivel de carácter: sirve para comparar el comportamiento de vocabularios de caracteres frente a tokenizadores BPE o SentencePiece en corpus pequeños.
- Evaluación con métricas de bits por carácter (BPC): el resultado publicado de 1,6283 BPC sobre *The Copper Beeches* actúa como línea base reproducible para experimentos de compresión de texto.
- Generación de continuaciones de estilo victoriano: al haberse entrenado con obras de Conan Doyle, puede producir fragmentos con esa estética para demostraciones o prototipos creativos.
- Pruebas de infraestructura de inferencia: su tamaño reducido lo convierte en un caso de prueba ligero para validar despliegues con Transformers, text-generation-inference o endpoints compatibles.
- Análisis de overfitting y generalización: la separación entre validación (historia XI) y test (historia XII) permite estudiar cómo generaliza un modelo pequeño a textos no vistos del mismo autor.
- Referencia para modelos "nano": útil como punto de partida para comparar arquitecturas mínimas en investigaciones sobre scaling laws en rangos de 1M a 10M de parámetros.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Bits por caracter (BPC) | 1,6283 | The Copper Beeches (53.030 predicciones) |
| Aciertos del primer token predicho | 34.871 de 53.030 | The Copper Beeches |
| Contexto de evaluación | 128 caracteres | Reinicio de contexto cada 128 predicciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (10M parámetros × 4 bytes ≈ 40 MB de pesos más overhead).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe holgadamente en cualquier GPU consumer, desde GTX 1050 hasta RTX 4090, y también en Raspberry Pi.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (el tag `text-generation-inference` está presente) y endpoints compatibles. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomNano-10M | 10.034.304 | 128 caracteres | Caracter | Apache 2.0 | Hugging Face |
| LoomNano-1M | no disponible | no disponible | Caracter | no disponible | Referenciado por el autor |
| GPT-2 small | 124M | 1.024 tokens | BPE | MIT | Hugging Face |
| TinyStories-1M | ~1M | 2.048 tokens | BPE | MIT | Hugging Face |

La comparación con LoomNano-1M solo se menciona cualitativamente en la model card: LoomNano-10M entrenó más tiempo y con más libros, por lo que la diferencia de BPC no aísla el efecto del tamaño. Frente a GPT-2 small o TinyStories, LoomNano-10M es dos órdenes de magnitud menor y con contexto mucho más corto, pero su licencia Apache 2.0 y su simplicidad lo hacen adecuado para experimentación educativa.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo puede reproducir estereotipos presentes en las obras de Conan Doyle del siglo XIX.
- Riesgo de alucinación: al ser un modelo de continuación de texto, puede dar respuestas poco fiables a preguntas y perder el hilo de una frase.
- Limitación de contexto: solo 128 caracteres, lo que impide mantener coherencia más allá de unas pocas frases.
- Limitación de idioma: entrenado exclusivamente en inglés; no generaliza a otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su calidad y tamaño.
- Caveat para producción: el modelo repite pasajes con frecuencia y no está alineado; no debe usarse en aplicaciones donde se espere precisión factual.
- El paquete no incluye los libros de entrenamiento; los enlaces a Project Gutenberg se proporcionan por separado.
- La evaluación se limita a una única historia de un único autor, por lo que las métricas no son representativas de un dominio amplio.

## Enlaces

- Hugging Face: https://huggingface.co/kfrancesco1/LoomNano-10M
- The Adventures of Sherlock Holmes (Project Gutenberg): https://www.gutenberg.org/ebooks/1661
- A Study in Scarlet: https://www.gutenberg.org/ebooks/244
- The Sign of the Four: https://www.gutenberg.org/ebooks/2097
- The Hound of the Baskervilles: https://www.gutenberg.org/ebooks/2852
- The Valley of Fear: https://www.gutenberg.org/ebooks/3289
- The Memoirs of Sherlock Holmes: https://www.gutenberg.org/ebooks/834
- The Return of Sherlock Holmes: https://www.gutenberg.org/ebooks/108
- His Last Bow: https://www.gutenberg.org/ebooks/2350
- The Lost World: https://www.gutenberg.org/ebooks/139
