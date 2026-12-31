# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Harsha001 y construida sobre la variante sin censura de OpenUncensored. El modelo original es un modelo de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con capacidades multimodales de imagen y texto, modo de razonamiento y una ventana de contexto que el autor emplea a 32.768 tokens en sus ejemplos de inferencia.

Lo diferencial de esta publicación no es el modelo base, sino el formato de cuantización ROCmFPX, orientado específicamente a aceleradores AMD (ROCm, Vulkan y APUs Strix Halo como la Radeon 8060S). El autor ofrece cuatro variantes de peso —Q8, Q4, 2-bit y una 2-bit Strix Quality añadida el 29 de diciembre de 2026— con tamaños que van de 23,7 GB a 59,0 GB, pensadas para que el modelo corra en máquinas de 16 GB, 32 GB, 128 GB y portátiles Strix Halo con memoria unificada.

Su relevancia actual radica en que demuestra inferencia de un MoE multimodal de 35B en hardware AMD de gama consumo con decodificación especulativa MTP integrada en los propios archivos, alcanzando velocidades de entre 59 y 94 tokens por segundo en un portátil Strix Halo de 13 pulgadas. Con 37.773 descargas y actualizaciones semanales desde el 4 de diciembre de 2026, es una publicación activa dentro del ecosistema AMD de IA local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (image-text-to-text) con torre de visión |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token) |
| Longitud de contexto | No especificada en la model card; los ejemplos de inferencia usan 32.768 tokens (`-c 32768`) |
| Tipos de cuantizacion | Q8_0 (ROCMFPX), Q4_0 (ROCMFP4 con base Q8), IQ2_XXS_ROCMIQ (2-bit) y 2-bit Strix Quality; Q6_K eliminado el 20 de diciembre de 2026 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`), con tabla n-gram por capa (`per_layer_token_embd`) y proyector multimodal `mmproj` en F16 |

Desglose de los archivos publicados:

| Archivo | Tamano total | Tabla n-gram | Resto del modelo | Uso recomendado |
|---|---:|---:|---:|---|
| Q8 | 59,0 GB | 21,8 GB | 37,2 GB | Maquinas de 128 GB, el mas fiel al original |
| Q4 | 37,0 GB | 21,6 GB | 21,6 GB | GPUs de 24 a 32 GB |
| 2-bit Strix Quality | 23,7 GB | 21,6 GB | 12,2 GB | GPUs de 16 GB y maquinas de 32 GB |
| 2-bit (IQ2_XXS_ROCMIQ) | 23,7 GB | 21,6 GB | 12,2 GB | Mismo tamano, ligeramente mas rapido |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token, lo que explica su perfil de velocidad lineal en parámetros activos. La publicación es una cuantización de segundo nivel sobre `OpenUncensored/Qwen4-35B-A3B-Uncensored`, a su vez una derivación sin rechazos del Qwen4-35B-A3B original. No se detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO, ni el proceso de eliminación de rechazos.

La innovación técnica más destacable de esta publicación son dos mecanismos propios del formato ROCmFPX: por un lado, la partición del modelo en una tabla n-gram por capa (`per_layer_token_embd`), que actúa como tabla de búsqueda de la que solo se leen unas pocas filas por token y que puede residir en RAM del sistema o en el SSD en lugar de la VRAM; por otro, la decodificación especulativa MTP (multi-token prediction) integrada en los archivos de pesos, que el usuario activa con `--spec-type draft-mtp --spec-draft-n-max 2` en `llama-server`. La cuantización se construyó con matrices de importancia (tag `imatrix`) y se mide con divergencia KL frente a BF16, porcentaje de coincidencia del token top respecto a BF16 y perplejidad sobre WikiText-2.

Calidad frente a BF16 según la model card:

| Archivo | KL vs BF16 | Coincidencia top-1 con BF16 | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|
| Q8 | 0,028 | 93,2 % | 6,58 | 0/8 |
| Q6_K (retirado) | 0,032 | 92,5 % | 6,57 | 0/8 |
| 2-bit Strix Quality | 0,319 | No disponible | No disponible | No disponible |
| 2-bit (IQ2_XXS_ROCMIQ) | 0,369 | No disponible | No disponible | No disponible |

El autor reporta también que la variante Strix Quality obtiene KL 0,464 frente a 0,569 de la 2-bit original en una prueba ampliada de siete áreas, a cambio de aproximadamente un 3 % más de latencia.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja activable mediante `--jinja`.
- Razonamiento en modo thinking con niveles de esfuerzo (`high`, `xhigh`); por defecto el modelo razona con esfuerzo `high`.
- Comprensión de imagen y texto ("image-text-to-text"), mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf`. El autor solo verificó la entrada de imagen en CPU, no en GPU.
- Decodificación especulativa MTP integrada, activable en `llama-server` para acelerar la generación.
- Uso conversacional y de instrucciones con muestreo recomendado específico: en modo thinking `temperature 1.0, top_p 0.95, top_k 20`; en modo no-thinking `temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5`.
- Comportamiento sin censura: la model card reporta 0 rechazos en 8 pruebas para los archivos Q8 y Q6.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con las herramientas `llama-cli`, `llama-server` y `llama-mtmd-cli` de ROCmFPX.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no se documenta explícitamente en la model card.

