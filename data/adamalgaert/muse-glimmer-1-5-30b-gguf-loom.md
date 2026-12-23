# AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom

## Resumen

Muse-Glimmer-1.5-30B-GGUF-loom es un paquete de despliegue para Loom, el runtime de inferencia para GPU AMD basado en ROCm desarrollado por el proyecto hrx-system, que empaqueta el checkpoint GGUF sin modificar `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` del modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF`. Lo publica el usuario AdamAlgaert y su valor no reside en los pesos, sino en los programas `.loom` y el `model.json` que permiten servir el modelo en una AMD Radeon AI PRO R9700 con decodificación especulativa DFlash y presets de memoria elástica.

El modelo subyacente es un modelo multimodal de 30.000 millones de parámetros en cuantización INT4 Q4_K, con una longitud de contexto nativa de 1.048.576 tokens y capacidad de entrada imagen-texto. El paquete es relevante porque demuestra una alternativa real a llama.cpp ROCm en hardware AMD, con mejoras medidas de entre 1,36x y 2,92x en velocidad de decodificación según el contexto.

La licencia es MIT y el paquete se generó con el flujo de trabajo loom-skills. Es un artefacto de desarrollo con dependencias muy concretas (build de desarrollo de hrx-loom 0.3.1.dev0 y un artefacto de CI de GitHub con fecha de caducidad), por lo que su uso en producción exige atención a esas restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto; el paquete es un runtime Loom, no una arquitectura nueva) |
| Parametros totales | 30B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 174.080 tokens por peticion con el preset `full`, 196.608 con `draft`, 262.144 con `text` y `vision` (con `--pool_backing=elastic`) |
| Tipos de cuantizacion | INT4 Q4_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, capas, composición del dataset o método de alineación como RLHF o DPO). Lo que sí documenta la model card es la capa de inferencia: el paquete Loom incluye decodificación especulativa con DFlash (DFlash2 con profundidad 3 en el preset `full`), gestión de memoria con `--pool_backing=elastic` dentro de un presupuesto de 34.000.000.000 bytes, y espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`.

Los presets (`full`, `draft`, `text`, `vision`) difieren en la ventana de contexto servida por petición y en el modo de decodificación especulativa. El paquete se generó con hrx-loom 0.3.0 y requiere un build de desarrollo de hrx-loom 0.3.1.dev0 (ROCm/hrx-system, commit `3a6f83ca`, artefacto de CI `17340403873`); la versión de PyPI no lo ejecuta todavía.

## Capacidades

