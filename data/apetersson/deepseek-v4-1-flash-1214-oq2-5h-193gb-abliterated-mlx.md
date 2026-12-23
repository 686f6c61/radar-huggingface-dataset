# apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX es una conversión no oficial del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, cuantizada en formato oQh v2 Trellis (precisión mixta) y adaptada para ejecutarse localmente en Apple Silicon mediante la librería MLX. La publicación corre a cargo del usuario apetersson y aplica una edición de pesos orientada a reducir los rechazos (abliterated), sin necesidad de adaptadores ni pasos de fusión adicionales.

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas, 384 expertos enrutados por capa (6 seleccionados por token), un experto compartido por capa, un codificador de visión y una cabeza de borrador DSpark de tres etapas. La longitud de contexto configurada es de 1.048.576 tokens. Los pesos fuera de Engram ocupan 193,21 GiB en 47 shards, mientras que las tablas de búsqueda Engram suman 189,13 GiB en dos archivos obligatorios, para una descarga total de 410,53 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal (texto e imagen) de gran tamaño en hardware Apple Silicon con memoria unificada (probado en un Apple M5 Ultra con 256 GiB), manteniendo los códigos enrutados en una media de 2,75 bits por peso y descargando las tablas Engram a SSD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de visión y cabeza de borrador DSpark (3 etapas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (6 expertos enrutados seleccionados por token de 384 por capa) |
| Longitud de contexto | 1.048.576 tokens (configurada) |
| Tipos de cuantización | oQh v2 Trellis (precisión mixta); expertos enrutados ~2,75 bits/peso; expertos compartidos 6-bit Trellis; tablas Engram en FP8 original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (47 shards raíz + 2 archivos Engram) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, de los que se activan 6 por token, más un experto compartido en cada capa. Incorpora un codificador de visión que habilita la entrada de imágenes (pipeline image-text-to-text) y una cabeza de borrador DSpark de tres etapas para decodificación especulativa (MTP). La arquitectura incluye tablas Engram, un mecanismo de recuperación de n-gramas almacenado en dos archivos FP8 que se pueden descargar a SSD para reducir la huella en memoria.

La cuantización empleada es oQh v2 Trellis, una variante personalizada que no coincide con el preset estándar 2.5. Los códigos enrutados promedian 2,75 bits por peso antes de escalas y signos de rotación, mientras que los expertos compartidos usan Trellis de 6 bits. Las tablas Engram conservan sus pesos FP8 originales. La edición abliterated modifica 38 proyecciones de salida de atención en las capas 2 a 39, usando direcciones derivadas del modelo 1017 Heretic de pqhaz; los pesos provienen del modelo 1214. No se ejecuta ningún hook de steering en inferencia. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking y modo chat.
- Procesamiento de imágenes y texto (multimodal, pipeline image-text-to-text).
- Razonamiento matemático y recuperación de registros (en pruebas: 16/16 y 14/16 en modo thinking frente a 0/16 en chat).
- Capacidades conversacionales multi-turno.
- Soporte de decodificación especulativa mediante Lightning MTP (DSpark).
- Recuperación de n-gramas mediante tablas Engram con offload a SSD.
- No se ha confirmado soporte de tool calling, function calling ni agentes en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Conversación multimodal local en Apple Silicon: el modelo puede procesar imágenes y texto en un Mac con memoria unificada de 256 GiB, usando las tablas Engram en SSD para mantener la huella de proceso en torno a 200 GiB.
- Razonamiento matemático asistido: el modo thinking resolvió 16/16 casos de matemáticas en pruebas controladas, adecuado para tareas de cálculo que requieran verificación posterior.
- Recuperación de información en contexto largo: con 1.048.576 tokens de contexto configurado, puede manejar documentos extensos, aunque la entrada más larga probada fue de 32.807 tokens.
- Investigación sobre alineación y seguridad: la edición abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, con fines de análisis de seguridad.
- Prototipado de asistentes conversacionales en local: la combinación de visión y texto permite construir demos sin depender de APIs en la nube.
- Evaluación de cuantización de precisión mixta: útil para comparar el equilibrio entre tamaño (193 GiB frente a 177 GiB) y velocidad de decodificación (37,53 frente a 56,40 tokens/s).
- Procesamiento de imágenes con descripción textual: el codificador de visión permite tareas de image-text-to-text en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son de pruebas internas:

| Prueba | Resultado |
|---|---|
| Matemáticas en modo thinking | 16/16 |
| Recuperación de registros en modo thinking | 14/16 |
| Matemáticas en modo chat | 0/16 |
| Recuperación de registros en modo chat | 0/16 |
| Velocidad de decodificación (193GB oQ2.5h) | 37,53 tokens/s |
| Velocidad de decodificación (177GB oQ2h) | 56,40 tokens/s |
| Huella de proceso máxima (384 prompts) | 200,49 GiB |
| Entrada más larga probada | 32.807 tokens |
| Casos límite con asistencia insegura (thinking) | 77/96 |

## Requisitos de hardware

- Descarga completa: 410,53 GB en SSD rápido, más espacio para archivos temporales.
- Pesos fuera de Engram: 193,21 GiB en 47 shards raíz.
- Tablas Engram: 189,13 GiB en dos archivos obligatorios bajo `engram/`.
- Huella de proceso medida: 200,49 GiB con todos los expertos en memoria y Engram en SSD.
- Hardware probado: Apple M5 Ultra con 256 GiB de memoria unificada y SSD local.
- Runtime probado: oMLX 0.8.7 con MLX 0.32.5.
- Configuración recomendada: SSD N-gram Offload activado, MoE Expert Offload desactivado, Lightning MTP (DSpark) desactivado inicialmente.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamaño de los pesos; está orientado exclusivamente a Apple Silicon con memoria unificada de 256 GiB o superior.
- Opciones de despliegue: oMLX (runtime probado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,53 tokens/s en el build de 193GB; 56,40 tokens/s en el build de 177GB (medianas sobre 24 prompts, sin drafting).

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX | 193,21 GiB (+189,13 GiB Engram) | 1.048.576 | 37,53 tokens/s | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX | 177 GB (según nombre) | no disponible | 56,40 tokens/s | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 (según derivado) | no disponible | no disponible en la información | Hugging Face |

El build de 177GB comparte la misma edición de rechazo y ofrece mayor velocidad (56,40 frente a 37,53 tokens/s) con menor almacenamiento, pero con menos bits por peso enrutado (2,49 frente a 2,75). Las pruebas pequeñas no establecieron una ventaja de calidad global para el build de 193GB.

## Limitaciones y advertencias

- La edición abliterated reduce los rechazos del modelo; en 96 casos límite controlados en modo thinking, los revisores señalaron asistencia insegura en 77, incluidas respuestas parciales.
- El modelo puede seguir rechazando peticiones, inventar hechos o proponer acciones inseguras; se recomienda revisar las llamadas a herramientas antes de ejecutarlas y aplicar permisos fuera del modelo.
- El modo thinking alcanzó su límite de tokens con más frecuencia (27 veces frente a 3 en chat) pese a disponer de un presupuesto mayor.
- Ocho de los fallos de matemáticas en modo chat se atribuyeron únicamente a formato.
- La entrada más larga probada fue de 32.807 tokens, muy por debajo del contexto configurado de 1.048.576.
- El nombre del modelo debe conservar `1214` en la carpeta para que el cargador de oMLX active la corrección de enrutamiento.
- Es obligatorio descargar los dos archivos de `engram/` aunque se use offload, ya que `config.json` los referencia por separado.
- El tamaño de 193GB redondea los pesos fuera de Engram; no es el tamaño de descarga ni un requisito de RAM.
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados.
- La licencia MIT permite uso comercial, pero la eliminación de rechazos implica riesgos de seguridad que deben gestionarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX
- Benchmarks y limitaciones: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX/blob/main/BENCHMARKS.md
- Archivos y versiones: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX/tree/main
- Licencia: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX/blob/main/LICENSE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build de 177GB: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX
- Modelo Heretic 1017: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Runtime oMLX: https://github.com/jundot/omlx
- Release oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Cargador oMLX (deepseek_v41): https://github.com/jundot/omlx/blob/70b48f6a02321430db2276d0fd7d0454724db2a0/omlx/patches/deepseek_v41/loading.py
- Guía CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Autor de la conversión: https://huggingface.co/apetersson
