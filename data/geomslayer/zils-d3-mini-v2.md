# geomslayer/zils-d3-mini-v2

## Resumen

`zils-d3-mini-v2` es un ajuste fino (fine-tune) completo de `Qwen/Qwen3.5-4B` publicado por el usuario `geomslayer` en Hugging Face, orientado a la Subnet 127 (Zils) de Bittensor y al pool `d3-mini`. El modelo conserva tanto el cuerpo de lenguaje (`language_model.*`) como el componente visual (`visual.*`) del modelo base en BF16, con 4.539.265.536 parámetros totales y un tamaño de repositorio de 9,1 GB.

El ajuste se realizó a partir de `zils-ai/z3-mini-weekly` (commit `1daebd56a31b`) sobre resultados cronológicos resueltos de `zils.current`, procesados mediante un `PromptEncoder` con atención no causal completa (`noncausal_full_attention`) y una cabeza de lectura fijada en FP32 con 255 códigos. El modelo está diseñado para producir "decisiones tipadas" (typed decisions) compatibles con el validador de la subnet, no como un asistente conversacional general.

Su relevancia es acotada: se trata de un artefacto de competición/incentivo de Bittensor, con 0 descargas y 0 likes en el momento de la ficha, y sin model card orientada a uso general. La información pública disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (cuerpo de lenguaje + componente visual), ajuste completo en BF16 |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y mantiene su estructura completa: cuerpo de lenguaje (`language_model.*`) y torre visual (`visual.*`). El ajuste se aplica como "soup" completo en BF16, con una variación relativa de Frobenius estimada frente al modelo base de `0,01796`, dentro del límite de `0,15` que impone el validador de la subnet.

El entrenamiento se hizo sobre resultados cronológicos resueltos de `zils.current` usando un `PromptEncoder` con `noncausal_full_attention` y una cabeza de lectura fijada en FP32 de 255 códigos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y ajuste a decisiones tipadas según el esquema de la subnet Zils (`typed-decisions`).
- Procesamiento multimodal potencial, al conservarse el componente `visual.*` del modelo base; no se documenta su uso efectivo tras el ajuste.
- Integración con el flujo de validación de Bittensor Subnet 127 (formato de compromiso `zilsb2:<sha256>:<hf_commit_sha>:<hf_repo>`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Participación en la Subnet 127 (Zils) de Bittensor: el modelo está construido para cumplir el formato de compromiso y el límite de cambio de Frobenius del validador, por lo que su uso principal es servir como "body" en el pool `d3-mini`.
- Evaluación de estrategias de ajuste fino con control de deriva: el valor `0,01796` frente al límite `0,15` permite estudiar cuánto se puede alejar un fine-tune del base sin romper la validación.
- Investigación sobre cabezas de lectura tipadas: la combinación de `PromptEncoder` con atención no causal completa y readout FP32 de 255 códigos es un caso concreto para estudiar clasificación estructurada sobre transformers.
- Reproducción de experimentos de la subnet: el SHA-256 del cuerpo (`c93cf721...`) y el commit del modelo base permiten verificar reproducibilidad en pipelines internos.
- Punto de partida para fine-tunes posteriores en el mismo pool: al conservar el cuerpo completo de Qwen3.5-4B, puede servir como inicialización para nuevas iteraciones `d3-mini`.
- Análisis de modelos de competición: útil para comparar cómo distintos participantes modifican el mismo base bajo restricciones idénticas de deriva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54 B × 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 9,1 GB.
- GPU recomendadas: no se especifican; por tamaño, encaja en GPUs con 16 GB o más (RTX 4080/4090, A10, L4) en BF16, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen; en GPUs de 12 GB requeriría cuantización.
- Opciones de despliegue: no se documentan; al ser safetensors de un transformer estándar, sería compatible con vLLM, TGI o transformers, pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geomslayer/zils-d3-mini-v2` | 4,54 B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-4B` (base) | ~4 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| `zils-ai/z3-mini-weekly` (origen del fine-tune) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en una tarea muy concreta (decisiones tipadas para la Subnet 127 de Bittensor); su comportamiento como asistente general no está documentado y probablemente esté degradado respecto al base.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- No se documentan idiomas soportados ni longitud de contexto; asumir los del base Qwen3.5-4B sin verificación es arriesgado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La licencia `apache-2.0` permite uso comercial, pero el modelo está pensado para un entorno de validación específico; su uso fuera de ese contexto no está respaldado por documentación.
- El componente visual se conserva, pero no hay indicación de que el ajuste haya preservado sus capacidades; conviene validar antes de usarlo en tareas multimodales.
- Repositorio con 0 descargas y 0 likes: no hay señal de adopción ni mantenimiento por parte de la comunidad.
- El formato de compromiso (`zilsb2:...`) y el SHA-256 del cuerpo indican que el artefacto está atado a una versión concreta; cualquier cambio invalida la verificación.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-mini-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de origen del fine-tune: https://huggingface.co/zils-ai/z3-mini-weekly
- Bittensor Subnet 127 (Zils): no se proporciona enlace en la información disponible.
