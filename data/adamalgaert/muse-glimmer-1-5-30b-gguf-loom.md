# AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom

## Resumen

Muse-Glimmer-1.5-30B-GGUF-loom es un paquete de despliegue para el runtime Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-1.5-30B-GGUF`, en su variante `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`. Lo publica el usuario AdamAlgaert y está generado con el flujo de trabajo loom-skills sobre una GPU AMD Radeon AI PRO R9700.

El modelo base es un modelo multimodal de 30.000 millones de parámetros en cuantización INT4/Q4_K, con una ventana de contexto nativa de 1.048.576 tokens según la model card del paquete. El interés de esta publicación no reside en el modelo en sí, sino en la integración: ofrece presets de servicio (`full`, `draft`, `text`, `vision`) con decodificación especulativa DFlash-2, gestión elástica de memoria (`--pool_backing=elastic`) y una corrección documentada de un fallo de driver gfx1201 en `hrx-loom` 0.3.0.

Es relevante ahora porque documenta un caso real de serving de contexto largo (hasta 262.144 tokens por petición en los presets `text` y `vision`) sobre hardware AMD consumer/prosumer, con presupuesto de memoria explícito de 34 GB y evidencia de depuración reproducible de un fallo de GPU. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos segun la model card; 174.080 tokens por peticion en preset `full`, 196.608 en `draft`, 262.144 en `text` y `vision` con `--pool_backing=elastic` |
| Tipos de cuantizacion | INT4 / Q4_K (unico archivo citado: `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base ni sus datos de entrenamiento: la model card del paquete solo identifica el checkpoint de origen (`meta-models/Muse-Glimmer-1.5-30B-GGUF`, archivo INT4 Q4_K) y describe el stack de ejecución. El paquete incluye un drafter DFlash-2 para decodificación especulativa, compilado para profundidades de borrador de hasta 15 (registro de verificación de 16 tokens); los presets entregados usan profundidad 3 y admiten ajuste entre 1 y 15 mediante `execution.draft_depth`. Los parámetros de muestreo por defecto son los recomendados por Meta para Muse-Glimmer 1.5: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

La innovación técnica destacable es la gestión de memoria del pool con `--pool_backing=elastic` dentro de un presupuesto de 34.000.000.000 bytes, que permite servir peticiones de hasta 174.080-262.144 tokens según el preset. La model card documenta además un fallo de driver en gfx1201 (Radeon AI PRO R9700): un page fault de GPU seguido de timeout MES y `DATA_LOSS(15) ... gpu.event_wait` durante serving de contexto largo o concurrente, causado por reclamación de estado cuando las asignaciones de época completaban con el cómputo AQL aún en vuelo. La corrección validada está en la rama `fix/v0.3.0-state-reclaim-order` de `hrx-system`; el `hrx-loom 0.3.0` de PyPI no la incluye.

## Capacidades

- Generación de texto e inferencia multimodal `image-text-to-text` (preset `vision` con hasta 262.144 tokens por petición).
- Razonamiento configurable mediante el parámetro `reasoning_effort` de la API (la model card muestra `"low"`); la plantilla y el modo de pensamiento están activados por defecto en las mediciones.
- Decodificación especulativa con drafter DFlash-2 (profundidad ajustable de 1 a 15, por defecto 3).
- Servicio compatible con API OpenAI (`/v1/chat/completions` en el puerto 8080).
- Contexto largo: hasta 1.048.576 tokens nativos y 174.080-262.144 tokens por petición según preset y memoria disponible.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio ni idiomas específicos.

## Casos de uso

