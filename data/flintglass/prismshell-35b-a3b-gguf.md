# flintglass/PrismShell-35B-A3B-GGUF

## Resumen

PrismShell-35B-A3B es un ajuste fino especializado en Bash para Linux, DevOps y SRE, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.6-35B-A3B. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (20,25 GB), orientado a su ejecución local con llama.cpp y Ollama.

El modelo resuelve un problema concreto: la generación de scripts de shell que pasan ShellCheck sin advertencias y funcionan correctamente en entornos reales (nombres con espacios, guiones iniciales, globs, códigos de salida y limpieza con trap). Frente a su modelo base, mejora la tasa de aprobación Pass@1 en tareas de shell en 32,60 puntos porcentuales (de 29,40 % a 62,00 %) y reduce la longitud media de salida un 46,6 %.

Es relevante ahora porque ofrece un modelo de 35.505 millones de parámetros totales (arquitectura MoE, 3B activos según la nomenclatura A3B) ejecutable en hardware de consumo mediante cuantización Q4_K_M, con licencia Apache-2.0 y entrenado únicamente sobre un corpus sintético verificado con ShellCheck v0.10.0 y bash 5.x.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen3.6-35B-A3B) |
| Parámetros totales | 35.505.251.456 |
| Parámetros activos | 3B (según nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Ajuste | LoRA (adapter fuente: flintglass/PrismShell-35B-A3B) |
| Tamaño del repo | 72,7 GB |
| Pipeline | text-generation |
| Descargas / likes | 753 / 0 |
| Fecha de creación | 14 de diciembre de 2026 |
| Última actualización | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.505 millones de parámetros totales y 3B activos por token, sobre el que se aplica un ajuste fino con adaptador LoRA PEFT (flintglass/PrismShell-35B-A3B, Wave 53). Posteriormente se convierte a GGUF y se cuantiza a Q4_K_M (20,25 GB).

El entrenamiento se realizó sobre el dataset flintglass/PrismShell-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba retenida (hard_test). Cada script del corpus se verificó en vivo con ShellCheck v0.10.0 con severidad warning en modo bash, comprobación sintáctica con bash -n y ejecución en sandbox con bash -euo pipefail, incluyendo pruebas unitarias ocultas adversariales (espacios, comillas, globs, ficheros con guion inicial, ausencia de salto de línea final, códigos de salida y limpieza con trap). La selección de checkpoint se hizo estrictamente sobre validación (best_epoch=2). No se detalla en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de scripts Bash seguros y conformes a ShellCheck para administración de sistemas Linux.
- Gestión robusta de nombres de fichero con espacios, comillas, globs y guiones iniciales.
- Uso de buenas prácticas de scripting: modo estricto (-euo pipefail), comprobación de errores y limpieza con trap.
- Control de códigos de salida y manejo de fallos en pipelines.
- Tareas de DevOps y SRE: automatización, mantenimiento y normalización de ficheros, diagnóstico de sistemas.
- Solo idioma inglés según metadatos de idioma (en).
- Soporte de conversación (tag conversational) y compatible con endpoints inference.
- No constan capacidades de visión, audio, tool calling explícito ni modo de razonamiento dedicado; no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de normalización de ficheros: generar scripts que renombren archivos con espacios o guiones iniciales usando find, mv y comillas correctas, con verificación previa mediante ShellCheck.
- Scripts de mantenimiento en cron: el modelo produce scripts con -euo pipefail y trap para registrar errores y limpiar temporales, reduciendo fallos silenciosos en ejecuciones desatendidas.
- Onboarding en CI/CD: empaquetar scripts de despliegue o de recolección de artefactos que deben pasar controles de calidad estática (ShellCheck sin advertencias) como paso de validación en pipelines.
- Diagnóstico y auditoría de sistemas Linux: generar comandos o scripts para inspeccionar uso de disco, procesos, logs o permisos, con manejo explícito de errores y salida estructurada.
- Herramientas internas para SRE: crear utilidades de extracción de métricas, backup o limpieza de directorios con comprobaciones de existencia y retorno de código de salida adecuado.
- Asistentes de desarrollo integrados en IDE o CLI: responder peticiones en inglés como "escribe un script Bash limpio con ShellCheck que normalice nombres con espacios", con salidas más compactas (620 tokens de media frente a 1.162 del base).
- Generación de scripts desechables en entornos aislados: aprovechar su ejecución local con Ollama para prototipos de automatización sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Resultados en hard_test (n=500) publicados por el autor:

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismShell-35B-A3B (35B MoE / 3B activos) | 62,00 % | 91,2 % | 73,6 % | 62,0 % | 620,2 |
| Qwen3.6-35B-A3B | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1404,5 |
| Qwen/Qwen3.6-35B-A3B (base idéntico) | 29,40 % | 47,0 % | 33,2 % | 29,4 % | 1162,2 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1362,9 |

Comparación base frente a ajustado (etiquetas de la model card, sin invertir; el primer valor del listado corresponde al par base frente a entrenado según la tabla):

- All-Shell Pass@1: 29,40 % → 62,00 % (+32,60 pts).
- ShellCheck Zero-Warning: 47,0 % → 91,2 %.
- Tokens medios de salida: 1162,2 → 620,2 (-46,6 %).
- Selección de checkpoint: solo validación (best_epoch=2).

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 20,25 GB solo para los pesos Q4_K_M; sumando contexto y caché KV se recomienda reservar entre 22 y 26 GB según la longitud de contexto.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada para producción; en consumo cabe en RTX 4090 (24 GB) con margen limitado de contexto.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB), usando contexto reducido; no cabe en GPUs de 16 GB o menos en Q4_K_M salvo offload a CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run hf.co/flintglass/PrismShell-35B-A3B-GGUF:Q4_K_M) y cualquier runtime compatible con GGUF; la compatibilidad con vLLM o TGI no está indicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | All-Shell Pass@1 | Disponibilidad |
|---|---|---|---|---|---|
| PrismShell-35B-A3B-GGUF | 35,5B totales / 3B activos | no disponible | Apache-2.0 | 62,00 % | GGUF Q4_K_M en Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,5B totales / 3B activos | no disponible | no disponible en la información | 35,20 % | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | no disponible en la información | 34,40 % | no disponible |
| GPT-OSS-120B | 120B | no disponible | no disponible en la información | 33,00 % | no disponible |
| DeepSeek-V3.2 | no disponible en la información | no disponible | no disponible en la información | 21,40 % | no disponible |

