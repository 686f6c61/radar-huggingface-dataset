# FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen4-35B-A3B-VortiaxFlow-GGUF es una cuantización preparada para ejecución en dispositivo de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) publicado por Qwen. El repositorio lo mantiene FJ-Martinez y se distribuye bajo licencia Apache 2.0. Su objetivo es hacer viable la inferencia offline de un modelo de unos 35.000 millones de parámetros totales y unos 3.000 millones activos en un iPhone de 12 GB de RAM.

La clave técnica es el motor Vortiax Flow, un fork de llama.cpp que aplica streaming de expertos desde el SSD: el móvil solo mantiene residentes en memoria GPU aproximadamente 1,6 GB de pesos y una caché de unos 4,4 GB de expertos (131 de los 256 expertos por capa), mientras que el resto se lee bajo demanda. El GGUF ocupa unos 23,7 GB repartidos en dos ficheros, por encima de la memoria que iOS concede a una aplicación, de modo que sin esta estrategia de streaming no cabría.

Es relevante porque demuestra que un MoE de esta escala puede ejecutarse de forma local en hardware de consumo con velocidades interactivas: prefill de hasta unos 859 tokens por segundo y generación de entre 31 y 59 tokens por segundo según la tarea y el uso de decodificación especulativa con la capa MTP incluida en el paquete. La cuantización de base es UD-IQ2_XXS de Unsloth, sin recuantizar los pesos salvo la capa MTP, que sí se reentrenó para esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas: 40 capas (30 Gated DeltaNet y 10 sparse attention QSA), 256 expertos con 8 activos más un experto compartido, ×4 hyper-connections y tabla n-gram |
| Parámetros totales | ~35B (56.807.870.920 parámetros en metadatos del Hub), más una tabla n-gram de 20B y una capa MTP de 2B |
| Parámetros activos | ~3B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Unsloth Dynamic UD-IQ2_XXS (solo cambia la capa MTP); cabeza de salida Q5_K con shortlist dinámico q1_0 de 1.024 tokens |
| Idiomas soportados | No disponible (la model card cita evaluación de calidad en español e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos ficheros: `Qwen4-35B-A3B-UD-IQ2_XXS-VortiaxFlow-00001-of-00002.gguf` (12,17 GB) y `Qwen4-35B-A3B-UD-IQ2_XXS-VortiaxFlow-00002-of-00002.gguf` (11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA), un enrutador MoE con 256 expertos donde se activan 8 más un experto compartido, y conexiones hiperconectadas ×4. Adicionalmente dispone de una tabla de embeddings n-gram de aproximadamente 20B parámetros (11,5 GB en el segundo fichero GGUF) y una capa de multi-token prediction (MTP).

El trabajo de FJ-Martinez no reentrena el modelo base ni recuantiza los pesos: reordena los tensores, añade una copia podada de la cabeza de salida y cinco predictores pequeños aprendidos, y ajusta la capa MTP para la cuantización IQ2_XXS concreta. En concreto se reentrenaron 52 millones de parámetros de esa capa MTP (todo excepto sus expertos y su indexador de atención), partiendo de una versión anterior y entrenando sobre los valores cuantizados con los 4 pasos de borrador encadenados como en inferencia. Las otras 40 capas no se modifican. El resto de los pesos conserva los valores de la cuantización de Unsloth del 4 de diciembre de 2026; la versión Dynamic v3.5 publicada el 28 de diciembre no se ha adoptado todavía porque exigiría reajustar de nuevo la capa MTP.

La decodificación especulativa usa la capa MTP refinada (versión T7, 21 de diciembre de 2026): redacta hasta 4 tokens por paso y los verifica. Los umbrales por paso para cortar el borrador son 0,40, 0,20, 0,75 y 0,80, con cortes de probabilidad acumulada de 0,40, 0,25, 0,30 y 0,35. En las herramientas de Vortiax Flow el parámetro correspondiente es `--draft-p-min auto`. La cabeza de salida se lee en Q5_K y en carga se construye una copia de 1 bit (q1_0) de 40,5 MiB que preselecciona los 1.024 tokens más probables (`LLAMA_HEAD_SHORTLIST=q1_0:1024`), de forma que solo esos se evalúan con la cabeza Q5_K.

## Capacidades

- Generación de texto conversacional con etiquetas think (modo de razonamiento activable).
- Generación de código: el autor reporta pruebas escribiendo una página HTML+CSS de ~1.390 tokens.
- Razonamiento de varios pasos: la capa MTP también redacta el contenido de razonamiento cuando el modo thinking está activo.
- Decodificación especulativa integrada mediante la capa MTP ajustada para esta cuantización.
- Ejecución totalmente offline en iPhone mediante streaming de expertos desde el SSD.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades multilingües, tool calling y function calling: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: con 8 expertos activos y la caché de expertos en memoria, el modelo atiende conversaciones multi-turno sin conexión a velocidades de 45,2 tokens por segundo con MTP en chat, suficiente para una interacción fluida.
- Escritura de código en movilidad: el autor mide 59,3 tokens por segundo con MTP en una página HTML+CSS de ~1.390 tokens, un rendimiento apto para generar y revisar fragmentos de código directamente en el teléfono.
- Asistentes con modo de razonamiento: las etiquetas think permiten activar cadenas de razonamiento internas con 46,1 tokens por segundo (frente a 33,5 sin MTP).
- Procesamiento de prompts largos en dispositivo: el prefill por lotes alcanza 801 tokens por segundo con prompts de 2.357 tokens, adecuado para resumir documentos o analizar correos e informes locales.
- Demostraciones y prototipos de inferencia on-device: sirve como referencia reproducible (shas256 y tamaños documentados) para investigar streaming de expertos, decodificación especulativa y cuantizaciones sub-3 bit en hardware de consumo.
- Aplicaciones con requisitos de privacidad: al no requerir red, encaja en escenarios donde los datos no pueden salir del dispositivo, como notas personales o borradores de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Sí se documentan mediciones de velocidad en un iPhone 18 Pro Max (12 GB, A20 Pro, A20 Pro) del autor:

| Prueba | Resultado |
|---|---|
| Prefill, prompt de 2.815 tokens (con MTP) | 859 tok/s (3,3 s) |
| Generación con MTP, escritura de código (~1.390 tokens, greedy, motor v0.6) | 59,3 tok/s; 90 % de tokens aceptados (4,33 por paso) |
| Generación con MTP, chat (media de 3 respuestas largas) | 45,2 tok/s; 56-64 % de aceptación |
| Generación con MTP, thinking activado | 46,1 tok/s; 68 % de aceptación (33,5 tok/s sin MTP) |
| Generación sin MTP tras el prompt | 31,2 tok/s |

Sin MTP y con mediciones del 13 de diciembre de 2026 (greedy, tokens 10-149 de la respuesta): prompt de 48 tokens → prefill 81 tok/s, primer token 0,59 s, 31,0 tok/s; prompt de 749 tokens → prefill 437 tok/s, primer token 1,71 s, 31,2 tok/s; prompt de 2.357 tokens → prefill 801 tok/s, primer token 2,94 s, 30,9 tok/s. El autor indica que los kernels GPU rápidos usados en ese teléfono redondean de forma distinta, pero que frente a la compilación Q8_0 la divergencia KL en español e inglés es equivalente.

## Requisitos de hardware

- Memoria: el autor documenta ~1,6 GB de pesos residentes en memoria GPU y una caché de ~4,4 GB de expertos (131 de los 256 expertos por capa) en un iPhone de 12 GB; el resto se lee del SSD. El GGUF completo ocupa ~23,7 GB (12,17 + 11,52 GB).
- Hardware de referencia: iPhone 18 Pro Max (12 GB de RAM, chip A20 Pro). No se proporcionan mediciones en GPU de escritorio, A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta compatibilidad ni rendimiento en tarjetas de consumo; el paquete está pensado para Vortiax Flow en iOS.
- Despliegue: motor Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD), disponible en https://github.com/FJ-Martinez/vortiax-flow. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput: primer token de 0,59 s con prompt de 48 tokens y de 2,94 s con prompt de 2.357 tokens; generación de 31,0 a 31,2 tok/s sin MTP y de 45,2 a 59,3 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortiaxFlow-GGUF (este) | ~35B totales / ~3B activos + 20B n-gram + 2B MTP | No disponible | 31-59 tok/s en iPhone 18 Pro Max | Apache 2.0 | 2.503 descargas; GGUF en dos ficheros |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B activos | No disponible | No disponible | Apache 2.0 (según base_model) | Modelo original del que deriva este paquete |
| unsloth/Qwen4-35B-A3B-GGUF | Cuantización UD-IQ2_XXS del base; misma arquitectura | No disponible | No disponible | Apache 2.0 (según base_model) | Cuantización de Unsloth; versión Dynamic v3.5 del 28 de diciembre de 2026 |

No se dispone de datos de rendimiento ni de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Calidad medida solo en un dispositivo concreto (iPhone 18 Pro Max) y sin benchmarks de tareas (razonamiento, código, matemáticas); solo hay datos de velocidad.
- Los kernels GPU rápidos de esa plataforma redondean de forma distinta, por lo que el texto puede diferir de la ruta de streaming simple; el autor afirma equivalencia de calidad mediante divergencia KL frente a Q8_0 en español e inglés.
- Es una cuantización IQ2_XXS (sub-3 bits): no hay medición de degradación respecto al modelo en precisión completa.
- El paquete depende del motor Vortiax Flow; no se confirma su funcionamiento con otras implementaciones de llama.cpp.
- La cuantización base es la de Unsloth del 4 de diciembre de 2026; la versión Dynamic v3.5 del 28 de diciembre no está incorporada porque requiere reentrenar la capa MTP.
- El fichero total (~23,7 GB) supera la memoria disponible para una aplicación en iOS, de modo que el uso sin streaming de expertos no es viable en ese entorno.
- Sesgos, riesgo de alucinación y longitud de contexto soportada: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no constan restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
