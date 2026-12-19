# DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab

## Resumen

LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab es un checkpoint de ajuste fino supervisado (SFT) sobre `meta-llama/Llama-3.2-1B-Instruct`, publicado por el usuario DJCheng, que implementa la técnica de razonamiento latente denominada "chain of superposition" descrita en el artículo *LLM Latent Reasoning as Chain of Superposition* (arXiv:2510.15522). En lugar de generar tokens de razonamiento explícitos entre etiquetas think, el modelo produce estados latentes continuos calculados como la combinación ponderada de todo el vocabulario (`softmax(logits) @ E`), lo que reduce el número de pasos de razonamiento necesarios.

La variante `AllVocab` corresponde a la configuración original del artículo con espacio de superposición de vocabulario completo y `r=2`, y se distribuye fusionada en `safetensors` estándar, sin necesidad de adaptadores PEFT. El modelo está orientado a tareas matemáticas y de razonamiento de varios pasos, y sirve como referencia reproducible para investigar razonamiento latente en modelos pequeños (1.235 millones de parámetros).

Su relevancia radica en que demuestra que un modelo de 1B puede alcanzar alrededor del 55,4 % de media en benchmarks aritméticos (GSM8K-Aug, GSM-Hard, SVAMP, MultiArith) con una media de 10,37 tokens latentes, lo que abre la puerta a estudiar eficiencia de razonamiento en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con inferencia en espacio latente de superposición |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Llama 3.2 1B Instruct; no se indica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo usa bfloat16/float32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 2,5 GB, sin adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.235 millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado en el que la fase de razonamiento se realiza en espacio latente: en cada paso, en lugar de muestrear un token discreto, se calcula la distribución softmax sobre todo el vocabulario y se proyecta contra la matriz de embeddings (`probs @ embed_weight`), obteniendo un vector continuo que se realimenta como entrada al modelo. La generación de la respuesta final se hace de forma convencional tras insertar el token de cierre de razonamiento.

El entrenamiento se describe en el artículo arXiv:2510.15522 (tabla 1) y el código está disponible en el repositorio `DJC-GO-SOLO/Latent-SFT`. La ficha no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Como trabajo posterior, el autor publica *Latent-GRPO* (arXiv:2604.27998) con una variante Top-10 del checkpoint para reducir el coste de memoria en RL posterior. La innovación principal es el mecanismo de superposición latente, que sustituye cadenas de pensamiento explícitas por estados continuos y reduce el número de pasos de razonamiento (media de 10,37 tokens latentes en los benchmarks evaluados).

## Capacidades

- Generación de texto conversacional en formato chat de Llama 3 (cabeceras `start_header_id`/`end_header_id`).
- Razonamiento matemático de varios pasos mediante tokens latentes continuos en lugar de cadenas de pensamiento explícitas.
- Resolución de problemas aritméticos y de word problems (GSM8K-Aug, GSM-Hard, SVAMP, MultiArith).
- Modo de razonamiento latente controlado por etiquetas think insertadas por el usuario en el prompt.
- Generación de respuesta final en lenguaje natural tras la fase latente.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específico más allá de las heredadas del modelo base.

## Casos de uso

- Investigación en razonamiento latente: el checkpoint permite reproducir los resultados del artículo arXiv:2510.15522 con espacio de superposición de vocabulario completo, sirviendo como línea base para comparar con variantes Top-k o con cadenas de pensamiento explícitas.
- Evaluación de eficiencia de razonamiento: al reducir la fase de razonamiento a una media de 10,37 tokens latentes, es adecuado para medir el compromiso entre precisión y coste computacional en modelos de 1B.
- Docencia y prototipado de técnicas de SFT: el código de ejemplo en la ficha muestra cómo implementar inferencia latente paso a paso, útil para cursos o laboratorios sobre interpretabilidad y razonamiento en LLM.
- Resolución de problemas aritméticos en entornos con recursos limitados: con 1.235 millones de parámetros en bfloat16, el modelo cabe en GPUs de consumo y puede ejecutar word problems sencillos (MultiArith con 97 % de acierto) en local.
- Base para RL posterior: el checkpoint AllVocab y su variante Top-10 documentada en Latent-GRPO sirven como punto de partida para experimentos de optimización de política con recompensas sobre razonamiento latente.
- Análisis de representaciones internas: los estados latentes intermedios (`latent_states`) pueden registrarse para estudiar cómo el modelo codifica pasos de razonamiento en el espacio de embeddings.
- Comparación de metodologías de razonamiento: permite contrastar empíricamente el rendimiento de razonamiento latente frente a razonamiento explícito con el mismo modelo base Llama 3.2 1B Instruct.

