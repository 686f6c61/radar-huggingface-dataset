# jakeatx/Inkling-2-Mini-ATX-GGUF

## Resumen

Inkling 2 Mini es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Thinking Machines, con 26.070.385.152 parámetros totales según los pesos en safetensors del modelo base. La ficha que nos ocupa, sin embargo, no es el modelo original, sino una cuantización GGUF publicada por el usuario jakeatx bajo el identificador `jakeatx/Inkling-2-Mini-ATX-GGUF`, orientada específicamente a tarjetas gráficas de 24 GB de la serie RTX 30 (arquitectura Ampere).

El problema que resuelve esta publicación es la imposibilidad de ejecutar un modelo MoE de 26.000 millones de parámetros con contexto muy largo en una GPU de consumo de 24 GB. Para ello emplea un motor derivado de llama.cpp denominado llamAmpere, que permite cargar el modelo completo en VRAM, mantener una ventana de contexto de 262.144 tokens por defecto (ampliable a 385.024 o 614.400 según el fichero) y utilizar un drafter para decodificación especulativa. Los ficheros no cargan en llama.cpp estándar.

La relevancia actual radica en que combina tres elementos poco habituales en el ecosistema de cuantizaciones: un esquema de cuantización NVFP4/AI4 con 4,4 y 5,4 bits por peso, caché KV de 4 bits, y una divergencia KL muy baja frente al modelo de precisión completa (0,0032 y 0,0048 en los ficheros de mayor y menor tamaño respectivamente). Todo ello bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles de capas y atención no disponibles |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 por defecto; hasta 385.024 (fichero 5,4 bpw) y 614.400 (fichero 4,4 bpw) en una RTX 3090 de 24 GB |
| Tipos de cuantización | NVFP4Q8 5,4 bpw; AI4 4,4 bpw; drafter Q8_0; proyectores de visión F16 y Q8_0; caché KV de 4 bits (SJ-KVaRN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio, con 26.070.385.152 parámetros totales. No se dispone de información sobre el número de parámetros activos por token, el número de expertos, el número de capas ni la configuración de atención. Tampoco se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

La innovación técnica destacable de esta publicación no está en el modelo sino en el empaquetado de inferencia. Los ficheros emplean un esquema de cuantización mixta NVFP4Q8 a 5,4 bits por peso y AI4 a 4,4 bits por peso, combinados con una caché KV de 4 bits (denominada SJ-KVaRN) que permite sostener contextos de cientos de miles de tokens dentro de 23.552 MiB de VRAM. Además se incluye un modelo drafter separado de 0,45 GB (Q8_0) para decodificación especulativa, y un proyector multimodal independiente (mmproj) en F16 o Q8_0 que habilita la entrada de imágenes. El motor llamAmpere, derivado de llama.cpp, es un requisito obligatorio: los ficheros no cargan en llama.cpp estándar.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia y temperatura recomendada de 1.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), mediante el proyector mmproj y el servidor compatible con la API de OpenAI, que acepta partes `image_url` en `/v1/chat/completions`.
- Razonamiento de contexto largo: ventanas de 262.144 tokens por defecto y hasta 614.400 tokens con el fichero de 4,4 bpw en una sola GPU de 24 GB.
- Decodificación especulativa mediante drafter, que incrementa el throughput de generación.
- Servidor con API compatible con OpenAI, lo que facilita la integración con clientes y frameworks existentes.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking ni audio; las etiquetas del repositorio mencionan únicamente conversacional y multimodal.

## Casos de uso

- Análisis de documentación extensa en una sola pasada: con 262.144 tokens de contexto por defecto, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas sin fragmentación, algo inviable en modelos de contexto corto.
- Asistencia conversacional con imágenes: el servidor acepta entradas `image_url`, por lo que se puede desplegar un chat que reciba capturas de pantalla, diagramas o fotografías y responda en texto, con el proyector ejecutándose en la misma GPU (unos 0,75 GB de VRAM adicionales).
- Procesamiento por lotes de documentos largos en estaciones de trabajo con RTX 3090: el rendimiento medido de prefill a 100K tokens (2.462 tok/s con el fichero de 5,4 bpw y 2.692 tok/s con el de 4,4 bpw) permite encolar análisis de documentos de forma interactiva.
- Sustitución local de APIs en la nube para equipos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse íntegramente en local, permite tratar datos sensibles sin salida a terceros.
- Prototipado de aplicaciones RAG sobre corpus muy grandes: la ventana de contexto permite incluir muchos fragmentos recuperados en un único prompt, reduciendo la dependencia de la calidad del reranking.
- Evaluación e investigación de cuantizaciones: la publicación documenta KLD y coincidencia de token principal, lo que la convierte en una referencia útil para estudiar el impacto de NVFP4/AI4 y de la caché KV de 4 bits en la calidad de salida.
- Inferencia interactiva de baja latencia en una única GPU de consumo: con 141,8 a 188,7 tok/s de decodificación según longitud de prompt, es adecuada para asistentes en tiempo real en escritorio.

## Benchmarks y rendimiento

Rendimiento de decodificación medido en una RTX 3090 (3090 Ti limitada a 350 W, cifras ajustadas un 2 % a la baja), con `--preset 24ink`, drafter activo y contexto de 262.144 tokens:

