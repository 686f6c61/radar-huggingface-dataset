# Belluxx/base-models-lib

## Resumen

Belluxx/base-models-lib es una biblioteca de versiones GGUF de modelos base (pre-entrenados, no instruct) publicada por el usuario Belluxx en Hugging Face. No se trata de un modelo único, sino de una colección curada que reúne los modelos base abiertos más populares del ecosistema (Qwen, OLMo, Gemma, Llama, Mistral, Granite, Nemotron, entre otros) en un mismo repositorio, cada uno en formato bf16 y Q8_0. El problema que resuelve es concreto: las versiones GGUF de modelos base son difíciles de encontrar porque la demanda fuera del ámbito de investigación es baja, y esta biblioteca las centraliza.

La relevancia de la colección radica en su utilidad para investigación y experimentación: permite disponer de pesos pre-entrenados sin ajuste instructivo listos para llama.cpp, con una estructura de carpetas homogénea (`empresa/familia/generación/Modelo/`) y conversión uniforme con una misma versión de llama.cpp (commit `4f96610`). Cada carpeta incluye la licencia original del modelo, lo que facilita la trazabilidad legal.

El dato de parámetros totales registrado en safetensors (32.234.279.936) corresponde a la entrada de mayor tamaño del repositorio, no a un modelo único de la colección. El repositorio ocupa 2,35 TB en total, coherente con la acumulación de decenas de modelos en dos cuantizaciones cada uno. La licencia es "per-model", es decir, cada modelo conserva la licencia de su autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variable según modelo (transformers densos y MoE; p. ej. Qwen3-30B-A3B es MoE) |
| Parámetros totales | Variable por entrada; máximo registrado en safetensors: 32.234.279.936 |
| Parámetros activos | Variable; no disponible de forma agregada (algunos modelos son MoE, p. ej. Qwen3-30B-A3B-Base) |
| Longitud de contexto | Variable por modelo: desde 4K (OLMo-2) hasta 128K (Qwen2.5-7B/14B/32B) y 64K (OLMo-3) |
| Tipos de cuantización | bf16 y Q8_0 (GGUF) |
| Idiomas soportados | No disponible de forma agregada (depende del modelo base) |
| Licencia | per-model (cada modelo conserva su licencia original: Apache-2.0, Qwen Research, Gemma, Llama, etc.) |
| Formato de pesos | GGUF (bf16 y Q8_0) |

## Arquitectura y entrenamiento

La biblioteca no define una arquitectura propia: agrupa pesos de terceros convertidos a GGUF sin reentrenamiento ni modificación de los pesos. Cada entrada corresponde al modelo base original de su autor (AI2, Alibaba, Google, Meta, Mistral, IBM, NVIDIA, HuggingFaceTB, LiquidAI, Arcee AI, ByteDance-Seed), por lo que la arquitectura, los datos de entrenamiento y las técnicas de alineación son las de cada modelo fuente. La colección incluye tanto transformers densos como arquitecturas MoE (por ejemplo, Qwen3-30B-A3B-Base, Gemma-4-26B-A4B, NVIDIA Nemotron-3 Nano 30B-A3B).

La innovación técnica de esta publicación es de proceso, no de modelado: todas las conversiones se realizaron con una única versión de llama.cpp (commit `4f96610`), lo que garantiza consistencia en el formato GGUF y en el comportamiento de carga entre todas las entradas. No se documentan datos sobre tokens de entrenamiento, composición de datasets ni etapas de RLHF/DPO, ya que esa información pertenece a las model cards de los modelos originales.

## Capacidades

- Generación de texto en modo base (continuación y completado), sin ajuste instructivo ni plantilla de chat.
- Razonamiento y conocimiento general heredado de cada modelo fuente (Qwen, Llama, Mistral, Gemma, OLMo, etc.).
- Capacidad de código y matemáticas según el modelo base concreto (destacan Qwen2.5/Qwen3 y Mistral en este terreno).
- Capacidades multilingües variables según el modelo (Qwen y Gemma cubren un espectro amplio de idiomas; OLMo y Llama se centran más en inglés).
- Punto de partida para fine-tuning, evaluación de modelos base y experimentos de investigación.
- No incluye tool calling, function calling ni modo agente de forma nativa, al tratarse de modelos pre-entrenados sin alineación instructiva.
- No incluye visión ni audio en las entradas listadas (son modelos de texto).

## Casos de uso

