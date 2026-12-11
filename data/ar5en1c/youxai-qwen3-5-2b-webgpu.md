# Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU

## Resumen

YouxAI-Qwen3.5-2B-WebGPU es una exportación cuantizada del modelo base Qwen/Qwen3.5-2B, empaquetada específicamente para ejecución local dentro de un navegador mediante WebGPU y WGSL. La desarrolla Ar5en1c (YouxAI Labs) y su propósito no es ofrecer un modelo nuevo, sino un artefacto de despliegue: pesos GPTQ de 4 bits preempaquetados junto con una cabeza nativa de Multi-Token Prediction (MTP) de una capa que actúa como drafter para decodificación especulativa en el navegador.

El modelo resuelve un problema concreto de ingeniería: ejecutar inferencia de un transformer de aproximadamente 298 millones de parámetros en una pestaña de Chrome sin llamadas al servidor tras el cacheado, con un runtime TypeScript y WGSL de cero dependencias (0 B de WASM, 249 KB minificados). La arquitectura subyacente es la de Qwen3.5-2B, con atención de tipo Gated DeltaNet según las etiquetas del autor, y el contexto se configura en la demo con `maxContext: 4096`, aunque la cabeza MTP se exporta con vocabulario caliente de 16K.

La relevancia actual reside en la combinación de decodificación especulativa nativa (MTP) con un motor WebGPU minimalista que, según las mediciones del autor, supera a Transformers.js y WebLLM en la misma sesión de navegador. El repositorio ocupa 1,1 GB y la licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con Gated DeltaNet (según etiquetas del autor) |
| Parámetros totales | 297.644.928 (dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de demo (`maxContext: 4096`); contexto nativo del base no disponible |
| Tipos de cuantización | GPTQ 4-bit en grupos de 32 con escalas f16; FFN `down_proj` en int8; embedding y LM head atados en una matriz 4-bit g32 |
| Idiomas soportados | no disponible (vocabulario recortado a 140.189 tokens: inglés, código y script latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone `model.safetensors` y cabeza MTP `mtp-q4-hot16k.safetensors`) |

## Arquitectura y entrenamiento

El backbone es el modelo base Qwen3.5-2B en su variante `v140k-broad`, cuantizado con GPTQ de 4 bits calibrado sobre texto público, sin LoRA fusionado. El vocabulario original de 248.320 tokens se recorta a 140.189 (inglés, código y script latino), lo que reduce `model.safetensors` de 1.211.436.224 a 1.086.869.400 bytes. La cabeza MTP nativa (`mtp-q4-hot16k.safetensors`, 34.516.792 bytes) empaqueta los 15 tensores `mtp.*` del modelo fuente en 18 entradas safetensors, con `qkv` y `gate_up` fusionados y `hot_rows`, y su cabeza de vocabulario caliente de 16.384 filas recoge filas directamente en la GPU desde la tabla de embedding atada del backbone. No hay entrenamiento adicional en esta exportación ("zero training" según el autor).

La innovación técnica principal es la decodificación especulativa mediante MTP ejecutada de forma residente en GPU (`drafter: 'mtp', draft: 2`, `K = 2`, `2x2` GPU-resident), que produce tokens idénticos al greedy plano verificados por SHA-256 (12/12 streams). El runtime `youxai-webgpu` está escrito en TypeScript y WGSL, sin WASM, y se distribuye como paquete npm instalable desde GitHub. Existe además un drafter entrenado pareado (EAGL1) en un repositorio separado.

## Capacidades

- Generación de texto y conversación multi-turno mediante `engine.generate` con roles de mensaje.
- Razonamiento y matemáticas: la model card reporta evaluaciones en GSM8K (134/200 flex en simulador 4-bit, 136/200 en fp32).
- Generación de código: evaluado en HumanEval (87/164 en 4-bit, 88/164 en fp32).
- Decodificación especulativa nativa con cabeza MTP y soporte de drafter alternativo EAGL1.
- Ejecución 100% local en navegador con WebGPU, sin llamadas al servidor tras el cacheado.
- Streaming de tokens mediante iterador asíncrono (`for await`).
- Soporte de vocabulario recortado orientado a inglés, código y script latino.
- Tool calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes embebidos en aplicaciones web: el modelo se carga con `loadDecoder` desde una URL de Hugging Face y genera respuestas en la propia pestaña, eliminando costes de servidor y latencia de red para chatbots de documentación o soporte dentro de un producto SaaS.
- Procesamiento de texto con privacidad estricta: al no haber llamadas al servidor tras el cacheado, encaja en herramientas internas donde los datos del usuario no pueden salir del navegador (borradores, notas, clasificación de texto sensible).
- Generación de código en entornos de documentación interactiva: con HumanEval reportado en torno a 87/164 en 4-bit, es adecuado para autocompletar snippets y explicar APIs dentro de portales de desarrolladores, no para pipelines de CI/CD de producción.
- Prototipado rápido de interfaces de IA: el runtime de 249 KB y la instalación vía `npm install github:Ar5en1c/youxai-webgpu` permiten integrar un decoder en demos y pruebas de concepto sin infraestructura.
- Aplicaciones offline-first y PWA: una vez cacheados los pesos (repo de 1,1 GB), la inferencia funciona sin conexión, útil en entornos con conectividad intermitente.
- Evaluación comparativa de motores de inferencia en navegador: sirve como referencia reproducible para medir throughput y consumo de RAM frente a Transformers.js y WebLLM en el mismo hardware.
- Educación y demostraciones técnicas: la verificación SHA-256 de que la salida especulativa coincide bit a bit con greedy plano lo hace útil para enseñar decodificación especulativa con garantías de corrección.

## Benchmarks y rendimiento

Mediciones del autor en Chrome 158, misma sesión, greedy, 4 prompts x 3 rondas (JSON, Math, Code, Prose), pesos servidos localmente:

NVIDIA RTX 5070 12 GB (Windows 11):

| Modo | JSON | Math | Code | Prose | Media tok/s | Tokens/ronda | TTFT | SHA-256 = plano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy plano | 365,76 | 368,61 | 366,87 | 365,61 | 366,71 | 1,00 | 36 ms | baseline |
| EAGL1 (drafter entrenado) | 484,89 | 554,56 | 464,23 | 333,00 | 459,17 | 2,03 | 35 ms | 12/12 |
| MTP nativo (cabeza 16K) | 537,98 | 604,50 | 535,47 | 405,72 | 520,92 | 2,42 | 54 ms | 12/12 |

Apple M1 (macOS, Chrome 158, bajo carga de fondo):

| Modo | JSON | Math | Code | Prose | Media tok/s | Tokens/ronda | TTFT | SHA-256 = plano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy plano | 43,13 | 45,16 | 45,33 | 45,20 | 44,71 | 1,00 | 226 ms | baseline |
| EAGL1 (drafter entrenado) | 77,92 | 91,76 | 79,00 | 54,55 | 75,81 | 2,03 | 227 ms | 12/12 |
| MTP nativo (cabeza 16K) | 88,88 | 98,54 | 91,97 | 66,02 | 86,35 | 2,42 | 239 ms | 12/12 |

Comparativa de motores en Apple M1 (misma sesión, greedy):

| Motor | Media tok/s | vs Transformers.js | vs WebLLM | RAM pico Chrome | Runtime JS + WASM |
|---|---:|---:|---:|---:|---|
| YouxAI WebGPU plano | 47,58 | 2,01x | 3,23x | 2,54 GB | 249 KB, 0 B WASM |
| YouxAI WebGPU Turbo (EAGL1) | 80,73 | 3,40x | 5,47x | 2,54 GB | 249 KB, 0 B WASM |
| Transformers.js 4.3.2 (q4f16) | 23,72 | 1,00x | 1,61x | 5,59 GB | 27,6 MB |
| WebLLM 0.2.89 (q4f16_1) | 14,75 | 0,62x | 1,00x | 3,60 GB | 13,5 MB |

Calidad en simulador PyTorch 4-bit (`v140k-broad`): GSM8K 134/200 flex (126/200 estricto) frente a 136/200 (128/200) en fp32; HumanEval 87/164 frente a 88/164 en fp32.

## Requisitos de hardware

- VRAM/GPU: el modelo corre sobre WebGPU, no sobre CUDA; requiere un navegador con soporte WebGPU (Chrome 158 verificado).
- GPU verificadas por el autor: NVIDIA RTX 5070 12 GB (Windows 11) y Apple M1 (macOS).
- Huella de memoria en navegador: 2,54 GB de RAM pico en Chrome (Apple M1) para el motor YouxAI, frente a 5,59 GB de Transformers.js y 3,60 GB de WebLLM.
- Tamaño en disco/red: repositorio de 1,1 GB; backbone de 1.086.869.400 bytes y cabeza MTP de 34.516.792 bytes.
- Despliegue: runtime `youxai-webgpu` vía npm desde GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia: TTFT de 54 ms (RTX 5070, modo MTP) y 239 ms (M1, modo MTP).
- Throughput: hasta 520,92 tok/s en RTX 5070 y 86,35 tok/s en M1 con MTP nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YouxAI-Qwen3.5-2B-WebGPU | 297.644.928 | 4096 (demo) | WebGPU + MTP, 4-bit GPTQ | Apache-2.0 | Hugging Face, npm |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | Modelo original sin cuantizar para navegador | no disponible | Hugging Face |
| Transformers.js 4.3.2 (q4f16) | no disponible | no disponible | Runtime de inferencia en navegador | no disponible | npm |
| WebLLM 0.2.89 (q4f16_1) | no disponible | no disponible | Runtime de inferencia en navegador | no disponible | npm |

La comparación relevante es de motor más que de modelo: con el mismo backbone, YouxAI reporta 2,01x sobre Transformers.js y 3,23x sobre WebLLM en modo plano, y 3,40x y 5,47x respectivamente en modo Turbo con EAGL1.

## Limitaciones y advertencias

- El vocabulario está recortado a 140.189 tokens (inglés, código y script latino); el rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea degradado.
- La cuantización 4-bit introduce deriva medible: GSM8K baja de 136/200 a 134/200 flex y HumanEval de 88/164 a 87/164 respecto a fp32 en el simulador del autor.
- Las mediciones de M1 se tomaron con carga de fondo (load average 17,8–19,8); solo son válidas las comparaciones dentro de la misma tabla.
- Requiere WebGPU y una versión de Chrome verificada (158); la compatibilidad con otros navegadores no está documentada.
- El repositorio tiene 123 descargas y 0 likes, con creación en diciembre de 2026; es un artefacto reciente y de un solo autor, sin validación independiente.
- Riesgo de alucinación inherente a un modelo de ~298M parámetros; no apto para tareas de alta precisión sin verificación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y el runtime deben verificarse por separado; el autor declara Apache-2.0 para el motor.
- El contexto de demo es de 4096 tokens; no se documenta el contexto nativo máximo del backbone.
- No hay información sobre sesgos, tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU
- Demo en HF Space: https://huggingface.co/spaces/Ar5en1c/YouxAI-WebGPU
- Demo en GitHub Pages: https://ar5en1c.github.io/youxai-webgpu/demo/
- Código del motor (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Repositorio del drafter EAGL1: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1
- Producto: https://youxai.app
- Manifiesto de integridad: https://huggingface.co/YouxAI-Labs/Qwen3.5-2B-MTP-WebGPU/resolve/main/sha256-manifest.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
