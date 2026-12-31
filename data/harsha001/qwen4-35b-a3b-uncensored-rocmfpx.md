# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B-Uncensored-ROCmFPX es una cuantización en formato GGUF de un modelo Qwen4 de 35.000 millones de parámetros con arquitectura MoE (3.000 millones de parámetros activos), editado para eliminar los rechazos y optimizado para GPUs AMD. Lo publica el usuario Harsha001 sobre el modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`, aplicando el formato propietario ROCmFPX y cuantizaciones del tipo ROCMIQ e imatrix, con soporte explícito para Vulkan y ROCm en chips Strix Halo.

El modelo resuelve un problema muy concreto: ejecutar un modelo de 35B con visión y modo de razonamiento en hardware AMD de gama alta de consumo, incluidos portátiles con APU Strix Halo (Radeon 8060S) y 128 GB de memoria unificada. Incluye MTP (multi-token prediction) integrado para decodificación especulativa, lo que permite alcanzar entre 69 y 94 tokens por segundo en un portátil de 13 pulgadas con límite de 60 W sostenidos.

Es relevante ahora porque, a fecha de diciembre de 2026, es una de las pocas cuantizaciones publicadas específicamente para el ecosistema ROCmFPX/Vulkan en AMD, con archivos de 2 bits de 23,7 GB que caben en GPUs de 16 GB, y porque la versión "uncensored" elimina los rechazos del modelo original (0/8 refusals según la model card). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, con torre de visión y MTP para decodificación especulativa |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue (`-c 32768`); contexto máximo no disponible |
| Tipos de cuantizacion | Q8_0, Q4_0/ROCMFP4 con base Q8, IQ2_XXS_ROCMIQ (2 bits), 2-bit Strix Quality; todas en formato ROCMFPX |
| Idiomas soportados | No disponible (no se indican idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFPX), con archivos separados mmproj en F16 para visión |
| Tamano del repo | 370,6 GB |
| Descargas | 37.773 |
| Likes | 2 |
| Creado | 2026-12-04 |
| Actualizado | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE: 35B parámetros totales y 3B activos por token. Incluye una torre de visión (pipeline `image-text-to-text`, archivo `mmproj-Qwen4-35B-A3B-F16.gguf`) y soporte de MTP integrado en los archivos cuantizados, que permite decodificación especulativa sin descargar componentes adicionales. Las cuantizaciones emplean tablas n-gram (`per_layer_token_embd`) almacenadas como parte del archivo, que pueden permanecer en RAM del sistema o en SSD si no caben en la VRAM, reduciendo la huella en GPU.

