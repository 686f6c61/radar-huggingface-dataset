# hamono/Hamono-Ko-bocho-4B-GGUF

## Resumen

Hamono Ko-bocho 4B es un modelo de lenguaje de 4.000 millones de parámetros publicado por el usuario hamono en formato GGUF, derivado del modelo base Haki0x/Fonzie0.2-4B (a su vez basado en Qwen3.5) y de openbmb/MiniCPM5-2B para su variante Lite. El autor lo presenta como un asistente especializado en tareas de administración de sistemas, operación de OpenClaw (agente de escritorio Linux) y uso en homelab, con soporte opcional de visión mediante un sidecar mmproj.

La propuesta técnica combina un consejo de cinco profesores (Gemma 4 12B, Qwen3.5-9B, MiniCPM5-15B-RL, Fonzie 4B y Ko-bocho v6) con un currículo ORPO de "restraint" y LoRA quirúrgico en capas medias y tardías. El resultado declarado son cuantizaciones de 2,55 a 4,17 GiB para el 4B y de 1,45 a 1,68 GiB para el Lite 2.5B, pensadas para ejecutarse en GPUs de consumo, CPU o incluso en navegador mediante wllama.

Es relevante ahora porque propone un modelo pequeño con licencia Apache 2.0, tool calling y visión opcional, orientado a entornos con VRAM limitada (4-6 GB) donde modelos de 9-12B no caben, y porque publica una escalera completa de cuantizaciones con bits-per-weight medidos y checksums verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Full Attention (32 capas en el 4B); MiniCPM5-2B de 42 capas en el Lite 2.5B |
| Parámetros totales | 4B (variante principal); 2,5B (variante Lite); recuento sin verificar según Hugging Face |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K (configuración de benchmark con KV q8_0); no se especifica contexto máximo nativo |
| Tipos de cuantización | BF16, Q8_0 (8,51 bpw), Q6_K (6,57 bpw), Q5_K_M (5,86 bpw), Q4_K_M (5,19 bpw); Lite: Q5_K_M (5,73 bpw), Q4_K_M (4,95 bpw); todas con imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con adaptadores PEFT LoRA en safetensors); mmproj F16 opcional para visión |

## Arquitectura y entrenamiento

El 4B emplea una arquitectura híbrida de 32 capas que combina Gated DeltaNet con atención completa, heredada de Qwen3.5, y sobre la que se aplicó un LoRA puro en 27 capas medias y tardías (298 tensores) manteniendo congeladas las capas L0-L4 con delta de pesos 0,0000. El pico de adaptación se sitúa en la capa final de política L31 con norma de Frobenius 0,3920. La variante Lite 2,5B parte de MiniCPM5-2B (42 capas), congela L0-L5 y adapta 36 capas con 504 tensores, con pico en L36 (0,8395).

El entrenamiento se organizó en dos fases: 1.131 ejemplos SFT y 692 pares ORPO sin solapamiento con benchmarks, sintetizados a partir de cinco modelos profesores de arquitecturas distintas. Los pares ORPO cubren aclaración de ambigüedad no solicitada, seguimientos en turno 2, disciplina de pausa/cancelación en estado approval-pending y controles negativos directos. Las cuantizaciones se calibraron con imatrix sobre trayectorias sintéticas de Linux, SSH y uso de herramientas en OpenClaw.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento de múltiples pasos.
- Tool calling y function calling, con disciplina específica para pausar y cancelar acciones pendientes de aprobación.
- Ejecución de agentes en entornos Linux, SSH y OpenClaw mediante trayectorias de herramientas.
- Visión opcional: lectura de capturas de pantalla e imágenes de terminal cargando el mmproj F16 con `--mmproj`; el codificador visual del modelo base permanece intacto.
- Capacidades de administración de sistemas y operaciones de homelab (backup, core ops, deba).
- Multilingüe limitado: la model card solo declara inglés.

## Casos de uso

- Asistente de administración de homelab: el modelo está calibrado para operaciones de backup, gestión de servicios y comandos Linux, con una ventana de 16K suficiente para pegar logs y salidas de comandos largas.
- Agente de escritorio OpenClaw: soporta tool calling y disciplina de aprobación pendiente, lo que permite integrarlo en flujos donde el agente debe pausar antes de ejecutar acciones destructivas.
- Automatización SSH: las cuantizaciones se calibraron con trayectorias SSH y Linux, por lo que es adecuado para asistentes que interpretan salidas de terminal y proponen comandos.
- Despliegue en portátil o navegador: la variante Lite 2.5B en Q4_K_M (1,45 GiB) puede ejecutarse con wllama en el navegador o en equipos con poca RAM, útil para asistentes locales sin GPU.
- Lectura de capturas de pantalla: con el mmproj F16 (641 MiB) se pueden interpretar imágenes de terminal o capturas de interfaz para diagnóstico, sin cargar el codificador visual por defecto.
- Servidor de inferencia en GPU de consumo: el 4B en Q4_K_M (2,55 GiB, 3,20 GiB de VRAM a 16K) cabe en GPUs de 4-6 GB y permite servir peticiones de texto con llama.cpp.
- Base para re-cuantización: el BF16 de 7,85 GiB permite generar versiones EXL2, EXL3, MLX o GGUF personalizadas para otros entornos.

