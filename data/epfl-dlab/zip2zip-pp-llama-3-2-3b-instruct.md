# epfl-dlab/zip2zip-pp-Llama-3.2-3B-Instruct

## Resumen

zip2zip-pp-Llama-3.2-3B-Instruct es un checkpoint de investigación publicado por el laboratorio epfl-dlab (EPFL) que aplica la técnica Zip2Zip++, una variante de tokenización adaptativa, sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. El objetivo no es tanto ofrecer un modelo de propósito general mejorado como demostrar que un transformer de 3B parámetros puede operar con vocabularios dinámicos que se adaptan al texto de entrada, reduciendo la longitud efectiva de la secuencia y, con ello, el coste computacional de la generación. El checkpoint corresponde al paso de entrenamiento 8000.

El repositorio distingue dos revisiones: `main`, que contiene el checkpoint de entrenamiento original, y `hf`, que es la exportación autocontenida pensada para inferencia con la librería zip2zip (versión 0.2.0 o superior). Esta separación es importante en producción, porque `main` no es una revisión compatible con Transformers ni con el flujo estándar de zip2zip para inferencia; solo debe usarse para reanudar entrenamiento o reproducir la exportación con el repositorio zip2zip-plus-plus.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct (transformer decoder-only de aproximadamente 3.2 mil millones de parámetros, contexto de 128 000 tokens), pero sustituye el tokenizador fijo por un esquema de tokenización adaptativa que construye tokens a partir de fragmentos del texto. Es relevante para investigadores interesados en compresión de secuencias, eficiencia de inferencia y tokenización dinámica, no tanto para despliegues comerciales estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con tokenización adaptativa Zip2Zip++ |
| Parametros totales | ~3,2 mil millones (heredados de Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | no disponible en la informacion proporcionada; el repo ocupa 28,6 GB y la revision `hf` es una exportacion autocontenida para la libreria zip2zip |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Sobre esa base, Zip2Zip++ introduce un mecanismo de tokenización adaptativa: en lugar de un vocabulario fijo predefinido, el modelo construye tokens a partir de fragmentos de texto y los proyecta en el espacio de embeddings, de modo que la secuencia de entrada puede comprimirse dinámicamente según el contenido. Esto reduce el número de posiciones que el transformer debe procesar y, en teoría, mejora el throughput en textos con mucha repetición o estructura predecible.

El checkpoint corresponde al paso de entrenamiento 8000 de un proceso de ajuste sobre el modelo base. La información disponible no detalla el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales más allá del ajuste instruct ya presente en Llama 3.2 3B Instruct. La innovación principal es la tokenización adaptativa Zip2Zip++, que requiere una librería específica (`zip2zip>=0.2.0`) y un tokenizador propio (`Zip2ZipTokenizer`) para funcionar; no es compatible con el pipeline estándar de Transformers sin esa capa.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base, con calidad condicionada por el ajuste instruct de Llama 3.2 3B.
- Razonamiento de propósito general y respuesta a instrucciones, heredado del checkpoint Instruct original.
- Generación de código y matemáticas a nivel de un modelo de 3B parámetros, sin garantías de rendimiento específicas publicadas.
- Tokenización adaptativa: compresión dinámica de secuencias que puede reducir el número de tokens procesados en textos con patrones repetitivos.
- Compatibilidad con la API de zip2zip (`Zip2ZipModel`, `Zip2ZipTokenizer`) para generación con `generate`.
- Soporte de tool calling y function calling: no confirmado en la información disponible; probablemente limitado por el ajuste del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.

## Casos de uso

- Investigación en tokenización adaptativa: el modelo sirve como banco de pruebas para medir el impacto de vocabularios dinámicos en la longitud de secuencia y el coste de inferencia frente a Llama 3.2 3B Instruct con tokenizador fijo.
- Compresión de secuencias en dominios repetitivos: en logs, código con estructuras recurrentes o textos con plantillas, la tokenización Zip2Zip++ puede reducir el número de posiciones procesadas y, con ello, el tiempo de generación.
- Reproducción de experimentos académicos: el repositorio incluye la revisión `main` y el repositorio zip2zip-plus-plus para reanudar entrenamiento o replicar la exportación, lo que facilita la verificación por parte de otros grupos.
- Evaluación comparativa de eficiencia: útil para comparar throughput y calidad entre tokenización fija y adaptativa sobre la misma arquitectura de 3B parámetros.
- Prototipado de pipelines de generación con contexto largo: los 128 000 tokens de contexto heredados permiten probar escenarios de documentos extensos, aunque la calidad real con tokenización adaptativa no está documentada.
- Docencia y formación: ejemplo práctico de cómo modificar el tokenizador de un modelo abierto sin reentrenar desde cero, útil en cursos de NLP y eficiencia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6-7 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo, el consumo crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB, aunque la compatibilidad de cuantización con la librería zip2zip no está documentada.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado; GPUs de 8-12 GB solo con cuantización agresiva.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin cuantización para contextos moderados, y en GPUs de 8 GB con cuantización, siempre que la librería zip2zip lo permita.
- Opciones de despliegue: la vía documentada es la librería zip2zip (`pip install "zip2zip>=0.2.0"`) con `device_map="auto"`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el tokenizador adaptativo requiere soporte específico.
- Latencia y throughput estimados: no disponibles; la tokenización adaptativa podría reducir el número de tokens procesados, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zip2zip-pp-Llama-3.2-3B-Instruct | ~3,2B | 128k | Adaptativa (Zip2Zip++) | llama3.2 | Hugging Face, revision `hf` para inferencia |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2B | 128k | Fija (BPE, ~128k vocab) | llama3.2 | Hugging Face, ampliamente soportado |
| Qwen2.5-3B-Instruct | ~3,1B | 32k (128k en variantes) | Fija (BPE) | Apache 2.0 | Hugging Face, ecosistema amplio |
| Phi-3.5-mini-instruct | ~3,8B | 128k | Fija (BPE) | MIT | Hugging Face, ecosistema amplio |

La comparativa se limita a parámetros y contexto; no hay datos de rendimiento publicados para el modelo Zip2Zip++ que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación: el checkpoint corresponde al paso 8000 de entrenamiento y no se presenta como un modelo listo para producción; la calidad puede ser inferior a la del Llama 3.2 3B Instruct original.
- Dependencia de la librería zip2zip: la inferencia requiere `zip2zip>=0.2.0` y la revisión `hf`; usar `main` con Transformers o con la API estándar no funciona.
- Compatibilidad limitada: no se confirma soporte en vLLM, llama.cpp, Ollama o TGI, lo que restringe su integración en infraestructuras existentes.
- Idiomas soportados no documentados: aunque hereda el multilingüismo de Llama 3.2, no hay evaluación específica con tokenización adaptativa.
- Riesgo de alucinación: inherente a un modelo de 3B parámetros; sin benchmarks publicados no se puede acotar su magnitud.
- Sesgos: heredados del dataset de entrenamiento de Llama 3.2 y del ajuste instruct; no se documentan mitigaciones adicionales.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue comercial.
- Contexto de 128k heredado: no se ha verificado que la tokenización adaptativa mantenga la calidad en ventanas largas; el rendimiento efectivo con contexto extenso es desconocido.
- Sin datos de cuantización: no se documenta si el tokenizador adaptativo funciona correctamente con pesos cuantizados, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epfl-dlab/zip2zip-pp-Llama-3.2-3B-Instruct
- Repositorio zip2zip-plus-plus: https://github.com/epfl-dlab/zip2zip-plus-plus
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
