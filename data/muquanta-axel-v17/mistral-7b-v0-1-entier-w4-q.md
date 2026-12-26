# muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q

## Resumen
W4-Q es una implementación de Mistral-7B-v0.1 (base de mistralai) que ejecuta toda la inferencia —desde los embeddings de tokens hasta la elección del siguiente token— con aritmética entera en una GPU NVIDIA, sin operaciones en coma flotante durante el forward pass del modelo. El autor, `muquanta-axel-v17`, empaqueta en el mismo repositorio los pesos cuantizados (int4, safetensors) y un binario precompilado (`w4q-0.1.0`, wheel para Linux x86-64/Python 3.12) instalable con una sola orden.

El objetivo es reducir el pico de memoria GPU manteniendo el rendimiento en hardware modesto: el modelo completo de 32 capas cabe en una GPU de portátil de 6 GB (RTX 4050 Laptop, 4,94 GB de pico con contexto de 2.048 tokens) a unos 30-31 tokens/s, y escala hasta 103-104 tokens/s en una RTX PRO 6000 Blackwell. El modelo base es Mistral-7B-v0.1, con ventana nativa de 8.192 tokens sobre paper, aunque la implementación de W4-Q limita el contexto configurable a 4.096 tokens (prompt incluido).

Es relevante ahora por dos motivos: la ejecución entera determinista (misma entrada, misma salida en todas las GPU probadas) y el uso intensivo de memoria reducida, que abre la ejecución local de un modelo base de 7B a equipos de bajo presupuesto. La licencia es no comercial para el programa precompilado, lo que condiciona cualquier uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.1: 32 capas, atención por sliding window en el modelo original), ejecutada con aritmética entera |
| Parametros totales | 4.205.794.289 (metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4.096 tokens en la implementación W4-Q (prompt incluido); Mistral-7B-v0.1 soporta 8.192 tokens en su configuración original |
| Tipos de cuantizacion | Int4 (integer-only), etiquetas secundarias `8-bit` en el Hub, sin más detalle en la información disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `apache-2.0-weights-noncommercial-program` (licencia `other`, no comercial para el programa; pesos con restricciones) |
| Formato de pesos | Safetensors (tamaño de repo: 4,9 GB) |

## Arquitectura y entrenamiento
El modelo subyacente es Mistral-7B-v0.1, un transformer decoder-only con 32 capas y atención de ventana deslizante, entrenado originalmente por Mistral AI. W4-Q no reentrena ni afina: cuantiza los pesos a 4 bits y los ejecuta con un runtime entero propio. Los pesos ocupan 4,88 GB y el contexto de 2.048 tokens añade 0,13 GB; en la RTX 4050 Laptop, la tabla de embeddings de tokens (0,13 GB) queda en memoria del sistema. Las etiquetas indican también `deterministic` y `integer-only`, es decir, que la elección del siguiente token se realiza sin operaciones en coma flotante y que la salida es reproducible.

El repositorio incluye dos variantes: W4 v1.2 (código fuente legible, Apache 2.0, uso comercial permitido) y W4-Q (programa precompilado, uso no comercial, menos memoria y desplazamiento automático de capas a memoria del sistema si falta VRAM). No hay datos disponibles sobre el proceso de cuantización (calibración, sensibilidad por capa, etc.) ni sobre el entrenamiento del modelo base, aparte de lo que ya existe en la ficha original de Mistral-7B-v0.1.

## Capacidades
- Generación de texto libre (modelo base: continúa un prompt; no es un asistente conversacional ni sigue instrucciones de chat).
- Ejecución determinista: la misma entrada produce la misma salida en todas las GPU probadas.
- Aritmética entera de extremo a extremo (embebido de tokens a token de salida) sin coma flotante en el forward pass.
- Gestión automática de memoria: si falta VRAM, desplaza capas a memoria del sistema (a costa de velocidad).
- CLI con diagnóstico de compatibilidad (`w4q check`), benchmark (`w4q bench`) y generación interactiva (`w4q run`).
- Servidor de ejemplo en el kit de Windows y notebook de Colab para ejecución en la nube.
- Sin capacidades de tool calling, function calling, análisis de imagen, audio ni razonamiento guiado por etiquetas `think` documentadas.

## Casos de uso
- Generación de texto en portátiles modestos: el modelo completo cabe en 4,94 GB en una RTX 4050 Laptop a ~30 tokens/s, permitiendo continuar prompts en equipos con 6 GB de VRAM.
- Reproducción determinista de resultados: útil en entornos de investigación o auditoría donde se necesita que la misma entrada produzca exactamente la misma salida en hardware distinto.
- Evaluación y benchmarking de cuantización: como punto de partida para comparar aritmética entera frente a cuantización estándar (GGUF, AWQ, GPTQ) sobre una base bien conocida como es Mistral-7B.
- Laboratorios de docencia e investigación: el binario `w4q` y el notebook de Colab permiten montar un entorno de inferencia reproducible en minutos en L4, A100 o G4.
- Prototipado de aplicaciones de generación de texto en una sola GPU L4 o A10G con rendimiento de 39-58 tokens/s y pico de 5,29 GB.
- Despliegue en entornos con límites estrictos de VRAM como nodo de preprocesado o servicio de baja concurrencia (una secuencia a la vez según las mediciones del autor).
- Comparativa de memoria frente a W4 v1.2: 5,4 GB de pico frente a 7,9 GB leyendo 4.096 tokens permite decidir la variante según la GPU disponible.

## Benchmarks y rendimiento

Tabla de rendimiento publicada por el autor con `w4q bench` (greedy, una secuencia, 64 tokens nuevos, mediana de 3 ejecuciones, contexto de 2.048 tokens):

| GPU | Prompt | Lectura del prompt | Tokens nuevos/s | Memoria pico |
|---|---:|---:|---:|---:|
| RTX 4050 Laptop 6 GB | 16 | 0,19 s | 31,4 | 4,94 GB |
| RTX 4050 Laptop 6 GB | 512 | 0,80 s | 30,5 | 4,94 GB |
| RTX 4050 Laptop 6 GB | 1.500 | 2,49 s | 29,0 | 4,94 GB |
| L4 24 GB | 16 | 0,20 s | 40,3 | 5,29 GB |
| L4 24 GB | 512 | 0,46 s | 39,3 | 5,29 GB |
| L4 24 GB | 1.500 | 1,41 s | 37,8 | 5,29 GB |
| A10G 24 GB | 16 | 0,19 s | 58,2 | 5,29 GB |
| A10G 24 GB | 512 | 0,36 s | 57,1 | 5,29 GB |
| A10G 24 GB | 1.500 | 1,13 s | 55,2 | 5,29 GB |
| A100 40 GB | 16 | 0,24 s | 79,4 | 5,29 GB |
| A100 40 GB | 512 | 0,25 s | 78,0 | 5,29 GB |
| A100 40 GB | 1.500 | 0,75 s | 75,0 | 5,29 GB |
| A100 80 GB | 16 | 0,25 s | 82,8 | 5,29 GB |
| A100 80 GB | 512 | 0,25 s | 81,3 | 5,29 GB |
| A100 80 GB | 1.500 | 0,74 s | 78,1 | 5,29 GB |
| RTX PRO 6000 Blackwell 96 GB | 16 | 0,07 s | 104,1 | 5,29 GB |
| RTX PRO 6000 Blackwell 96 GB | 512 | 0,12 s | 102,7 | 5,29 GB |
| RTX PRO 6000 Blackwell 96 GB | 1.500 | 0,36 s | 100,6 | 5,29 GB |

Comparativa de variantes publicada por el autor (512 tokens de prompt, L4):

| | W4 v1.2 | W4-Q |
|---|---|---|
| Programa | Código fuente, Apache 2.0 | Compilado, uso no comercial |
| Velocidad (L4, 512 tokens) | 38,1 tokens/s | 38,1 tokens/s |
| Memoria pico leyendo 4.096 tokens | 7,9 GB | 5,4 GB |
| Si falta VRAM | Error out-of-memory | Desplaza capas a RAM del sistema, más lento |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 4,94 GB de pico en RTX 4050 Laptop (6 GB) con contexto de 2.048 tokens; 5,29 GB en L4, A10G, A100 40/80 GB y RTX PRO 6000 Blackwell. En la GPU de 6 GB, la tabla de embeddings (0,13 GB) queda en RAM del sistema.
- GPU probadas: RTX 4050 Laptop 6 GB (Windows con WSL 2), L4 24 GB, A10G 24 GB, A100 40 GB, A100 80 GB y RTX PRO 6000 Blackwell Server Edition 96 GB (Linux).
- GPU incluidas pero no probadas: otras RTX de las series 30, 40 y 50. No hay pruebas en tarjetas físicas de 4 GB ni 8 GB.
- GPU no soportadas: H100, T4, tarjetas GTX, AMD, Intel y Apple.
- Consumer GPU: sí cabe en RTX 4050 Laptop de 6 GB; se indica compatibilidad con series RTX 30/40/50 sin verificar.
- Despliegue: programa propio vía pip (`w4q-0.1.0` wheel manylinux_2_34_x86_64 para Python 3.12), lista de requisitos: Linux x86-64 o Windows con WSL 2, ~11 GB de disco (5,4 GB de PyTorch y librerías, 4,9 GB de pesos), SHA-256 verificado en la primera ejecución. Opciones como vLLM, llama.cpp, Ollama o TGI no están soportadas.
- Latencia y throughput: los datos anteriores (31-104 tokens/s según GPU, lectura de prompt de 0,07-2,49 s según longitud y GPU). Si falta VRAM, el desplazamiento de capas a memoria del sistema ralentiza notablemente la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W4-Q (Mistral-7B-v0.1) | 4,2 B (int4, implícitos) | 4.096 en runtime; 8.192 base | 31-104 tokens/s según GPU | No comercial (programa); pesos con restricciones | Hub Hugging Face, wheel Linux |
| W4 v1.2 (Mistral-7B-v0.1) | 4,2 B (int4) | 4.096 en runtime | 38,1 tokens/s en L4 con 512 tokens (igual que W4-Q) | Apache 2.0 (código) | Hub Hugging Face, código fuente |
| Mistral-7B-v0.1 (FP16/BF16 original) | 7,2 B nominales (4,2 B metadatos de pesos) | 8.192 tokens | No disponible en esta ficha | Apache 2.0 | Hub Hugging Face |
| Mistral-7B-Instruct (misma base) | 7,2 B nominales | 8.192 tokens | No disponible en esta ficha | Apache 2.0 | Hub Hugging Face |

No se han documentado comparativas de calidad (perplejidad, MMLU, etc.) ni con otras implementaciones entero-only del mismo modelo.

## Limitaciones y advertencias
- El modelo es una base: continúa texto y no sigue instrucciones ni mantiene conversación formateada como un asistente.
- Solo inglés: no hay datos de entrenamiento ni pruebas en otros idiomas.
- Contexto limitado a 4.096 tokens en W4-Q (y la configuración original de Mistral-7B-v0.1 tiene 8.192 tokens); no se documenta comportamiento en longitudes mayores.
- Licencia restrictiva: el programa W4-Q es de uso no comercial (`apache-2.0-weights-noncommercial-program`); para producción comercial debe usarse W4 v1.2 (Apache 2.0) o el modelo base original.
- Determinismo: se afirma igualdad de salida entre GPU probadas, pero no hay datos publicados sobre diferencias entre versiones de drivers, cuDNN ni otras combinaciones no listadas.
- GPU no soportadas explícitamente (H100, T4, GTX, AMD, Intel, Apple) y ninguna tarjeta física de 4 GB o 8 GB probada.
- No hay benchmarks de calidad publicados para esta cuantización; no se conoce la pérdida de perplejidad respecto al modelo FP16/BF16.
- Riesgo de alucinación inherente al modelo base; no se han evaluado tasas de alucinación en la información disponible.
- Desplazamiento de capas a memoria del sistema: al superarse la VRAM disponible, la generación es "mucho más lenta" según el autor, sin cifras concretas.
- Descargas 0 y likes 0 en el Hub (a 26 de diciembre de 2026): muy poco uso, poca validación comunitaria.
- Repositorio creado el 25 de diciembre de 2026 y actualizado el 26: proyecto muy reciente, sin historial de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q
- Licencia del programa: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/blob/main/LICENSE-PROGRAM.md
- Notebook de Colab: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/blob/main/notebook.ipynb
- Kit de demostración para Windows: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/resolve/main/W4-Q-Windows-Demo-Kit.zip
- Variante W4 v1.2 (código fuente Apache 2.0): https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4
- Modelo base Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
