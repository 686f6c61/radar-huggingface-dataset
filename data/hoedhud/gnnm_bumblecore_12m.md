# Hoedhud/GNNM_bumblecore_12m

## Resumen

GNNM-BumbleCore-12M (también identificado como `BumbleCore-12M-GK-v1.1` o `GNNM-01-12M`) es un transformer decoder-only bilingüe (indonesio e inglés) de 11,24 millones de parámetros, desarrollado por Hoedhud desde cero para el stack propietario GajahMada AI. Emplea una arquitectura `GNNMTransformer` con pre-normalización RMSNorm, RoPE, atención causal multi-cabeza y SwiGLU, junto con un tokenizador BPE a nivel de byte propio (`GNNMBPETokenizer`) de 1.619 tokens de vocabulario.

El modelo se entrenó sobre un corpus de conocimiento general de 25.294 registros (70,3% indonesio, 29,7% inglés) derivado mayoritariamente de Wikipedia, con un total de 19,36 millones de tokens procesados en una única Tesla T4. Es un checkpoint experimental, no un oráculo factual autónomo: según el autor, está diseñado para operar detrás del motor de arbitraje de respuestas y del sistema de RAG híbrido de GajahMada AI, no como modelo de generación directa.

Su relevancia radica en ser un ejemplo de entrenamiento reproducible de un modelo compacto desde cero con stack propio, licencia Apache 2.0 y ventana de contexto de 512 tokens. Los resultados publicados muestran mejoras sustanciales respecto al checkpoint base en perplejidad (de 1.792,5 a 28,66 en el benchmark interno), aunque la precisión de generación real sigue siendo muy baja (4,76%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `GNNMTransformer` decoder-only (pre-norm RMSNorm, RoPE, MHA causal, SwiGLU, embeddings atados) |
| Parámetros totales | 11.243.520 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, FP32, ~45 MB) |

Otras especificaciones: `d_model` = 384, 6 capas, 6 cabezas de atención (6 cabezas KV, `head_dim` = 64), `d_ff` = 1.024, vocabulario de 1.619 tokens. Tamaño del repositorio: 0,3 GB. SHA-256 del modelo: `013e19a1badfe2599d3820e75442d50fd149e1ea6503640b212faea6f7f89e3d`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con normalización previa RMSNorm, embeddings rotatorios (RoPE) para la codificación posicional, atención causal multi-cabeza estándar (sin GQA, ya que `n_heads` = `n_kv_heads` = 6) y capa feed-forward SwiGLU de dimensión 1.024. Los embeddings de entrada y salida están atados. No incorpora innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas SSM.

El entrenamiento se realizó en dos fases sobre una Tesla T4 (14,56 GB VRAM, Google Colab). La fase 1 (continued pretraining) ejecutó 4.000 pasos con `lr` = 5e-4 (cosine), `batch_size` = 12, `seq_len` = 512, `weight_decay` = 0,02 y `grad_clip` = 1,0, reduciendo la pérdida de entrenamiento de 7,44451 a 2,00987 (val_loss = 2,40291). La fase 2 (SFT) ejecutó 800 pasos con `lr` = 2e-4, alcanzando una pérdida de validación de 2,04544 (mejor perplejidad de validación: 7,733). En total se procesaron 19.362.806 tokens a 21.769,5 tokens/s durante 889,45 s. El corpus (25.294 registros, splits 90/5/5 group-aware) proviene de `wikimedia/wikipedia` (25.000 registros, CC-BY-SA-4.0) y `gajahmada_curated_gk_v1` (294 registros, Apache-2.0), con auditoría de fugas y contradicciones sin incidencias.

## Capacidades

- Generación de texto bilingüe indonesio-inglés con vocabulario BPE a nivel de byte.
- Conocimiento general estático y temporal limitado a los 12 dominios del corpus de entrenamiento.
- Razonamiento básico de un solo paso dentro de la ventana de 512 tokens.
- Resistencia parcial a alucinaciones (tasa reportada del 95,24%, es decir, todavía alucina en la mayoría de casos).
- Capacidad de abstención: no demostrada (0,00% de precisión de abstención en el benchmark).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Integración con el runtime propietario `BumbleCoreInferenceRuntime` y con el gateway HTTP de GajahMada AI (`POST /v1/chat/completions`).

## Casos de uso