La comparativa se limita a la métrica All-Shell Pass@1 publicada por el autor; el contexto y licencia de los modelos alternativos no figuran en la información disponible.

## Limitaciones y advertencias

- Entrenado solo en inglés: no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Distribución evaluada limitada: tareas puras de Bash con coreutils; la orquestación multi-host por SSH y las herramientas interactivas de TTY quedan fuera de la distribución evaluada según la propia model card.
- Corpus sintético: los scripts provienen de profesores y verificación automatizada; pueden existir sesgos hacia patrones del corpus y no cubrir casos reales arbitrarios.
- Riesgo de alucinación: como modelo generativo puede producir comandos peligrosos o incorrectos; es imprescindible revisar y pasar ShellCheck antes de ejecutar en producción.
- Pass@1 del 62,00 % en hard_test implica que casi un 38 % de las tareas fallan; no es adecuado para despliegue autónomo sin supervisión.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen/Qwen3.6-35B-A3B.
- Longitud de contexto no documentada: el rendimiento para entradas muy largas es desconocido.
- Solo se publica una cuantización (Q4_K_M), con posible pérdida de precisión frente a pesos originales.
- Sin likes ni historial de uso amplio (753 descargas): comunidad reducida, soporte y validación independiente limitados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismShell-35B-A3B-GGUF
- Adapter LoRA fuente: https://huggingface.co/flintglass/PrismShell-35B-A3B
- Dataset: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
