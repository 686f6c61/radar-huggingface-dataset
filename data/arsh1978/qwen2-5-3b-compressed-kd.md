# Arsh1978/qwen2.5-3b-compressed-kd

## Resumen

`Arsh1978/qwen2.5-3b-compressed-kd` es un repositorio que agrupa dos modelos derivados de Qwen2.5-3B-Instruct mediante poda estructural y destilación de conocimiento, con el objetivo de reducir drásticamente el coste de inferencia en CPU y dispositivos de borde. El autor, Arsh1978, publica tanto los pesos en bf16 (safetensors) como versiones cuantizadas en GGUF listas para llama.cpp, junto con los modelos oficiales de referencia para comparación directa.

La técnica aplicada es una poda de las capas MLP: en `ours44-kd` se recorta `intermediate_size` de 11.008 a 4.864 neuronas (44% de los parámetros eliminados) y se recupera la capacidad con LoRA y destilación de logits desde el 3B original sobre 187M tokens, resultando en 1,73B parámetros. En `ours15-kd` se parte de Qwen2.5-1.5B-Instruct, se recorta de 8.960 a 3.840 neuronas (43% eliminado) y se destila desde el 3B sobre 115M tokens, quedando en 0,88B parámetros y un fichero Q4_K_M de 0,59 GB.

