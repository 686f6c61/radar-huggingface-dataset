# Aslam7/Vibe-Coding-Qwen3-SLM

## Resumen

Vibe-Coding-Qwen3-SLM es un modelo de lenguaje compacto de 173,4 millones de parámetros desarrollado por Aslam7 como experimento de investigación. No se trata de un ajuste fino (fine-tuning) de un modelo Qwen3 preentrenado, sino de un modelo entrenado desde cero con pesos inicializados aleatoriamente, reutilizando únicamente la arquitectura `Qwen3ForCausalLM` y el tokenizador de Qwen3-8B. Su propósito es explorar el pipeline completo de desarrollo de un modelo pequeño: preparación de datos, configuración de arquitectura, entrenamiento, monitorización, exportación a GGUF y despliegue local con Ollama.

La arquitectura es un transformer causal de tipo Qwen3 con 6 capas, tamaño oculto de 512, 8 cabezas de atención con 2 cabezas KV (GQA), tamaño intermedio de 1.536 y una longitud de contexto de solo 128 tokens. Incorpora los componentes habituales de Qwen3: RMSNorm, RoPE, SwiGLU y normalización QK.

Es relevante ahora únicamente como referencia metodológica y didáctica, no como modelo de producción. El propio autor reporta sobreajuste severo, una pérdida de validación de 4,8824 en el mejor checkpoint (actualización 100 de 1.200) y una precisión exact-match del 0 % sobre un conjunto de test de un solo ejemplo. La calidad de generación es, por tanto, muy limitada y no debe interpretarse como una medición fiable de capacidad de codificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (`Qwen3ForCausalLM`) |
| Parámetros totales | 173.404.416 (173,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | F16 y Q4_K_M (GGUF); safetensors en precisión nativa |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (Ollama) |

Detalles adicionales de configuración: 6 capas de transformer, hidden size 512, 8 cabezas de atención, 2 cabezas KV, intermediate size 1.536, tokenizador de Qwen3-8B, inicialización aleatoria.

## Arquitectura y entrenamiento

El modelo emplea la implementación de Hugging Face `Qwen3ForCausalLM` con una configuración compacta personalizada (`Qwen3Config`). Conserva los bloques característicos de Qwen3: RMSNorm, Grouped Query Attention con 8 cabezas de consulta y 2 de clave-valor, Rotary Positional Embeddings, activación SwiGLU y normalización QK. No se cargaron pesos preentrenados de Qwen3; solo se reutilizó el tokenizador.

El entrenamiento se realizó sobre la versión preparada del dataset Vibe-Coding-Instruct (Aslam7/Vibe-Coding-Instruct-Prepared), derivado del original CodeDevX/Vibe-Coding-Instruct. Tras auditoría, limpieza y deduplicación, el conjunto quedó reducido a 14 ejemplos únicos, divididos en 12 de entrenamiento, 1 de validación y 1 de test. Se usó el optimizador AdamW, 1.200 actualizaciones, pérdida causal solo sobre la respuesta, monitorización de validación y selección del mejor checkpoint por pérdida de validación. No se reporta uso de RLHF ni DPO. Los diagnósticos muestran sobreajuste: la pérdida de entrenamiento baja mientras la de validación empeora.

## Capacidades

- Generación de texto causal condicionada a instrucciones breves de tipo "vibe coding".
- Formato conversacional mediante plantilla de chat (`apply_chat_template`).
- Generación determinista con `do_sample=False` o muestreo configurable.
- Exportación a GGUF y ejecución local con Ollama.
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- No se reporta capacidad multilingüe declarada.
- No se reporta modo thinking, visión ni audio.
- Capacidad real de codificación: no demostrada (exact-match del 0 % en el único ejemplo de test).

## Casos de uso

- Estudio del pipeline completo de entrenamiento de un SLM: sirve para reproducir paso a paso la configuración de arquitectura, inicialización aleatoria, entrenamiento, checkpointing y exportación, sin necesidad de grandes recursos de cómputo.
- Docencia y formación en transformers: permite ilustrar cómo se configura `Qwen3Config` con parámetros reducidos y cómo se comporta un modelo entrenado desde cero con datos escasos.
- Pruebas de integración con Hugging Face Transformers: útil para validar scripts de carga, tokenización y generación con un checkpoint pequeño (0,7 GB) antes de escalar a modelos mayores.
- Validación de pipelines de conversión a GGUF y despliegue en Ollama: el modelo sirve como banco de pruebas para verificar el flujo de cuantización F16 y Q4_K_M y la inferencia local.
- Benchmarking de infraestructura de inferencia: al ser tan pequeño, permite medir latencia y throughput de frameworks (transformers, llama.cpp, Ollama) sin cuellos de botella de memoria.
- Experimentos controlados de sobreajuste: su comportamiento (pérdida de validación creciente, exact-match nulo) es un caso de estudio útil para analizar dinámicas de entrenamiento con datasets minúsculos.
- Prototipado de interfaces conversacionales: solo para pruebas de UI con respuestas de baja calidad, nunca en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del entrenamiento y una evaluación preliminar:

| Métrica | Resultado |
|---|---|
| Parámetros | 173,4 M |
| Actualizaciones del optimizador | 1.200 |
| Mejor checkpoint de validación | Actualización 100 |
| Mejor pérdida de validación | 4,8824 |
| Exact-match en test (held-out) | 0 % |
| Ejemplos de test | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte explícitamente que el conjunto de test contiene un solo ejemplo y que los resultados no deben interpretarse como una medición fiable de capacidad de codificación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (173,4 M de parámetros ≈ 0,35 GB de pesos más overhead); alrededor de 0,15-0,2 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Funciona correctamente en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos de baja memoria.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), llama.cpp vía GGUF, Ollama (formatos F16 y Q4_K_M), y text-generation-inference por compatibilidad de pipeline.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño y el contexto de 128 tokens, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| Vibe-Coding-Qwen3-SLM (Aslam7) | 173,4 M | 128 tokens | Desde cero, 14 ejemplos | Apache 2.0 | Exact-match 0 % en test de 1 ejemplo |
| Qwen3-0.6B (Alibaba) | ~0,6 B | 32.768 tokens (extensible) | Preentrenado + post-entrenamiento | Apache 2.0 | Benchmarks públicos amplios |
| SmolLM2-135M (Hugging Face) | 135 M | 8.192 tokens | Preentrenado en ~2 billones de tokens | Apache 2.0 | Benchmarks públicos |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Preentrenado en 3 billones de tokens | Apache 2.0 | Benchmarks públicos |

