# Negix/Foveated-HyperPixel-300M-MiniR1

## Resumen

Foveated-HyperPixel 300M Mini-R1 es un modelo de lenguaje de 329,57 millones de parámetros desarrollado por el usuario Negix, entrenado desde cero para generación de texto y razonamiento en japonés. Su rasgo más diferencial es una arquitectura propia y no convencional que abandona la tokenización al uso: codifica las secuencias de bytes UTF-8 como micro-glifos en 2D y las procesa con una Pixel-U-Net, combinando Mixture-of-Depths (MoD), un objetivo auxiliar JEPA y una memoria óptica "foveada". El modelo se ha afinado con SFT de cadena de pensamiento pura y GRPO al estilo DeepSeek-R1, con un formato de etiquetas think y respuesta.

El modelo parte de un preentrenamiento sobre 17,83 mil millones de tokens en japonés procedentes de FineWeb-2 (subconjunto `jpn_Jpan`), con un BPB de validación de 0,9822 y un entrenamiento de aproximadamente 4,5 horas en una sola GPU B200. El repositorio ocupa 0,7 GB y los pesos se distribuyen en safetensors en BF16 (unos 660 MB). La licencia es Apache-2.0, lo que permite uso comercial.

Es relevante ahora por su enfoque experimental: demuestra que es viable entrenar desde cero un modelo de razonamiento en japonés de escala pequeña con una arquitectura alternativa a los transformers token-based, y publica una evaluación comparativa en el mismo arnés frente a modelos japoneses establecidos como open-calm-medium, open-calm-1b y Qwen2.5-0.5B. No obstante, sus resultados en benchmarks estándar son modestos y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pixel-LLM propia: CNN de micro-glifos UTF-8 16k sin pérdida, Pixel-U-Net (g=4), Mixture-of-Depths, JEPA auxiliar y memoria óptica foveada |
| Parametros totales | 329.565.853 (329,30M) |
| Parametros activos | No es MoE; MoD con enrutamiento disperso Top-50% en preentrenamiento (no aplica como parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~660 MB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es completamente original y no se basa en un transformer estándar. El modelo codifica las secuencias de bytes UTF-8 como micro-glifos en 2D mediante una CNN de 16k sin pérdida de información, y después las procesa con una Pixel-U-Net con factor de compresión g=4 (4 tokens comprimidos en 1 parche). El tronco consta de un encoder de 2 capas con dimensión 640, un trunk de 10 capas con dimensión 1536 y 16 cabezas, y un decoder de 2 capas con dimensión 640. Sobre esta base se añaden tres mecanismos: Mixture-of-Depths (MoD) con enrutamiento disperso Top-50%, un objetivo auxiliar JEPA con `lambda_jepa=0.15` y una memoria óptica foveada que codifica parches gruesos del pasado y aplica zoom Top-K mediante atención cruzada de memoria.

El preentrenamiento usó 17,83B de tokens japoneses de FineWeb-2 (`jpn_Jpan`), con un BPB de validación de 0,9822 y unas 4,5 horas en una B200. El post-entrenamiento consistió en SFT de cadena de pensamiento pura seguido de GRPO al estilo DeepSeek-R1, con el formato de etiquetas think y respuesta. Una particularidad de implementación: en inferencia, `config.force_full_trunk=True` (tronco completo con compuerta densa) es el valor por defecto para maximizar la precisión en prompts cortos; para activar el salto disperso real de parches hay que poner `force_full_trunk=False`. La memoria óptica foveada solo se invoca pasando `past_tiles=(B, N_tiles, T_len)`. El autor reporta una aceleración de 2,27x y una reducción del 55% de VRAM con el enrutamiento MoD disperso en un benchmark de 100M en H100.

## Capacidades

- Generación de texto en japonés con modo de razonamiento explícito (cadena de pensamiento con etiquetas think y respuesta).
- Razonamiento de múltiples pasos mediante el entrenamiento GRPO al estilo R1.
- Codificación y decodificación a nivel de bytes UTF-8 mediante micro-glifos, sin tokenizador BPE convencional.
- Memoria óptica foveada para contexto de parches pasados (invocable manualmente con `past_tiles`).
- Enrutamiento disperso MoD opcional para reducir cómputo y VRAM en inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al japonés; no se documentan otros idiomas.
- Capacidades de visión, audio o multimodalidad: no disponibles (pese a la terminología "pixel", el modelo es solo de texto).

## Casos de uso

- Investigación en arquitecturas alternativas: sirve como banco de pruebas reproducible para estudiar tokenización por micro-glifos, MoD y memoria foveada frente a transformers convencionales, dado su tamaño reducido y su entrenamiento documentado en una sola GPU.
- Razonamiento en japonés de bajo coste: adecuado para prototipos de respuesta a preguntas de opción múltiple y tareas de sentido común en japonés, donde alcanza un 38,7% en JCommonsenseQA con solo 329M de parámetros.
- Experimentación con decodificación y memoria: permite probar el efecto de `force_full_trunk` y de `past_tiles` en la precisión y el coste computacional, útil para estudiar el compromiso entre dispersión y calidad.
- Fine-tuning académico: al ser Apache-2.0 y caber en una GPU de consumo en BF16, es viable para experimentos de SFT o GRPO sobre dominios japoneses específicos.
- Docencia y divulgación: ilustra de forma práctica cómo se entrena un modelo de razonamiento desde cero con SFT de CoT y GRPO, con métricas BPB y benchmarks publicados.
- Evaluación comparativa de modelos pequeños en japonés: su tabla de benchmarks en el mismo arnés permite situarlo frente a open-calm y Qwen2.5-0.5B en tareas de opción múltiple y comprensión lectora.

## Benchmarks y rendimiento

Evaluación en el mismo arnés (prompts idénticos y log-verosimilitud normalizada por bytes UTF-8), según la model card:

| Modelo | Params | JCommonsenseQA (5 opciones) | JMMLU (4 opciones) | JSQuAD F1 | Wiki BPB ↓ |
|---|---|---|---|---|---|
| Foveated-HyperPixel 300M (Base 17.8B) | 329M | 37,7% | 29,6% | 16,7 | 1,1675 |
| Foveated-HyperPixel 300M (Mini-R1 SFT) | 329M | 38,7% | 25,4% | 15,8 | 1,2664 |
| Foveated-HyperPixel 300M (Mini-R1 GRPO) | 329M | 38,3% | 25,0% | 15,5 | 1,2635 |
| cyberagent/open-calm-medium | 409M | 45,0% | 27,5% | 31,3 | 0,9742 |
| Qwen/Qwen2.5-0.5B | 494M | 32,3% | 28,3% | 36,2 | 1,1372 |
| cyberagent/open-calm-1b | 1.422M | 42,7% | 31,2% | 27,9 | 0,9678 |

Línea base aleatoria: JCommonsenseQA = 20,0%, JMMLU = 25,0%. Menor Wiki BPB es mejor. El autor reporta además una aceleración de 2,27x y un -55% de VRAM con MoD disperso en un benchmark de 100M en H100.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan unos 660 MB; con activaciones y caché, la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más. No se documentan requisitos exactos.
- GPU recomendadas: cualquier GPU con soporte BF16; el autor entrenó en una B200. Para inferencia son suficientes RTX 3060/4060 (8-12 GB), RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, en BF16 en GPUs con 8 GB o más; en FP32 requeriría aproximadamente el doble.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (único método documentado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura `custom_code` probablemente no sea compatible con ellos sin portabilidad adicional.
- Latencia y throughput: no disponibles de forma directa; el autor menciona una aceleración de 2,27x con MoD disperso en un benchmark de 100M en H100, pero no cifras absolutas para este modelo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | JCommonsenseQA | JMMLU | JSQuAD F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Foveated-HyperPixel 300M Mini-R1 | 329M | No disponible | 38,7% (SFT) | 25,4% (SFT) | 15,8 | Apache-2.0 | Hugging Face |
| cyberagent/open-calm-medium | 409M | No disponible | 45,0% | 27,5% | 31,3 | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | No disponible | 32,3% | 28,3% | 36,2 | Apache-2.0 | Hugging Face |
| cyberagent/open-calm-1b | 1.422M | No disponible | 42,7% | 31,2% | 27,9 | Apache-2.0 | Hugging Face |

Frente a open-calm-medium (409M), el modelo de Negix queda por debajo en JCommonsenseQA, JMMLU, JSQuAD y Wiki BPB. Frente a Qwen2.5-0.5B, mejora en JCommonsenseQA pero empeora en JMMLU, JSQuAD y Wiki BPB. Frente a open-calm-1b, queda por debajo en todas las métricas pese a tener menos de la cuarta parte de parámetros, lo que es esperable por escala.

## Limitaciones y advertencias

- Rendimiento modesto: en JMMLU el modelo SFT (25,4%) está en el nivel de la línea base aleatoria (25,0%), y en JSQuAD F1 (15,8) queda muy por debajo de open-calm-medium (31,3) y Qwen2.5-0.5B (36,2).
- El post-entrenamiento degrada algunas métricas: el Wiki BPB empeora de 1,1675 (base) a 1,2664 (SFT) y 1,2635 (GRPO), y JMMLU cae de 29,6% a 25,4% tras SFT.
- Solo japonés: no se documenta soporte multilingüe, por lo que no es adecuado para otros idiomas.
- Longitud de contexto no documentada: limita su uso en tareas de contexto largo sin verificación previa.
- Riesgo de alucinación: como todo modelo de razonamiento pequeño, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente en tareas de conocimiento factual.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de desplegar en producción.
- Compatibilidad limitada: al usar `custom_code`, no hay soporte documentado para motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue a escala.
- Comportamiento de inferencia sensible a la configuración: el resultado depende de `force_full_trunk` y de si se pasa `past_tiles`; la memoria foveada no se activa por defecto.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-2 en japonés, puede heredar sesgos del corpus web.
- Licencia Apache-2.0: permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Negix/Foveated-HyperPixel-300M-MiniR1
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de SFT: https://huggingface.co/datasets/llm-jp/ft-llm-2027-sft-sample
- Modelo comparable open-calm-medium: https://huggingface.co/cyberagent/open-calm-medium
- Modelo comparable open-calm-1b: https://huggingface.co/cyberagent/open-calm-1b
- Modelo comparable Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
