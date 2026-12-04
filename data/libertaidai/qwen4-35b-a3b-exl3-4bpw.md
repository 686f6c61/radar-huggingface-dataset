# LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y empaquetado para ExLlamaV3 por LibertAIDAI. Se trata de un modelo de mezcla de expertos (MoE) multimodal texto-imagen con 56,8 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, lo que permite una inferencia muy eficiente en terminos de computo. La cuantizacion EXL3 reduce el checkpoint original de 105,84 GiB en BF16 a 31,74 GiB, manteniendo en BF16 exacto los tensores no expertos y comprimiendo unicamente los expertos enrutados y la tabla n-gram.

La relevancia de esta version radica en que hace viable desplegar un modelo de 1.048.576 tokens de contexto y capacidades de vision en una sola GPU de 32 GB, gracias a que la tabla n-gram de 20 mil millones de parametros se transmite desde memoria de host en lugar de residir en VRAM. El modelo base incorpora una arquitectura hibrida con capas Gated DeltaNet y Qwen Sparse Attention, ademas de un modulo de decodificacion especulativa (MTP) preservado en 6 bpw para mantener su calidad.

Esta ficha describe la variante 4.0 bpw, la de mayor calidad de la familia EXL3 publicada por LibertAIDAI, que incluye tambien builds de 3.5, 3.0 y 2.5 bpw. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 x Gated DeltaNet + 10 x Qwen Sparse Attention), 256 expertos enrutados top-8 + 1 compartido, modulo MTP |
| Parametros totales | 56,8 B (35 B lenguaje + 20 B n-gram + 2 B MTP); 11.760.936.339 en el checkpoint safetensors segun Hugging Face |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 4.00 bpw (expertos enrutados), EXL3 6 bpw (bloque MTP), EXL3 trellis K=4 / 4.125 bpw (tabla n-gram), BF16 byte-exact (resto de tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 40 capas que combina 30 capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention. La capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, con dimension intermedia de experto de 512. Ademas, incorpora una tabla n-gram (PLE) en la capa 2 con un vocabulario de 10 millones de bigramas/trigramas y una tabla de 160 M x 128, que aporta 20 B de parametros adicionales. El modulo MTP (multi-token prediction) de una capa actua como cabecera de decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el material proporcionado. La cuantizacion EXL3 se calibro sobre 128 filas x 2048 columnas y utiliza codebook `mul1` con `out_scales: auto`. Los tensores de atencion, GDN, indexador QSA, expertos compartidos, router, hyper-connections, proyecciones y normas PLE, embeddings de token, `lm_head` y la torre de vision se copian en BF16 byte-exact desde el checkpoint original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), gracias a la torre de vision preservada en BF16.
- Comprension de contexto extremadamente largo: hasta 1.048.576 tokens.
- Razonamiento de multiples pasos y uso como base para agentes, apoyado por el modulo MTP de decodificacion especulativa.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Capacidad de computo eficiente: solo ~3 B de parametros activos por token, lo que reduce el coste de inferencia frente a modelos densos del mismo tamano total.
- No se confirma en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, algo inviable en modelos con ventanas de 32K o 128K.
- Asistencia multimodal en escritorio: al caber en una GPU de 32 GB y aceptar entrada de imagen y texto, puede desplegarse localmente para tareas de descripcion de imagenes, extraccion de datos de capturas o soporte visual sin depender de la nube.
- Servicio de atencion al cliente con historial largo: la ventana de contexto permite mantener conversaciones multi-turno con memoria de interacciones previas y documentacion adjunta, manteniendo coherencia a lo largo de sesiones extensas.
- Investigacion sobre eficiencia de inferencia: la combinacion de MoE con ~3 B activos y cuantizacion EXL3 4 bpw lo convierte en un banco de pruebas para estudiar el equilibrio entre calidad y huella de VRAM en GPUs de consumo.
- Procesamiento por lotes de contenido audiovisual textualizado: con la tabla n-gram transmitida desde host, se puede ejecutar en un servidor con 32 GB de VRAM y mucha RAM para resumir o clasificar grandes volumenes de texto e imagenes.
- Despliegue en estaciones de trabajo con una sola RTX 5090: el autor verifica la generacion coherente en 1x RTX 5090 con 20,7 GiB de VRAM cargados, lo que habilita prototipado local de aplicaciones de vision-lenguaje sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los cuatro builds de la familia se validaron mediante carga, generacion y comprobacion de integridad de tensores, no mediante perplejidad o divergencia KL sobre conjuntos reservados. La unica prueba funcional reportada es que el prompt `What is 17*23?` devuelve 391 en los cuatro builds.