El proceso de cuantización ROCmFPX usa imatrix y produce métricas de fidelidad frente a BF16 documentadas por el autor: la versión Q8 tiene KL 0,028, 93,2% de mismo token top y perplejidad 6,58; la nueva 2-bit Strix Quality reduce la KL a 0,319 frente a 0,369 de la 2-bit anterior en WikiText-2, y a 0,464 frente a 0,569 en una prueba más exigente sobre siete áreas. Los detalles del entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`, pipeline `image-text-to-text`).
- Modo de razonamiento con niveles de esfuerzo (`high` por defecto, también `xhigh`), con etiquetas think propias del modelo.
- Visión: entrada de imágenes mediante la torre mmproj en F16 (verificada en CPU según el autor).
- Comprensión de imágenes junto con texto (por ejemplo, descripción de páginas web o generación de páginas con la prueba "pelican test").
- Capacidad MoE eficiente: solo 3B parámetros activos por token, lo que acelera la inferencia.
- Decodificación especulativa mediante MTP embebido (parámetro `--spec-type draft-mtp`).
- Funcionamiento en Windows con Vulkan y en Linux con ROCm/HIP.
- Modelo "uncensored": eliminación de rechazos (0/8 refusals reportados por el autor).
- Soporte de llama-server con plantilla de chat Jinja (`--jinja`).

## Casos de uso

- Asistente local de propósito general en portátiles AMD Strix Halo: con los archivos de 2 bits y la configuración de Vulkan, el modelo corre en un equipo con 128 GB de memoria unificada a entre 70 y 93 tokens/s, útil para conversaciones y redacción sin conexión a internet.
- Descripción y análisis de imágenes en local: la torre de visión permite pasar imágenes como entrada para resumir capturas de pantalla, describir fotografías o extraer información de diagramas, todo sin enviar datos a servicios externos. En teoría caben en una GPU de 16 GB con la cuantización 2-bit Strix Quality (12,2 GB en GPU más contexto).
- Generación de páginas web o maquetación visual: la prueba del autor con pelicanos en bicicleta (4 de 4 páginas correctas en la Q4 y 3 de 4 en la Strix Quality) muestra su uso para crear HTML o interfaces a partir de instrucciones de texto e imagen.
- Análisis de documentos extensos: con 32.768 tokens de contexto es adecuado para resumir artículos, informes o conversaciones largas manteniendo coherencia multi-turno.
- Investigación sobre sesgos y seguridad: al ser una versión uncensored, permite estudiar el comportamiento del modelo sin mecanismos de rechazo, útil para auditores de seguridad, evaluación de sesgos y desarrollo de sistemas de moderación.
- Prototipado en entornos de investigación universitaria con GPUs Radeon RX 7900 (gfx1100) o Strix Halo (gfx1151): la API compatible con OpenAI de llama-server permite conectar el modelo a aplicaciones existentes sin infraestructura en la nube.
- Asistente de programación local: el tamaño de 3B activos permite respuestas rápidas en equipos de consumo, aunque la información no incluye benchmarks de código; su uso es viable dentro de un editor como servidor local en `endpoints_compatible`.

## Benchmarks y rendimiento

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de cuantización y velocidad:

| Metrica | Q8 | Q4 | 2-bit (IQ2_XXS_ROCMIQ) | 2-bit Strix Quality |
|---|---|---|---|---|
| Tamano total | 59,0 GB | 37,0 GB | 23,7 GB | 23,7 GB |
| Memoria en GPU (sin contexto) | 37,2 GB | 21,6 GB | 12,2 GB | 12,2 GB |
| KL vs BF16 (WikiText-2) | 0,028 | no disponible | 0,369 | 0,319 |
| KL vs BF16 (test de 7 áreas) | no disponible | no disponible | 0,569 | 0,464 |
| Mismo token top que BF16 | 93,2% | no disponible | no disponible | no disponible |
| Perplejidad | 6,58 | no disponible | no disponible | no disponible |
| Rechazos | 0/8 | no disponible | no disponible | no disponible |

Velocidad en Strix Halo (Radeon 8060S, Vulkan, Windows, 60 W sostenidos):

| Archivo | Sin MTP | Con MTP |
|---|---|---|
| Q4 | 46 tokens/s | ~60 tokens/s |
| 2-bit (IQ2_XXS_ROCMIQ) | 61 tokens/s | ~80 tokens/s (rango 69-94) |
| 2-bit Strix Quality | 59 tokens/s | ~78 tokens/s (rango 70-93) |

## Requisitos de hardware

- VRAM estimada (sin contar contexto, aplicando la tabla del autor): Q8, 37,2 GB; Q4, 21,6 GB; 2-bit y 2-bit Strix Quality, 12,2 GB. La tabla n-gram puede quedar en RAM del sistema o en SSD.
- GPU recomendadas: Strix Halo con Radeon 8060S (Vulkan, hasta 94 tokens/s con MTP en 2 bits), Radeon RX 7900 (gfx1100, compilación con HIP), y GPUs de 24-32 GB para Q4. No se mencionan A100 ni H100, aunque por formato GGUF son compatibles con llama.cpp.
- GPUs de consumo: los archivos de 2 bits caben en 16 GB; Q4 necesita 24-32 GB (dos RTX 4090 o una RTX 4090 de 24 GB queda justa). El Q8 necesita una máquina de 128 GB de memoria unificada.
- Despliegue: llama.cpp compilado desde el repositorio ROCmFPX (`-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), con `llama-cli`, `llama-server` y `llama-mtmd-cli`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver la tabla de velocidad (46-94 tokens/s según archivo, MTP y condiciones térmicas). Requiere ROCmFPX `main` de 19 de diciembre de 2026 o posterior. Q4 y los dos 2-bit funcionan con Vulkan en Strix Halo (solo texto); Q8 y la entrada de imagen solo se verificaron en CPU.
- Se requiere `--spec-type draft-mtp --spec-draft-n-max 2` para el rango con MTP; valores más altos de `--spec-draft-n-max` fueron más lentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ROCmFPX (este) | 35B totales / 3B activos | 32.768 (ejemplo) | GGUF ROCmFPX | Apache 2.0 | Hugging Face (Harsha001) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF (Harsha001) | no disponible | no disponible | GGUF | no disponible | Hugging Face (~21 tokens/s en Strix Halo 128 GB) |

No hay datos de benchmarking comparativo entre estos modelos en la información disponible; la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Los pesos "uncensored" eliminan mecanismos de rechazo, por lo que el modelo puede generar contenido sensible (según admiten explícitamente 0/8 rechazos). No es adecuado para aplicaciones donde se requiera moderación estricta.
- La pérdida de fidelidad frente a BF16 en 2 bits es considerable: KL 0,319-0,464, es decir, degradación notable en comparación con Q8 (KL 0,028). El autor reporta 2 de 4 páginas correctas con `xhigh` en 2-bit frente a 4 de 4 en Q4.
- Riesgo de alucinación propio de modelos cuantizados a baja precisión; no hay datos de benchmarks estándar que lo cuantifiquen.
- La longitud máxima de contexto no está documentada; el ejemplo usa 32.768 tokens, pero no consta si el modelo base soporta más.
- Los idiomas soportados no están disponibles; no consta que haya sido evaluado en castellano.
- La cuantización ROCmFPX es propietaria y requiere compilar el fork ROCmFPX; el modelo no carga en llama.cpp estándar sin ese soporte.
- Las velocidades reportadas corresponden a medidas del autor en hardware concreto (Strix Halo, Windows, Vulkan, 60 W) y varían con el texto y la temperatura; en respuestas largas el rendimiento baja al calentarse el equipo.
- La inferencia de imágenes solo se verificó en CPU; el soporte de visión en GPU no está confirmado.
- El recuento de parámetros es el indicado en la ficha y no está verificado por tamaño de pesos; el tamaño del repo (370,6 GB) se debe a los múltiples archivos cuantizados.
- El modelo se creó y actualizó en diciembre de 2026; a la fecha de redacción (31 de diciembre de 2026), la versión "2-bit Strix Quality" lleva menos de tres días publicada, por lo que puede contener errores no detectados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
