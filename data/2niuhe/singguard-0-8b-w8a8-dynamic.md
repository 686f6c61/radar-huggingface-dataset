# 2niuhe/SingGuard-0.8b-W8A8-Dynamic

## Resumen

SingGuard-0.8b-W8A8-Dynamic es una cuantización comunitaria en INT8 del modelo SingGuard-0.8b, desarrollado por inclusionAI, publicada por el usuario 2niuhe. Se trata de un guardrail multimodal de 0,85 mil millones de parámetros (852.985.920 según los metadatos del Hub) especializado en moderación de contenido: evalúa prompts de texto, imágenes y respuestas de asistentes frente a políticas de seguridad por defecto o personalizadas, y devuelve la etiqueta `safe` o `unsafe` junto a una categoría de riesgo dentro de etiquetas answer.

El interés de esta variante reside en su compresión para despliegue en CPU y GPU: el checkpoint pesa 1,21 GB frente a los 1,71 GB del modelo en BF16 (una reducción del 29,1 %), aplicando cuantización simétrica INT8 por canal de salida en los pesos y activaciones INT8 dinámicas por token en las 186 proyecciones lineales del bloque de texto. La torre de visión, las normas, el embedding/output head compartido y los pesos de estado Conv1d/GDN permanecen en BF16/FP32.

