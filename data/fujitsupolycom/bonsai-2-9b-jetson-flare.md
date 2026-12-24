# FujitsuPolycom/Bonsai-2-9B-Jetson-Flare

## Resumen

Bonsai-2-9B-Jetson-Flare es un artefacto de despliegue del modelo multimodal prism-ml/Ternary-Bonsai-2-9B-gguf, reempaquetado por FujitsuPolycom para ejecutarse de forma nativa en NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b) mediante el runtime stock Hyperflare (`flare`). El modelo combina un tronco de pesos ternarios cuantizados en PQ2_0 (3,31 GiB residentes en VRAM, sin descarga a disco) con una torre de visión GPTQ (`Q2_K16`/`Q4_A64`), una caché KV paginada `K4V8` y decodificación especulativa `DFlash2` (`D=7`) con pesos `Q4_0`.

Resuelve un problema concreto de ingeniería: ejecutar un modelo de 9B con capacidad imagen-texto y contexto largo en hardware edge de consumo energético reducido, sin flags especiales del runtime. Con una ventana KV viva de entre 137,6K y 149,6K tokens según límite de memoria, ofrece prefill en frío de 690,9 tok/s (2K) y decodificación de 78,9 tok/s de media (pico 114,2) en modo `C=1`, y hasta 135,1 tok/s agregados en el modo `c4` de cuatro solicitudes concurrentes.

Es relevante ahora porque demuestra que una cuantización ternaria agresiva más decodificación especulativa sin pérdida (`TV=0`) permite llevar modelos multimodales de clase 9B a SoC Jetson con 8 GB de memoria, con validación de calidad en tareas de contexto largo (NIAH a 40,3K y 80,6K) y OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), tronco cuantizado ternario PQ2_0 con torre de visión GPTQ; base etiquetada como qwen3.5 |
| Parametros totales | 9B nominales (denominación del modelo base); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 149,6K tokens de caché KV viva en `ga10b` con `--memory-limit -200M` (137,6K por defecto, 160,3K con factor 0,95); 142,6K en `c4` |
| Tipos de cuantizacion | Tronco `PQ2_0` ternario; visión `Q2_K16` / `Q4_A64` GPTQ; KV `K4V8` paginada; especulación `Q4_0` DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 archivos `weights/*.safetensors`, SHAs idénticos entre ramas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de 9B nominales (etiquetado como qwen3.5 en las etiquetas de la ficha) cuyo tronco se ha cuantizado mediante una representación ternaria `PQ2_0` que ocupa 3,31 GiB residentes en VRAM. La torre de visión emplea cuantización GPTQ con esquemas `Q2_K16` y `Q4_A64`, procesando imágenes en parches de 2.048 con 512 características. La inferencia usa caché KV paginada con formato `K4V8` y decodificación especulativa `DFlash2` de profundidad `D=7` y vocabulario de 248.320 tokens.