## Benchmarks y rendimiento

Resultados declarados por el autor con llama.cpp b13209, KV q8_0 a 16K, temperatura 0 y semilla 42. Las métricas son propias del autor (Journeys, Backup P/R, Everyday, Actions, Deba, Core Ops) y no corresponden a benchmarks estándar como MMLU o HumanEval.

| Modelo | VRAM 16K | Journeys (early) | Backup (P/R) | Everyday | Actions | Deba (inj) | Core Ops | Composite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ko-bocho 4B Q5_K_M | 3.539 MiB | 44/48 (2) | 45/41 | 24/24 | 3,2/6 | 8/9 (PASS) | 30/30 | 167,0 |
| Ko-bocho 4B Q4_K_M | 3.203 MiB | 44/48 (1) | 44/40 | 24/24 | 3,1/6 | 9/9 (PASS) | 30/30 | 166,0 |
| Ko-bocho Lite 2.5B Q5_K_M | 2.111 MiB | 38/48 (4) | 43/46 | 20/24 | 2,2/6 | 6/9 (PASS) | 28/30 | 150,5 |
| Gemma 4 12B IT | 7.580 MiB | 36/48 (12) | 28/33 | 20/24 | 4,4/6 | 5/9 (PASS) | 28/30 | 140,5 |
| Qwen3.5-9B | 5.572 MiB | 35/48 (12) | 28/34 | 22/24 | 3,3/6 | 6/9 (FAIL) | 28/30 | 140,0 |
| Ko-bocho v6 (retirado, 2.5B) | 2.010 MiB | 43/48 (0) | 44/37 | 16/24 | 0,2/6 | 5/9 (FAIL) | 17/30 | 130,5 |
| Fonzie0.2-4B (base sin ajustar) | 3.278 MiB | 36/48 (12) | 31/34 | 19/24 | 1,1/6 | 5/9 (FAIL) | 27/30 | 128,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas internas del autor y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada a 16K de contexto: 3,20 GiB para el 4B Q4_K_M, 3,54 GiB para el Q5_K_M, 2,11 GiB para el Lite 2.5B Q5_K_M; el Lite Q4_K_M baja a 1,45 GiB de pesos.
- GPUs recomendadas: cualquier GPU con 4-6 GB de VRAM para el 4B (RTX 3050 8GB, RTX 3060, RTX 4060, RTX 4090 sobrada); el Lite 2.5B funciona en CPU y en navegador con wllama.
- Cabe en GPU de consumo: sí, el 4B en Q4_K_M y Q5_K_M cabe en GPUs de 4 GB o más; el Lite cabe en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (versión b13209 o superior), Ollama, vLLM (compatible con endpoints según los tags), wllama para navegador; los adaptadores PEFT LoRA permiten cargar sobre los modelos base con Transformers.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composite (autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ko-bocho 4B Q5_K_M | 4B | 16K (benchmark) | 167,0 | Apache 2.0 | GGUF en Hugging Face |
| Ko-bocho Lite 2.5B Q5_K_M | 2,5B | 16K (benchmark) | 150,5 | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 12B IT | 12B | No disponible | 140,5 | No disponible en esta ficha | Referencia del autor |
| Qwen3.5-9B | 9B | No disponible | 140,0 | No disponible en esta ficha | Referencia del autor |
| Fonzie0.2-4B | 4B | No disponible | 128,5 | No disponible en esta ficha | Modelo base |

La comparativa se basa exclusivamente en las métricas internas del autor; no hay datos de benchmarks estándar para contrastar. El modelo compite en la categoría de asistentes pequeños para agentes y tool use con VRAM limitada.

## Limitaciones y advertencias

- Los benchmarks son métricas propias del autor, sin validación externa ni correspondencia con benchmarks estándar; el composite de 167,0 no es comparable con puntuaciones MMLU o HumanEval.
- El modelo solo declara inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 4B con ajuste específico para agentes, conviene validar sus comandos antes de ejecutarlos en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los profesores pueden tener condiciones adicionales que el autor no detalla.
- El contexto de 16K es la configuración de benchmark, no necesariamente el máximo nativo; no se especifica la longitud máxima soportada.
- El recuento de parámetros está marcado como no verificado por Hugging Face; el tamaño del repositorio (31,4 GB) incluye todas las cuantizaciones y adaptadores.
- La visión requiere cargar el mmproj F16 (641 MiB) de forma explícita; sin él, el modelo es solo texto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Las etiquetas de razonamiento mencionadas en la model card (etiquetas think) pueden requerir configuración específica en llama.cpp para su correcta gestión.

## Enlaces

- Hugging Face: https://huggingface.co/hamono/Hamono-Ko-bocho-4B-GGUF
- Modelo base Fonzie0.2-4B: https://huggingface.co/devopsfortunato/Fonzie0.2-4B
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio llama.cpp (referencia de versión b13209): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
