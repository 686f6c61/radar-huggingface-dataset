# flintglass/Gemma-4-E4B-PrismDuckDB-GGUF

## Resumen

Gemma-4-E4B-PrismDuckDB es un ajuste fino con LoRA de propósito específico sobre el modelo instructivo google/gemma-4-e4b-it, publicado por el usuario flintglass. Su objetivo es la generación de SQL analítico moderno orientado a DuckDB: consultas con sintaxis avanzada como ASOF JOIN, QUALIFY, funciones de ventana y agregaciones complejas sobre esquemas analíticos en memoria. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismDuckDB-Hard-Corpus (3.200 muestras de entrenamiento, 300 de validación y 500 de test retenido), con verificación real de cada consulta ejecutándola contra DuckDB, incluidos casos adversariales con nulos, empates exactos, joins sin coincidencia, timestamps límite y claves duplicadas. El autor declara una mejora de 19,60 % a 37,60 % de Pass@1 en el conjunto hard_test respecto al modelo base, con una reducción del 29,2 % en tokens de salida medios (de 752,6 a 532,9). Esta distribución GGUF cuantizada en Q4_K_M (4,94 GB) está pensada para ejecución local mediante llama.cpp y Ollama. Los pesos completos declarados en el Hub suman 7.463.013.674 parámetros y el repositorio ocupa 5,3 GB. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-4-e4b-it (familia Gemma 4 con mezcla de expertos, según la denominación E4B/A4B del autor); detalles exactos de capas no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | No disponible (el modelo base se denomina E4B y el generador de datos A4B, lo que sugiere una arquitectura MoE con aproximadamente 4.000 millones activos, pero el dato exacto no está publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única distribución publicada, 4,94 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M); el adaptador LoRA de origen se publica por separado en flintglass/Gemma-4-E4B-PrismDuckDB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un instructivo de la familia Gemma 4, y se especializa mediante un adaptador LoRA PEFT publicado en el repositorio flintglass/Gemma-4-E4B-PrismDuckDB. La distribución de este repositorio es una conversión a GGUF con cuantización Q4_K_M, orientada a inferencia local con llama.cpp y Ollama.

El entrenamiento se realizó únicamente sobre el corpus flintglass/PrismDuckDB-Hard-Corpus, que el autor describe como sintetizado con google/gemma-4-26b-a4b-it y verificado en vivo con DuckDB. El corpus se divide en 3.200 muestras de entrenamiento, 300 de validación y 500 de test retenido denominado hard_test. La validación de cada consulta se hizo ejecutándola contra bases de datos semilla visibles y contra bases de datos ocultas adversariales que incluyen nulos, empates exactos, joins sin coincidencia, timestamps en los límites y claves duplicadas. La selección de checkpoint se hizo estrictamente sobre validación, con best_epoch=2 según la model card. No se documenta el uso de RLHF ni de DPO en la información disponible.

## Capacidades

