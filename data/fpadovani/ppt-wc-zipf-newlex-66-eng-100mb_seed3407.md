# fpadovani/ppt-wc-zipf-newlex-66-eng-100mb_seed3407

## Resumen

`ppt-wc-zipf-newlex-66-eng-100mb_seed3407` es un modelo de lenguaje de tipo GPT-2 desarrollado por fpadovani (Universidad de Groningen, grupo de investigación de Cotterell, según la URL de Weights & Biases) como parte de un experimento de ajuste fino supervisado (SFT) con TRL sobre el modelo base `goldfish-models/eng_latn_100mb`. El nombre del modelo sugiere un experimento sobre distribución Zipf y vocabulario ("newlex") en inglés con un corpus de 100 MB, aunque la model card no documenta explícitamente el propósito científico.

Se trata de un modelo pequeño, de 86.508.288 parámetros (aproximadamente 86,5 millones), lo que lo sitúa en la gama de los GPT-2 small. Su relevancia es fundamentalmente académica: sirve como artefacto reproducible de un estudio sobre tokenización, distribución léxica o ajuste de instrucciones en modelos de escala reducida, más que como modelo de producción.

El modelo tiene un uso muy limitado fuera de su contexto de investigación: no se documentan idiomas soportados, licencia ni resultados de benchmarks, y su número de descargas es de 9. Cualquier evaluación práctica debe partir de la premisa de que se desconoce su calidad real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parámetros totales | 86.508.288 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | no disponible (el nombre indica inglés, `eng`, pero no se declara oficialmente) |
| Licencia | no disponible (la model card indica `licence: license`, sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `goldfish-models/eng_latn_100mb`, un transformer decoder-only de la familia GPT-2 con 86,5 millones de parámetros. El modelo ha sido ajustado con SFT (supervised fine-tuning) mediante TRL 0.23.0, sobre Transformers 4.56.2, PyTorch 2.11.0 y Datasets 4.8.4. No se documenta el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo etapas posteriores de RLHF o DPO.

El nombre del experimento (`ppt-wc-zipf-newlex-66-eng-100mb_seed3407`) apunta a un estudio sobre la distribución de Zipf en el vocabulario y a la introducción de léxico nuevo, con una semilla fija (3407) para reproducibilidad. La model card no ofrece detalles sobre la innovación técnica ni sobre el dataset; el registro de entrenamiento está disponible en Weights & Biases.

## Capacidades

- Generación de texto autoregresiva en el formato de chat simple que muestra la model card (lista de mensajes con rol `user`).
- Ajuste a instrucciones básico derivado del SFT, aunque sin evaluación publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el identificador sugiere entrenamiento en inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos académicos: el modelo sirve para replicar el estudio de distribución léxica y ajuste SFT con la semilla 3407, comparando con otras semillas del mismo autor.
- Análisis de tokenización y vocabulario: permite estudiar cómo un vocabulario de 100 MB en inglés afecta a la generación, útil en investigación sobre eficiencia de tokenizadores.
- Baseline en experimentos de ajuste fino: al ser un GPT-2 pequeño con SFT, sirve como referencia de bajo coste frente a modelos mayores en estudios controlados.
- Pruebas de pipelines de inferencia: su tamaño reducido permite validar integraciones con `transformers` pipeline y text-generation-inference en entornos de desarrollo.
- Docencia y formación: adecuado para demostrar el flujo completo de SFT con TRL en un modelo que cabe en cualquier GPU consumer.
- Generación de texto de bajo coste en prototipos: para tareas no críticas donde la calidad no es el requisito principal y se prioriza la velocidad de iteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 350 MB de pesos (86,5 M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 175 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas: ninguna en particular; el modelo es demasiado pequeño para necesitar A100 o H100.
- Opciones de despliegue: `transformers` pipeline (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles; por tamaño, se espera un throughput muy alto y latencia de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fpadovani/ppt-wc-zipf-newlex-66-eng-100mb_seed3407` | 86,5 M | no disponible | no disponible | Hugging Face, 9 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| `goldfish-models/eng_latn_100mb` (base) | ~86 M (misma familia) | no disponible | no disponible | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y DistilGPT-2 es la más directa por escala. No hay datos de rendimiento del modelo evaluado que permitan comparar calidad; la diferencia principal es que los modelos de OpenAI y Hugging Face tienen licencia y documentación claras, mientras que este artefacto carece de ambas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; la model card solo indica `licence: license`.
- Idiomas no declarados oficialmente; el identificador sugiere inglés, pero no hay confirmación.
- Sin benchmarks ni evaluación de calidad: se desconoce el grado de alucinación, sesgo y coherencia.
- Modelo de 86,5 M de parámetros: capacidad limitada de razonamiento, conocimiento factual y contexto; no apto para tareas complejas de producción.
- Sin documentación del dataset de SFT: no se pueden evaluar sesgos de entrenamiento ni contaminación.
- Longitud de contexto no documentada: no se debe asumir la ventana de 1024 tokens de GPT-2 sin verificación.
- Uso previsto académico y experimental; no recomendado como componente crítico en sistemas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fpadovani/ppt-wc-zipf-newlex-66-eng-100mb_seed3407
- Modelo base: https://huggingface.co/goldfish-models/eng_latn_100mb
- Repositorio TRL: https://github.com/huggingface/trl
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/white_cotterell/runs/2xn9000o