La relevancia actual reside en que ambos modelos conservan la arquitectura Qwen2 estándar (solo cambia `intermediate_size`), por lo que se cargan en transformers, vLLM y llama.cpp sin código personalizado, y ofrecen mejor precisión que los modelos oficiales de tamaño similar en el rango de 300-700 MB, según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), poda estructural de MLP + destilación |
| Parametros totales | `ours44-kd`: 1,73B; `ours15-kd`: 0,88B (883.111.424 en safetensors del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (valor usado en los ejemplos de llama.cpp; el contexto nativo de Qwen2.5 no se detalla en la información disponible) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; bf16 en safetensors |
| Idiomas soportados | Inglés (evaluado solo en inglés) |
| Licencia | Qwen Research License (solo investigación, no comercial) |
| Formato de pesos | safetensors (bf16) y GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

Ambos modelos mantienen la arquitectura Qwen2 original sin modificaciones más allá del tamaño de la capa MLP intermedia (`intermediate_size`). `ours44-kd` parte de Qwen2.5-3B-Instruct y reduce cada MLP de 11.008 a 4.864 neuronas, eliminando el 44% de los parámetros; `ours15-kd` parte de Qwen2.5-1.5B-Instruct y reduce de 8.960 a 3.840 neuronas, eliminando el 43%. Tras la poda, la capacidad se recupera mediante LoRA y destilación de logits desde el Qwen2.5-3B-Instruct original, con 187M tokens para `ours44-kd` y 115M tokens para `ours15-kd`.

No se especifica en la información disponible la composición del dataset de destilación ni si hubo fases de RLHF o DPO adicionales. La innovación principal es la combinación de poda estructural con destilación de logits para preservar el comportamiento del modelo mayor, manteniendo la compatibilidad total con el ecosistema Qwen2 (transformers, vLLM, llama.cpp) sin necesidad de kernels ni código personalizado. Los ficheros GGUF se generaron con el conversor de llama.cpp en el commit 8e23278 y se cuantizaron con la release b12808.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen.
- Razonamiento matemático y aritmético (evaluado con GSM8K).
- Seguimiento de instrucciones (evaluado con IFEval).
- Razonamiento lógico y multietapa (evaluado con BIG-Bench Hard).
- Inferencia en CPU y dispositivos de borde mediante llama.cpp.
- Compatibilidad con transformers y vLLM para despliegue en servidor.
- Decodificación greedy con penalización de repetición 1.05 como configuración recomendada.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en movil: `ours15-kd` en Q4_K_M ocupa 0,59 GB y consume 1,62 GB de RAM pico en CPU, lo que permite integrarlo en una app Android o iOS con llama.cpp para respuestas offline sin conexión.
- Procesamiento por lotes en CPU en servidores sin GPU: `ours44-kd` alcanza 18,0 tokens/s en un Ryzen 5 5600U con Q4_K_M, adecuado para clasificación, extracción o resumen de textos en pipelines batch donde no hay acelerador disponible.
- Routers y pasarelas de bajo coste: con 0,66 s hasta el primer token en `ours44-kd`, sirve como primera etapa de filtrado o enrutado antes de escalar a un modelo mayor en la nube.
- Prototipado de agentes y asistentes con restricciones de memoria: al cargarse en transformers sin código extra, permite iterar rápidamente en notebooks con 2,6 GB de RAM pico (`ours44-kd` Q4_K_M).
- Evaluación comparativa de técnicas de compresión: el repositorio incluye los modelos oficiales 3B, 1,5B y 0,5B en Q4_K_M convertidos con la misma versión de llama.cpp, lo que facilita reproducir los benchmarks del autor.
- Despliegue en entornos educativos o de investigación con hardware modesto: la licencia Qwen Research encaja con uso académico y experimentación, no con producto comercial.
- Tareas de razonamiento aritmético simple y seguimiento de instrucciones en inglés: útil para demos de asistentes que respondan preguntas tipo "What is 17 * 23?" con formato controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 700 preguntas fijas (IFEval, GSM8K, BIG-Bench Hard), evaluadas por código contra respuestas conocidas. Velocidad medida en CPU de portátil (AMD Ryzen 5 5600U, 6 hilos), llama.cpp b12808, 256 tokens generados por petición, medianas.

| Modelo | Precisión fp | Precisión Q4_K_M | Velocidad CPU Q4_K_M | TTFT prompt corto | RAM pico Q4_K_M |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct original | 71,4% | 70,3% | 12,4 tok/s | 1,33 s | 4,20 GB |
| `ours44-kd` | 59,9% | 61,1% | 18,0 tok/s | 0,66 s | 2,60 GB |
| Qwen2.5-1.5B-Instruct oficial | 55,0% | 53,4% | 22,3 tok/s | 0,73 s | 2,37 GB |
| `ours15-kd` | 51,3% | 48,6% | 32,1 tok/s | 0,30 s | 1,62 GB |
| Qwen2.5-0.5B-Instruct oficial | 36,1% | 33,7% | 50,6 tok/s | 0,35 s | 0,77 GB |

Según el autor, `ours44-kd` supera al 1,5B oficial en 7,7 puntos con Q4_K_M (McNemar p = 0,0006) y `ours15-kd` supera al 0,5B oficial en 14,9 puntos (p < 0,0001). No se han publicado resultados desagregados por benchmark (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: `ours15-kd` Q4_K_M requiere 1,62 GB de RAM pico; `ours44-kd` Q4_K_M requiere 2,60 GB. En bf16, el repositorio completo ocupa 13,0 GB, pero cada subcarpeta de safetensors es mucho menor.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, `ours15-kd` cabe en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060); `ours44-kd` requiere al menos 4-6 GB en Q4_K_M y 8 GB en bf16. Para A100/H100 no hay datos publicados.
- Cabe en GPU consumer: sí, ambos en cuantización Q4_K_M en GPUs con 4 GB o más; en bf16, `ours44-kd` necesita aproximadamente 3,5 GB y `ours15-kd` unos 1,8 GB.
- Opciones de despliegue: llama.cpp (llama-server, binarios b12808 o compatibles), transformers (con `AutoModelForCausalLM`), vLLM (según el autor, sin código personalizado).
- Latencia y throughput: en CPU Ryzen 5 5600U con 6 hilos, `ours44-kd` Q4_K_M genera 18,0 tok/s con TTFT de 0,66 s; `ours15-kd` Q4_K_M genera 32,1 tok/s con TTFT de 0,30 s. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión Q4_K_M (700 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ours44-kd` | 1,73B | 4.096 (usado en ejemplos) | 61,1% | Qwen Research (no comercial) | Hugging Face, GGUF + safetensors |
| `ours15-kd` | 0,88B | 4.096 (usado en ejemplos) | 48,6% | Qwen Research (no comercial) | Hugging Face, GGUF + safetensors |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 (nativo Qwen2.5) | 53,4% | Apache 2.0 | Hugging Face, GGUF oficial |
| Qwen2.5-0.5B-Instruct | 0,49B | 32.768 (nativo Qwen2.5) | 33,7% | Apache 2.0 | Hugging Face, GGUF oficial |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (nativo Qwen2.5) | 70,3% | Qwen Research (no comercial) | Hugging Face, GGUF oficial |

La ventaja de los modelos comprimidos es la relación precisión/tamaño en el rango 300-700 MB, pero pierden frente al 3B original (61,1% vs 70,3%) y frente al 1,5B oficial en el caso de `ours15-kd` (48,6% vs 53,4%). La licencia no comercial es una desventaja frente a los modelos oficiales de 1,5B y 0,5B, que son Apache 2.0.

## Limitaciones y advertencias

- Pérdida de precisión frente al 3B original: `ours44-kd` conserva el 87% de la precisión del 3B en Q4_K_M; `ours15-kd` queda por debajo del 1,5B oficial.
- Mayor tendencia a no cerrar la respuesta con una respuesta final en preguntas difíciles, según el propio autor.
- Evaluación exclusivamente en inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia Qwen Research (no comercial): no apta para uso en producto comercial sin autorización; los modelos derivados heredan los términos del modelo base.
- Modelos descritos por el autor como "research artifacts", sin garantías de robustez en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a modelos pequeños destilados; no se han publicado métricas de fidelidad factual.
- El contexto usado en los ejemplos es 4.096 tokens; no se confirma si se puede ampliar al contexto nativo de Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arsh1978/qwen2.5-3b-compressed-kd
- Repositorio GitHub con código, evaluación e informe técnico: https://github.com/Arsh1978/llm_distill
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (conversor y release b12808): https://github.com/ggml-org/llama.cpp
