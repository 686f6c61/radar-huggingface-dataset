# AtomGradient/Qwen3.5-Chronos-2B-VLM-4bit

## Resumen

Qwen3.5-Chronos-2B-VLM-4bit es un paquete de modelo multimodal (LLM + VLM) cuantizado a 4 bits, publicado por AtomGradient el 15 de diciembre de 2026 (actualizado el 28 de diciembre de 2026). Se presenta como un artefacto "lockless" `llm_vlm` con un puente firmado de manifold continuo de roles de 256 dimensiones para el runtime Chronos v0.8.0, orientado a inferencia on-device con enrutamiento automático `AUTO` en menos de 2 ms entre backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`.

El modelo está pensado para ejecución local en dispositivos de recursos limitados, con capacidades de aprendizaje continuo (`continual-learning`) y arbitraje de nivel 2 sin texto (`VSP1`). Su nombre sugiere que es una variante cuantizada a 4 bits derivada de una familia Qwen 3.5 de 2B parámetros (posiblemente VLM), pero el alcance del recuento de parámetros no está verificado y no hay datos en la información proporcionada sobre arquitectura concreta, longitud de contexto, idiomas ni benchmarks.

Es relevante ahora porque combina tres tendencias del ecosistema: modelos pequeños cuantizados a 4 bits para on-device, motores de inferencia con enrutamiento automático por backend, y licencias "source-available" con cláusulas de exclusión dirigidas a laboratorios específicos (en este caso, Anthropic y Claude), lo que plantea implicaciones legales relevantes para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; VLM multimodal, presumiblemente transformer, no confirmado) |
| Parámetros totales | No disponible (nombre indica 2B; alcance del recuento sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (única variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + anexo No-Anthropic / No-Claude; source-available, no OSI) |
| Formato de pesos | Safetensors (tamaño repo: 1,8 GB) |

Otros datos relevantes:

| Campo | Valor |
|---|---|
| ID | AtomGradient/Qwen3.5-Chronos-2B-VLM-4bit |
| Autor | AtomGradient |
| Versión del runtime | Chronos v0.8.0 |
| Backends soportados | APPLE_METAL / CUDA / OPENVINO / VULKAN / CPU_SIMD |
| Latencia de enrutamiento | < 2 ms (`AUTO`) |
| Descargas | 56 |
| Likes | 0 |
| Creado | 2026-12-15 |
| Actualizado | 2026-12-28 |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base (transformers, MoE, híbrida, etc.) ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Las únicas pistas son las etiquetas `qwen3_5` (familia de modelos Qwen 3.5) y `llm_vlm` (modelo multimodal de lenguaje y visión) y el nombre `2B-VLM-4bit`, que indica una variante de 2B parámetros cuantizada a 4 bits.

Tampoco se detallan innovaciones técnicas del modelo en sí. La innovación declarada está en el runtime Chronos v0.8.0, que aporta: un puente de manifold continuo de roles (`256d`, firmado), enrutamiento automático `AUTO` entre cinco backends en menos de 2 ms, arbitraje de nivel 2 `VSP1` sin texto, y un mecanismo de relay "Path B". La model card tampoco menciona decodificación especulativa, atención lineal ni otras técnicas de inferencia.

## Capacidades

- Generación de texto y, presumiblemente, comprensión visual (etiqueta `llm_vlm` y nombre `VLM`); no hay confirmación detallada.
- Ejecución on-device con Chronos v0.8.0 (etiqueta `on-device`).
- Aprendizaje continuo (etiqueta `continual-learning`); el mecanismo concreto no está descrito.
- Enrutamiento automático entre backends de hardware (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia < 2 ms.
- Arbitraje de nivel 2 sin texto (`VSP1`).
- Integración vía paquetes `chronos-learn==0.8.0` y `chronos-infer==0.8.0`.
- No hay información sobre tool calling, function calling, agentes, multi-step reasoning, modo "thinking", audio, capacidades multilingües ni soporte de idiomas específicos.

## Casos de uso

- Inferencia local en dispositivos Apple Silicon: el paquete se puede desplegar con el backend `APPLE_METAL` de Chronos v0.8.0 y enrutamiento `AUTO`, lo que permite ejecutar el modelo en Mac sin configuración manual del backend.
- Despliegue en Linux con GPU NVIDIA: el backend `CUDA` del runtime es una alternativa directa para entornos con GPU dedicada, con la misma API de inferencia.
- Inferencia en CPU sin aceleración: el backend `CPU_SIMD` permite ejecutar el modelo en servidores sin GPU, útil para prototipado o entornos con restricciones de hardware.
- Ejecución en dispositivos con OpenVINO (Intel) o Vulkan (GPUs genéricas): el enrutamiento `AUTO` selecciona el backend adecuado, lo que simplifica el despliegue en flotas heterogéneas.
- Aplicaciones de visión y lenguaje en el borde: la combinación `VLM` + 4 bits + on-device encaja en escenarios de borde (asistentes visuales, OCR local, etiquetado de imágenes) donde no se quiere enviar datos a la nube; la calidad real no está documentada.
- Aprendizaje continuo experimental: la etiqueta `continual-learning` sugiere que el modelo se puede adaptar a datos nuevos sin reentrenamiento completo, aunque la metodología concreta no está publicada.
- Investigación en enrutamiento multi-backend: el runtime Chronos (`AUTO` < 2 ms) es un caso de estudio para sistemas de inferencia que seleccionan backend dinámicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K, benchmarks de visión ni comparativas de throughput/latencia. La única cifra de rendimiento declarada es la latencia del enrutamiento `AUTO` (< 2 ms), que corresponde al runtime, no al modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con rigor. El repo pesa 1,8 GB y los pesos están cuantizados a 4 bits; si el nombre `2B` correspondiera realmente a 2.000 millones de parámetros, los pesos en 4 bits ocuparían aproximadamente 1 GB, pero el recuento de parámetros no está verificado y no se debe inferir a partir del tamaño del repo.
- GPU recomendadas: no disponibles. El runtime declara compatibilidad con `CUDA`, `APPLE_METAL`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada. Un paquete de 1,8 GB en 4 bits es compatible a priori con GPUs de consumo contemporáneas, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` (runtime propio). No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores estándar.
- Latencia y throughput: no disponibles. La única métrica es la latencia de enrutamiento `AUTO` (< 2 ms).

