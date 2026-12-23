# belarsen/gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a

## Resumen

`gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a` es un ajuste fino completo (full fine-tuning) del modelo base `Qwen/Qwen3-1.7B-Base`, publicado por el usuario `belarsen` en Hugging Face. El entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas matemáticos de primaria expresados en lenguaje natural) con una tasa de aprendizaje de 3e-5, y el checkpoint publicado corresponde a la época 2, seleccionada por alcanzar la mayor precisión en el conjunto de desarrollo (78,00 %).

El modelo conserva la arquitectura transformer densa del Qwen3-1.7B-Base, con 1.720.574.976 parámetros de pesos completos según los metadatos del Hub. Su relevancia es acotada: se trata de un experimento de ajuste fino orientado a razonamiento aritmético, sin model card extendida, sin licencia declarada y sin datos publicados de idiomas o cuantizaciones. Resulta útil como referencia reproducible de un pipeline de fine-tuning sobre GSM8K y como punto de partida para evaluar el efecto del ajuste en modelos pequeños de la familia Qwen3.

El repositorio ocupa 31,0 GB e incluye una rama `checkpoints` con las exportaciones reanudables de cada época. El modelo se carga con `AutoModelForCausalLM` y requiere el tokenizador de `Qwen/Qwen3-1.7B-Base` en el commit `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer denso de la familia Qwen3 con 1.720.574.976 parámetros. No se ha publicado información sobre la composición del dataset de preentrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

El ajuste fino se ha realizado de forma completa (todos los parámetros) sobre GSM8K con una tasa de aprendizaje de 3e-5. La model card reporta la evolución por épocas:

| Epoca | Paso | Precision dev | Perdida dev |
|---|---|---|---|
| 1 | 436 | 76,20 % | 0,35294 |
| 2 | 872 | 78,00 % | 0,36181 |
| 3 | 1308 | 77,00 % | 0,39122 |

La época 2 se seleccionó por mayor precisión en desarrollo, desempatando por menor pérdida y época más temprana. La receta completa está en el archivo `training.json` del repositorio. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM`.
- Razonamiento aritmético y resolución de problemas matemáticos de estilo GSM8K, con una precisión de desarrollo del 78,00 % en la época seleccionada.
- Capacidad de ajuste adicional: al ser un fine-tuning completo sobre el modelo base, conserva las capacidades generales del Qwen3-1.7B-Base, aunque no se han evaluado ni documentado en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Evaluación reproducible de fine-tuning sobre GSM8K: el repositorio incluye la receta (`training.json`) y las exportaciones por época en la rama `checkpoints`, lo que permite reproducir el experimento y comparar curvas de precisión y pérdida entre épocas.
- Investigación sobre sobreajuste en modelos pequeños: la caída de precisión entre la época 2 (78,00 %) y la época 3 (77,00 %) junto con el aumento de pérdida (0,36181 frente a 0,39122) sirve como caso de estudio de sobreajuste en ajuste fino completo.
- Punto de partida para ajustes posteriores: al conservar los pesos completos del Qwen3-1.7B-Base, puede utilizarse como base para experimentos adicionales de fine-tuning o destilación en tareas matemáticas.
- Generación de soluciones paso a paso para problemas aritméticos de primaria: el ajuste sobre GSM8K está orientado a este tipo de enunciados, aunque no se han publicado evaluaciones fuera del conjunto de desarrollo.
- Comparación de estrategias de entrenamiento: permite contrastar el ajuste completo con tasa 3e-5 frente a otras configuraciones (LoRA, tasas menores) sobre el mismo modelo base.
- Integración en pipelines de evaluación con `transformers` y text-generation-inference: el modelo es compatible con endpoints y la librería estándar, lo que facilita su despliegue en pruebas controladas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de desarrollo durante el entrenamiento:

| Metrica | Epoca 1 | Epoca 2 (seleccionada) | Epoca 3 |
|---|---|---|---|
| Precision dev | 76,20 % | 78,00 % | 77,00 % |
| Perdida dev | 0,35294 | 0,36181 | 0,39122 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K test, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 1,72 mil millones de parámetros en precisión completa (fp32) requiere aproximadamente 6,9 GB solo para pesos; en fp16/bf16, unos 3,4 GB; en cuantización de 8 bits, unos 1,7 GB; y en 4 bits, alrededor de 0,9 GB. Estas cifras son estimaciones genéricas y no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, el modelo podría caber en GPU de consumo con al menos 8 GB de VRAM en fp16, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (confirmado por la model card), text-generation-inference y endpoints compatibles (según los tags del Hub). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI más allá de los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `belarsen/gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a` | 1,72 B | No disponible | 78,00 % en dev GSM8K (epoca 2) | No disponible | Hugging Face |
| `Qwen/Qwen3-1.7B-Base` (modelo base) | 1,72 B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-1.7B` (version instruct) | 1,72 B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros de contexto, benchmarks ni licencias de los modelos alternativos. La comparativa se limita al tamaño y a la disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no evaluado; el ajuste sobre GSM8K puede incrementar la tendencia a producir cadenas de razonamiento plausibles pero incorrectas fuera del dominio matemático.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles. El ajuste se realizó sobre GSM8K, un dataset en inglés, por lo que el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido. Debe consultarse la licencia del modelo base `Qwen/Qwen3-1.7B-Base` antes de cualquier uso en producción.
- Caveats para producción: el modelo no tiene model card extendida, no se han publicado evaluaciones en conjuntos de test independientes y la selección de época se basó únicamente en el conjunto de desarrollo. El repositorio ocupa 31,0 GB debido a la rama `checkpoints`, lo que puede complicar su descarga y almacenamiento.
- Uso responsable: al ser un fine-tuning completo sobre un modelo base, hereda cualquier sesgo o limitación del Qwen3-1.7B-Base, no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/belarsen/gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Tokenizador (commit `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`): https://huggingface.co/Qwen/Qwen3-1.7B-Base/tree/ea980cb0a6c2ae4b936e82123acc929f1cec04c1
- Rama de checkpoints: https://huggingface.co/belarsen/gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a/tree/checkpoints
- Receta de entrenamiento (`training.json`): https://huggingface.co/belarsen/gsm8k-qwen3-1p7b-base-full-lr3e-5-3d34d63f321a/blob/main/training.json
