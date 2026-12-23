# MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF

## Resumen

Matilda-Quokka-1-40B-calibrated-mixed-GGUF es una cuantización GGUF de precisión mixta, calibrada y de autoría comunitaria, del modelo denso Maincode/Matilda-Quokka-1-40B (39.098.816.256 parámetros). El trabajo lo publica el usuario MegaPanchamZ y su objetivo es permitir la ejecución de un modelo de razonamiento de 39,1B de parámetros con hasta 64K tokens de contexto dentro de un presupuesto de 24 GB de memoria combinada entre RAM y VRAM, validado en dos GPU RTX 5060 Ti de 16 GB.

El modelo base emplea una arquitectura propietaria con capas Relay y atención lineal, lo que obliga a usar un parche específico de llama.cpp incluido en el repositorio; la compatibilidad con llama.cpp estándar, Ollama o LM Studio no está establecida. La cuantización no es uniforme: asigna tipos de tensor según la sensibilidad de cada bloque, con la capa Relay mantenida en F32 exacto respecto al original. El archivo GGUF ocupa 19,06 GB y la licencia es Apache-2.0, con soporte únicamente de inglés.

Su relevancia radica en que demuestra que un modelo denso de casi 40B con ventana de 64K puede servirse en hardware de consumo de gama alta (dos GPU de 16 GB) manteniendo una coincidencia exacta de aciertos con la referencia BF16 en 61 casos de evaluación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas Relay propietarias y atención lineal (según model card) |
| Parámetros totales | 39.098.816.256 (39,1B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65.536 tokens (prompt + salida, caché KV Q4_0) |
| Tipos de cuantización | GGUF de precisión mixta: embedding Q3_K, cabeza de salida Q5_K, MLP mayoritariamente IQ3_S, atención lineal en tipos de mayor precisión, capa Relay en F32 exacto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `quokka-runtime-stable-calibrated.gguf`, 19.060.965.664 bytes) |

Datos adicionales del repositorio: SHA-256 del GGUF `d727a01aa2e27a3b6d70bddd570928dd327403073941f853ab6c7b07cb7c1bb1`; tamaño del repo 19,1 GB; 1.026 descargas; 0 likes; creado el 2026-12-20 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 39,1B parámetros con una arquitectura personalizada denominada Relay y capas de atención lineal, según la model card. Esta arquitectura no es compatible con las implementaciones estándar de llama.cpp: el repositorio incluye `runtime/quokka-runtime.patch`, que añade el soporte de la arquitectura Quokka sobre llama.cpp en el commit `aa16847d7c49c1094d076dc8e1cdd2413b485a98` (b13085) y un modo opcional `QUOKKA_STRICT_F32` que promociona a FP32 los intermedios BF16/F16 del grafo manteniendo las multiplicaciones matriciales en sus kernels cuantizados.