El modelo base emplea la arquitectura Qwen3.5, con una ventana de contexto operable de hasta 8192 tokens en CPU (solo texto) y 12288 tokens en GPU (multimodal), y se sirve de forma nativa mediante vLLM con kernels INT8 (oneDNN AVX-512 VNNI en CPU y CUTLASS en GPU). Está pensado para integrarse como capa de filtrado en pipelines de moderación de contenido con latencias de pocas centésimas de segundo en gating binario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (bloque de texto + torre de visión), con capas Conv1d/GDN |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en CPU (solo texto); 12288 tokens en GPU (multimodal) |
| Tipos de cuantizacion | INT8 simetrica W8A8 Dynamic: pesos INT8 por canal de salida y activaciones INT8 dinamicas por token en las 186 proyecciones lineales del bloque de texto; torre de visión, normas, head compartido y Conv1d/GDN en BF16/FP32 |
| Idiomas soportados | No disponible (la evaluación cubre 17 idiomas vía PolyGuardPrompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 1,21 GB |

## Arquitectura y entrenamiento

SingGuard-0.8b es un modelo multimodal basado en Qwen3.5 orientado a moderación de contenido. Procesa entradas de texto e imagen (pipeline image-text-to-text) y emite una etiqueta binaria `safe`/`unsafe` seguida de una categoría de riesgo en etiquetas answer. Esta variante cuantizada aplica cuantización estática de pesos a INT8 por canal de salida y activaciones dinámicas a INT8 por token en las 186 proyecciones lineales del modelo de lenguaje, sin datos de calibración. El resto de componentes (torre de visión, normas, head de entrada/salida compartido y estados Conv1d/GDN) se mantienen en BF16/FP32 para preservar precisión.

No se dispone de información sobre la composición del dataset de entrenamiento, número de tokens, proceso de alineamiento (RLHF/DPO) ni innovaciones técnicas del entrenamiento del modelo base en la información proporcionada. La cuantización no requiere calibración y reduce el tamaño del checkpoint de 1,71 GB a 1,21 GB manteniendo una alta concordancia binaria con el modelo BF16 (99,43 % en texto y 99,54 % en multimodal).

## Capacidades

- Moderación de prompts de texto contra políticas de seguridad por defecto o personalizadas, devolviendo `safe`/`unsafe` y categoría de riesgo.
- Moderación de respuestas de asistentes: se incluye la respuesta tras el mensaje del usuario para evaluarla.
- Moderación multimodal: análisis de imágenes, casos cross-modales, OCR y moderación de respuestas multimodales.
- Gating binario rápido: con `max_tokens=1` el primer token ya es `safe`/`unsafe`.
- Clasificación con categoría de riesgo detallada: con `max_tokens=64`.
- Modo de razonamiento rápido mediante `chat_template_kwargs={"thinking_type": "fast"}`.
- Servido nativo con vLLM con kernels INT8 (CPU vía oneDNN AVX-512 VNNI, GPU vía CUTLASS).
- Carga directa en transformers mediante `AutoModelForImageTextToText` y `compressed-tensors` (descomprime INT8 a BF16 en memoria al cargar).
- Capacidad multilingüe en 17 idiomas (evaluada en PolyGuardPrompts).

## Casos de uso

- Filtrado de prompts en tiempo real en una API de chat: el modelo devuelve `safe`/`unsafe` en el primer token, lo que permite un gating binario con 445 ms de mediana en CPU y descartar entradas dañinas antes de invocar un LLM mayor, ahorrando coste y exposición a contenido inseguro.
- Moderación de respuestas generadas por asistentes: añadiendo la respuesta tras el mensaje del usuario se evalúa la salida del LLM antes de mostrarla, cubriendo texto y casos multimodales con ventana de 12288 tokens en GPU.
- Moderación de imágenes subidas por usuarios: la torre de visión evalúa contenido visual, casos cross-modales, OCR y contenido sensible, integrándose en pipelines de subida de medios.
- Guardrail personalizable por dominio: admite políticas personalizadas para adaptar las categorías de riesgo a sectores regulados (educación, salud, plataformas infantiles) sin reentrenar el modelo.
- Despliegue en CPU sin GPU: con `--language-model-only` se omite la torre de visión y el modelo corre en CPU (evaluado en Ryzen 7 PRO 8845HS con 1,79 req/s en gating binario), apto para entornos on-premise con recursos limitados.
- Moderación multimodal en producción con GPU: con vLLM y kernels CUTLASS se procesan textos e imágenes a 12288 tokens de contexto, cubriendo prompts y respuestas simultáneamente.
- Auditoría y clasificación por lotes de contenido histórico: con `max_tokens=64` se obtienen categorías de riesgo para etiquetar corpus existentes y validar políticas antes de publicar contenido.

## Benchmarks y rendimiento

Evaluación del autor (macro F1 en RTX 3080, modo `fast`):

| Macro F1 | BF16 | INT8 |
|---|---:|---:|
| Moderación de prompts de texto | 84,75 % | 84,61 % |
| Moderación de respuestas de texto | 84,99 % | 84,70 % |
| Seguridad multimodal (1291 casos) | 78,14 % | 77,98 % |

Las puntuaciones de texto cubren 200 ejemplos alineados en cada uno de los 17 idiomas de PolyGuardPrompts evaluados frente a `harm_label`, con un 99,43 % de concordancia binaria frente a BF16 en 6800 tareas. Las puntuaciones multimodales cubren 1291 casos (solo imagen, cross-modal, OCR y moderación multimodal de respuestas) con un 99,54 % de concordancia binaria frente a BF16 y 0 etiquetas mal formadas.

Rendimiento en Ryzen 7 PRO 8845HS con siete hilos y vLLM 0.34.0 (`--language-model-only`, 102 peticiones con 852 tokens de entrada de media, sin prefix caching):

| Metrica | BF16 | INT8 |
|---|---:|---:|
| Latencia mediana salida completa | 1074 ms | 841 ms |
| Latencia P95 salida completa | 1867 ms | 1492 ms |
| Throughput concurrencia 8 | 1,28 req/s | 1,63 req/s |

Gating binario (`max_tokens=1`): 445 ms de latencia mediana y 1,79 req/s. Throughput pico de 1,66 req/s con concurrencia 16.

## Requisitos de hardware

- Checkpoint de 1,21 GB en disco; con `--language-model-only` se evita cargar la torre de visión en CPU.
- Inferencia en CPU: viable en arquitecturas con AVX-512 VNNI (evaluado en Ryzen 7 PRO 8845HS con 7 hilos y `VLLM_CPU_KVCACHE_SPACE=4`).
- Inferencia en GPU: requiere kernels INT8 CUTLASS, evaluado en RTX 3080 para benchmarks; cabe con holgura en GPUs consumer (RTX 3080/3090/4090) gracias a su tamaño reducido.
- Despliegue mediante vLLM (nativo, con kernels INT8) o transformers con `AutoModelForImageTextToText` + `compressed-tensors` (descomprime a BF16 en memoria).
- Opciones de contexto: `--max-model-len 8192` en CPU y `--max-model-len 12288` en GPU, con `--enforce-eager`.
- Latencia: 445 ms mediana en gating binario en CPU, 841 ms mediana en salida completa; throughput de 1,63 req/s a concurrencia 8 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento relevante |
|---|---:|---:|---|---|---|
| 2niuhe/SingGuard-0.8b-W8A8-Dynamic | 0,85 B | 8192 (CPU) / 12288 (GPU) | INT8 W8A8 Dynamic | Apache 2.0 | F1 84,61 % texto / 77,98 % multimodal |
| inclusionAI/SingGuard-0.8b (BF16) | 0,85 B | No disponible | BF16 (1,71 GB) | Apache 2.0 | F1 84,75 % texto / 78,14 % multimodal |

No se dispone de datos sobre enfoques de moderación alternativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo clasifica contenido y puede emitir mal las etiquetas answer en usos fuera de su distribución.
- Sesgos: no se documentan sesgos concretos; la evaluación solo cubre los 17 idiomas de PolyGuardPrompts y las políticas de la evaluación, por lo que el autor recomienda validar en los idiomas, modalidades y políticas del destino antes de desplegar.
- Limitaciones de contexto: la ventana máxima operativa es 8192 tokens en CPU y 12288 en GPU; entradas más largas deben recortarse o trocearse.
- En CPU la moderación multimodal no es posible con `--language-model-only`; se requiere GPU para la torre de visión.
- Precisión en GPU frente a CPU: los benchmarks de precisión se ejecutaron en RTX 3080; el rendimiento en CPU no se ha medido más allá de la latencia/throughput descritos.
- La cuantización introduce pérdida de precisión leve (0,14–0,16 puntos de macro F1 frente a BF16); validar el impacto en políticas personalizadas.
- La carga con transformers descomprime INT8 a BF16 en memoria, perdiendo el ahorro de memoria de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/2niuhe/SingGuard-0.8b-W8A8-Dynamic
- Modelo base: https://huggingface.co/inclusionAI/SingGuard-0.8b
- Dataset de evaluación: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
- vLLM: https://github.com/vllm-project/vllm
