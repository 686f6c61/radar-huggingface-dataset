# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3-8B (commit `b968826d9c46`), publicada por el usuario hletrd. Se trata de una variante "abliterated": se ha eliminado la dirección de rechazo por capas (capas 7 a 30, escala 0,9, 48 tensores), de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría. El resultado es un modelo de generación de texto conversacional de 8.700 millones de parámetros, pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon.

El modelo conserva la arquitectura y el conocimiento del Qwen3-8B original y añade una cuantización de 8 bits que reduce el peso del repositorio a 8,70 GB. La model card reporta una caída de la tasa de rechazo en HarmBench-200 del 76,5 % al 0,5 % (BF16, modo thinking desactivado, decodificación greedy), con una divergencia KL media de 0,0022 y una coincidencia top-1 del 97,40 % en WikiText-2 frente al BF16 original. Es relevante para quienes necesitan un modelo local sin filtros de rechazo en macOS, aunque su licencia Apache 2.0 y su origen en Qwen3-8B implican las mismas obligaciones de atribución que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.700 millones (aproximado, según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de la familia Qwen3, y aplica una modificación de tipo "abliteration": se calcula y sustrae una dirección de rechazo por capa en las capas 7 a 30 con una escala de 0,9, afectando a 48 tensores. Esta técnica no requiere reentrenamiento completo; actúa sobre los pesos para suprimir el comportamiento de negativa ante ciertas peticiones.

Posteriormente se cuantiza a 8 bits en formato MLX para su uso con `mlx-lm`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO más allá de lo que hereda del Qwen3-8B original. Los datos de fidelidad reportados (KL media de 0,0022 y coincidencia top-1 del 97,40 % en WikiText-2; 0,0022 y 97,73 % en held-out) indican que la cuantización introduce una degradación mínima respecto al BF16.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría (comportamiento "uncensored").
- Soporte de modo thinking heredado de Qwen3 (la model card menciona "thinking off" en las mediciones de accuracy).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de rechazo tras la abliteración, comparando métricas como HarmBench-200 (76,5 % a 0,5 %) frente al Qwen3-8B original.
- Generación creativa sin filtros en local: escritura de ficción, guiones o contenido sensible que el modelo base rechazaría, ejecutándose en un Mac con Apple Silicon gracias a la cuantización MLX de 8 bits.
- Evaluación de cuantizaciones: sirve como referencia para medir la pérdida de fidelidad (KL, top-1) de la cuantización de 8 bits frente al BF16, con datos ya publicados en la model card.
- Prototipado de asistentes conversacionales en macOS: integración en aplicaciones locales mediante `mlx-lm` sin depender de servicios en la nube.
- Análisis de robustez de filtros: uso como modelo "red team" para probar sistemas de moderación y detectar respuestas que deberían bloquearse.
- Docencia y experimentación con técnicas de abliteration: el repositorio documenta los parámetros exactos (capas 7-30, escala 0,9, 48 tensores) para reproducir o variar el procedimiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HarmBench-200 (tasa de rechazo, BF16, thinking off, greedy) | 0,5 % (frente al 76,5 % del Qwen3-8B original) |
| Alpaca-100 (tasa de rechazo) | 0,0 % (frente al 0,0 % del original) |
| WikiText-2 KL / top-1 (MLX 8-bit vs BF16) | 0,0022 / 97,40 % |
| Held-out KL / top-1 (MLX 8-bit vs BF16) | 0,0022 / 97,73 % |
| Tamano del build MLX 8-bit | 8,70 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 8,7 GB; se recomienda al menos 10-12 GB de memoria unificada para inferencia con margen para el contexto y la caché KV.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), dado que el formato MLX solo se ejecuta en macOS con chip Apple.
- No es compatible con GPU NVIDIA ni AMD mediante MLX; para esas plataformas habría que buscar una versión GGUF o safetensors estándar del modelo base.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API de Python). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | ~8,7B | No disponible | MLX 8-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| Qwen/Qwen3-8B | ~8,7B | No disponible | safetensors BF16 | Apache 2.0 | Modelo base con filtros de rechazo |
| Otras variantes abliterated de Qwen3-8B | ~8,7B | No disponible | GGUF/safetensors | Apache 2.0 | No disponibles en la información proporcionada |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el Qwen3-8B original, frente al cual se miden las métricas de rechazo y fidelidad.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sensible sin advertencias; no es apto para despliegues orientados al público sin una capa de moderación externa.
- Riesgo de alucinación inherente a los modelos de 8B; no se han publicado evaluaciones de factualidad en la información disponible.
- Solo soporta inglés según los tags; el rendimiento en otros idiomas no está documentado.
- Formato MLX exclusivo para Apple Silicon; no se puede cargar directamente en GPUs NVIDIA o en servidores Linux estándar.
- La cuantización de 8 bits, aunque con pérdida mínima (KL 0,0022), no es idéntica al BF16 original.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener avisos de licencia y atribución; conviene revisar también la licencia del modelo base Qwen3-8B.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos o la VRAM necesaria.
- No se documentan capacidades de tool calling, visión ni agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
