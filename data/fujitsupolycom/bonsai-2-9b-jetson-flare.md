# FujitsuPolycom/Bonsai-2-9B-Jetson-Flare

## Resumen

Bonsai-2-9B-Jetson-Flare es una exportación optimizada del checkpoint cuantizado `prism-ml/Ternary-Bonsai-2-9B-gguf` (licencia Apache-2.0) publicada por FujitsuPolycom para ejecutarse con el runtime Hyperflare de NVIDIA en hardware Jetson Orin (arquitectura `ga10b`, capacidad de cómputo SM87). Se trata de un núcleo de inferencia "flare-only": no usa Python, PyTorch, GGUF ni vLLM, sino un binario nativo en Rust con la API de controladores CUDA. El modelo es multimodal (image-text-to-text) y está pensado para desplegarse en dispositivos de borde con 8 GB de memoria (Jetson Orin Nano Super) o en variantes AGX Orin de 32 y 64 GB.

La relevancia de esta ficha radica en que demuestra que un modelo de 9.000 millones de parámetros cuantizado en ternario (PQ2_0) puede ejecutarse con contexto efectivo de más de 100.000 tokens y decodificación especulativa (DFlash2) en una GPU integrada de 8 GB, con un rendimiento medio de ~78,9 tok/s (pico de 114,2 tok/s) y prefill de ~690 tok/s a 2K. La arquitectura base deriva de Qwen3.5 según las etiquetas del repositorio, aunque la model card no detalla la arquitectura interna del transformer ni el número de tokens de entrenamiento.

