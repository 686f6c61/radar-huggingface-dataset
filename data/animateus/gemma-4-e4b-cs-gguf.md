# Animateus/gemma-4-E4B-cs-GGUF

## Resumen

`Animateus/gemma-4-E4B-cs-GGUF` es una distribución derivada del checkpoint base `google/gemma-4-E4B` de Google, convertida a formato GGUF para su uso con llama.cpp. La modificación principal consiste en un recorte drástico del vocabulario: de los 262.144 tokens originales se conservan 42.485, seleccionados por su frecuencia en texto checo (corpus FineWeb y FineWeb-2, unas 40 millones de caracteres por idioma). El objetivo declarado por el autor es servir de motor de sugerencias de texto en dispositivo para la aplicación TypeSeer.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original; solo se eliminan las filas sobrantes de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizador, con renumeración de ids y remapeo de tokens especiales. El resultado pesa 3,81 GB en cuantización Q6_K frente a los 6,22 GB de la versión sin recortar, lo que reduce el uso de memoria y la CPU en inferencia local.

Es relevante ahora porque demuestra una técnica práctica de compresión de vocabulario para despliegues monolingües en el borde, con métricas concretas de degradación en idiomas no objetivo. No es una versión oficial de Google y no incluye los codificadores de audio ni de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B); no se detalla en la model card |
| Parametros totales | 4.593.968.682 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con la misma imatrix que Animateus/gemma-4-E4B-GGUF); no se publican otras variantes |
| Idiomas soportados | Checo (objetivo del recorte); inglés y otros idiomas funcionan con peor calidad; lista oficial no disponible |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma que Google mantiene |
| Formato de pesos | GGUF (`gemma-4-E4B-cs.Q6_K.gguf`, 3,81 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de `google/gemma-4-E4B`, lo convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y lo cuantiza a Q6_K usando la misma importance matrix que la distribución completa del mismo autor. Las capas y los pesos son idénticos al checkpoint original; la única intervención es sobre las tablas de embeddings y el tokenizador. El recorte conserva todo token que aparezca al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para construir esos tokens y todos los tokens de control, byte y ASCII imprimible.

La selección de tokens se hizo con scripts propios de TypeSeer. Los ids se renumeran y los tokens especiales se remapean. La model card no documenta el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la ficha oficial de `google/gemma-4-E4B`, no a este repositorio. La innovación destacable es el propio recorte de vocabulario como técnica de compresión para despliegue monolingüe.

## Capacidades

- Generación de texto autorregresiva en modo continuación de texto sin formato de chat: es un checkpoint base, no instruction-tuned.
- Sugerencia de texto en dispositivo (text continuation) para checo, con 1,74 caracteres ahorrados por posición en la prueba de TypeSeer.
- Funcionamiento multilingüe degradado: las palabras fuera del vocabulario recortado se deletrean con tokens más cortos o bytes, lo que empeora la predicción.
- Sin soporte de tool calling, function calling ni agentes: no se menciona en la model card y el formato base no lo contempla.
- Sin visión ni audio: los codificadores correspondientes no están incluidos en el GGUF.
- Sin modo thinking ni capacidades de razonamiento extendido documentadas.

## Casos de uso

- Sugerencias de texto en dispositivo para checo: es el caso de uso declarado; el modelo predice la continuación de una línea mientras el usuario escribe, con 1,74 caracteres ahorrados por posición y un consumo de 394 MB de pico de memoria en 120 pulsaciones.
- Autocompletado en editores y formularios checos: el vocabulario recortado reduce el tamaño del modelo a 3,81 GB y el uso de CPU (0,6 s de CPU en la prueba de 120 pulsaciones), lo que permite ejecutarlo en portátiles sin GPU.
- Aplicaciones de escritorio sin conexión: al ser GGUF para llama.cpp, se integra en herramientas locales que no pueden enviar texto a la nube por privacidad.
- Prototipado de funciones de continuación de texto en checo: sirve para validar la calidad de un modelo base de 4,6 mil millones de parámetros antes de invertir en un modelo mayor o en fine-tuning.
- Evaluación comparativa de recortes de vocabulario: el repositorio publica métricas de solapamiento de tokens (100 % en checo, 22,9 % en inglés) que permiten medir el coste del recorte en distintos idiomas.
- Despliegue en entornos con poca memoria: 394 MB de pico frente a 535 MB de la versión completa en la misma prueba, útil en dispositivos con 4-8 GB de RAM.
- Generación de texto en checo en pipelines por lotes: con llama.cpp se puede ejecutar en CPU para tareas de continuación o reescritura sin requisitos de GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo incluye mediciones internas de TypeSeer comparando la versión recortada con la completa:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| cs | sí | 100,0 % | 89,1 % | 1,74 → 1,74 | 45,0 % → 45,2 % |
| en | no | 22,9 % | 47,7 % | 2,36 → 2,25 | 56,6 % → 53,7 % |

Medición de rendimiento en 120 pulsaciones: versión completa 3,6 s, 1,0 s de CPU, 535 MB de pico; versión recortada 3,7 s, 0,6 s de CPU, 394 MB de pico.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K pesa 3,81 GB; en GPU se necesita al menos esa cantidad más overhead de contexto (aproximadamente 4,5-5 GB para contextos moderados).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). En GPU de gama alta el modelo queda limitado por memoria de ancho de banda, no por cómputo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En 8 GB entra con contexto corto.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: la model card solo reporta la medición en CPU descrita arriba (120 pulsaciones en 3,7 s con 0,6 s de CPU). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-cs-GGUF | 4.593.968.682 | no disponible | 42.485 tokens (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 3,81 GB |
| Animateus/gemma-4-E4B-GGUF | 4.593.968.682 | no disponible | 262.144 tokens (completo) | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 4.593.968.682 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Safetensors (Hugging Face) |

La comparativa se limita a las variantes del mismo checkpoint base porque la model card no ofrece datos de modelos alternativos de otros autores. No hay información sobre benchmarks que permita comparar rendimiento con modelos de otros proveedores.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni instrucciones; hay que alimentarlo con texto plano para continuación.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del checo: en inglés solo el 22,9 % de las líneas se tokenizan igual y la primera palabra correcta baja del 56,6 % al 53,7 %.
- No incluye codificadores de visión ni de audio, por lo que no puede procesar imágenes ni sonido.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- Aunque la licencia es Apache 2.0, Google mantiene restricciones de uso adicionales (Gemma Terms of Use, Prohibited Use Policy, Intended Use Statement) que siguen aplicando a estos pesos.
- Riesgo de alucinación inherente a un modelo base de 4,6 mil millones de parámetros sin alineación; no se han publicado evaluaciones de sesgo ni de seguridad.
- La longitud de contexto no está documentada en la model card; hay que consultar la ficha oficial de `google/gemma-4-E4B`.
- El recorte se hizo con scripts propios del autor y no ha sido validado por terceros; los ids de tokens están renumerados, lo que puede romper herramientas que asuman el vocabulario original de Gemma.
- Solo se publica una cuantización (Q6_K); no hay variantes Q4, Q5 u Q8 para ajustar el equilibrio tamaño/calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-cs-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Distribución completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