## Casos de uso

- Inferencia local en portátiles con APU Strix Halo: los archivos de 2 bits (23,7 GB) y el Q4 (37,0 GB) están dimensionados y optimizados para Radeon 8060S con Vulkan, con velocidades medidas de 59 a 94 tokens por segundo, lo que permite asistentes conversacionales fluidos sin GPU dedicada.
- Equipos con GPU AMD de gama consumo: el archivo 2-bit Strix Quality requiere 12,2 GB en GPU más contexto, por lo que cabe en tarjetas de 16 GB; el Q4 requiere 21,6 GB y está dirigido a GPUs de 24 a 32 GB.
- Despliegue con memoria de sistema como extensión: la tabla n-gram (21,6-21,8 GB) puede permanecer en RAM o SSD, de modo que equipos con 8-24 GB de VRAM pueden servir el modelo dejando esa tabla fuera de la GPU.
- Razonamiento asistido en local: el modo thinking con esfuerzo configurable (`high` por defecto, `xhigh` opcional) permite usarlo para análisis y resolución de problemas de varios pasos, limitando el consumo de tokens mediante el nivel de esfuerzo elegido.
- Flujos multimodales con imagen: mediante `llama-mtmd-cli` y el proyector `mmproj` F16 se pueden procesar consultas sobre imágenes en local, aunque el autor advierte que la entrada de imagen solo se probó en CPU.
- Escenarios donde el filtrado de contenido es un obstáculo: el modelo está explícitamente liberado sin rechazos, lo que interesa en investigación abierta sobre modelos, evaluación de seguridad y generación de contenido de ficción o creativo sin negativas automáticas.
- Integración en servidores HTTP con `llama-server`: el tag `endpoints_compatible` y la compatibilidad con plantilla Jinja permiten exponer una API compatible con clientes habituales, aplicando los parámetros de muestreo específicos del modelo segun el modo.
- Aprovechamiento de la decodificación especulativa: en entornos con `llama-server` se puede activar MTP para pasar de unos 46 a 60 tokens/s en el archivo Q4 y de unos 61 a 80 tokens/s en el 2-bit, según las mediciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento cuantitativos son las mediciones del autor sobre divergencia KL, coincidencia de token top, perplejidad y velocidad de inferencia, recogidos en las secciones anteriores.

Velocidad en Windows sobre portátil Strix Halo de 128 GB con Radeon 8060S, Vulkan y 60 W sostenidos:

| Archivo | Sin MTP | Con MTP |
|---|---:|---:|
| Q4 | 46 tokens/s | Aproximadamente 60 tokens/s |
| 2-bit (IQ2_XXS_ROCMIQ) | 61 tokens/s | Aproximadamente 80 tokens/s (rango 69-94) |
| 2-bit Strix Quality | 59 tokens/s | Aproximadamente 78 tokens/s (rango 70-93) |

## Requisitos de hardware