El repositorio pesa 3,5 GB y la rama `main` es solo de metadatos; los pesos reales residen en las ramas `ga10b` (por defecto) y `c4` (cuatro peticiones concurrentes), que comparten el 100 % de los pesos de capas, torre de visión y DFlash2 (33/33 ficheros safetensors con SHA-256 idéntico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 según etiquetas; tronco cuantizado en ternario PQ2_0, torre de visión GPTQ Q2_K16/Q4_A64, decodificación especulativa DFlash2 |
| Parametros totales | 9.000 millones (según el sufijo "9B" del nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta ~160.300 tokens de KV en vivo en `ga10b` con `--memory-limit 0.95`; ~149.600 con `-200M`; ~137.600 por defecto. NIAH superado a 40,3K y 80,6K tokens |
| Tipos de cuantizacion | Ternario PQ2_0 (tronco, 3,31 GiB residentes), GPTQ Q2_K16/Q4_A64 (torre de visión), K4V8 (caché KV paginada), Q4_0 (DFlash2, vocabulario completo de 248.320 tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (33 ficheros `weights/*.safetensors`) para el runtime Flare; el checkpoint base está en GGUF |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del checkpoint `prism-ml/Ternary-Bonsai-2-9B-gguf`, preparado con el runtime Hyperflare (`NVIDIA/hyperflare-inference@651d2b764989`). El tronco principal emplea pesos ternarios PQ2_0 con 3,31 GiB residentes en memoria y sin descarga de embeddings a disco ("zero disk-embedding offload"). La torre de visión está cuantizada con GPTQ en Q2_K16 y Q4_A64, procesando 2.048 parches con 512 características. La caché KV es paginada con formato K4V8.

La innovación técnica principal es la decodificación especulativa DFlash2 con profundidad D=7, vocabulario completo de 248.320 tokens y verificación estocástica sin pérdida (TV=0). En `ga10b`, DFlash2 alcanza tasas de aceptación de d1=75,4 %, d2=56,9 % y d3=43,1 %, lo que supone 3,84 tokens por ronda con ventana W=8. Además, la exportación incluye una GEMM de prefill PQ2_0 con tiles BN=128×BM=64 y 2-CTA específica para SM87, y dimensionado de bloques DFlash2 ajustado a la anchura, sin derrames de pila en SASS. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el checkpoint original.

## Capacidades

- Generación de texto y razonamiento conversacional en formato chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Comprensión multimodal imagen-texto: descripción de imágenes y lectura de texto visible (OCR), con 4/4 aciertos en las pruebas OCR reportadas.
- Contexto largo con recuperación verificada: NIAH superado a 40,3K tokens (555,2 tok/s de prefill, 57,3 tok/s de decodificación) y a 80,6K tokens (445,6 tok/s de prefill, 29,8 tok/s de decodificación).
- Decodificación especulativa integrada (DFlash2) para acelerar la generación sin pérdida de calidad.
- Modo de razonamiento controlable mediante `chat_template_kwargs` con `enable_thinking` (etiquetas think).
- Concurrencia: la variante `@c4` atiende cuatro peticiones simultáneas con aislamiento verificado entre peticiones (0 fugas a 256 tokens, 4/4).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en dispositivo de borde: el modelo gestiona conversaciones multi-turno con hasta ~137.600–160.300 tokens de KV en vivo en Jetson Orin Nano Super 8 GB, lo que permite mantener historiales largos sin servidor externo.
- OCR y accesibilidad en tiempo real: la torre de visión con 2.048 parches y 512 características permite describir imágenes y leer texto visible (4/4 en pruebas OCR) en un dispositivo embebido, útil para gafas inteligentes o terminales de campo.
- Asistente local para documentación técnica: con contexto de 80,6K tokens verificado por NIAH, puede responder preguntas sobre manuales extensos cargados en la caché KV sin reindexación.
- Despliegue concurrente en servidor de borde: la variante `@c4` ofrece 126,4 tok/s agregados (pico de 135,1 tok/s, 33–36,5 tok/s por flujo) con aislamiento entre peticiones, adecuada para atender a varios usuarios en un Jetson AGX Orin de 32 o 64 GB.
- Prototipado de agentes multimodales en robótica: el pipeline image-text-to-text con arranque en ~7,2–7,4 s y API compatible con OpenAI facilita integrar percepción visual y diálogo en bucles de control embebidos.
- Evaluación de cuantización ternaria en producción: sirve como banco de pruebas para medir el impacto de pesos PQ2_0 y DFlash2 frente a checkpoints en punto flotante, con métricas de aceptación y throughput reproducibles.
- Sustitución de pilas Python/PyTorch en entornos restringidos: el runtime nativo en Rust con CUDA Driver API elimina dependencias de Python, GGUF y vLLM, lo que simplifica el despliegue en imágenes mínimas como `jetson-orin-slim`.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del propio autor en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, `flare` upstream `651d2b764989`, `cached_tokens=0`, 0 preempciones):

| Metrica | `ga10b` (C=1) | `c4` (C=4) |
|---|---|---|
| KV en vivo (default / -200M / 0.95) | 137,6K / 149,6K / 160,3K | 142,6K (-200M, 109 snapshots) |
| Prefill en frío 2K / 10K / 20K | 690,9 / 675,3 / 629,5 tok/s | no disponible |
| Decodificación T=1.0 (media / pico) | 78,9 / 114,2 tok/s | 126,4 agregado / 135,1 pico (33–36,5 por flujo) |
| Aceptación DFlash2 (d1/d2/d3) | 75,4 % / 56,9 % / 43,1 % (3,84 tok/ronda a W=8) | no disponible |
| NIAH 40,3K | PASS (555,2 prefill / 57,3 dec) | no disponible |
| NIAH 80,6K | PASS (445,6 prefill / 29,8 dec) | no disponible |
| OCR | 4/4 | 4/4 |
| Aislamiento entre peticiones | no aplica | 4/4, 0 fugas a 256 tokens |
| Tiempo de arranque | ~7,2–7,4 s | ~7,2–7,4 s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tronco ternario PQ2_0 ocupa 3,31 GiB residentes; el repositorio completo pesa 3,5 GB. En Jetson Orin Nano Super 8 GB (7.940 MiB de MemTotal con la imagen `jetson-orin-slim`) se obtienen ~137,6K–160,3K tokens de KV según el límite de memoria configurado.
- GPU recomendadas: Jetson Orin Nano Super 8 GB (SM87, `ga10b`, 8 SMs) y Jetson AGX Orin de 32 GB o 64 GB (con JetPack estándar, sin imagen slim).
- Cabe en GPU de consumo: no está orientado a GPUs de escritorio; el runtime Flare y la exportación están específicamente dimensionados para `ga10b`/SM87. No se documenta compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: binario `flare` v0.5.1+ de NVIDIA/hyperflare-inference (Linux ARM64, Ubuntu 24.04 / JetPack 7.2.2), con API compatible con OpenAI en `http://127.0.0.1:8000/v1/chat/completions`. No se usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en ~7,2–7,4 s; prefill de 690,9 tok/s a 2K y decodificación media de 78,9 tok/s (pico 114,2 tok/s) en `ga10b`; 126,4 tok/s agregados en `@c4`. Se recomienda ejecutar `sync && echo 3 > /proc/sys/vm/drop_caches` antes del lanzamiento en 8 GB para maximizar el margen de KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2-9B-Jetson-Flare (`ga10b`) | 9B (ternario PQ2_0) | ~137,6K–160,3K KV en vivo | 78,9 tok/s dec media, 690,9 tok/s prefill 2K | Apache-2.0 | Hugging Face, runtime Flare |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 9B (ternario) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF |
| Modelos 7–9B en punto flotante para Jetson | ~7–9B | típicamente 8K–32K | no disponible | variable | requieren pilas Python/PyTorch o llama.cpp |

La comparativa se limita al checkpoint base y a categorías genéricas, ya que la información proporcionada no incluye resultados de benchmarks de modelos alternativos concretos. La ventaja diferencial de esta exportación es el contexto efectivo superior a 100.000 tokens y la decodificación especulativa en 8 GB, algo que los checkpoints GGUF genéricos no documentan en esta fuente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo de razonamiento (`enable_thinking`) puede incrementar la verbosidad si no se controla.
- Limitaciones de contexto e idioma: los idiomas soportados no están disponibles; el contexto máximo práctico depende del límite de memoria configurado (137,6K por defecto, 160,3K con `--memory-limit 0.95`) y el rendimiento cae con la longitud (29,8 tok/s de decodificación a 80,6K frente a 57,3 tok/s a 40,3K).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime Hyperflare y la identidad del publicador `FujitsuPolycom` deben aceptarse en el primer arranque; conviene revisar los términos del runtime de NVIDIA por separado.
- Caveats para producción: el modelo solo funciona con el runtime `flare` v0.5.1+ en SM87/`ga10b`; no es portable a otras GPU sin reexportación. La rama `main` no contiene pesos (solo metadatos), por lo que hay que usar `ga10b` o `@c4`. En 8 GB es necesario liberar cachés de página antes del lanzamiento para evitar preempciones. No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Bonsai-2-9B-Jetson-Flare
- Checkpoint base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Releases de Flare: https://github.com/NVIDIA/hyperflare-inference/releases
- Imagen para Jetson Orin 8 GB: https://github.com/local-inference-lab/jetson-orin-slim
