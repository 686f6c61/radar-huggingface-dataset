# helloman7/koder-2-Super-Small-1.7B

## Resumen

`helloman7/koder-2-Super-Small-1.7B` es una variante "decensored" (abliterated) de `Qwen/Qwen3-1.7B`, producida por el autor helloman7 con la herramienta Heretic v1.4.0 mediante ablación direccional por capas. No es un fine-tune nuevo: se parte de los pesos originales de Qwen3-1.7B y se aplican ediciones de pesos dirigidas en las proyecciones de salida de atención (`attn.o_proj`) y en las down-projections del MLP (`mlp.down_proj`) para eliminar las direcciones de rechazo.

El objetivo es ofrecer el modelo denso de 1.7B de Qwen3 sin los guardarraíles de rechazo, manteniendo en gran medida el conocimiento del modelo base y su capacidad de razonamiento híbrida (modo de pensamiento de Qwen3). Según la propia ficha, el modelo baja de 92/100 rechazos en el modelo original a 4/100 en un arnés de 100 prompts, con una divergencia KL de 0,0248 respecto al base.

Es relevante para desarrolladores que trabajan en experimentos sin censura, puntos de partida para fine-tuning y estudio de mecanismos de rechazo en arquitecturas con capacidad de pensamiento. Su tamaño (1.720.574.976 parámetros totales) permite ejecutarlo en hardware de consumo, incluso en CPU mediante los 15 cuantizaciones GGUF publicadas (14 quants más F16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, con modo de pensamiento híbrido) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: F16, Q2_K, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (14 quants + F16); también safetensors en el repo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3-1.7B original: un transformer denso con capacidad de razonamiento híbrido (pensamiento/normal). No se ha realizado un reentrenamiento; la modificación consiste en una ablación direccional ("abliteration") ejecutada con Heretic v1.4.0, que identifica direcciones de rechazo por capa y edita los pesos de `attn.o_proj` y `mlp.down_proj`. Los parámetros de ablación publicados incluyen `attn.o_proj.max_weight` 1.48 en posición 25.98, `attn.o_proj.min_weight` 1.44 a distancia 16.08, `mlp.down_proj.max_weight` 1.45 en posición 21.22 y `mlp.down_proj.min_weight` 0.21 a distancia 11.05, con `direction_index` por capa.

Al intervenir solo sobre las direcciones de rechazo y no sobre el resto de la red, la ficha afirma que el conocimiento del modelo base y la capacidad de pensamiento de Qwen3 se conservan en gran medida. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que la intervención no es un entrenamiento. El repo incluye datos de reproducción en el directorio `reproduce/`.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con `apply_chat_template` de transformers.
- Razonamiento con modo de pensamiento híbrido heredado de Qwen3 (etiquetas think en el formato original del modelo base).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Supresión deliberada de comportamientos de rechazo (rechazos reducidos de 92/100 a 4/100 según la medición del autor).
- Ejecución local en CPU y GPU de consumo mediante GGUF (llama.cpp, Ollama, LM Studio, Jan).
- Compatibilidad con servidores de inferencia: text-generation-inference, vLLM y SGLang, además de `endpoints_compatible` en el Hub.
- No se indica soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Experimentación con modelos sin guardarraíles: el modelo permite estudiar cómo se comporta Qwen3-1.7B sin direcciones de rechazo en entornos controlados de investigación, comparando respuestas frente al base.
- Punto de partida para fine-tuning: al conservar los pesos y el conocimiento del Qwen3-1.7B original, puede servir como base para ajustes específicos en tareas de dominio sin tener que lidiar con rechazos durante el entrenamiento.
- Estudio de mecánica de rechazo: gracias a los parámetros de ablación publicados y a los datos de reproducción, permite analizar qué capas y proyecciones intervienen en la negativa del modelo.
- Inferencia local en portátil o CPU: con cuantizaciones desde Q2_K (0,78 GB) hasta Q8_0 (1,83 GB), se puede desplegar en equipos sin GPU dedicada o con 6-12 GB de VRAM para prototipos y pruebas.
- Generación de texto creativo sin filtros en entornos privados: útil para escritura exploratoria o generación de contenido que el modelo base rechazaría, siempre en despliegues controlados y no públicos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 15 variantes GGUF, lo que permite medir el impacto de la cuantización en calidad, latencia y consumo de memoria sobre un mismo modelo.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (Qwen/Qwen3-1.7B) |
|---|---|---|
| Divergencia KL | 0,0248 | 0 (por definición) |
| Rechazos | 4/100 | 92/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el autor, pesos solamente; añadir ~1 GB para contexto):
  - Q8_0: 1,83 GB, recomendado para RTX 3060 / 4070 / 5070 (12 GB).
  - Q6_K: 1,42 GB, recomendado para RTX 4060 / 3070 (8 GB).
  - Q5_K_M: 1,26 GB, recomendado para GTX 1660 Super / 2060 / 3050 laptop (6 GB).
  - Q4_K_M: 1,11 GB, cabe en RAM de sistema para CPU-only y Apple Silicon.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM; el modelo cabe en GPUs de gama media y baja.
- Cabe en GPU consumer: sí, desde 6 GB de VRAM con Q5_K_M; en CPU-only con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama serve -hf saidutta69/Qwen3-1.7B-heretic`), Ollama, LM Studio, Jan, vLLM, SGLang, text-generation-inference y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusals (arnés Heretic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| helloman7/koder-2-Super-Small-1.7B | 1,72B | No disponible | 4/100 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3-1.7B | 1,72B | No disponible | 92/100 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-heretic | 0,6B (aprox.) | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (referenciado en la ficha) |

La comparativa con otros modelos abliterated de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La supresión de rechazos es deliberada y funciona según lo previsto: el modelo aceptará peticiones que el base rechazaría, incluidas algunas que no debería. No hay filtrado de seguridad adicional.
- No debe exponerse detrás de un endpoint público sin moderación que sirva a terceros.
- Hereda las limitaciones factuales y los sesgos de Qwen3-1.7B; la abliteración elimina direcciones de rechazo, no añade capacidad ni criterio.
- Riesgo de alucinación propio de un modelo de 1.7B; no se han publicado evaluaciones de factualidad.
- Idiomas soportados limitados a inglés (`en`) según los metadatos del Hub.
- La longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable recae en el despliegue.
- La ablación introduce una divergencia KL de 0,0248 respecto al base, por lo que puede haber degradación menor en algunas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/helloman7/koder-2-Super-Small-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo relacionado (Qwen3-0.6B-heretic): https://huggingface.co/saidutta69/Qwen3-0.6B-heretic (referencia truncada en la ficha original)