| Metrica | Resultado |
|---|---|
| MMLU, HumanEval, GSM8K | no disponible |
| Perplejidad / KLD | no medida (segun el autor) |
| Prueba de humo (17*23) | 391 en los cuatro builds |
| Error de reconstruccion de tabla n-gram (Frobenius relativo) | 0,0655 (6,55 %) sobre 16.384 filas muestreadas |

## Requisitos de hardware

- VRAM cargada medida: 20,7 GiB en 1x RTX 5090 con cache de 2K tokens (build 4.0 bpw).
- Huella total en disco: 31,74 GiB (trunk 21,91 GiB + tabla n-gram 9,84 GiB).
- GPU de 24 GB: encaje ajustado para el build 4.0 bpw; los builds de 3.0 bpw y menores son holgados en 24 GB.
- GPU de 32 GB: encaje comodo (unico escenario medido por el autor).
- GPU de 48 GB: encaje comodo (estimacion del autor a partir de la huella cargada).
- La tabla n-gram se transmite desde memoria de host o disco, por lo que no consume VRAM; se recomienda RAM de sistema abundante y almacenamiento rapido (NVMe) para evitar cuellos de botella.
- Opciones de despliegue: exclusivamente ExLlamaV3. Requiere una build con soporte de Qwen4 (`qwen4_moe`) y filas n-gram de 128; la build probada es ExLlamaV3 1.6.7 (commit 8c593e4) mas el parche `qwen4-exllamav3.patch` incluido en el repositorio, seguido de la recompilacion de la extension CUDA.
- No compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 56,8 B / ~3 B | 1.048.576 | EXL3 4 bpw | Apache-2.0 | ExLlamaV3 con parche |
| Qwen4-35B-A3B-EXL3-3bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 3 bpw | Apache-2.0 | ExLlamaV3 con parche |
| Qwen4-35B-A3B (BF16 oficial) | 56,8 B / ~3 B | 1.048.576 | BF16 (105,84 GiB) | Apache-2.0 | Requiere ~106 GiB |
| Qwen4-35B-A3B-EXL3-2.5bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 2,5 bpw | Apache-2.0 | ExLlamaV3 con parche |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado metricas de perplejidad ni de calidad de tarea para esta cuantizacion; el autor advierte que la tabla de bpw debe interpretarse como una escala de tamano/calidad, no como calidad medida.
- El error de reconstruccion de la tabla n-gram es del 6,55 % (Frobenius relativo) sobre las filas muestreadas, lo que puede degradar sutilmente el comportamiento dependiente de n-gramas.
- El encaje en GPU de 24 GB para el build 4.0 bpw es ajustado; se recomienda 32 GB o mas para produccion.
- Requiere una build parcheada de ExLlamaV3 y recompilacion de la extension CUDA; no funciona con versiones estandar ni con otros runners.
- La tabla n-gram se transmite desde host, por lo que el rendimiento depende de la RAM y del almacenamiento del sistema.
- Sesgos conocidos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles en la informacion proporcionada.
- Uso comercial permitido por la licencia Apache-2.0 heredada del modelo base, que incluye los archivos de licencia, tokenizer y processor oficiales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (4 de diciembre de 2026) sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B NVFP4 + EXL3: https://huggingface.co/collections/LibertAIDAI/qwen4-35b-a3b-nvfp4-exl3-6b12f53794c117a6b7ccb4cc
- Build 3.5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw
- Build 3.0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3bpw
- Build 2.5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-2.5bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
