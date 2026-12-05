# ikimyaii/Transformer-1.3B-unstructured-ELSA-90pct

## Resumen

Transformer-1.3B-unstructured-ELSA-90pct es un checkpoint de investigación publicado por el usuario ikimyaii en Hugging Face: una versión del modelo base fla-hub/transformer-1.3B-100B podada al 90% de dispersión no estructurada mediante ELSA, el algoritmo presentado en el artículo arXiv:2510.01650. No es un modelo entrenado desde cero ni afinado para una tarea concreta, sino un artefacto de experimentación que sirve como línea base (baseline) para la familia de modelos EHWS del mismo autor.

El modelo conserva la arquitectura del transformer de 1.300 millones de parámetros del que parte, con capas de atención propias de la librería flash-linear-attention (requiere `import fla` y `flash-attn` para cargarse). La poda se aplica a todas las capas lineales internas de los bloques, mientras que los embeddings y la cabeza lm_head permanecen densos. El resultado es un modelo con 1.364.297.728 parámetros almacenados, de los cuales aproximadamente el 90% de los pesos de las capas lineales son cero.

Su relevancia es metodológica más que práctica: documenta el coste en calidad de una poda agresiva no estructurada con un protocolo reproducible (4096 pasos ADMM, 5,03 horas en una A100 de 40 GB) y ofrece cifras de perplejidad comparables entre el modelo denso y el podado. No está pensado para producción ni para uso general, sino para estudiar el comportamiento de la dispersión extrema en transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención de flash-linear-attention (requiere `fla` y `flash-attn`) |
| Parámetros totales | 1.364.297.728 |
| Parámetros activos | No aplica (no es MoE); ~90% de dispersión no estructurada en las capas lineales de los bloques |
| Longitud de contexto | No disponible (el modelo base se entrenó con secuencias de 2.048 tokens según el protocolo de poda) |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor reporta evaluación en fp16 y poda en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | fla-hub/transformer-1.3B-100B |
| Tamaño del repositorio | 5,5 GB |
| Dispersión medida | 0,9000 en las capas podadas (168 capas) |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/transformer-1.3B-100B, un transformer de 1.300 millones de parámetros con capas de atención implementadas en la librería flash-linear-attention. Sobre ese checkpoint se aplica ELSA (artículo arXiv:2510.01650) con la configuración oficial del run HGRN-1.3B al 80% del propio artículo, sin modificaciones para ningún modelo ni nivel de dispersión: 4096 pasos ADMM, un paso z cada 32 pasos, batch de 1 con 8 acumulaciones, learning rate 2e-4, lambda 0,01, precisión bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. El entrenamiento completo de poda consumió 5,03 horas en una única A100 de 40 GB.

La poda es no estructurada: se aplica un umbral de magnitud por capa, de modo que las filas acaban con distinto número de valores no nulos. Se podan todas las capas lineales dentro de los bloques; embeddings y lm_head quedan densos. El autor advierte de que las filas no están equilibradas: en las 168 capas podadas, la fila más densa tiene de media 5,21 veces los no nulos de la fila media, y en la peor capa la ratio llega a 9,59 veces. No se reporta ningún entrenamiento adicional de recuperación (fine-tuning posterior a la poda) ni fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base, sujeta a la degradación severa que impone la poda al 90%.
- Razonamiento y conocimiento general limitados: la perplejidad resultante (82,04 en WikiText-2 y 59,91 en C4) indica una calidad muy inferior a la del modelo denso de partida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- No se documentan modos especiales (thinking, visión, audio).
- Uso previsto como línea base de investigación en poda y dispersión, no como modelo de propósito general.

## Casos de uso