La cuantización se calibró con 51.200 tokens fijos y 601 vectores de momentos de referencia recogidos del modelo fuente, congelando las precisiones por tensor antes de la evaluación final. La asignación de tipos es sensible a la función de cada bloque: Q3_K para embeddings, Q5_K para la cabeza de salida, IQ3_S predominante en las capas feed-forward (MLP), tipos de mayor precisión en la atención lineal y F32 exacto en la capa Relay (verificado bit a bit en `evaluation/tensor-verification.json`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y modo de razonamiento activable mediante etiquetas think.
- Razonamiento matemático de varios pasos: resuelve problemas de tipo GSM8K con cadenas de razonamiento extensas (28.862 tokens generados en 32 casos finales).
- Razonamiento de contexto largo: tareas de búsqueda, cruce y reconciliación de información distribuida en ventanas de 4K, 16K, 32K y 64K tokens.
- Ejecución de programas y predicción de salidas: los casos de evaluación conductual incluyen aritmética y predicción de resultados de programas.
- Parámetro de esfuerzo de razonamiento (`reasoning_effort="xhigh"`) en la plantilla de chat del tokenizador fuente.
- API de chat compatible con `/v1/chat/completions` mediante `--jinja` en `llama-server`.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos largos en local: con 65.536 tokens de contexto total, el modelo puede ingerir contratos, informes o bases de código extensas y responder preguntas sobre ellas sin fragmentación, siempre que se reserve espacio para los tokens de razonamiento y la respuesta.
- Asistente matemático y de razonamiento paso a paso: el modo de razonamiento con esfuerzo alto y las cadenas largas de tokens lo hacen adecuado para resolver problemas aritméticos y de lógica en un servidor privado sin enviar datos a la nube.
- Reconciliación y cruce de registros: los casos de evaluación de 4K a 64K incluyen tareas de lookup, join y reconciliación, un patrón replicable en validación de facturas, conciliación contable o comparación de inventarios.
- Servicio de inferencia autoalojado en hardware de consumo: con dos RTX 5060 Ti de 16 GB se obtienen 18-19 tok/s en decodificación y unos 14,5 tok/s cerca de 64K, suficiente para un asistente interactivo de un solo slot (`-np 1`).
- Evaluación y desarrollo de modelos: el parche de llama.cpp y los scripts de verificación de tensores sirven como referencia para portar arquitecturas personalizadas a llama.cpp y validar cuantizaciones frente al modelo BF16.
- Despliegue en entornos con requisitos de privacidad: al ser Apache-2.0 y ejecutarse íntegramente en local, encaja en escenarios con datos sensibles donde no se permite salida a servicios externos.
- Investigación sobre cuantización sensible: la asignación por tensor y la calibración con vectores de momentos constituyen un caso de estudio reproducible para comparar estrategias de cuantización mixta frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

Evaluación comparativa entre el modelo original en BF16 (H200, Transformers 5.27.1, PyTorch 2.8.0+cu128, SDPA) y este GGUF (dos RTX 5060 Ti 16 GB con el servidor configurado en la model card). Todos los casos de razonamiento se ejecutaron con el modo think activado y se calificó solo la respuesta final tras la etiqueta de cierre think.

| Suite de evaluación | BF16 original | Este GGUF |
|---|---:|---:|
| Desarrollo corto (16 tareas × 3 semillas) | 48 / 48 | 48 / 48 |
| Desarrollo largo (4 tareas × 3 semillas) | 12 / 12 | 12 / 12 |
| Final independiente: matemáticas GSM8K (32 casos, 1 semilla) | 31 / 32 | 31 / 32 |
| Final independiente: conducta y contexto largo (29 casos, 1 semilla) | 29 / 29 | 29 / 29 |

- Coincidencia exacta de aciertos y fallos en los 61 casos finales: ambos modelos fallaron el mismo problema (`GSM8K test/340`, esperado 4, respondido 6).
- Los 29 casos conductuales cubren aritmética corta, predicción de salidas de programas y 16 tareas de lookup, join y reconciliación en contextos de 4K, 16K, 32K y 64K (4 por longitud, con hasta 8.192 tokens de salida reservados).
- Longitud de razonamiento: en los 32 casos finales de matemáticas, el GGUF generó 28.862 tokens frente a 16.650 del BF16, incluyendo razonamiento más largo en el error compartido.
- Velocidad de decodificación local: 19,17 tok/s de media en matemáticas finales, 18,09 tok/s en conducta final y aproximadamente 14,5 tok/s cerca de 64K.
- Métricas de desarrollo con teacher forcing (sin modo think): en 18 registros de desarrollo (2.754 tokens objetivo, 144 posiciones muestreadas), la NLL pasó de 1,3881 a 1,4133 (+0,0251 nats/token, IC bootstrap al 95% [0,0104, ...]; el límite superior queda truncado en la información disponible).

## Requisitos de hardware

- Memoria pico medida: 23,76 GB combinados en contexto de 64K con un slot (22,13 GiB: 1,78 GB de RSS en host, 9,36 GB en GPU 0 y 12,61 GB en GPU 1).
- Configuración de referencia: dos RTX 5060 Ti de 16 GB con reparto de capas `-ts 0.45,0.55` y caché KV Q4_0 (`-ctk q4_0 -ctv q4_0`).
- GPU única: con 24 GB o más de VRAM se omite `-ts 0.45,0.55`. No se documenta el comportamiento en GPU de 24 GB concretas ni en modelos como A100, H100 o RTX 4090.
- Hardware de evaluación del BF16 de referencia: H200 (solo para la referencia, no para el GGUF).
- Compatibilidad: requiere compilar llama.cpp con el parche incluido (`bash runtime/build.sh`, CUDA 13.0 y `CUDA_ARCH=120` por defecto, probado en RTX 50). Ollama, LM Studio y llama.cpp sin parche no tienen compatibilidad establecida.
- Throughput: 18-19 tok/s en prompts cortos y medios, aproximadamente 14,5 tok/s cerca de 64K, con un solo slot (`-np 1`).
- Opciones de despliegue: `llama-server` parcheado con API compatible con `/v1/chat/completions` añadiendo `--jinja`. No se mencionan vLLM, TGI ni otras alternativas.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de la misma categoría (tamaño o tarea). Los únicos datos de referencia son los del propio modelo base Maincode/Matilda-Quokka-1-40B en BF16, ya recogidos en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B (BF16) | 39,1B | No disponible en la información | Apache-2.0 | Hugging Face (Maincode) | Referencia: 31/32 GSM8K, 29/29 conducta |
| Este GGUF calibrado | 39,1B | 65.536 tokens | Apache-2.0 | Hugging Face (MegaPanchamZ) | Idéntico: 31/32 GSM8K, 29/29 conducta |
| Alternativas de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere un runtime parcheado: sin el parche de llama.cpp incluido en el repositorio, el modelo no carga en llama.cpp estándar, Ollama ni LM Studio.
- Solo inglés: la model card declara únicamente el idioma `en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- Alucinación: no se han publicado tasas de alucinación; el modelo falló 1 de 32 casos de GSM8K, y el GGUF genera cadenas de razonamiento más largas que el BF16 (28.862 frente a 16.650 tokens), lo que incrementa el coste y el tiempo de respuesta.
- Degradación de precisión: la NLL con teacher forcing empeora 0,0251 nats/token respecto al BF16 en desarrollo, aunque el impacto en los casos finales evaluados fue nulo.
- Presupuesto de memoria ajustado: 23,76 GB de pico en 64K dejan poco margen sobre los 24 GB objetivo; hay que reservar espacio para razonamiento y respuesta dentro de los 65.536 tokens totales.
- Un solo slot: la configuración probada usa `-np 1`, por lo que no hay datos de concurrencia ni de throughput con múltiples peticiones.
- Compatibilidad de tooling: la plantilla de chat debe verificarse con `--jinja`; la evaluación se realizó enviando IDs de tokens preformateados a `/completion`, no a través de la API de chat.
- Licencia Apache-2.0: permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Archivo de pesos: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF/blob/main/quokka-runtime-stable-calibrated.gguf
- Verificación de tensores: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF/blob/main/evaluation/tensor-verification.json
- Parche de runtime: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF/blob/main/runtime/quokka-runtime.patch
- Script de compilación: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF/blob/main/runtime/build.sh