- Investigación en modelos base: permite comparar el comportamiento de pesos pre-entrenados de distintos autores bajo el mismo runtime (llama.cpp), eliminando la variabilidad de conversión entre fuentes.
- Fine-tuning y ajuste instructivo: sirve como punto de partida para SFT o DPO, ya que ofrece pesos base limpios en bf16 sin capas de alineación previas.
- Evaluación de capacidades de completado: útil para medir perplejidad, calibración y sesgos en modelos sin instrucciones, un escenario habitual en papers de interpretabilidad.
- Despliegue en CPU y hardware modesto: las versiones Q8_0 de los modelos pequeños (Qwen2.5-0.5B, Qwen3-0.6B, SmolLM3-3B, Gemma-3-270m) caben en equipos sin GPU dedicada y permiten prototipado rápido.
- Reproducibilidad de experimentos: la conversión uniforme con un commit fijo de llama.cpp facilita replicar resultados entre entornos.
- Docencia y formación: la estructura `empresa/familia/generación/Modelo/` y la inclusión de licencias por carpeta simplifican la enseñanza de licencias y formatos de pesos en cursos de IA.
- Benchmarking comparativo de arquitecturas: la presencia de modelos densos y MoE de tamaños comparables (por ejemplo, Qwen3-30B-A3B frente a modelos densos de 32B) permite estudios controlados de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares; el rendimiento de cada entrada corresponde al del modelo base original, cuyos benchmarks deben consultarse en la model card del autor correspondiente.

## Requisitos de hardware

- VRAM estimada: depende de la entrada. Ejemplos de la tabla de la model card: Qwen2.5-0.5B Q8_0 ocupa 0,5 GB; Qwen2.5-7B Q8_0 ocupa 8,1 GB; Qwen2.5-32B Q8_0 ocupa 34,8 GB; OLMo-2-0325-32B Q8_0 ocupa 34,3 GB; OLMo-2-0325-32B bf16 ocupa 64,5 GB.
- GPU recomendadas: modelos de hasta 7-8B en Q8_0 caben en RTX 4090 (24 GB) y RTX 3090; modelos de 13-14B en Q8_0 requieren 16 GB o más y encajan en RTX 4090; modelos de 32B en Q8_0 exigen A100 40 GB, H100 o dos GPU consumer.
- Modelos pequeños (0.5B-3B) en Q8_0 caben en GPU consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Colección | Contenido | Formatos | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belluxx/base-models-lib | Modelos base de múltiples autores (Qwen, OLMo, Gemma, Llama, Mistral, etc.) | GGUF | bf16, Q8_0 | per-model | Hugging Face, 19.187 descargas |
| Repositorios oficiales de cada autor (p. ej. Qwen/Qwen3-8B-Base) | Modelo base individual | safetensors | bf16, fp16 | Licencia del autor | Hugging Face |
| TheBloke y similares (histórico) | Cuantizaciones GGUF de modelos instruct y base | GGUF | múltiples (Q4_K_M, Q5_K_M, Q8_0, etc.) | Variable | Hugging Face |

La diferencia principal frente a los repositorios oficiales es la unificación de formatos y la conversión homogénea; la diferencia frente a cuantizadores históricos es el enfoque exclusivo en modelos base y la limitación a dos cuantizaciones (bf16 y Q8_0), sin opciones de menor precisión como Q4_K_M.

## Limitaciones y advertencias

- No es un modelo único: cualquier evaluación debe referirse a la entrada concreta (por ejemplo, Qwen3-8B-Base) y no a la biblioteca en su conjunto.
- Los modelos son base, sin alineación instructiva: no siguen instrucciones de forma fiable ni soportan plantillas de chat sin ajuste previo.
- Solo se ofrecen bf16 y Q8_0; no hay cuantizaciones de 4 bits, lo que limita el despliegue en hardware muy restringido.
- Licencia heterogénea: algunas entradas usan Apache-2.0, pero otras (Qwen Research, Gemma, Llama, Mistral) imponen restricciones de uso comercial. Es imprescindible revisar la licencia de cada carpeta antes de un uso en producción.
- Riesgo de alucinación y sesgos heredado de cada modelo fuente; no hay mitigaciones adicionales en esta colección.
- Idiomas y longitudes de contexto varían por entrada; no existe un perfil multilingüe o de contexto unificado.
- El repositorio ocupa 2,35 TB, por lo que la descarga completa no es viable en la mayoría de entornos; conviene descargar solo las entradas necesarias.
- La fecha de creación indicada (2026-12-06) y la inclusión de modelos como Gemma-4 o Qwen3.5 deben tratarse con cautela y verificarse contra las fuentes originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Belluxx/base-models-lib
- Licencia de la colección: https://huggingface.co/Belluxx/base-models-lib/blob/main/README.md
- Modelo base destacado (ByteDance-Seed/Seed-OSS-36B-Base): https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base
- Modelos base de referencia: https://huggingface.co/Qwen/Qwen3-8B-Base, https://huggingface.co/allenai/OLMo-2-0325-32B, https://huggingface.co/google/gemma-3-27b-pt
- llama.cpp (runtime de conversión, commit 4f96610): https://github.com/ggml-org/llama.cpp