- VRAM estimada en GPU: 12,2 GB para los archivos 2-bit, 21,6 GB para Q4 y 37,2 GB para Q8, en todos los casos más el contexto. La tabla n-gram (21,6-21,8 GB) es adicional y puede quedarse en RAM del sistema o en SSD.
- GPUs recomendadas según el autor: GPUs de 16 GB para 2-bit, GPUs de 24 a 32 GB para Q4 y máquinas de 128 GB para Q8. El tag `amdga` y los ejemplos apuntan a AMD: `gfx1151` (Strix Halo) con HIP y `gfx1100` (Radeon 8060S) con Vulkan.
- Cabe en GPU de consumo: sí, en el caso de los 2-bit en tarjetas de 16 GB y Q4 en tarjetas de 24 GB; en portátiles Strix Halo de 13 pulgadas se han verificado las variantes Q4 y 2-bit.
- Opciones de despliegue: build de ROCmFPX (requiere la rama `main` del 19 de diciembre de 2026 o posterior) con `llama-cli`, `llama-server` y `llama-mtmd-cli`, compilado con `-DGGML_VULKAN=ON` o con `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (gfx1100 para RX 7900). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput medidos: entre 46 y 94 tokens/s según archivo, modo MTP y condiciones térmicas, con un promedio de aproximadamente 80 tokens/s en el mejor caso. El autor advierte que las respuestas largas se ralentizan cuando el portátil se calienta.
- Tamaño del repositorio: 370,6 GB, por el conjunto de variantes publicadas.

## Comparativa con modelos similares

No se han publicado datos comparativos frente a alternativas en la información disponible. A modo de referencia interna, la propia tabla de archivos del autor compara las cuatro variantes entre sí:

| Variante | Tamano | VRAM requerida | KL vs BF16 | Velocidad (con MTP) | Licencia |
|---|---:|---:|---:|---:|---|
| Q8 | 59,0 GB | 37,2 GB | 0,028 | No medida en Vulkan | Apache 2.0 |
| Q4 | 37,0 GB | 21,6 GB | No disponible | ~60 tokens/s | Apache 2.0 |
| 2-bit Strix Quality | 23,7 GB | 12,2 GB | 0,319 | ~78 tokens/s | Apache 2.0 |
| 2-bit IQ2_XXS_ROCMIQ | 23,7 GB | 12,2 GB | 0,369 | ~80 tokens/s | Apache 2.0 |

Comparativa frente a otros modelos de la misma categoría: no disponible.

## Limitaciones y advertencias

- El alcance del recuento de parámetros (35B totales, 3B activos) no está verificado; no debe inferirse tamaño de pesos ni VRAM únicamente a partir de esa cifra.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es una derivación sin censura cuyo origen y proceso de modificación no se documentan; conviene revisar las condiciones de la licencia del modelo base original.
- El comportamiento "uncensored" reportado (0/8 rechazos) implica que el modelo no aplica filtros de contenido: es un riesgo operativo en producción y requiere controles externos.
- La exactitud de los archivos cuantizados baja de forma notable en 2 bits: el KL de 0,319 de 2-bit Strix Quality contrasta con 0,028 de Q8, y solo el 93,2 % de coincidencia top-1 con BF16 en Q8.
- La entrada de imagen fue comprobada solo en CPU; Q4 y 2-bit se probaron en GPU únicamente con texto.
- Requiere ROCmFPX `main` del 19 de diciembre de 2026 o posterior; no funciona con builds estándar de llama.cpp ni con el `main` antiguo.
- Los resultados de velocidad son mediciones de un único autor en un único equipo, con condiciones de potencia (60 W sostenidos) y térmicas específicas; no son reproducibles oficialmente.
- No hay información sobre idiomas soportados, sesgos conocidos ni documentación de la plantilla de chat o de soporte de tool calling.
- El repositorio ocupa 370,6 GB, lo que exige planificar el almacenamiento antes de clonar.
- Los datos de calidad del archivo Q4 son incompletos en la model card (no consta su KL ni su perplejidad).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF (publicación del mismo autor): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
