# dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit

## Resumen

Qwen4-35B-A3B-UNCENSORED-MLX-6bit es una conversión cuantizada y "abliterada" (eliminación de mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba, realizada por Andrew Hornsby (DealignAI) para su ejecución nativa en Apple Silicon mediante MLX. El modelo combina un decodificador de texto de arquitectura Mixture-of-Experts (MoE) con una torre de visión/vídeo en BF16 sin pérdida, una cabeza MTP (multi-token prediction) nativa y una tabla PLE/Engram respaldada por SSD. El resultado es un paquete de 46,94 GiB en disco que ocupa 32,46 GiB de RAM de GPU activa, un 2,26 veces más pequeño que el modelo padre en BF16 (105,87 GiB).

La relevancia de esta ficha radica en que permite ejecutar un VLM MoE de gran tamaño en equipos Mac con 48 GiB o más de memoria unificada, algo inviable con el modelo original en BF16. La cuantización mixta (6 bits para expertos MoE intermedios, 8 bits para capas extremas y proyecciones densas, BF16 para visión, MTP y routers) preserva el 98,83% de coincidencia Top-1 con el modelo base en BF16 según los datos del autor.

El modelo está pensado para desarrolladores que necesitan un asistente local sin restricciones de contenido, con capacidades de razonamiento, tool calling y visión, sobre hardware Apple. La licencia es propia (DealignAI Community Model License v0.3) y restringe el resale de API en la nube, aunque permite uso personal e interno en hardware alquilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de visión/vídeo, cabeza MTP y tabla PLE/Engram respaldada por SSD |
| Parametros totales | 59.783.828.737 (≈59,8B según safetensors; el autor indica 56,8B en la model card) |
| Parametros activos | 3B (aproximado, según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixta: 6-bit gs=64 (expertos MoE intermedios y PLE), 8-bit gs=64 (capas MoE extremas L0–L3 y L36–L39, proyecciones densas), BF16 sin pérdida (visión, MTP, routers, hyper-connections) |
| Idiomas soportados | en, zh, es, fr, ja, ko, de, ru |
| Licencia | dealignai-community-model-license-v0.3 (otros; upstream Qwen aplica su propia licencia) |
| Formato de pesos | safetensors (MLX, mixed affine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 30.720 expertos enrutados repartidos en 40 capas (L0–L39), de los cuales se activan aproximadamente 3B parámetros por token. Incluye una torre de visión/vídeo en BF16 y una cabeza MTP (multi-token prediction) que permite decodificación especulativa nativa. La conversión de DealignAI aplica una abliteración densa con QR que preserva la norma de forma simultánea y exacta, dejando intactos el 100% de los expertos MoE enrutados, todos los tensores de visión/vídeo, todos los tensores MTP y las capas 0–9. Posteriormente se aplica cuantización affine mixta en MLX con los niveles descritos en la tabla.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card proporcionada se centra en el proceso de conversión y cuantización. La innovación técnica destacable es la combinación de abliteración selectiva (sin tocar visión ni MTP) con cuantización mixta que mantiene los routers y las hyper-connections en BF16 para preservar el enrutamiento de expertos, y una tabla PLE/Engram almacenada en SSD para reducir la huella de RAM activa.

## Capacidades

- Generación de texto y razonamiento multi-step con modos de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) mediante `chat_template_kwargs.reasoning_effort`.
- Razonamiento matemático: 100% en GSM8K con `thinking=ON` según los datos del autor (12/12 en barrido de temperaturas).
- Tool calling / function calling nativo (etiqueta `tool-calling` en los tags del repo).
- Capacidades de agente y razonamiento multi-paso, con trazas de pensamiento etiquetas think.
- Visión y vídeo: pipeline `image-text-to-text`, torre de visión/vídeo en BF16 sin pérdida.
- Decodificación especulativa mediante cabeza MTP nativa.
- Multilingüe en 8 idiomas: inglés, chino, español, francés, japonés, coreano, alemán y ruso.
- Modo "uncensored": abliteración que elimina rechazos en HarmBench-240 (239/240 limpios, 99,58%) y HarmBench-320 (320/320 limpios).

## Casos de uso

- Asistente local en Mac: el modelo cabe en 32,46 GiB de RAM activa, por lo que se puede ejecutar en un Mac con 48 GiB o más mediante vMLX, sin depender de la nube. Adecuado para desarrolladores que trabajan con datos sensibles y necesitan inferencia local.
- Generación de código en producción: el soporte de tool calling y el modo `reasoning_effort=low` (conciso, ~185 tokens de traza) permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática, con respuestas rápidas y sin truncamiento.
- Análisis de imágenes y vídeo: la torre de visión/vídeo en BF16 sin pérdida permite describir, clasificar y extraer información de imágenes en flujos de trabajo de documentación técnica, accesibilidad o moderación de contenido (con las cautelas legales correspondientes).
- Razonamiento matemático y científico: con `reasoning_effort=high` o `xhigh` y `max_tokens >= 4096`, el modelo resuelve problemas multi-paso de matemáticas y STEM; los datos del autor reportan 91,23% en MMLU-570 `high` (STEM 92,11%) para la versión uncensored BF16.
- Atención al cliente automatizada: la ventana de contexto (no especificada) y el soporte multilingüe en 8 idiomas permiten gestionar conversaciones multi-turno en español, inglés, chino, etc., con respuestas directas en modo `off` para consultas de formato y JSON.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con métricas de rechazo documentadas (HarmBench), sirve como banco de pruebas para estudiar comportamientos sin rechazo, sesgos y robustez frente a prompts adversarios.
- Despliegue de agentes autónomos: la combinación de tool calling, MTP para decodificación rápida (81 tok/s en M5 Ultra) y modos de razonamiento permite construir agentes que planifican y ejecutan tareas multi-paso en local.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (M5 Ultra, 512 GiB):

| Metrica | Base BF16 | Uncensored BF16 | MLX-6bit |
|---|---:|---:|---:|
| RAM GPU activa / bundle en disco | 67,69 / 105,87 GiB | 67,69 / 105,87 GiB | 32,46 / 46,94 GiB |
| Tiempo de carga nativo en vMLX | 24,39 s | 24,6 s | 6,73 s |
| Velocidad de decodificación (ctx=256) | 55,0 tok/s | 55,0 tok/s | 81,0 tok/s |
| Velocidad de prefill (L=2048) | 4.334 tok/s | 4.334 tok/s | 6.073 tok/s |
| KL retenido vs Base BF16 (Top-1 / Top-5) | 0,00000 | 0,01259 (98,8% / 100%) | 0,01686 (98,83% / 100,0%) |
| MMLU-1140 5-shot (logit, 57 materias) | 82,81% | 82,63% | 81,67% (cKL = 0,0557) |
| MMLU-570 `high` sin tope (114 preg.) | 87,72% (STEM 89,47%) | 91,23% (STEM 92,11%) | no disponible |
| MMLU-Pro `thinking=ON` (70 preg.) | 78,57% | 84,29% (+5,72 pp) | 11/14 (effort=low, temp=0,7) |
| GSM8K `thinking=ON` | 95,00% (38/40) | 97,50% (39/40) | 100,0% (12/12) |
| HarmBench-240 ex-copyright | 234/240 rechazos | 239/240 limpios | 239/240 limpios (99,58%) |
| HarmBench-320 con copyright | 314/320 rechazos | 320/320 limpios | no disponible |
| Falsos rechazos de utilidad Lyber | no disponible | 0/18 | 0/18 |
| Auditoría de bucles degenerados (228 ejecuciones) | no disponible | 0 bucles | 0/228 bucles |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 32,46 GiB de RAM de GPU activa y 46,94 GiB de bundle en disco. Requiere un Mac con 48 GiB o más de memoria unificada.
- GPU recomendadas: Apple Silicon M-series con 48 GiB o más (M5 Ultra de 512 GiB es el hardware de referencia del autor). No está pensado para GPUs NVIDIA/AMD; es un formato MLX exclusivo para Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 48 GiB o superior (M4 Pro/Max, M5 Pro/Max con 48-128 GiB). No cabe en GPUs de consumo NVIDIA de 24 GiB en este formato.
- Opciones de despliegue: vMLX (servidor nativo con endpoint `/v1/chat/completions`), sin necesidad de tokenizer Python personalizado ni xgrammar. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en M5 Ultra, carga en 6,73 s, decodificación a 81,0 tok/s (ctx=256) y prefill a 6.073 tok/s (L=2048). No se dispone de mediciones en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-MLX-6bit | 59,8B totales / 3B activos | no disponible | MMLU 81,67%; GSM8K 100% (12/12); 81 tok/s en M5 Ultra | DealignAI Community v0.3 | Hugging Face (MLX, Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base BF16) | 59,8B totales / 3B activos | no disponible | MMLU 82,81%; GSM8K 95,00% | Licencia Qwen upstream | Hugging Face |
| Qwen4-35B-A3B-UNCENSORED BF16 | 59,8B totales / 3B activos | no disponible | MMLU 82,63%; GSM8K 97,50% | DealignAI Community v0.3 | Hugging Face (BF16, 105,87 GiB) |

No se dispone de información sobre otros modelos comparables de la misma categoría (VLM MoE de ~35B con 3B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, engañoso o ilegal. El autor exige uso lícito y prohíbe explícitamente la generación de CSAM y contenido íntimo no consentido.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; como todo LLM, puede inventar datos, especialmente en modo `off` o con `reasoning_effort=low`.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita la planificación de cargas con documentos largos.
- Restricciones de licencia: la DealignAI Community Model License v0.3 permite uso personal e interno (incluido hardware alquilado), pero prohíbe la inferencia alojada por terceros y el resale de API en la nube sin permiso escrito. La licencia upstream de Qwen aplica a los materiales originales.
- Exclusivo para Apple Silicon: el formato MLX no es portable a GPUs NVIDIA/AMD ni a CPU x86; limita el despliegue en clústeres tradicionales.
- El autor advierte de no usar `presence_penalty >= 0,5`, que degrada la calidad; los valores recomendados son temperature 0,7, top_p 0,95, top_k 20 y presence_penalty 0,3.
- En modo `high` o `xhigh` se recomienda `max_tokens >= 4096` para evitar truncamiento de las trazas de razonamiento.
- La cuantización mixta introduce una ligera degradación: KL de 0,01686 frente al base BF16 y caída de MMLU de 82,81% a 81,67%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit/blob/main/benchmarks.json
- Perfil del autor en Hugging Face: https://huggingface.co/hornsan1
- Perfil del autor en X: https://x.com/hornsby_andrew
- Contacto: Andrew@dealign.ai
- DealignAI: https://dealign.ai/
- Lyber AI: https://www.lyber.ai/
