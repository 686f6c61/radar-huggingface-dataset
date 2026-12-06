# duyhungdoan/qwen2.5-1.5b-toan-hoc-gguf

## Resumen

`duyhungdoan/qwen2.5-1.5b-toan-hoc-gguf` es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) derivado de la familia Qwen2.5 y ajustado mediante fine-tuning por el usuario duyhungdoan. El nombre "toan-hoc" (matemáticas en vietnamita) sugiere una especialización en contenido matemático, aunque la model card no documenta explícitamente el corpus de entrenamiento ni el objetivo del ajuste. El modelo se distribuye en formato GGUF, cuantizado en Q4_K_M, y está pensado para su uso con llama.cpp.

El artefacto se generó con Unsloth, una herramienta de fine-tuning y conversión optimizada que acelera el entrenamiento y produce pesos compatibles con llama.cpp. El repositorio ocupa 1,0 GB y contiene un único archivo GGUF. Se trata de un modelo conversacional (etiqueta `conversational`) y con compatibilidad con endpoints, según los tags de Hugging Face.

La relevancia de esta ficha es limitada: el modelo no tiene descargas ni likes, la licencia no está declarada y no se han publicado benchmarks. Es un ejemplo típico de fine-tuning comunitario de bajo perfil sobre una base conocida (Qwen2.5-1.5B), útil para quien necesite un modelo pequeño en GGUF para tareas matemáticas en vietnamita o castellano, pero sin garantías de calidad documentadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B) |
| Parámetros totales | 1.543.714.304 (~1,5 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible (la base Qwen2.5 es multilingüe; el ajuste parece orientado a vietnamita por el nombre) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU, tal como se define en la familia Qwen2.5 de Alibaba. El modelo ha sido sometido a un fine-tuning supervisado (SFT) por parte del autor, aunque no se detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El nombre "toan-hoc" apunta a un corpus centrado en problemas matemáticos, presumiblemente en vietnamita.

La conversión a GGUF se realizó con Unsloth, que integra herramientas de exportación compatibles con llama.cpp. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de las propias de la base Qwen2.5. Tampoco se indica si el ajuste preservó el tokenizador original o si se modificó el vocabulario.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la base Qwen2.5-1.5B.
- Razonamiento matemático y resolución de problemas, presumiblemente reforzado por el fine-tuning "toan-hoc", aunque sin evidencia publicada.
- Soporte de tool calling / function calling: la base Qwen2.5 lo incluye, pero no se confirma que el ajuste lo preserve.
- Capacidades multilingües: la base Qwen2.5 cubre decenas de idiomas; el ajuste podría haber desplazado el equilibrio hacia el vietnamita.
- Compatibilidad con llama.cpp mediante `llama-cli` y `llama-mtmd-cli` (según la model card).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Asistencia en resolución de problemas matemáticos en vietnamita: el modelo puede emplearse como tutor conversacional para explicar pasos de cálculo, aprovechando el ajuste específico sobre contenido "toan-hoc".
- Prototipado rápido en local: al ser un GGUF de 1 GB en Q4_K_M, cabe en cualquier portátil y permite experimentar con llama.cpp sin infraestructura dedicada.
- Generación de ejercicios y soluciones: útil para docentes que necesiten borradores de problemas matemáticos en vietnamita, siempre con revisión humana.
- Chatbot educativo de bajo coste: integrable en aplicaciones web o móviles mediante endpoints compatibles, con latencia baja gracias al tamaño reducido.
- Filtrado y clasificación de texto matemático: el modelo puede etiquetar o resumir enunciados en pipelines de procesamiento por lotes.
- Base para nuevos fine-tunings: al ser un GGUF pequeño y abierto, sirve como punto de partida para ajustes específicos en dominios educativos o científicos.
- Evaluación comparativa de fine-tunings comunitarios: útil en investigación para medir el impacto de ajustes específicos sobre una base conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,0-1,2 GB para el archivo Q4_K_M en inferencia, más overhead de contexto (aproximadamente 1,5-2 GB con contexto de 4K tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (incluso iGPU con memoria compartida) y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (tras importar el GGUF), y endpoints compatibles con la API de llama.cpp. No se confirma soporte de vLLM ni TGI para este artefacto GGUF concreto.
- Latencia y throughput: no disponibles; por el tamaño, se espera decodificación de decenas de tokens por segundo en CPU moderna y cientos en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| duyhungdoan/qwen2.5-1.5b-toan-hoc-gguf | ~1,5 B | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-Math-1.5B-Instruct | ~1,5 B | 4.096 tokens | Apache 2.0 | safetensors | Hugging Face (especializado en matemáticas) |
| google/gemma-2-2b-it | ~2,6 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face |

La comparativa directa es difícil porque el modelo no publica benchmarks ni licencia. Frente a Qwen2.5-Math-1.5B-Instruct (oficial de Alibaba, con licencia Apache 2.0 y evaluación publicada), este fine-tuning comunitario carece de garantías. Frente a la base Qwen2.5-1.5B-Instruct, la única diferencia documentada es el ajuste "toan-hoc" y el formato GGUF Q4_K_M.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre; es imprescindible contactar con el autor o verificar la licencia de la base Qwen2.5 (Apache 2.0) antes de desplegar en producción.
- Sin benchmarks publicados: no hay evidencia objetiva de mejora sobre la base Qwen2.5-1.5B ni sobre Qwen2.5-Math-1.5B.
- Riesgo de alucinación: como todo modelo de 1,5 B, tiende a inventar pasos en razonamiento matemático; requiere verificación humana.
- Sesgos desconocidos: el corpus de fine-tuning no está documentado, por lo que no se pueden evaluar sesgos de género, culturales o idiomáticos.
- Contexto no confirmado: aunque la base Qwen2.5 soporta 32K tokens, no se garantiza que el ajuste preserve esa ventana; conviene probar con contextos cortos.
- Idioma: el nombre sugiere especialización en vietnamita; el rendimiento en castellano no está evaluado y podría degradarse respecto a la base.
- Un solo archivo GGUF (Q4_K_M): no hay opciones de cuantización superiores (Q8, FP16) para quienes necesiten mayor precisión.
- Repositorio sin descargas ni likes: no hay señales de validación por parte de la comunidad; tratar como experimental.
- Fecha de creación futura (2026-12-06): metadato anómalo que conviene verificar antes de confiar en el artefacto.

## Enlaces

- [Hugging Face: duyhungdoan/qwen2.5-1.5b-toan-hoc-gguf](https://huggingface.co/duyhungdoan/qwen2.5-1.5b-toan-hoc-gguf)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [llama.cpp (GitHub)](https://github.com/ggerganov/llama.cpp)
- [Qwen2.5-1.5B-Instruct (modelo base)](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Qwen2.5-Math-1.5B-Instruct (alternativa especializada)](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct)