- **Prototipado e investigación de arquitecturas compactas**: sirve como referencia reproducible de un transformer de ~11M parámetros entrenado desde cero con stack propio, útil para estudiar dinámicas de entrenamiento en GPUs de gama media como la T4.
- **Generación de texto en indonesio para dominios acotados**: puede emplearse en tareas de continuación de texto o respuesta breve sobre temas del corpus Wikipedia en indonesio, siempre con validación humana posterior.
- **Componente de un pipeline RAG**: el autor lo diseña explícitamente para operar detrás de un motor de arbitraje y RAG híbrido, donde el modelo genera borradores que se contrastan con fuentes externas.
- **Pruebas de integración del runtime GajahMada**: útil para validar el funcionamiento de `BumbleCoreInferenceRuntime`, el gateway de inferencia y la API alojada antes de desplegar modelos mayores del mismo stack.
- **Generación de texto en entornos con recursos mínimos**: al ocupar ~45 MB en FP32, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generación de baja latencia y calidad moderada.
- **Evaluación de sistemas de abstención y detección de alucinaciones**: su tasa de alucinación del 95,24% lo convierte en un caso de prueba útil para calibrar capas de verificación posteriores (U-UAAE, RAG) en pipelines de producción.
- **Educación y docencia**: ejemplo práctico para explicar tokenización BPE, RoPE, SwiGLU y el ciclo completo de preentrenamiento y SFT en un modelo pequeño.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark interno `GNNM-GK-Benchmark-v1.1` (1.000 preguntas retenidas, sin solapamiento con entrenamiento):

| Métrica | Baseline (`gnnm-01-12m`) | `BumbleCore-12M-GK-v1.1` | Delta |
|---|---|---|---|
| Pérdida CE / PPL de validación | 7,52295 / 1.850,0 | 2,04544 / 7,733 | -5,478 |
| Pérdida CE en benchmark (1.000 preguntas) | 7,49138 | 3,35551 | -4,136 |
| Perplejidad en benchmark | 1.792,524 | 28,66 | 62,5× mejor |
| Precisión de generación real (105 preguntas) | 0,00% | 4,76% (estático 13,33%, resistencia a alucinación 20,0%) | +4,76 pp |
| Tasa de alucinación | 100,0% | 95,24% | -4,76 pp |
| Precisión de abstención | 0,00% | 0,00% | 0,00 pp |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden exclusivamente del benchmark propietario del autor y no son directamente comparables con evaluaciones externas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB en FP32 (~45 MB de pesos más overhead de activaciones y contexto de 512 tokens); en la práctica cabe en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una NVIDIA Tesla T4 (14,56 GB). Funciona también en CPU.
- **GPU consumer**: sí, cabe en cualquier RTX (2060 o superior), GTX 1060 o incluso en Raspberry Pi con suficiente RAM.
- **Opciones de despliegue**: runtime propietario `BumbleCoreInferenceRuntime` (PyTorch), gateway `run_bumblecore_inference_server.py` (HTTP), y API alojada de GajahMada AI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos usan nombres de tensor personalizados y no son compatibles con `AutoModelForCausalLM` de Hugging Face.
- **Latencia y throughput**: el autor reporta 21.769,5 tokens/s durante el entrenamiento en T4; no se publican cifras de latencia o throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GNNM-BumbleCore-12M | 11,24M | 512 | Apache 2.0 | Hugging Face + API propietaria | Stack propio, no compatible con HF Transformers |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado | ~11× más parámetros, ecosistema maduro |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, vLLM, llama.cpp | ~100× más parámetros, mucho mayor calidad |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, llama.cpp, Ollama | ~12× más parámetros, soporte de tooling estándar |

No se dispone de benchmarks comparables publicados entre estos modelos y BumbleCore-12M en la información proporcionada. La comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- **Calidad de generación muy baja**: precisión de generación real del 4,76% en el benchmark interno; no es apto como modelo de producción para respuestas factuales.
- **Tasa de alucinación del 95,24%**: la gran mayoría de respuestas generadas contienen información incorrecta o inventada.
- **Abstención nula**: no sabe decir "no lo sé"; siempre genera una respuesta.
- **Contexto muy limitado**: 512 tokens restringen las conversaciones multi-turno y el razonamiento con documentos largos.
- **Cobertura lingüística restringida**: solo indonesio e inglés; no soporta castellano ni otros idiomas.
- **Ecosistema cerrado**: no es compatible con `AutoModelForCausalLM`, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime propietario GajahMada AI.
- **Sesgos del corpus**: entrenado sobre Wikipedia (CC-BY-SA-4.0) y un conjunto curado propio, por lo que hereda los sesgos de esas fuentes y la sobrerrepresentación del indonesio (70,3%).
- **Licencia Apache 2.0**: permite uso comercial, pero el corpus Wikipedia subyacente está bajo CC-BY-SA-4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas del texto.
- **Checkpoint experimental**: el propio autor lo etiqueta como "experimental" y lo diseña para operar detrás de sistemas de arbitraje y RAG, no de forma autónoma.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-03, lo que sugiere metadatos inconsistentes o un entorno de pruebas; conviene verificar la integridad del checkpoint antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_12m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Space de gateway de inferencia: https://huggingface.co/spaces/Hoedhud/gajahmada-bumblecore-12m-gateway
- Dataset de entrenamiento (Wikipedia indonesio): https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog o demo adicional: no disponible en la información proporcionada.