## Benchmarks y rendimiento

Resultados verificados en el checkpoint fusionado con inferencia latente de vocabulario completo (`max_new_tokens=128`, `temperature=0.6`, `top_p=0.95`, `do_sample=True`, bfloat16, una sola ejecución), comparados con la tabla 1 del artículo (media de 5 semillas):

| Benchmark | Pass@1 verificado (este ckpt) | #L verificado (tokens latentes) | Pass@1 paper (5 semillas) | #L paper |
|---|---:|---:|---:|---:|
| GSM8K-Aug | 52,01 % | 12,89 | 52,4 ± 0,2 % | 12,8 ± 0,0 |
| GSM-Hard | 12,43 % | 15,17 | 12,6 ± 0,4 % | 15,0 ± 0,1 |
| SVAMP | 60,10 % | 6,21 | 61,3 ± 0,4 % | 6,21 ± 0,1 |
| MultiArith | 97,00 % | 7,20 | 96,8 ± 0,3 % | 7,19 ± 0,2 |
| Media | 55,39 % | 10,37 | 55,8 % | 10,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 para los pesos (1.235 millones de parámetros × 2 bytes) más la caché KV y los estados latentes; en float32 serían unos 5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en bfloat16 (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100, H100 o L4 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bfloat16; en cuantización de 4 bits (no publicada en el repo) cabría en GPUs de 4 GB.
- Opciones de despliegue: `transformers` con el código de inferencia latente de la ficha; los tags del Hub indican compatibilidad con `text-generation-inference` y endpoints compatibles, aunque la inferencia latente requiere el bucle personalizado con `inputs_embeds` y no el pipeline estándar de generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab (este) | 1,235 B | No disponible | Razonamiento latente (vocabulario completo, r=2) | No disponible | Hugging Face (DJCheng) |
| LLaMA3.2-1B-Instruct-Latent-SFT-Top10 | 1,235 B | No disponible | Razonamiento latente truncado a Top-10 | No disponible | Hugging Face (DJCheng) |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1,235 B | 128K (según ficha oficial de Llama 3.2) | Generación estándar / cadena de pensamiento explícita | Llama 3.2 Community License | Hugging Face (Meta) |

La comparativa con modelos de otras familias (por ejemplo, Qwen2.5-1.5B-Instruct o Gemma 2 2B) no está documentada en la información disponible.

## Limitaciones y advertencias

- La licencia no está indicada en la ficha; el modelo deriva de Llama 3.2, por lo que es razonable asumir las restricciones de la Llama 3.2 Community License, pero conviene verificarlo antes de uso comercial.
- El rendimiento en GSM-Hard es bajo (12,43 %), lo que indica dificultades en problemas aritméticos complejos.
- La inferencia requiere implementar el bucle latente personalizado con `inputs_embeds` y proyección `softmax(logits) @ embed_weight`; usar generación estándar o truncamiento Top-k no reproduce los resultados publicados.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; no se han publicado evaluaciones de robustez ni de sesgos.
- Idiomas soportados no documentados; el entrenamiento y los benchmarks son en inglés, por lo que el rendimiento en castellano no está verificado.
- Los resultados de benchmarks proceden de una sola ejecución en el checkpoint fusionado; la variabilidad entre ejecuciones no se reporta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab
- Checkpoint Top-10: https://huggingface.co/DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-Top10
- Artículo Latent-SFT: https://arxiv.org/abs/2510.15522
- Artículo Latent-GRPO: https://arxiv.org/abs/2604.27998
- Código Latent-SFT: https://github.com/DJC-GO-SOLO/Latent-SFT
- Código Latent-GRPO: https://github.com/DJC-GO-SOLO/Latent-GRPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