| Motor y fichero | Tamaño | Prompt 3K | Prompt 32K | Prompt 100K | Prefill a 100K | Contexto máximo |
|---|---:|---:|---:|---:|---:|---:|
| llamAmpere 0.7.5, NVFP4Q8 5,4 bpw | 17,6 GB | 185,2 tok/s | 179,0 tok/s | 141,8 tok/s | 2.462 tok/s | 385.024 |
| llamAmpere 0.7.5, AI4 4,4 bpw | 14,4 GB | 188,7 tok/s | 186,9 tok/s | 144,9 tok/s | 2.692 tok/s | 614.400 |
| llama.cpp estándar b12627, Unsloth UD-Q4_K_XL | 17,6 GB | 51,3 tok/s | 48,4 tok/s | 33,3 tok/s | 249 tok/s | 278.528 |

Calidad frente al modelo de precisión completa (16.200 tokens evaluados en chats de código, agentes y RAG, con caché KV de 4 bits):

| Fichero | Tamaño | KLD media | Coincidencia de token principal |
|---|---:|---:|---:|
| NVFP4Q8 5,4 bpw | 17,6 GB | 0,0032 | 98,1 % |
| AI4 4,4 bpw | 14,4 GB | 0,0048 | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: pensado para 24 GB. El fichero de 5,4 bpw ocupa 17,56 GB y el de 4,4 bpw 14,37 GB; a ello se suman 0,45 GB del drafter y, si se usa visión, 0,64 GB (F16) o 0,35 GB (Q8_0) del proyector. El preset `24ink` fija contexto de 262.144 tokens, un slot y caché KV de 4 bits.
- GPU recomendadas: RTX 3090 y 3090 Ti (Ampere, 24 GB) son el objetivo declarado. Para tarjetas de 8, 10 y 12 GB existe un repositorio separado (`jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF`); también hay ficheros de 12 GB y 24 GB a 4,4 bpw en repositorios adicionales.
- GPU de consumo: sí, en RTX 3090/3090 Ti. No se documenta compatibilidad con otras familias (Ada, Blackwell) en la información disponible.
- Despliegue: exclusivamente llamAmpere v0.7.4 o superior (v0.7.5 recomendada por rendimiento; los ficheros de 4,4 bpw y 12 GB requieren v0.8 o superior). No carga en llama.cpp estándar. El servidor expone una API compatible con OpenAI en `http://127.0.0.1:8080`.
- Latencia y throughput: 185,2 tok/s con prompt de 3K y 141,8 tok/s con prompt de 100K para el fichero de 5,4 bpw; prefill de 2.462 tok/s a 100K. El fichero de 4,4 bpw es ligeramente más rápido (188,7 y 144,9 tok/s; prefill de 2.692 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-ATX-GGUF (5,4 bpw) | 26,07 B totales (MoE) | 262.144 por defecto; 385.024 máx. | 141,8 tok/s a 100K; KLD 0,0032 | Apache 2.0 | GGUF en HF, requiere llamAmpere |
| Inkling-2-Mini-ATX-GGUF (4,4 bpw) | 26,07 B totales (MoE) | 262.144 por defecto; 614.400 máx. | 144,9 tok/s a 100K; KLD 0,0048 | Apache 2.0 | GGUF en HF, requiere llamAmpere v0.8 |
| Unsloth UD-Q4_K_XL sobre llama.cpp estándar | 17,6 GB | 278.528 | 33,3 tok/s a 100K; prefill 249 tok/s | dependiente del modelo base | GGUF en llama.cpp estándar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~26 B con contexto superior a 256K) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor no estándar: los ficheros no cargan en llama.cpp oficial ni, presumiblemente, en la mayoría de herramientas del ecosistema (Ollama, vLLM, TGI). El despliegue queda ligado a llamAmpere, con el riesgo de mantenimiento que ello implica.
- Compatibilidad de hardware limitada: el objetivo declarado son tarjetas Ampere de 24 GB; no se documenta funcionamiento en otras arquitecturas.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe ni se especifica qué lenguas cubre el modelo base.
- Parámetros activos y detalles de arquitectura no disponibles, lo que dificulta estimar coste computacional teórico y comparar con otros MoE.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni tasas de alucinación; como en cualquier modelo generativo, debe validarse la salida en producción.
- Sesgos: no se dispone de información sobre sesgos conocidos ni sobre el proceso de alineamiento del modelo base.
- Cuantización con pérdida: aunque la KLD es baja (0,0032–0,0048), existe una degradación medible frente al modelo de precisión completa; la coincidencia de token principal es del 98,1 % en el fichero de 5,4 bpw.
- Contexto máximo condicionado al presupuesto de VRAM: las cifras de 385.024 y 614.400 tokens se obtuvieron dentro de 23.552 MiB y con tamaños de lote de prompt concretos; en configuraciones distintas el contexto útil puede ser menor.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo base ni sobre el motor llamAmpere.
- Repositorio con solo 2 likes y actualizado en diciembre de 2026: comunidad pequeña, menor probabilidad de soporte y de corrección de errores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante para tarjetas pequeñas (8, 10 y 12 GB): https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF
- Variante 24 GB a 4,4 bpw: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF
- Variante 12 GB a 4,1 bpw: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
