# Misraj/kuwain-1.5B

## Resumen

Kuwain 1.5B es un modelo de lenguaje compacto bilingüe árabe-inglés desarrollado por Misraj AI. Se construye sobre TinyLlama 1.1B, un modelo originalmente centrado en inglés, mediante una técnica de "inyección de idioma": se amplía el vocabulario con 26.000 tokens árabes y se insertan 8 capas decodificadoras inicializadas como identidad, sin reentrenar el modelo desde cero. El resultado es un modelo de aproximadamente 1,56B de parámetros con licencia Apache 2.0.

La relevancia del modelo radica en su enfoque de eficiencia computacional para lenguas de bajos recursos: en lugar de entrenar un modelo árabe desde cero, reutiliza los pesos de TinyLlama y entrena de forma selectiva únicamente las capas inyectadas y la capa final. Con 2048 tokens de contexto y pesos en bfloat16, está orientado a entornos con recursos limitados que necesitan generación de texto en árabe e inglés. Es un modelo base, no ajustado por instrucciones, sin plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | ~1,56B (1.558.898.688 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible en la model card (los pesos se publican en bfloat16; al ser safetensors es convertible a GGUF/otros formatos) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

Detalles adicionales de arquitectura: 30 capas decodificadoras (22 de TinyLlama + 8 inyectadas), tamaño oculto 2048, tamaño intermedio 5632, 32 cabezas de atención y 4 cabezas KV (GQA), vocabulario de 58.000 tokens (32.000 originales + 26.000 árabes). Tamaño del repositorio: 3,1 GB.

## Arquitectura y entrenamiento

El modelo parte de TinyLlama 1.1B y aplica una inyección de idioma en tres pasos: primero amplía el tokenizador con un vocabulario SentencePiece árabe de 26K tokens; después inserta 8 capas decodificadoras inicializadas como identidad (proyecciones de salida de atención y feed-forward a cero) en posiciones no consecutivas; por último, entrena de forma selectiva manteniendo congeladas las capas originales, salvo la última, que según el paper debe ser entrenable para garantizar estabilidad. La atención usa 32 cabezas de consulta y 4 cabezas KV.

El entrenamiento utilizó 110.000 millones de tokens (90.000 millones en árabe y 20.000 millones en inglés) procedentes de CulturaX, C4 y ArabicText 2022, además de árabe dialectal de repositorios de Hugging Face. Se realizaron 3 épocas sobre 8 GPU A100 con un tamaño de lote efectivo de 1 millón de tokens. No consta el uso de RLHF ni DPO: es un modelo base preentrenado.

## Capacidades

- Generación de texto en árabe e inglés (continuación de texto, no instrucciones).
- Modelado de lenguaje y razonamiento básico acotado por el tamaño y el contexto de 2048 tokens.
- Modelado de árabe estándar moderno, con soporte adicional de árabe dialectal vía datos de entrenamiento.
- Capacidad bilingüe árabe-inglés en el mismo vocabulario ampliado.
- No dispone de tool calling, function calling ni modo de razonamiento extenso.
- No dispone de capacidades de visión, audio ni agentes multi-paso.
- Al ser modelo base sin plantilla de chat, no incluye soporte nativo de conversación ni etiquetas think.

## Casos de uso

- Autocompletado y generación de texto en árabe: el modelo puede continuar frases y párrafos en árabe estándar moderno, útil para redacción asistida, resúmenes o generación de titulares en medios árabes.
- Aumento de datos para entrenamiento de modelos árabes: al ser un modelo base bilingüe, puede generar texto sintético en árabe para ampliar corpus de entrenamiento o tareas de clasificación.
- Punto de partida para fine-tuning especializado: su licencia Apache 2.0 y tamaño de 1,56B permiten ajustarlo en un único acelerador para tareas concretas (clasificación, extracción de información, resumen) con presupuestos ajustados.
- Despliegue en entornos con recursos limitados: con 2048 tokens de contexto y pesos bfloat16 (~3,1 GB), cabe en GPU de consumo y puede servirse con vLLM o llama.cpp para prototipos o sistemas on-premise.
- Análisis de texto bilingüe para mercados árabes: clasificación de sentimiento, detección de temas o extracción de entidades en contenidos que mezclan árabe e inglés.
- Investigación sobre inyección de idioma: sirve como referencia reproducible para estudiar cómo adaptar modelos anglófonos a lenguas de bajos recursos sin reentrenar por completo.
- Generación bilingüe para contenido educativo: creación de ejercicios, definiciones o explicaciones sencillas en árabe e inglés, con supervisión humana dado que es un modelo base.

## Benchmarks y rendimiento

Resultados publicados en el paper (comparación con TinyLlama):

| Benchmark | TinyLlama (árabe) | Kuwain (árabe) |
|---|---|---|
| HellaSwag | 29,90 | 37,14 |
| OBQA | 28,12 | 29,20 |
| ARC-c | 23,00 | 28,15 |
| ARC-e | 26,76 | 40,10 |
| BoolQ | 50,88 | 62,04 |
| PIQA | 51,68 | 56,42 |
| COPA | 48,31 | 58,38 |
| Media | 36,95 | 44,49 |

| Benchmark | TinyLlama (inglés) | Kuwain (inglés) |
|---|---|---|
| HellaSwag | 59,20 | 57,79 |
| OBQA | 36,00 | 35,60 |
| ARC-c | 30,10 | 30,29 |
| ARC-e | 55,25 | 56,31 |
| BoolQ | 57,83 | 60,43 |
| PIQA | 73,29 | 72,63 |
| WinoGrande | 59,12 | 59,99 |
| Media | 52,99 | 53,28 |

No se han publicado en la información disponible resultados de HumanEval, GSM8K, MMLU ni benchmarks específicos de código o matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB en bfloat16; entre 1,5 y 2 GB si se cuantiza a 8 bits o 4 bits (no se publican cuantizaciones oficiales, pero los pesos safetensors son convertibles).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; A100, H100 o RTX 4090 lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 o inferiores con 4-6 GB de VRAM.
- Opciones de despliegue: vLLM (`vllm serve Misraj/kuwain-1.5B --max-model-len 2048`), transformers con accelerate; llama.cpp u Ollama viables previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento árabe (media) |
|---|---|---|---|---|---|
| Kuwain 1.5B | ~1,56B | 2048 | ar, en | Apache 2.0 | 44,49 |
| TinyLlama 1.1B | ~1,1B | 2048 | en (principal) | Apache 2.0 | 36,95 |
| Modelos árabes de tamaño similar | no disponible | no disponible | ar | no disponible | no disponible |

El único comparable directo con datos en la información disponible es TinyLlama 1.1B, del que Kuwain mejora en árabe una media de 44,49 frente a 36,95 (7,54 puntos) manteniendo un rendimiento en inglés casi idéntico (53,28 frente a 52,99).

## Limitaciones y advertencias

- No está ajustado por instrucciones ni alineado en seguridad; requiere filtrado y evaluación propios antes de uso en producción.
- Como modelo pequeño, puede afirmar información falsa con fluidez y presenta dificultades en razonamiento multi-paso.
- La calidad en dialectos árabes puede ser inferior a la del árabe estándar moderno.
- Ventana de contexto limitada a 2048 tokens, lo que restringe conversaciones largas y documentos extensos.
- Es un modelo base sin plantilla de chat: no debe usarse directamente como asistente conversacional sin un ajuste previo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda posibles sesgos de TinyLlama y de los corpus CulturaX, C4 y ArabicText 2022.
- Licencia Apache 2.0: permite uso comercial, aunque las condiciones de los corpus de entrenamiento no se detallan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Misraj/kuwain-1.5B
- Paper (ACL Anthology): https://aclanthology.org/2026.latell-1.39/
- arXiv: https://arxiv.org/abs/2504.15120
- TinyLlama (arXiv): https://arxiv.org/abs/2401.02385
- Script de limpieza de árabe: https://github.com/misraj-ai/Kuwain-Arabic-cleaner
