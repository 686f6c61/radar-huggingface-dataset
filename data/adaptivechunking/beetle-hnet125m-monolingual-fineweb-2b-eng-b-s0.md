# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-eng-b-s0 es un modelo de lenguaje de 125 millones de parámetros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un experimento de investigación centrado en la tokenización a nivel de byte y en técnicas de chunking dinámico, no en un modelo conversacional orientado a producción. El modelo emplea una arquitectura H-Net (un transformer jerárquico con mecanismos de segmentación aprendida) y se ha entrenado con un objetivo de paridad sobre un corpus multilingüe de FineWeb.

El interés del modelo reside en su enfoque metodológico: procesa secuencias de bytes sin tokenizador BPE tradicional, con una ventana de 2048 bytes por paso y una programación de entrenamiento en fases. El checkpoint publicado corresponde a un brazo concreto (schedule B, semilla 0) de un barrido experimental, con 17.566 pasos de entrenamiento sobre un lote efectivo de 32 secuencias.

Con solo 125 millones de parámetros y cero descargas en el momento de la consulta, es un artefacto de investigación reproducible más que una herramienta lista para despliegue. Resulta relevante para quienes estudian tokenización byte-level, segmentación adaptativa y arquitecturas jerárquicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (transformer jerárquico con chunking dinámico) |
| Parámetros totales | 124.979.328 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2048 bytes por paso) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | entrenado con datos de en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; evaluación monolingüe en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados deduplicados vía `tied_weights` en config.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en el repositorio beetle-hnet, con `architecture=hnet` y `objective=parity`. Se trata de un transformer jerárquico que opera sobre bytes y aplica un mecanismo de chunking dinámico (`dechunk=ema`), es decir, una segmentación de la secuencia aprendida con decodificación basada en media móvil exponencial. Los pesos atados se almacenan una sola vez en `model.safetensors` y se mapean mediante la clave `tied_weights` del `config.json`.

El entrenamiento se realizó con 17.566 pasos, lote de 32 secuencias y 2048 bytes por secuencia, con una programación de fases denominada `schedule=B` y semilla 0. El corpus es FineWeb monolingüe en inglés, aunque la configuración declara idiomas adicionales (alemán, vietnamita, turco, finés, ruso, griego, hindi, tamil, tailandés, chino y birmano) en el barrido experimental. El repositorio conserva ramas `step-N` con checkpoints intermedios en una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, …, 2^k), cada una con estado completo del entrenador en `training_state/checkpoint.pt`, lo que permite reanudar el entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Modelado de lenguaje a nivel de byte: predice el siguiente byte sin tokenizador externo.
- Segmentación dinámica de secuencias mediante chunking aprendido (EMA dechunking).
- Entrenamiento y evaluación multilingüe declarada en 12 idiomas, aunque el brazo publicado es monolingüe inglés.
- Reanudación exacta del entrenamiento desde cualquier checkpoint `step-N` con estado del optimizador y del scheduler.
- Sondas de frontera FLORES+ incluidas en la rama `main` (`probe/`) para evaluar la calidad de la segmentación.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Investigación en tokenización byte-level: sirve como línea base reproducible para comparar H-Net frente a BPE o SentencePiece en tareas de modelado de lenguaje con presupuestos de cómputo pequeños.
- Estudio de chunking dinámico: el checkpoint y las sondas FLORES+ permiten analizar cómo la segmentación aprendida afecta a las fronteras de palabra y morfema en distintos idiomas.
- Reproducción de experimentos: las ramas `step-N` con `training_state/checkpoint.pt` permiten reanudar el entrenamiento exactamente y verificar resultados del barrido `schedule=B`.
- Evaluación de arquitecturas jerárquicas: útil para comparar H-Net con transformers planos de tamaño similar en perplejidad y eficiencia por byte.
- Análisis multilingüe de bajo recurso: el barrido declara idiomas como tamil, birmano o tailandés, útiles para estudiar transferencia entre escrituras diversas sin tokenizador.
- Prototipado de pipelines de datos: el formato de checkpoints y la configuración de entrenamiento sirven de plantilla para experimentos con corpus FineWeb a pequeña escala.
- Docencia y divulgación: modelo pequeño (125 M) que cabe en hardware modesto y permite ilustrar técnicas de segmentación y entrenamiento por fases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona sondas de frontera FLORES+ en `probe/`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo de pesos (125 M × 4 bytes), más activaciones y overhead del runtime.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB de pesos; en int8, unos 0,13 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para entrenamiento o fine-tuning: A100 o H100 para reproducir el barrido completo; una RTX 4090 es suficiente para fine-tuning del checkpoint publicado.
- Opciones de despliegue: PyTorch nativo (librería declarada), con posibilidad de exportación a GGUF o vLLM no documentada; llama.cpp y Ollama no ofrecen soporte oficial para H-Net.
- Latencia y throughput: no disponibles; dependen de la implementación de chunking dinámico, que no está optimizada para serving.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m (este modelo) | 125 M | 2048 bytes por paso | H-Net byte-level con chunking dinámico | apache-2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124 M | 1024 tokens | Transformer decoder BPE | MIT | Ampliamente disponible |
| Pythia-160m | 160 M | 2048 tokens | Transformer decoder BPE | apache-2.0 | Hugging Face, muy usado |
| CANINE-s | 132 M | 2048 caracteres | Transformer byte-level | apache-2.0 | Hugging Face |

La comparación directa es difícil porque beetle-hnet125m es un artefacto de investigación sin benchmarks publicados; GPT-2 small y Pythia-160m cuentan con evaluaciones extensas y soporte en herramientas de serving, mientras que CANINE-s es el referente byte-level más cercano en tamaño.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia de calidad en tareas downstream.
- Entrenado con solo 17.566 pasos y lote de 32 × 2048 bytes, un presupuesto de cómputo muy reducido; la calidad esperada es baja.
- El brazo publicado es monolingüe inglés pese a declarar 12 idiomas en el barrido; el rendimiento en otros idiomas no está verificado.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño y el presupuesto de entrenamiento.
- Sin soporte documentado en vLLM, llama.cpp, Ollama o TGI; el despliegue requiere código propio del repositorio beetle-hnet.
- La tokenización byte-level implica secuencias más largas que BPE para el mismo texto, con mayor coste de cómputo por token generado.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de garantías y de evaluación hace desaconsejable su uso en producción.
- El repositorio ocupa 23 GB por los múltiples checkpoints y estados del entrenador; conviene descargar solo la rama necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (corpus de entrenamiento): no disponible en la información proporcionada
- FLORES+ (sondas de frontera): no disponible en la información proporcionada