La parte de despliegue incluye kernels específicos para SM87: una GEMM de prefill `PQ2_0` con configuración `BN=128×BM=64` y 2 CTA, junto con dimensionado de bloques del modelo especulativo ajustado al ancho, lo que evita derrames de registros a la pila local en el SASS. No se ofrecen datos sobre el conjunto de entrenamiento (tokens, mezcla del dataset, RLHF/DPO) en la información disponible; el modelo es una cuantización derivada (relación `quantized`) del repositorio prism-ml/Ternary-Bonsai-2-9B-gguf.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`): descripción de imágenes y lectura de texto visible.
- Reconocimiento óptico de caracteres (OCR): 4/4 aciertos reportados en ambas ramas.
- Contexto largo validado con NIAH (agujas en un pajar): acierto en 40,3K y 80,6K tokens.
- Decodificación especulativa integrada (`DFlash2`, `D=7`) con aceptación d1=75,4%, d2=56,9%, d3=43,1% y 3,84 tokens por ronda con `W=8`.
- Atención aislada entre solicitudes concurrentes: 4/4 aislamiento cruzado en la rama `c4`, sin fugas a 256 tokens.
- Modo de pensamiento controlable mediante etiquetas think; con `enable_thinking: false` o temperatura `>= 0,7` se pueden obtener respuestas directas sin bucles.
- Concurrencia configurable: rama `ga10b` en `C=1` y rama `c4` en `C=4`.
- Soporte de llamadas en estilo OpenAI Chat Completions (endpoint `/v1/chat/completions` con nombre de modelo servido `Ternary-Bonsai-2-9B`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en dispositivos edge: sobre una Jetson Orin Nano 8 GB, el modelo procesa una imagen recibida por cámara y genera una descripción o extrae el texto visible (4/4 en OCR), lo que sirve para inspección industrial o accesibilidad sin depender de la nube.
- Análisis de documentos largos en local: con una ventana KV de hasta 149,6K tokens y acierto NIAH a 80,6K, se pueden resumir informes extensos o manuales técnicos en el propio dispositivo, manteniendo el contexto completo en memoria.
- Inferencia concurrente en servidor pequeño: la rama `c4` mantiene cuatro solicitudes simultáneas con 142,6K tokens de KV y hasta 135,1 tok/s agregados, adecuada para un asistente multiusuario en un único SoC.
- Automatización de chat sobre API OpenAI: el runtime expone `/v1/chat/completions`, de modo que aplicaciones existentes pueden apuntar al endpoint local cambiando solo la URL y el nombre de modelo `Ternary-Bonsai-2-9B`.
- Agente de inspección en bucle cerrado: combinando prefill de 690,9 tok/s a 2K y decodificación de 78,9 tok/s, se pueden encadenar turnos de visión y texto en tiempo casi interactivo dentro de un pipeline de robótica o mantenimiento.
- Arranque rápido de servicios en campo: el tiempo de arranque de ~7,2–7,4 s con `flare` stock y 0 B de descarga a disco permite reiniciar el servicio tras un corte eléctrico o un reinicio del dispositivo sin penalización significativa.
- Prototipado de modelos ternarios: los pesos `PQ2_0` y la especulación `DFlash2` permiten investigar el compromiso calidad/memoria de modelos cuantizados ternarios sobre hardware de 8 GB, con métricas de aceptación y aislamiento entre peticiones ya documentadas.

## Benchmarks y rendimiento

Las cifras siguientes son medidas de despliegue declaradas por el autor (Jetson Orin Nano Super 8 GB, SM87, 8 SMs, NVMe local, `flare` `651d2b764989`, `--memory-limit -200M`, `cached_tokens=0`):

| Metrica | `ga10b` (C=1) | `c4` (C=4) |
|---|---|---|
| Prefill en frio (2K / 10K / 20K) | 690,9 / 675,3 / 629,5 tok/s | 690,9 / 675,3 / 629,5 tok/s |
| Decodificacion media (`T=1.0`, 10 prompts) | 78,9 tok/s (mediana 78,9; pico 114,2) | 85,3 tok/s (pico 109,8) |
| Decodificacion agregada C=4 | — | 126,4 tok/s media (pico 135,1; 33–36,5 por flujo) |
| Contexto KV maximo (`-200M`) | 149,6K tokens | 142,6K tokens (109 snapshots) |
| Tiempo de arranque | ~7,2–7,4 s | ~7,2–7,4 s |
| Aceptacion especulativa | d1=75,4%, d2=56,9%, d3=43,1% (3,84 tok/ronda con W=8) | no disponible |

Validación de calidad reportada: NIAH a 40,3K en PASS (555,2 tok/s prefill, 57,3 tok/s decode); NIAH a 80,6K en PASS (445,6 tok/s prefill, 29,8 tok/s decode); OCR 4/4 en ambas ramas; aislamiento cruzado 4/4 en `c4`.

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 3,31 GiB residentes para los pesos en ambas ramas, con 0 B de descarga a disco en tiempo de ejecución.
- Hardware objetivo: NVIDIA Jetson Orin Nano 8 GB (`SM87` / `ga10b`), recomendado en modo Orin Nano Super 25W con imagen `jetson-orin-slim` (7.940 MiB de `MemTotal`); también funciona en Jetson AGX Orin de 32 GB y 64 GB con JetPack stock.
- Memoria adicional: la caché KV exige margen; con `--memory-limit -200M` se alcanzan 149,6K tokens en `ga10b` y 142,6K en `c4`.
- Almacenamiento: SSD NVMe local con ~3,23 GiB de descarga.
- Runtime: `flare` stock v0.5.1+ (commit `651d2b764989` o superior), con `--memory-limit -200M` recomendado tras limpiar cachés de página; sin flags especiales adicionales.
- GPU de escritorio o centros de datos (A100, H100, RTX 4090): no se documentan perfiles para esos equipos; los kernels incluidos son específicos de SM87.
- Cabe en GPU de consumo: no aplica a este artefacto, que está orientado a la GPU integrada de Jetson Orin; no se reportan medidas en GPU de sobremesa.
- Opciones de despliegue: `flare` (repositorio NVIDIA/hyperflare-inference), que expone una API compatible con OpenAI en `/v1/chat/completions`; vLLM, llama.cpp, Ollama y TGI no están documentados para este artefacto.
- Latencia y rendimiento: arranque ~7,2–7,4 s; decodificación de ~78,9 tok/s por flujo en `C=1` y 126,4 tok/s agregados en `C=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2-9B-Jetson-Flare (FujitsuPolycom) | 9B nominales, tronco ternario PQ2_0 | 149,6K KV (ga10b, -200M) | 690,9 tok/s prefill 2K; 78,9 tok/s decode C=1 | apache-2.0 | Hugging Face, ramas `ga10b` y `c4` |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 9B nominales, artefacto GGUF base | no disponible | no disponible en la fuente | no disponible en la fuente (modelo base) | Hugging Face |
| Alternativas MoE de clase ~9B activos (p. ej. familias tipo Qwen) | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base del que deriva este artefacto; no hay comparativas publicadas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización ternaria (`PQ2_0`) del tronco: la degradación de calidad frente al modelo original no se cuantifica en la información disponible; las métricas reportadas se limitan a NIAH, OCR, aceptación especulativa y aislamiento concurrente.
- El artefacto está optimizado para SM87 / Jetson Orin Nano y AGX Orin; no hay garantía de funcionamiento ni de rendimiento en GPUs de sobremesa o de centro de datos sin recompilación de kernels.
- Los pesos están firmados y publicados por `FujitsuPolycom`, no por el autor original del modelo base; conviene verificar la relación de derivación con `prism-ml/Ternary-Bonsai-2-9B-gguf`.
- Con modo de pensamiento activado pueden producirse bucles de etiquetas think; el autor recomienda temperatura `>= 0,7` (rango declarado `[0.7, 1.0]`) o `enable_thinking: false` para respuestas directas.
- Idiomas soportados y sesgos por idioma: no disponibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual.
- En la rama `c4` el rendimiento por flujo cae a 33–36,5 tok/s mientras el agregado llega a 126,4–135,1 tok/s, por lo que el modelo es adecuado para concurrencia de baja exigencia por usuario.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener avisos de copyright y atribución.
- Fecha de creación 2026-12-20 y actualización 2026-12-21: artefacto muy reciente, con 0 descargas y 0 likes en el momento de la ficha, sin comunidad de validación independiente.
- El modo de memoria requiere ajustar `--memory-limit -200M` y limpiar las cachés de página antes del arranque para reproducir los valores de KV y rendimiento citados.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Bonsai-2-9B-Jetson-Flare
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson recomendada: https://github.com/local-inference-lab/jetson-orin-slim
- Lanzamiento del runtime `flare`: https://github.com/NVIDIA/hyperflare-inference/releases/latest/download/flare-linux-arm64.tgz
- Commit del modelo base citado: `82265ccc78ddaac4700286a35e9badcc32376dd9`
- Commit del runtime citado: `651d2b764989`
- Paper, blog y demo: no disponibles.
