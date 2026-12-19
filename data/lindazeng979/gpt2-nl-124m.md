# lindazeng979/gpt2-nl-124m

## Resumen

`gpt2-nl-124m` es un checkpoint de GPT-2 Small (124M parámetros) entrenado en el marco del proyecto *bilingual-llms*, orientado a modelos bilingües inglés–neerlandés. Lo publica el usuario `lindazeng979` en Hugging Face y su propósito declarado es servir como modelo de lenguaje causal de pequeño tamaño para experimentación y evaluación comparativa en contextos bilingües.

La arquitectura corresponde a la familia GPT-2 de OpenAI: transformer decoder-only con 12 capas, 12 cabezas de atención y 768 dimensiones de embedding (124M parámetros totales). El repositorio no contiene un único modelo, sino una jerarquía de carpetas con el patrón `<condition>/seed_<n>/`, donde cada subcarpeta incluye pesos, tokenizador, `trainer_state.json`, resultados de evaluación y `run_info.json`. El tamaño total del repositorio (17,3 GB) sugiere múltiples ejecuciones o condiciones de entrenamiento empaquetadas conjuntamente.

Es relevante como ejemplo de artefacto de investigación reproducible para estudiar efectos de entrenamiento bilingüe en modelos pequeños, aunque no está orientado a uso en producción ni cuenta con documentación de licencia o benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | 124M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 estándar: 1024 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y neerlandés (según descripción del proyecto) |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; se carga con `transformers` desde subcarpetas |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 Small: transformer autoregresivo decoder-only con 12 bloques, 12 cabezas de atención y dimensión oculta de 768. Se carga mediante `AutoModelForCausalLM` y `AutoTokenizer` de la librería `transformers`, especificando la subcarpeta correspondiente a la condición y semilla (`<condition>/seed_<n>`).

La model card indica que forma parte del proyecto *bilingual-llms* y que se trata de modelos inglés–neerlandés. Sin embargo, no se detalla el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. Cada subcarpeta incluye `trainer_state.json` (registro de entrenamiento), resultados de evaluación guardados con la ejecución y `run_info.json` con el nombre y ubicación originales de la ejecución, lo que facilita la trazabilidad experimental.

## Capacidades

- Generación de texto autoregresiva en inglés y neerlandés (según el proyecto declarado).
- Modelado de lenguaje causal para tareas de continuación de texto y perplejidad.
- Evaluación comparativa entre condiciones y semillas de entrenamiento (gracias a la estructura de carpetas).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.
- Capacidades multilingües limitadas a los dos idiomas del proyecto (inglés y neerlandés).

## Casos de uso

- Investigación sobre bilingüismo en modelos pequeños: comparar el comportamiento de distintas condiciones y semillas almacenadas en el repositorio para estudiar cómo afecta el entrenamiento bilingüe al rendimiento en inglés y neerlandés.
- Reproducción de experimentos académicos: la presencia de `trainer_state.json` y `run_info.json` permite replicar curvas de entrenamiento y evaluaciones guardadas.
- Línea base (baseline) para modelos neerlandeses: usar GPT-2 Small bilingüe como referencia al evaluar modelos más grandes o ajustados en neerlandés.
- Generación de texto experimental en neerlandés: probar continuaciones y perplejidad en corpus neerlandeses con un modelo de 124M parámetros que cabe en cualquier GPU consumer.
- Enseñanza y demostraciones de fine-tuning: el tamaño reducido y la carga vía `transformers` lo hacen adecuado para talleres de ajuste fino con LoRA o cuantización.
- Estudio de sesgos lingüísticos: analizar cómo un modelo pequeño bilingüe distribuye probabilidad entre inglés y neerlandés en prompts ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos (124M × 4 bytes), más overhead de activaciones; en FP16/BF16 alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no se requiere hardware de datacenter; A100/H100 no son necesarias.
- Opciones de despliegue: `transformers` (método documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este repositorio.
- Latencia y throughput: no disponibles.
- Nota: el repositorio completo ocupa 17,3 GB por contener múltiples subcarpetas; conviene descargar solo la subcarpeta deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-nl-124m | 124M | no disponible | inglés, neerlandés | no disponible | Hugging Face (repo de usuario) |
| GPT-2 Small original (openai-community/gpt2) | 124M | 1024 | inglés | MIT (según el repositorio original) | Hugging Face |
| GroNLP/gpt2-small-dutch | ~124M | 1024 | neerlandés | no verificada en esta ficha | Hugging Face |

La comparación se basa en el tamaño y la naturaleza del modelo; no hay datos de rendimiento publicados para `gpt2-nl-124m` que permitan contrastar métricas.

## Limitaciones y advertencias

- No se especifica licencia: no se puede asumir uso comercial permitido sin consultar al autor.
- No hay benchmarks ni evaluación publicada; el rendimiento real es desconocido.
- Modelo de 124M parámetros: capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- Riesgo elevado de alucinación y de generación de texto incoherente, típico de GPT-2 Small.
- La documentación es mínima; no se detallan datos de entrenamiento, sesgos ni composición del corpus.
- La estructura de subcarpetas obliga a especificar `subfolder` al cargar; un uso incorrecto puede fallar.
- El repositorio de 17,3 GB puede consumir mucho espacio en disco si se descarga completo.
- No hay garantía de soporte mantenido ni de actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/lindazeng979/gpt2-nl-124m
- Repositorio GPT-2 original (referencia de arquitectura): https://huggingface.co/openai-community/gpt2
