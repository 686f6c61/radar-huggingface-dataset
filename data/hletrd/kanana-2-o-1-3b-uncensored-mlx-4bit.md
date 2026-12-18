# hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit

## Resumen

`hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit` es una cuantización en 4 bits (formato MLX, `group_size=64`) del modelo `hletrd/kanana-2-o-1.3b-Uncensored`, una variante "uncensored" de la familia Kanana 2 de 1.3B parámetros. La publica el usuario hletrd y está pensada para ejecutarse en Apple Silicon mediante `mlx-lm` (versión 0.31.3 o superior). El repo ocupa 1.0 GB y el artefacto cuantizado pesa 0.98 GB, con `embed_tokens` y `lm_head` mantenidos en 8 bits.

El modelo es solo texto: los encoders de visión y audio del modelo base han sido omitidos en esta conversión. Su relevancia práctica radica en que reduce el tamaño de un modelo de 1.3B a menos de 1 GB manteniendo una fidelidad razonable frente a BF16 (KL medio de 0.0448 y 6/7 respuestas correctas en la evaluación del autor), lo que permite inferencia local en equipos con memoria limitada.

La ficha técnica del modelo base no se ha publicado en la información disponible, por lo que varios parámetros de arquitectura y entrenamiento se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `step3p5`; detalles no disponibles) |
| Parametros totales | 1.3B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`group_size=64`), con `embed_tokens` y `lm_head` en 8-bit; el autor publica también variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | MLX safetensors (librería `mlx`, `mlx-lm >= 0.31.3`) |

## Arquitectura y entrenamiento

La model card solo indica que se trata de una cuantización 4-bit en MLX de un modelo de 1.3B parámetros con etiqueta `step3p5`, y que se han omitido los encoders de visión y audio del modelo base. No se proporcionan detalles sobre el número de capas, dimensiones de atención, tipo de atención (estándar, lineal, etc.) ni sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). La variante "Uncensored" sugiere un ajuste fino posterior para eliminar rechazos, pero no se documenta el método.

La innovación destacable de este repo es la cuantización: 4 bits con `group_size=64` y cabeceras en 8 bits, con métricas de fidelidad publicadas frente a BF16 en tres conjuntos (WikiText-2, Chat y un conjunto bilingüe held-out).

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas generales (la model card muestra un ejemplo en coreano).
- Modo "uncensored": el ajuste del modelo base elimina parte de los rechazos habituales, aunque no se documenta el alcance exacto.
- No incluye visión ni audio (encoders omitidos en esta conversión).
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a ko y en.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en menos de 1 GB y se ejecuta con `mlx-lm`, ideal para prototipos y pruebas en portátiles con memoria unificada limitada.
- Asistentes conversacionales en coreano: el modelo está entrenado para ko y en, por lo que puede usarse en chatbots de soporte o atención al cliente en coreano con despliegue local.
- Generación de texto en aplicaciones de escritorio: al ser un modelo de 1.3B cuantizado, puede integrarse en apps nativas de macOS sin depender de la nube.
- Experimentación con modelos "uncensored": útil para investigadores que estudian el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Evaluación de cuantizaciones: el repo publica métricas KL y top-1 frente a BF16, por lo que sirve como referencia para comparar técnicas de cuantización MLX.
- Educación y demos: el tamaño reducido permite ejecutar el modelo en talleres o entornos de aprendizaje sin GPU dedicada.
- Procesamiento de texto bilingüe ko/en en pipelines ligeros: traducción aproximada, resumen o clasificación de documentos cortos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a MLX BF16 (6/7 respuestas correctas) sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingüe held-out (39x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| MLX 4-bit (este) | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el artefacto pesa 0.98 GB; con overhead de `mlx-lm` y KV cache, se estima un uso de entre 1.2 y 2 GB de memoria unificada, dependiendo de la longitud de contexto (no se indica la ventana de contexto).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada; no está pensado para GPUs NVIDIA porque usa el backend MLX.
- Cabe en equipos consumer: sí, en cualquier Mac con Apple Silicon y 8 GB o más.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `python -m mlx_lm generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored MLX 4-bit | 1.3B | no disponible | MLX 4-bit | Kanana Open License | Hugging Face (hletrd) |
| kanana-2-o-1.3b-Uncensored MLX 8-bit | 1.3B | no disponible | MLX 8-bit (1.55 GB) | Kanana Open License | Hugging Face (hletrd) |
| kanana-2-o-1.3b-Uncensored MLX 3-bit | 1.3B | no disponible | MLX 3-bit (0.84 GB) | Kanana Open License | Hugging Face (hletrd) |
| hletrd/kanana-2-o-1.3b-Uncensored (base) | 1.3B | no disponible | safetensors | Kanana Open License | Hugging Face (hletrd) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: los encoders de visión y audio del modelo base se han omitido, por lo que no admite entradas multimodales.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- La cuantización 4-bit introduce pérdida de fidelidad: KL medio de 0.0448 y top-1 de ~88-90% frente a BF16, notablemente peor que 6-bit y 8-bit.
- El ajuste "uncensored" puede producir contenido inapropiado o no alineado con políticas de uso; requiere filtros externos en producción.
- Licencia Kanana Open License: es necesario revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar.
- Riesgo de alucinación propio de un modelo de 1.3B; no apto para tareas que requieran alta precisión factual sin verificación.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo.
- Dependencia de `mlx-lm >= 0.31.3` y de hardware Apple Silicon; no es portable a otros backends sin reconversión.
- El recuento de parámetros (1.3B) proviene del identificador y no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Benchmarks: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/LICENSE