La comparación relevante es que los modelos alternativos han sido preentrenados con volúmenes de datos de órdenes de magnitud superiores y disponen de contextos mucho mayores. Vibe-Coding-Qwen3-SLM no es comparable en calidad; su interés es exclusivamente metodológico.

## Limitaciones y advertencias

- Calidad de generación muy baja: exact-match del 0 % en el único ejemplo de test y pérdida de validación de 4,8824.
- Sobreajuste severo documentado por el propio autor (pérdida de entrenamiento decreciente frente a validación creciente).
- Dataset de entrenamiento de solo 14 ejemplos únicos tras deduplicación, lo que hace inviable cualquier generalización.
- Contexto de solo 128 tokens, insuficiente para la mayoría de tareas reales de codificación o conversación.
- No se declaran idiomas soportados; se desconoce el comportamiento multilingüe.
- Riesgo elevado de alucinación y de respuestas incoherentes.
- No apto para uso en producción ni para tareas de codificación reales.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo desaconseja totalmente.
- No se reportan evaluaciones de sesgo; al entrenarse desde cero con datos mínimos, los sesgos son desconocidos e impredecibles.
- El modelo reutiliza el tokenizador de Qwen3-8B, pero no sus pesos, por lo que no hereda sus capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aslam7/Vibe-Coding-Qwen3-SLM
- Dataset preparado: https://huggingface.co/datasets/Aslam7/Vibe-Coding-Instruct-Prepared
- Dataset original: https://huggingface.co/datasets/CodeDevX/Vibe-Coding-Instruct
