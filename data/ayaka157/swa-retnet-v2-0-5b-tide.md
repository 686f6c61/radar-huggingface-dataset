# Ayaka157/SWA-RetNet-v2-0.5B-Tide

## Resumen

SWA-RetNet-v2-0.5B-Tide (denominado "汐 / Tide") es un modelo de lenguaje conversacional bilingüe chino-inglés de 513 millones de parámetros desarrollado por el usuario independiente Ayaka157. Se trata de un ajuste fino supervisado (SFT v3) sobre el modelo base SWA-RetNet-v2-0.5B-Base, entrenado desde cero con una arquitectura híbrida que combina retención delta con ventana deslizante (sliding window attention). No es un transformer convencional: sustituye la atención global por un mecanismo de estado recurrente de memoria constante.

La relevancia del modelo radica en su eficiencia de decodificación: mantiene un estado O(1) más un búfer circular de 512 posiciones, lo que elimina la caché KV global y permite inferencia con memoria prácticamente constante independientemente de la longitud de la secuencia. El modelo está diseñado para conversación multi-turno con ventana de contexto de 4.096 tokens y ofrece un sistema de control de razonamiento en cinco modos mediante etiquetas think.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors almacenados en fp32 (recomendado cargar en bf16), e incluye código de modelado personalizado (`modeling_retnet_v2.py` y `delta_kernel.py`). Su tamaño compacto y su bajo consumo de VRAM lo sitúan en el segmento de modelos pequeños para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas (19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA en capas [4, 9, 14, 19, 23], W=512) |
| Parametros totales | 513.081.852 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; se recomienda bf16 para inferencia) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, fp32) |
| Anchura (d_model) | 1.280 |
| Cabezas de atención | 10 cabezas (head_dim=128, kv_heads=2) |
| FFN | SwiGLU con dimensión 3.200 |
| Convolución depthwise | k=4 |
| Vocabulario | 32.768 BPE bilingüe (`tokenizer_32k.json`) |
| Caché de decodificación | Estado O(1) constante + búfer circular W=512 (14,79 MiB/secuencia, sin caché KV global) |
| SHA-256 de `model.safetensors` | `a87f34ce85fb6dc1087cfa0f817e7268a7db22ea27ced9ee659e78f7febd9a5d` |

## Arquitectura y entrenamiento

La arquitectura es una variante de RetNet (Retentive Network) denominada SWA-RetNet-v2, que combina 19 capas de retención delta con compuertas multi-escala y 5 capas de atención local con ventana deslizante (sliding window attention) y GQA. La retención delta proporciona un mecanismo de memoria recurrente con coste de decodificación constante, mientras que las capas SWA con W=512 aportan capacidad de atención local precisa. Esta hibridación busca equilibrar la eficiencia de los modelos recurrentes con la capacidad de modelado local de la atención. El modelo usa SwiGLU en la FFN, convolución depthwise de kernel 4 y embeddings atados.

El entrenamiento parte del modelo base SWA-RetNet-v2-0.5B-Base, preentrenado con 5.45 mil millones de tokens bilingües únicos (CE de validación a 4k: 2.6035). El ajuste SFT v3 se ejecuta durante 5.600 pasos (64 secuencias por paso, DDP sobre 2× RTX PRO 6000, autocast BF16 con AdamW en FP32 maestro, cosine de 3e-5 a 2.5e-6) sobre 132.919 conversaciones bilingües limpias (97,10 millones de tokens supervisados). La mezcla incluye 16.370 ejemplos de cadena de pensamiento (CoT) bilingüe sobre los tokens reservados think, 5.000 diálogos cortos anti-eco con cambio de predicado, 11.681 trayectorias de actualización/corrección en contexto largo (con turnos de relleno enmascarados a pérdida cero) y 12.000 filas de replay del preentrenamiento a 4k.

## Capacidades

- Generación de texto conversacional bilingüe chino-inglés con formato de chat estructurado (tokens especiales bos, eos, im_start, im_end, system, user, assistant).
- Razonamiento con control de profundidad en cinco modos mediante etiquetas think: off (respuesta directa), auto (directo en charla casual, razonamiento conciso en tareas complejas), low (≤160 tokens), medium (≤420 tokens) y high (≤1024 tokens).
- Memoria de conversación multi-turno: actualizaciones semánticas y correcciones de rol a lo largo de 1k–2.5k tokens.
- Anti-eco en diálogos cortos con cambio de predicado (6/6 casos en la prueba local del autor).
- Cierre automático de etiquetas think ante EOS prematuro (implementado en `serve/v2_runtime.py`).
- Decodificación en streaming con memoria de estado constante.
- No dispone de soporte de tool calling ni function calling según la información disponible.
- No dispone de capacidades de visión ni audio.
- Capacidades aritméticas multi-paso y recuperación factual de nicho limitadas (ver limitaciones).

## Casos de uso