- Investigación en poda de redes: sirve como referencia reproducible para comparar nuevos algoritmos de poda contra ELSA con la misma configuración (4096 pasos ADMM, C4, semilla 0) y medir la brecha de perplejidad frente al modelo denso.
- Estudio de dispersión no estructurada: permite analizar el desequilibrio de filas (ratio media 5,21x, peor capa 9,59x) y su relación con el rendimiento, un fenómeno relevante para diseñar kernels y formatos de compresión.
- Evaluación de técnicas de compresión en hardware: al tener pesos con un 90% de ceros, es útil para probar kernels dispersos, formatos de almacenamiento comprimido o aceleradores que exploten la dispersión, midiendo la ganancia real frente a la pérdida de calidad.
- Docencia y divulgación: ejemplo concreto y con métricas publicadas de qué ocurre cuando se lleva la poda de magnitud al extremo en un transformer de 1.300 millones de parámetros.
- Reproducción de experimentos: el autor documenta el procedimiento completo (horas, GPU, hiperparámetros), lo que facilita replicar el resultado en una A100 de 40 GB y validar la metodología.
- Comparación de familias de modelos podados: como baseline de los modelos EHWS del mismo autor, permite aislar el efecto de distintas estrategias de poda manteniendo el mismo modelo base y protocolo de evaluación.
- Análisis de robustez y alucinación bajo compresión: estudiar cómo degrada la poda agresiva la coherencia y la fidelidad factual en comparación con el checkpoint denso.

## Benchmarks y rendimiento

Resultados de perplejidad reportados por el autor con el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4, fp16, ejecución única):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 9,77 | 14,65 |
| Este modelo (90% dispersión) | 82,04 | 59,91 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 5,5 GB en safetensors, coherente con 1.364 millones de parámetros en bf16/fp16.
- Inferencia en fp16/bf16: se estima alrededor de 3 GB de VRAM solo para pesos, más memoria para activaciones y caché KV; el autor no publica cifras de VRAM.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070), aunque la cifra exacta no está disponible.
- GPU usada para la poda: una A100 de 40 GB durante 5,03 horas.
- El despliegue requiere la librería flash-linear-attention (`import fla`) y `flash-attn` para la capa de atención; debe cargarse con `AutoModelForCausalLM.from_pretrained(...)`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado el requisito de `fla` y `flash-attn`, el soporte en estos motores no está garantizado.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dispersión | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (ELSA 90%) | 1.364 M | No disponible | 90% no estructurada | 82,04 | No disponible | Hugging Face |
| fla-hub/transformer-1.3B-100B (denso) | ~1.300 M | No disponible | 0% | 9,77 | No disponible | Hugging Face |
| Modelo HGRN-1.3B del artículo ELSA (80%) | ~1.300 M | No disponible | 80% | No disponible en esta ficha | No disponible | Referencia en arXiv:2510.01650 |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad pasa de 9,77 a 82,04 en WikiText-2 y de 14,65 a 59,91 en C4, lo que implica una generación de texto poco fiable y alto riesgo de incoherencia y alucinación.
- Dispersión no estructurada con filas desequilibradas: la fila más densa tiene de media 5,21 veces los no nulos de la fila media (hasta 9,59 veces en la peor capa), lo que complica el aprovechamiento real en hardware y puede generar comportamiento irregular entre neuronas.
- Requisitos de carga poco habituales: depende de `fla` y `flash-attn`, lo que limita su integración en herramientas estándar de despliegue.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Idiomas soportados no documentados; no se garantiza un rendimiento aceptable en castellano ni en ningún otro idioma concreto.
- Contexto máximo no documentado; el protocolo de poda usó secuencias de 2.048 tokens, pero no se especifica la ventana del modelo base.
- Resultados de una única ejecución (single run) y sin intervalos de confianza; la reproducibilidad exacta no está garantizada.
- Sin fine-tuning de recuperación tras la poda: no se ha aplicado ninguna fase posterior para mitigar la pérdida de calidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Transformer-1.3B-unstructured-ELSA-90pct
- Modelo base: https://huggingface.co/fla-hub/transformer-1.3B-100B
- Artículo ELSA: https://arxiv.org/abs/2510.01650
- Librería flash-linear-attention: no disponible en la información proporcionada