## Comparativa con modelos similares

No disponible: no hay datos en la información proporcionada sobre el modelo base real, benchmarks ni modelos comparables de su categoría (VLM 2B cuantizado a 4 bits).

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: la información de la fuente indica explícitamente que el alcance del recuento de parámetros no está verificado; el nombre `2B` no debe tomarse como dato confirmado.
- Licencia `MITNC-1.1-NoClaude`: es source-available, no OSI. Prohíbe explícitamente su uso por Anthropic, Claude, Claude Code, ClaudeBot y cualquier laboratorio de IA que practique restricciones asimétricas de investigación o "VIP gating". Antes de usar el modelo en producción hay que revisar LICENSE, NOTICE.md y LICENSE-weights.txt (los términos del modelo base upstream).
- Restricciones de uso comercial: el texto indica uso gratuito personal y comercial excepto para las partes excluidas; la cláusula "No Claude" introduce ambigüedad si la organización usa herramientas de Claude internamente. No se aporta interpretación legal.
- Idiomas soportados: no disponibles; no se puede asumir multilingüismo.
- Contexto: no disponible; sin longitud de contexto publicada no se puede dimensionar para tareas de contexto largo.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones; no hay información sobre seguridad ni calibración.
- Dependencia del runtime: el paquete está ligado a Chronos v0.8.0 (`chronos-learn`, `chronos-infer`); no hay instrucciones para cargarlo fuera de ese ecosistema.
- Madurez: 56 descargas y 0 likes, con primera publicación el 15 de diciembre de 2026 y última actualización el 28 de diciembre de 2026; es un artefacto reciente y con poca validación comunitaria.
- No hay información sobre la composición del dataset ni de filtros de datos, por lo que no se puede evaluar el cumplimiento de licencias de datos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-VLM-4bit
- Licencia (LICENSE, en el repo): no disponible como URL directa en la información; referenciada como `LICENSE` en la model card y con `SPDX-License-Identifier: LicenseRef-MITNC-1.1-NoClaude`.
- Atribución del modelo base: `NOTICE.md` (en el repo).
- Términos de pesos originales: `LICENSE-weights.txt` (en el repo).
- Repositorios de runtime: no disponibles como URL; se instalan con `python -m pip install chronos-learn==0.8.0 chronos-infer==0.8.0`.
- Papers, blogs, demos: no disponibles.