- Chat conversacional bilingüe de bajo consumo: el modelo gestiona conversaciones multi-turno en chino e inglés con un estado de decodificación de solo 14,79 MiB por secuencia, lo que permite atender muchas sesiones concurrentes en una única GPU de consumo.
- Asistentes de atención al cliente con contexto medio: con 4.096 tokens de ventana y capacidad de actualización semántica en 1k–2.5k tokens, puede mantener el hilo de una conversación de soporte con correcciones de datos del usuario.
- Despliegue en dispositivos con VRAM limitada: con 2,02 GiB de VRAM pico a 4k de contexto en una RTX 3070, es adecuado para prototipos locales, entornos de desarrollo y estaciones de trabajo sin GPU de datacenter.
- Generación de respuestas con razonamiento controlado: el modo thinking high (hasta 1024 tokens) permite obtener derivaciones detalladas en tareas de análisis, mientras que el modo off minimiza latencia en respuestas directas.
- Investigación en arquitecturas recurrentes: al incluir el código de modelado y el kernel delta, sirve como banco de pruebas para estudiar retención delta, SWA y decodificación O(1) frente a transformers convencionales.
- Sistemas de chat en streaming: la decodificación con estado constante y el cierre automático de etiquetas think facilitan la integración en interfaces de respuesta token a token.
- Filtrado y reescritura de diálogos bilingües: su entrenamiento en conversaciones limpias y anti-eco lo hace útil para tareas de normalización de turnos y reescritura de respuestas en pipelines de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CE de validación SFT v3 (ponderada, paso 0 → 5.600) | 2,6619 → 1,6366 |
| CE de diálogo | 2,3847 → 1,7677 |
| CE de tide | 2,6582 → 1,7376 |
| CE de memoria | 3,5924 → 0,0168 |
| CE de lenguaje (lm) | 2,6101 → 2,6420 (+0,032 nat de deriva) |
| Ganancia de contexto más allá de SWA a 4k (EN, 512 vs 4096 en últimos 256 tokens) | Δ_marginal = +0,0565 (IC 95% [+0,0236, +0,1025]) |
| Ganancia de contexto más allá de SWA a 4k (ZH) | Δ_marginal = +0,0254 (IC 95% [+0,0112, +0,0445]) |
| Decodificación local en RTX 3070 | 18–20 tok/s con 2,02 GiB de VRAM pico a 4k |
| Cambios de predicado en turnos cortos | 6/6 sin eco |
| CE de validación del modelo base a 4k | 2,6035 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,02 GiB de pico a 4k de contexto en bf16, medido en RTX 3070 por el autor. El estado de decodificación ocupa 14,79 MiB por secuencia.
- GPU recomendadas: RTX 3070 (medida de referencia), RTX 4090, A100, H100. Cualquier GPU con al menos 3–4 GiB de VRAM libre puede ejecutarlo.
- Cabe en GPU de consumo: sí, en RTX 3070 y superiores; previsiblemente también en GPUs con 4 GiB o más.
- Opciones de despliegue: el repositorio incluye código de modelado personalizado (`modeling_retnet_v2.py`, `delta_kernel.py`) y un runtime de servicio (`serve/v2_runtime.py`) en GitHub. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible; la arquitectura personalizada probablemente requiera el código del autor.
- Latencia y throughput: 18–20 tokens/s en RTX 3070 a 4k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Tide | 513 M | 4.096 | Híbrida RetNet + SWA | MIT | Estado de decodificación O(1), bilingüe zh/en |
| Qwen2.5-0.5B | ~494 M | 32.768 | Transformer | Apache 2.0 | Contexto mucho mayor, ecosistema amplio |
| SmolLM2-360M | ~362 M | 8.192 | Transformer | Apache 2.0 | Orientado a inglés, despliegue extendido |
| TinyLlama-1.1B | ~1.1 B | 2.048 | Transformer | Apache 2.0 | Mayor número de parámetros, solo inglés |

La comparación con modelos transformer de tamaño similar es aproximada: Tide prioriza eficiencia de memoria de decodificación y bilingüismo zh/en, mientras que los transformers convencionales ofrecen mayor contexto y compatibilidad con el ecosistema estándar de inferencia. No se dispone de comparaciones de rendimiento directas publicadas.

## Limitaciones y advertencias

- Con 0,5B de parámetros y ~5,45B tokens de preentrenamiento, la aritmética multi-paso, la recuperación factual de nicho y las demostraciones rigurosas no son fiables sin herramientas externas.
- La extracción literal de dígitos (needle exacto) más allá de W=512 queda cerca del azar en plantillas sintéticas de completado; las actualizaciones semánticas multi-turno sí funcionan en 1k–2.5k tokens.
- Deriva de la pérdida de lenguaje durante el SFT: +0,032 nat en la CE de lm, lo que puede implicar una ligera degradación de la perplejidad general frente al modelo base.
- Contexto limitado a 4.096 tokens, inferior al de transformers contemporáneos del mismo tamaño.
- Solo soporta chino e inglés; no hay capacidades multilingües adicionales documentadas.
- No se documenta soporte de tool calling, agentes ni function calling.
- La arquitectura personalizada requiere código propio; no se confirma compatibilidad con runtimes estándar como vLLM o llama.cpp.
- Riesgo de alucinación inherente a modelos pequeños; no se documentan sesgos específicos en la información disponible.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Modelo base: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Repositorio GitHub: https://github.com/Ayaka157/RetNet
- Informe técnico (EN-US, 16 páginas): SWA-RetNet-v2-Tide-Technical-Report-EN-US.pdf (en el repositorio del modelo)
- Informe técnico (ZH-CN, 15 páginas): SWA-RetNet-v2-Tide-Technical-Report-ZH-CN.pdf (en el repositorio del modelo)
