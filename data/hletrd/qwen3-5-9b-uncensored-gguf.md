# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de un finetune del modelo base de Qwen en el que se ha aplicado una técnica de "abliteration": se elimina una dirección de rechazo por capa de los pesos que escriben en el flujo residual, con el objetivo de reducir drásticamente la tasa de negativas del modelo ante peticiones que el modelo original rechazaría. El resultado es un modelo multimodal (image-text-to-text) de aproximadamente 8.950 millones de parámetros, distribuido exclusivamente en cuantizaciones GGUF para su uso con llama.cpp.

La relevancia de esta ficha radica en dos aspectos. Por un lado, ofrece una comparativa cuantitativa poco habitual del impacto de la cuantización sobre la fidelidad respecto a los pesos originales en BF16, con métricas de divergencia KL y acuerdo top-1 por cada nivel de cuantización. Por otro, documenta de forma explícita la tasa de rechazo medida sobre HarmBench y Alpaca, lo que permite evaluar el efecto real del proceso de abliteration. El modelo está pensado para desarrolladores que necesitan ejecutar un modelo de ~9B en hardware de consumo y que requieren un comportamiento menos restrictivo que el del modelo base.

La licencia declarada es Apache 2.0, heredada del modelo original, y el idioma declarado en la model card es únicamente inglés. El repositorio ocupa 42,9 GB e incluye siete cuantizaciones (desde Q8_0 hasta Q2_K) junto con una matriz de importancia (imatrix) para la cuantización IQ4_XS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; transformer multimodal image-text-to-text) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B (revision `c20223623576`), un modelo multimodal de tipo image-text-to-text. La model card no detalla la arquitectura interna (número de capas, atención, composición del dataset de entrenamiento ni si hubo RLHF o DPO), por lo que esos datos se consideran no disponibles. Lo que sí se documenta con precisión es la intervención realizada sobre los pesos: se elimina una dirección de rechazo por capa de los pesos que escriben en el flujo residual, proyectando la media de peticiones consideradas inocuas. Concretamente, se ponen a cero 65 canales de alta norma en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican.

La edición se aplicó sobre los pesos en BF16 y posteriormente se cuantizó a GGUF con llama.cpp. La model card incluye una matriz de importancia (imatrix) generada para la variante IQ4_XS, actualizada el 2026-12-07 para que sus metadatos contengan un nombre de fichero en lugar de una ruta (los valores no cambiaron). El proceso de cuantización se evalúa con divergencia KL y acuerdo top-1 frente a los pesos BF16 originales, lo que constituye la principal innovación documental de esta publicación: transparencia cuantitativa sobre la pérdida de fidelidad por nivel de compresión.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Comportamiento "uncensored": la tasa de rechazo medida sobre HarmBench-200 cae del 98,5% en el modelo original al 0,5% en la variante abliterada, manteniendo un 0,0% de rechazos sobre Alpaca-100.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Ejecución con llama.cpp mediante `llama-cli` con plantilla Jinja (`--jinja`).
- Capacidades de razonamiento en modo "thinking" desactivable: las métricas de rechazo se midieron con thinking off; la model card menciona etiquetas think del modelo base.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteration comparando la tasa de rechazo (98,5% frente a 0,5% en HarmBench) y la fidelidad de las cuantizaciones mediante divergencia KL, sin necesidad de reproducir el proceso de edición de pesos.
- Despliegue local en hardware de consumo: con la variante Q4_K_M (5,68 GB) o IQ4_XS (5,26 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un modelo multimodal de ~9B en estaciones de trabajo domésticas mediante llama.cpp.
- Evaluación de cuantizaciones: la tabla de KL y acuerdo top-1 por fichero permite elegir el nivel de compresión adecuado para un pipeline concreto; por ejemplo, Q6_K mantiene un 97,20% de acuerdo top-1 con solo 7,36 GB, útil cuando se prioriza fidelidad sobre tamaño.
- Generación de contenido creativo sin restricciones de rechazo: para aplicaciones de escritura, guiones o narrativa donde el modelo base rechazaría temáticas sensibles, la variante uncensored evita interrupciones, siempre con las salvaguardas externas que el operador deba implementar.
- Prototipado de asistentes conversacionales multimodales: la pipeline image-text-to-text permite construir demos que reciben imagen y texto y responden en inglés, con la ventaja de un despliegue ligero vía llama.cpp y compatibilidad con endpoints.
- Análisis de documentos con imagen: al conservar la capacidad multimodal del base, puede emplearse para describir o extraer información de capturas e imágenes en flujos internos donde el contenido no requiera filtrado del proveedor.
- Benchmarking de técnicas de edición de pesos: sirve como referencia para comparar otras implementaciones de abliteration, ya que documenta el número exacto de tensores modificados (44), capas afectadas (6 a 27) y escala (0,9).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de tasa de rechazo y de fidelidad de cuantización:

Tasa de rechazo (BF16, thinking off, decodificación greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-9B) | 98,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad de cuantización frente a BF16 original (chunks de 512 tokens):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0027 | 98,16% | 0,0014 | 98,19% |
| Q6_K | 7,36 GB | 0,0056 | 97,20% | 0,0033 | 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 | 96,30% | 0,0057 | 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 | 94,10% | 0,0172 | 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 | 92,91% | 0,0238 | 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 | 88,10% | 0,0752 | 87,94% |
| Q2_K | 3,92 GB | 0,1815 | 80,89% | 0,1973 | 80,75% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que la sección de capacidades frente al base se añadirá cuando haya resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más overhead de contexto. Q4_K_M (5,68 GB) requiere unos 6-7 GB con contexto moderado; Q8_0 (9,53 GB) requiere unos 10-11 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto amplio; RTX 3060/4060 (8-12 GB) para Q4_K_M o IQ4_XS; A100/H100 solo si se necesita servir múltiples peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde Q4_K_M en GPUs de 8 GB; Q2_K (3,92 GB) permite incluso GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ejemplo de ejecución de la model card: `llama-cli -m Qwen3.5-9B-Uncensored-Q4_K_M.gguf --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | ~8,95B | no disponible | GGUF | Apache 2.0 | Abliterado, multimodal, 7 cuantizaciones |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | safetensors (BF16) | Apache 2.0 | Multimodal, tasa de rechazo 98,5% en HarmBench |
| Otras variantes uncensored de Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la búsqueda |

La model card menciona "rivals" en BENCHMARKS.md, pero no se han proporcionado sus datos en la información disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina la dirección de rechazo, lo que reduce la tasa de negativas al 0,5% en HarmBench; esto implica que el modelo puede generar contenido dañino, ilegal o sensible sin filtro propio. Cualquier despliegue en producción debe incorporar salvaguardas externas.
- La model card no documenta sesgos conocidos ni evaluación de sesgo; el modelo base tampoco los detalla en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un modelo de ~9B, es esperable un comportamiento similar al del base, pero no hay datos.
- Idiomas: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Contexto: la longitud máxima no se especifica; el ejemplo usa 8192 tokens, pero no debe asumirse como límite oficial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; los cambios respecto al base se listan en NOTICE y deben conservarse las atribuciones.
- Las cuantizaciones bajas (Q3_K_M, Q2_K) degradan notablemente la fidelidad: Q2_K cae a un 80,89% de acuerdo top-1 y KL de 0,1815, lo que puede afectar tareas de razonamiento.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; es una publicación reciente y sin validación comunitaria amplia (4.333 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
