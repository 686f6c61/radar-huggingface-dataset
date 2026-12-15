# loom-fun/Qwen4-35B-A3B-Loom-gfx1150

## Resumen

Qwen4-35B-A3B-Loom-gfx1150 es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario loom-fun. No es un modelo entrenado desde cero, sino una conversión y empaquetado optimizado para ejecutar el modelo base Qwen4-35B-A3B (arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, a juzgar por la nomenclatura A3B) sobre GPUs AMD con arquitectura gfx1150, en concreto la Radeon 890M integrada.

El paquete se generó con el flujo de trabajo loom-skills y está pensado para el runtime `hrx-loom` (versión 0.3.0), que permite servir el modelo con decodificación especulativa mediante MTP (multi-token prediction) y streaming de pesos desde el checkpoint, algo crítico porque el GGUF completo ocupa 33,5 GiB y no cabe en la GTT de 27 GiB de un equipo con 32 GB de RAM. La relevancia actual radica en que demuestra inferencia viable de un MoE de 35B en hardware consumer AMD integrado, con métricas comparadas frente a llama.cpp ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), inferida de la nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nomenclatura del nombre) |
| Parametros activos | 3.000 millones (según nomenclatura del nombre) |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por petición en la Radeon 890M con `--pool_backing=elastic` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) más paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del paquete Loom no las documenta.

La innovación técnica del paquete reside en el runtime: soporte de decodificación especulativa con MTP (profundidad 3 en las mediciones), streaming de la tabla n-gram de 26,8 GiB desde el checkpoint para no requerir los 33,5 GiB completos en memoria, y un pool de memoria elástico que permite servir hasta 32.768 tokens por petición dentro de un presupuesto de 28,5 GB. El paquete activa además espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) para reducir latencia.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`), con etiquetas think.
- Decodificación especulativa con MTP para acelerar la generación.
- Servicio multi-stream: hasta 4 peticiones paralelas con decodificación agregada.
- Contexto largo nativo de hasta 1.048.576 tokens (limitado a 32.768 por petición en la Radeon 890M).
- Capacidades de código, matemáticas y tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil con GPU AMD integrada: el paquete permite servir el modelo en una Radeon 890M con 32 GB de RAM mediante streaming de pesos, algo imposible con llama.cpp ROCm según las mediciones del autor.
- Procesamiento de documentos largos: con 32.768 tokens por petición en la Radeon 890M (y hasta 1M nativos en hardware con más memoria), es adecuado para resumir o analizar documentos extensos en prefill de 8k-16k tokens a ~660-709 tok/s.
- Servicio multi-usuario ligero: el modo de 4 streams paralelos con 56,6 tok/s agregados permite atender pequeñas cargas concurrentes en un único equipo consumer.
- Prototipado de agentes con razonamiento: el modo thinking opcional permite alternar entre respuestas rápidas y razonamiento extendido según la tarea.
- Evaluación de runtimes alternativos: útil para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y la misma máquina, con metodología documentada.
- Despliegue en entornos con presupuesto de memoria ajustado: el pool elástico y el streaming de la tabla n-gram permiten operar dentro de una GTT de 27 GiB configurada con `amd-ttm --set 27`.
- Integración en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` facilita sustituir proveedores externos por inferencia local.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1, hrx-loom 0.3.0, frente a llama.cpp ROCm b1397 con el mismo GGUF:

| Metrica | Loom | % del roofline |
|---|---|---|
| Decode tok/s, prompt corto | 28,0 | 67 % |
| Decode tok/s, contexto 2k | 26,4 | 61 % |
| Decode tok/s, contexto 32k | n/a | n/a |
| Prefill tok/s, documento 1k | 655,0 | 16 % |
| Prefill tok/s, documento 2k | 714,6 | 17 % |
| Prefill tok/s, documento 8k | 709,3 | 18 % |
| Prefill tok/s, documento 16k | 660,3 | 17 % |
| Prefill tok/s, documento 32k | n/a | n/a |
| 4 streams, decode agregado | 56,6 | 48 % |
| Tokens aceptados en decodificación especulativa | 33 % (decode), 36 % (decode 2k) | — |

llama.cpp ROCm no pudo medirse porque exige los 33,5 GiB del GGUF residentes, por encima de la GTT de 27 GiB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: presupuesto de servicio de 28,5 GB (`--memory_bytes=28500000000`); requiere GTT de al menos 27 GiB, es decir, una máquina de 32 GB de RAM.
- GPU probada: AMD Radeon 890M (gfx1150) en Ryzen AI 9 HX 375; el paquete declara ser el mismo en cualquier GPU, pero solo hay mediciones para gfx1150.
- No cabe en GPUs consumer NVIDIA de 24 GB sin cuantización adicional, dado el tamaño del GGUF (33,5 GiB) y el streaming de la tabla n-gram.
- Despliegue: runtime `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve`; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia/throughput: 28,0 tok/s en decode corto, 26,4 tok/s a 2k de contexto, 655-715 tok/s en prefill de 1k-16k, 56,6 tok/s agregados con 4 streams.
- Configuración del sistema: `sudo amd-ttm --set 27` (paquete Ubuntu `amd-debug-tools`) y reinicio para ampliar la GTT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-gfx1150 | 35B totales / 3B activos | 1.048.576 nativos; 32.768 en 890M | MIT | Paquete Loom para hrx-loom |
| Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF Q4_K_M en Hugging Face |
| llama.cpp ROCm b1397 sobre el mismo GGUF | 35B totales / 3B activos | no disponible | MIT | No ejecutable en 27 GiB de GTT según el autor |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo está validado en AMD Radeon 890M (gfx1150); el rendimiento en otras GPUs no está medido.
- Requiere configuración manual de la GTT (`amd-ttm --set 27`) y un equipo de al menos 32 GB de RAM; en máquinas con menos memoria no arrancará.
- El contexto efectivo en la Radeon 890M se limita a 32.768 tokens por petición, muy por debajo del millón nativo.
- No hay mediciones de decode a 32k de contexto ni de tokens aceptados en decodificación especulativa para el paquete completo (solo para decode y decode 2k).
- llama.cpp ROCm no sirve como alternativa directa en este hardware porque no cabe en memoria.
- No se documentan idiomas soportados, sesgos, riesgo de alucinación ni evaluaciones de calidad del modelo base.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del modelo base Qwen4-35B-A3B-GGUF para uso comercial.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-Loom-gfx1150
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- `info.json` con throughput y roofline: incluido en el repositorio del paquete