- Generación de texto y conversación mediante API compatible con `/v1/chat/completions`.
- Entrada multimodal imagen-texto (`image-text-to-text`, tag `vision`), con preset específico `vision`.
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` (el ejemplo de la card usa `low`).
- Decodificación especulativa DFlash para acelerar la generación.
- Ventanas de contexto muy largas: hasta 262.144 tokens por petición en los presets `text` y `vision`, y hasta 196.608 en `draft`.
- Servicio concurrente: el benchmark local reporta 4 streams agregados.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en GPU AMD: con 174.080 tokens por petición en el preset `full` y 262.144 en `text`, el modelo puede procesar informes, contratos o expedientes completos en una sola llamada sin troceado, algo crítico en flujos de revisión legal o auditoría.
- Procesamiento de imágenes con contexto largo: el preset `vision` permite combinar capturas, diagramas o páginas escaneadas con instrucciones extensas, útil para extracción estructurada de información de documentación técnica.
- Despliegue en infraestructura AMD Radeon AI PRO R9700: el paquete está optimizado para `gfx1201` y ofrece entre 1,36x y 2,92x más velocidad de decodificación que llama.cpp ROCm en las mismas condiciones, lo que lo hace adecuado para entornos que ya tienen hardware AMD y no quieren migrar a NVIDIA.
- Servicio de chat con razonamiento ajustable: el parámetro `reasoning_effort` permite degradar el esfuerzo de razonamiento en consultas simples y subirlo en tareas complejas, controlando latencia y coste por petición.
- Atención al cliente automatizada multi-turno: la ventana de contexto de 174.080 tokens permite mantener historiales largos de conversación y documentación de producto en el mismo prompt, reduciendo la necesidad de resúmenes intermedios.
- Evaluación e investigación de runtimes alternativos: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm, con métricas de prefill y decode publicadas por contexto (de 1k a 32k documentos).
- Generación de código asistida: no hay datos específicos de rendimiento en código, pero el modelo base de 30B y la API de chat permiten integrarlo en asistentes de programación; conviene validar la calidad con benchmarks propios antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones locales de rendimiento del preset `full` en una AMD Radeon AI PRO R9700 (gfx1201), con tres sesiones nuevas por motor y un motor a la vez:

| Metrica | Loom tok/s | llama.cpp ROCm tok/s | Loom / llama.cpp |
|---|---:|---:|---:|
| Decode, prompt corto | 83,00 | 34,42 | 2,41x |
| Decode, contexto 2k | 96,62 | 33,06 | 2,92x |
| Decode, contexto 32k | 66,94 | 32,47 | 2,06x |
| Prefill, documento 1k | 1709,70 | 1283,60 | 1,33x |
| Prefill, documento 2k | 1783,20 | 1181,30 | 1,51x |
| Prefill, documento 8k | 1824,80 | 1290,50 | 1,41x |
| Prefill, documento 16k | 1802,50 | 1164,60 | 1,55x |
| Prefill, documento 32k | 1715,20 | 1094,10 | 1,57x |
| 4 streams, agregado | 143,80 | 105,60 | 1,36x |

Advertencia del propio autor: estos datos son evidencia de desarrollo local, no resultados de DevLab ni valores estándar de la card, y no corresponden a un benchmark nuevo de la revisión final del Hub. El campo `performance` de `info.json` está vacío. Los presets `text`, `draft` y `vision` no tienen ejecuciones equivalentes en el informe. La aceptación de DFlash varía según la carga de trabajo.

## Requisitos de hardware

- VRAM: el paquete se sirve con un presupuesto de memoria de 34.000.000.000 bytes (unos 31,7 GiB) en la Radeon AI PRO R9700, con pool elástico que crece según necesidad.
- GPU probada: AMD Radeon AI PRO R9700 (gfx1201) con VRAM dedicada local. No hay datos de otras GPU AMD ni NVIDIA.
- GPU de consumo: no disponible; el tamaño del repo figura como 0,0 GB y no se detallan requisitos para tarjetas de consumo.
- Despliegue: `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295`, `--memory_bytes=34000000000`, `--pool_backing=elastic` y preset `full`, `draft`, `text` o `vision`. El paquete se obtiene con `loom-fetch` desde Hugging Face.
- Dependencias: hrx-loom 0.3.1.dev0 (ROCm/hrx-system, commit `3a6f83ca`, artefacto de CI `17340403873`), instalado con `loom-skills/skills/loom-setup/scripts/install_loom.sh` y `gh auth login`. La versión de PyPI no ejecuta el paquete.
- Latencia y throughput: ver la tabla de benchmarks; en el preset `full`, 83-96,6 tok/s de decode según contexto y 1709-1824 tok/s de prefill en documentos de 1k a 32k.
- El artefacto de CI caduca el 2027-01-03; después hay que actualizar el pin del SDK o usar una release de PyPI con las funcionalidades necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-loom (este paquete) | 30B | 1.048.576 nativo; 174.080-262.144 por petición según preset | Decode 66,94-96,62 tok/s en R9700 (preset `full`) | MIT | Paquete Loom en Hugging Face; requiere build de desarrollo de hrx-loom |
| Muse-Glimmer-1.5-30B-GGUF (modelo base) | 30B | No disponible | No disponible | MIT (según el paquete) | GGUF en Hugging Face, ejecutable con llama.cpp ROCm |
| llama.cpp ROCm (motor de referencia en la comparativa) | No aplica (runtime) | No disponible | Decode 32,47-34,42 tok/s en R9700 | No disponible | Disponible en PyPI y repositorios |

No se dispone de datos de otros modelos de 30B comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete depende de un build de desarrollo de hrx-loom (0.3.1.dev0) descargado de un artefacto de CI de GitHub que caduca el 2027-01-03; la versión de PyPI no lo ejecuta. Sin refrescar el pin del SDK, el paquete deja de ser instalable.
- Los datos de rendimiento son mediciones locales de desarrollo, no benchmarks oficiales ni de DevLab; el campo `performance` de `info.json` está vacío.
- No hay resultados de calidad (MMLU, HumanEval, GSM8K) ni información sobre sesgos, alucinación o idiomas soportados.
- El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los pesos no se alojan en el repo y se obtienen del modelo base; conviene verificar la integridad del checkpoint (SHA256 `ded20b3bb3e98b9872a53e6e4c59b4b2e4c77d793c9559ac5c534d415addeb91`).
- Solo hay validación en AMD Radeon AI PRO R9700 (gfx1201); no hay datos de otras GPU AMD ni NVIDIA.
- El contexto máximo por petición depende del preset y del pool elástico; superar el presupuesto de 34.000.000.000 bytes puede degradar el servicio.
- La licencia MIT del paquete no garantiza que el modelo base tenga la misma licencia; hay que verificar la licencia de `meta-models/Muse-Glimmer-1.5-30B-GGUF` antes de uso comercial.
- La card está truncada en la sección de características; puede faltar información relevante.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Informe de rendimiento local: PERFORMANCE_LOCAL.md (en el repositorio del paquete)
- Datos de rendimiento local: PERFORMANCE_LOCAL.json (en el repositorio del paquete)