- Generación de SQL analítico avanzado para DuckDB, incluyendo ASOF JOIN, QUALIFY, funciones de ventana y agregaciones complejas.
- Resolución de consultas sobre esquemas analíticos en memoria con casos límite: nulos, empates exactos, joins sin coincidencia, timestamps en los bordes y claves duplicadas.
- Reducción de verbosidad: el autor reporta 532,9 tokens de salida medios frente a 752,6 del modelo base en el conjunto hard_test.
- Soporte declarado de endpoints compatibles (tag endpoints_compatible) y uso conversacional (tag conversational).
- Ejecución local mediante llama.cpp (llama-cli) y Ollama (ollama run hf.co/...).
- Generación de texto general heredada del modelo base instructivo, aunque el ajuste está orientado a SQL analítico.
- Tool calling, razonamiento multi-paso y capacidades multimodales o multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de consultas de atribución de conversión: el modelo está ajustado específicamente para escribir consultas con ASOF JOIN y QUALIFY que calculan la última conversión por cliente, caso que el propio autor propone como ejemplo de uso.
- Limpieza y validación de pipelines analíticos: puede redactar consultas que detectan nulos, duplicados y claves sin coincidencia en tablas de hechos antes de cargarlas en un almacén, gracias a su entrenamiento sobre casos adversariales.
- Aceleración de análisis exploratorio en DuckDB: al ejecutarse en local con Ollama o llama.cpp, permite generar y refinar consultas sobre ficheros Parquet o tablas en memoria sin enviar datos a servicios externos.
- Asistencia a ingenieros de datos en revisión de SQL: el modelo produce consultas más breves (reducción del 29,2 % en tokens) y puede servir para proponer alternativas con sintaxis idiomática de DuckDB.
- Integración en herramientas de desarrollo con soporte de endpoints compatibles: el GGUF puede exponerse mediante una API compatible con OpenAI (a través de llama.cpp u Ollama) para alimentar asistentes de SQL dentro de editores o notebooks.
- Educación y formación en SQL analítico: permite explicar y reescribir consultas complejas con funciones de ventana y joins temporales en entornos docentes sin infraestructura GPU dedicada.
- Prototipado de motores de recomendación sobre datos tabulares: puede generar consultas de cohortes, retención y atribución sobre bases DuckDB en memoria durante fases de experimentación.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al conjunto hard_test (n=500) y comparan el modelo ajustado con el modelo base y con varios modelos de referencia, todos evaluados con la misma metodología de ejecución en DuckDB:

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismDuckDB (efectivo 4.5B) | 37,60 % | 77,6 % | 51,6 % | 37,6 % | 532,9 |
| Gemma-4-31B-IT | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| GPT-OSS-120B | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| DeepSeek-V3.2 | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B (identificado como qwen/qwen3.5-27b en la model card) | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| google/gemma-4-e4b-it (base sin ajustar) | 19,60 % | 50,8 % | 31,8 % | 19,6 % | 752,6 |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 4,94 GB; con la caché KV y el contexto habitual, se recomienda disponer de al menos 6-8 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A10, L4, A100 o H100; el modelo cabe también en GPU de 8 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 o superiores). También puede ejecutarse en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), Ollama (ollama run hf.co/...), servidores compatibles con OpenAI mediante llama.cpp, y cualquier runtime que acepte GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La reducción del 29,2 % en tokens de salida medios respecto al base (532,9 frente a 752,6) implica una mejora proporcional en tiempo de generación a igual velocidad por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Pass@1 DuckDB (hard_test) | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismDuckDB | 7.463.013.674 (efectivo ~4,5B) | No disponible | Apache-2.0 | 37,60 % | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-e4b-it (base) | No disponible | No disponible | Apache-2.0 (familia Gemma) | 19,60 % | Hugging Face |
| google/gemma-4-31b-it | No disponible | No disponible | No disponible | 37,40 % | Hugging Face |
| openai/gpt-oss-120b | No disponible | No disponible | No disponible | 33,80 % | Hugging Face |
| deepseek/deepseek-v3.2 | No disponible | No disponible | No disponible | 33,20 % | Hugging Face |
| qwen/qwen3.5-27b | No disponible | No disponible | No disponible | 32,20 % | Hugging Face |
| qwen/qwen3.6-35b-a3b | No disponible | No disponible | No disponible | 28,20 % | Hugging Face |

La comparativa no incluye longitud de contexto ni cuantizaciones de los modelos alternativos porque no figuran en la información proporcionada. En términos de rendimiento específico en SQL analítico DuckDB, el modelo ajustado empata prácticamente con Gemma-4-31B-IT (37,60 % frente a 37,40 %) con un modelo efectivo del orden de 4,5B y un fichero de 4,94 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo base entrenado con datos generales, puede heredar los sesgos de este.
- Riesgo de alucinación: como cualquier modelo de generación de SQL, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; el autor solo garantiza la verificación en el corpus de evaluación, no en esquemas del usuario. Se recomienda ejecutar y validar cada consulta contra el esquema real.
- Distribución sintética: el propio autor advierte que los benchmarks se limitan a esquemas analíticos en memoria; el I/O externo a S3 o Parquet y las extensiones de DuckDB quedan fuera de la distribución evaluada, por lo que el rendimiento en esos escenarios no está garantizado.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están publicados; no se debe asumir cobertura multilingüe ni una ventana concreta sin verificarlo.
- Restricciones de licencia: la licencia declarada es Apache-2.0, pero el modelo base es de Google; conviene revisar los términos de la familia Gemma 4 aplicables al modelo base antes de un uso comercial.
- Madurez: el repositorio se creó y actualizó el 2026-12-27 con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa por parte de la comunidad. El nombre de Qwen3.8-27B en la model card apunta a qwen/qwen3.5-27b, lo que indica cierta imprecisión documental a tener en cuenta.
- Cuantización única: solo se ofrece Q4_K_M; si se necesita mayor precisión se debe partir del adaptador LoRA original y reconstruir la fusión con el modelo base.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDuckDB-GGUF
- Adaptador LoRA de origen: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDuckDB
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Referencias de comparación citadas por el autor: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/openai/gpt-oss-120b
- Papers, blogs, repositorios de código y demos adicionales: no disponibles en la información proporcionada.
