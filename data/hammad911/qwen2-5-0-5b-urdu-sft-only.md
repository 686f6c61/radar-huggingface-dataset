# hammad911/qwen2.5-0.5b-urdu-sft-only

## Resumen

`hammad911/qwen2.5-0.5b-urdu-sft-only` es un ajuste fino supervisado (SFT) del modelo base Qwen2.5-0.5B, desarrollado por el usuario hammad911 como proyecto de curso universitario (CS 417). Se trata del modelo de control de un experimento denominado Q2: parte del checkpoint base de Qwen2.5-0.5B sin preentrenamiento adicional en urdu y aplica únicamente SFT sobre datos de instrucciones en urdu e inglés. El objetivo declarado es medir el efecto del SFT en un idioma de bajos recursos frente a la línea base.

El modelo tiene 494.032.768 parámetros y un tamaño de repositorio de 1,0 GB en formato safetensors, con licencia no disponible en los metadatos del Hub. Está etiquetado para generación de texto conversacional en urdu (`ur`) e inglés (`en`), y es compatible con `transformers`, `text-generation-inference` y endpoints. Su relevancia es limitada y de carácter experimental: no es un modelo de producción, sino una referencia académica para estudiar cómo el ajuste fino supervisado afecta la probabilidad de datos en urdu frente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base Qwen2.5-0.5B admite cuantizacion, pero no se documenta para este ajuste) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repositorio | 1,0 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas adicionales | conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B, con 494 millones de parámetros. No se añade preentrenamiento en urdu: el autor lo describe explícitamente como "Qwen2.5-0.5B with supervised fine-tuning only (no Urdu pretraining)", concebido como control del experimento Q2.

Los datos de instrucción empleados en el SFT son: `large-traversaal/urdu-instruct` (CC-BY-SA-4.0), datos de Aya, XL-Sum Urdu (split de entrenamiento, CC-BY-NC-SA-4.0), SmolTalk y 300 ejemplos redactados por un LLM (Claude). El autor advierte que la mayor parte de los datos de instrucción en urdu son sintéticos. Se entrenó con una única semilla. No se documentan detalles de hiperparámetros, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con plantilla de chat (`apply_chat_template`).
- Ajuste fino supervisado sobre instrucciones multilingües (urdu e inglés).
- Razonamiento básico y respuesta a preguntas factuales, limitado por el tamaño de 0,5B parámetros.
- Soporte de conversaciones multi-turno mediante el formato de mensajes `system`/`user`/`assistant`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido, visión ni audio.
- Capacidades multilingües limitadas a urdu e inglés según los metadatos.

## Casos de uso

- Investigación académica sobre SFT en idiomas de bajos recursos: el modelo sirve como control para comparar el efecto del ajuste fino supervisado en urdu frente a modelos con preentrenamiento adicional, usando las métricas de bits/byte y perplejidad publicadas por el autor.
- Evaluación de probabilidad de datos en urdu: permite medir bits/byte sobre textos no vistos (por ejemplo, noticias de 2026) y comparar con la línea base Qwen2.5-0.5B (1,044 frente a 1,285 bits/byte en el conjunto de prueba en urdu).
- Prototipado de asistentes conversacionales en urdu en entornos de laboratorio: con 494 millones de parámetros cabe en GPU de consumo y permite iterar rápidamente sobre plantillas de chat y prompts.
- Estudio de olvido catastrófico y degradación en inglés: el autor reporta un empeoramiento en inglés (0,874 frente a 0,831 bits/byte en FineWeb-Edu), lo que lo convierte en un caso de análisis para medir el coste del SFT en el idioma original.
- Generación de respuestas sintéticas para aumentar datasets de urdu: aunque el autor advierte de que el modelo afirma hechos erróneos con confianza, puede usarse en pipelines de aumento de datos con revisión humana posterior.
- Docencia y prácticas de ajuste fino: el modelo está pensado para un proyecto de curso (CS 417), por lo que sirve como ejemplo reproducible de SFT con `transformers` sobre un modelo pequeño.

## Benchmarks y rendimiento

El autor publica métricas de verosimilitud sobre datos no vistos (held-out likelihood):

| Conjunto | Base bits/byte | Este modelo bits/byte | Perplejidad de este modelo |
|---|---|---|---|
| Urdu (noticias de 2026 no vistas) | 1,285 | 1,044 | 7,13 |
| Ingles (FineWeb-Edu) | 0,831 | 0,874 | 15,47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2 GB solo para pesos (494 M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- En fp16/bf16: alrededor de 1 GB para pesos; en cuantización de 8 bits, unos 0,5 GB; en 4 bits, unos 0,25 GB (estimaciones teóricas, no documentadas por el autor).
- Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con cuantización, dado el tamaño reducido.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` y endpoints compatibles según las etiquetas del Hub; también es viable `llama.cpp` u Ollama si se convierte a GGUF, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hammad911/qwen2.5-0.5b-urdu-sft-only | 494 M | no disponible | ur, en | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 494 M | no disponible en la informacion | multilingue (segun Qwen) | no disponible en la informacion | Hugging Face |
| Otros ajustes SFT de Qwen2.5-0.5B para urdu | no disponible | no disponible | ur, en | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Qwen2.5-0.5B, del que este ajuste mejora la verosimilitud en urdu (1,044 frente a 1,285 bits/byte) a costa de degradarla en inglés (0,874 frente a 0,831 bits/byte). No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación de 0,5B parámetros entrenado con una única semilla; no apto para producción.
- El autor advierte de que afirma hechos erróneos con confianza (alucinaciones).
- Puede mezclar idiomas o fallar al detenerse en la generación.
- No debe usarse para preguntas médicas, legales, religiosas ni otras cuestiones importantes.
- La mayor parte de los datos de instrucción en urdu son sintéticos, lo que puede introducir sesgos y artefactos.
- La licencia no está disponible en los metadatos del Hub, por lo que el uso comercial no está claramente permitido; además, los datos de entrenamiento incluyen XL-Sum Urdu con licencia CC-BY-NC-SA-4.0 (no comercial), lo que condiciona el uso.
- El SFT degrada el rendimiento en inglés respecto al modelo base.
- No se documenta la longitud de contexto soportada ni el soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-sft-only
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de instrucciones en urdu: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
