# CEIA-AI/Qwen3-Extract

## Resumen

Qwen3-Extract es un ajuste fino derivado de Qwen3-4B publicado por el usuario CEIA-AI en Hugging Face. La model card, generada automáticamente a partir de la plantilla estándar de `transformers`, apenas aporta información: únicamente indica dos variantes de entrenamiento, una combinación de Qwen3-4B con aprendizaje por refuerzo (RL) que da lugar a "Qwen_RL-step-180", y otra con supervisión más refuerzo (SFT + RL) que produce "RL-step-163". No se documentan datos de entrenamiento, hiperparámetros, licencia ni evaluación.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4,02 mil millones), lo que coincide con la familia Qwen3-4B, y un tamaño de repositorio de 32,2 GB, coherente con pesos en precisión alta (probablemente bf16/fp16 junto con archivos auxiliares). Está etiquetado para generación de texto y conversación, con soporte para `text-generation-inference` y endpoints compatibles.

Su relevancia es limitada y de carácter experimental: se trata de un checkpoint de investigación con muy pocas descargas (6) y sin documentación técnica. Resulta útil únicamente como referencia de experimentos de RL sobre Qwen3-4B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B); detalles especificos no disponibles |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene safetensors en precision alta |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only con mecanismos de atención estándar y modo de razonamiento (etiquetas think) en la familia Qwen3 original. Sin embargo, la model card de este checkpoint no describe la arquitectura de forma explícita ni confirma qué capacidades de Qwen3-4B se conservan tras el ajuste.

En cuanto al entrenamiento, la única información disponible son dos líneas de la model card: "qwen3-4B + RL = Qwen_RL-step-180" y "qwen3-4B + SFT + RL = RL-step-163". Esto sugiere dos pipelines experimentales: uno de aprendizaje por refuerzo directo sobre el modelo base y otro con una fase previa de ajuste supervisado (SFT) seguida de RL. No se especifican el algoritmo de RL (PPO, GRPO, DPO u otro), el número de tokens, la composición del dataset, la función de recompensa ni los hiperparámetros. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del Hub.
- Razonamiento y modo de pensamiento: presumiblemente heredados de Qwen3-4B (etiquetas think), aunque no confirmados en la model card.
- Generación de código y matemáticas: capacidad esperable de la base Qwen3-4B, no verificada para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles; el pipeline es únicamente `text-generation`.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el checkpoint sirve como referencia para reproducir o comparar experimentos de RL y SFT+RL sobre Qwen3-4B, dado que la model card expone los pasos de entrenamiento (step-180 y step-163).
- Evaluación comparativa de checkpoints intermedios: útil para analizar cómo evoluciona el comportamiento de Qwen3-4B a lo largo del entrenamiento con RL, comparando las dos variantes publicadas.
- Generación de texto experimental en entornos de laboratorio: puede desplegarse con `transformers` o `text-generation-inference` para pruebas internas de generación conversacional.
- Base para nuevos ajustes finos: al estar en formato safetensors y ser compatible con `transformers`, puede servir como punto de partida para SFT adicional en dominios concretos.
- Pruebas de pipelines de inferencia: útil para validar integraciones con TGI o endpoints compatibles antes de adoptar un modelo con documentación completa.
- Análisis de degradación o regresión tras RL: permite estudiar si el ajuste por refuerzo introduce olvido catastrófico o cambios de estilo respecto al Qwen3-4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB solo para pesos (4,02 B × 2 bytes), más KV cache y overhead; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB; en 4 bits (si se genera GGUF/AWQ), aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CEIA-AI/Qwen3-Extract | ~4,02 B | No disponible | No disponible | Hugging Face (6 descargas) |
| Qwen/Qwen3-4B | ~4 B | 32.768 tokens (ampliable) | Apache 2.0 (familia Qwen3) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | 262.144 tokens (segun version) | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparativa se basa en características conocidas de los modelos de referencia; para Qwen3-Extract no hay datos de rendimiento ni de contexto que permitan una comparación cuantitativa. Frente a Qwen3-4B original, este checkpoint carece de documentación sobre licencia, idiomas y evaluación, lo que lo hace menos adecuado para producción.

## Limitaciones y advertencias

- Model card generada automáticamente y sin completar: faltan secciones de uso previsto, datos de entrenamiento, evaluación y riesgos.
- Licencia no especificada: no se puede confirmar el uso comercial ni las obligaciones de atribución. Debe tratarse como no apto para producción hasta que el autor la aclare.
- Riesgo de alucinación: no evaluado; se desconoce el impacto del ajuste por RL en la fidelidad de las respuestas.
- Sesgos conocidos: no documentados; hereda los sesgos de Qwen3-4B y de los datos de RL no especificados.
- Limitaciones de contexto e idioma: no disponibles; no se confirma la ventana de contexto ni los idiomas soportados.
- Checkpoint experimental con muy baja adopción (6 descargas, 0 likes): sin evidencia de robustez en entornos reales.
- Posible olvido catastrófico o regresión de capacidades tras RL/SFT+RL: no hay benchmarks que lo descarten.
- Tamaño del repo de 32,2 GB para un modelo de 4 B parámetros sugiere archivos redundantes o pesos en precisión alta; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CEIA-AI/Qwen3-Extract
- Referencia citada en la model card (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Repositorio de Qwen3 (modelo base): https://huggingface.co/Qwen/Qwen3-4B