- Análisis de documentos extensos: con 174.080 tokens por petición en el preset `full` y 262.144 en `text`, el modelo puede procesar contratos, informes o bases de código completas en una sola petición sin troceado ni recuperación.
- Procesamiento de imágenes con contexto largo: el preset `vision` combina entrada de imagen y texto con hasta 262.144 tokens por petición, adecuado para revisión de capturas, diagramas o documentos escaneados junto a instrucciones extensas.
- Despliegue en hardware AMD de gama profesional: el paquete está generado y validado en una Radeon AI PRO R9700 con un presupuesto de memoria de 34 GB, lo que permite servir un modelo de 30B cuantizado a INT4 sin GPU NVIDIA.
- Integración con Lemonade: `lemonade pull AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom` permite incorporar el modelo a un servidor local con una sola orden, útil para entornos de desarrollo en estación de trabajo.
- Servicio de chat con API compatible con OpenAI: el endpoint `/v1/chat/completions` acepta el parámetro `reasoning_effort`, de modo que se puede desplegar detrás de clientes existentes y ajustar el coste de razonamiento por petición.
- Evaluación de decodificación especulativa: el rango de profundidad 1-15 del drafter DFlash-2 permitido por `execution.draft_depth` sirve para medir el compromiso entre velocidad y tasa de aceptación en una GPU concreta.
- Reproducción de depuración de drivers: el paquete incluye enlaces a un reproductor AQL determinista del fallo gfx1201, útil para equipos que validen builds de `hrx-system` antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que las mediciones locales en R9700 son evidencia de desarrollo y no resultados de DevLab ni valores estándar de la ficha; el campo `performance` de `info.json` permanece vacío. No se ofrecen cifras de throughput ni de latencia en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: la model card configura `--memory_bytes=34000000000` (34 GB) para el presupuesto de servicio en la Radeon AI PRO R9700 con `--pool_backing=elastic`.
- GPU recomendada: AMD Radeon AI PRO R9700 (gfx1201), único hardware con resultados documentados.
- GPU consumer: no disponible; no se documenta compatibilidad con GPU NVIDIA ni con otras GPU AMD.
- Software de despliegue: `lemonade` (`lemonade pull`) o `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de versión: el paquete está dirigido a `hrx-loom 0.3.0` (tag `v0.3.0`, commit `e2c41a72`), pero el 0.3.0 de PyPI no incluye la corrección de reclamación de estado; para servir en R9700 hay que usar un build 0.3.0 con ese parche o una versión posterior que lo incluya. Las mediciones de la ficha se recogieron con un `loom-serve` 0.3.0 parcheado localmente (`sha256 07c0f5dbe4c978bd7451b7dd7a07d18e1a6ebe5f7327ba835ebf3ae525313f90`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio en Hugging Face: 0,0 GB según los metadatos, lo que sugiere que los artefactos no están incluidos o se sirven aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom | 30B | 1.048.576 nativos; 174.080-262.144 por peticion | Sin benchmarks publicados | MIT | Hugging Face, 361 descargas |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | no disponible | no disponible en esta informacion | Hugging Face (modelo base) |
| Otros modelos de ~30B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones suficientes para comparar frente a alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: es un empaquetado Loom del GGUF `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`; cualquier limitación del modelo base aplica íntegramente.
- La cuantización INT4/Q4_K introduce pérdida de precisión frente a pesos de mayor bit depth; no se documenta evaluación de degradación.
- El campo `performance` de `info.json` está vacío y las cifras locales no son benchmarks estándar: no hay garantía de rendimiento reproducible.
- El 0.3.0 de PyPI puede provocar un page fault de GPU, timeout MES y `DATA_LOSS(15)` en gfx1201 bajo contexto largo o serving concurrente; es imprescindible aplicar el parche de reclamación de estado antes de usarlo en producción.
- Solo se documenta ejecución en AMD Radeon AI PRO R9700; el comportamiento en otras GPU no está verificado.
- El drafter DFlash-2 está compilado para profundidades de hasta 15; los presets entregados usan 3, no se han documentado mediciones de todas las profundidades en todos los presets.
- El repositorio ocupa 0,0 GB según los metadatos, lo que puede indicar que los archivos del paquete no están descargables directamente desde el Hub.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinación.
- La licencia MIT declarada corresponde al paquete; no se confirma en esta información la licencia del modelo base subyacente, conviene verificarla antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio runtime Loom: https://github.com/ROCm/hrx-system
- Tag v0.3.0 de hrx-system: https://github.com/ROCm/hrx-system/tree/v0.3.0
- Rama con la corrección validada: https://github.com/ROCm/hrx-system/tree/fix/v0.3.0-state-reclaim-order
- Rama equivalente en main: https://github.com/ROCm/hrx-system/tree/fix/defer-state-reclaim-during-epoch
- Reproducer del fallo AQL: https://github.com/ROCm/hrx-system/tree/repro/aql-partial-clear-v030
- Issue del fallo gfx1201: https://github.com/AdamAlgaert/hrx-system/issues/1
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
