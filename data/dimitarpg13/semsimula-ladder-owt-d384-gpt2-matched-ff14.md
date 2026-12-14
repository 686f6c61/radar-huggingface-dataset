# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14

## Resumen

El modelo `semsimula-ladder-owt-d384-gpt2-matched-ff14`, desarrollado por el usuario dimitarpg13, es un transformer de tipo GPT-2 concebido como referencia de control ("baseline") dentro de un estudio de ablación de mecanismos denominado Semantic Simulation ladder. No es un modelo pensado para uso en producción, sino un artefacto de investigación cuyo propósito es aislar el efecto de una arquitectura alternativa (los modelos "conservative language model" basados en potencial escalar y mecánica lagrangiana) frente a un transformer convencional con idéntico presupuesto de parámetros y de tokens de entrenamiento.

Concretamente, replica la anchura (384), la profundidad (8 bloques) y el recuento total de parámetros (76.614.144) del modelo SR2-NP-L8, el mejor modelo de la familia Semantic Simulation en ese presupuesto. Para igualar los parámetros sin cambiar el espacio semántico, ensancha las capas feed-forward hasta 14 veces la anchura y desata los embeddings, una forma muy alejada del 4 habitual en GPT-2. Se entrenó sobre OpenWebText con un presupuesto exacto de 532,48 millones de tokens.

Su relevancia es metodológica: demuestra que, con el mismo presupuesto, un transformer convencional con esta configuración alcanza una perplejidad de validación de 44,07 frente a 49,27 del modelo conservador, y documenta que la mayor parte de esa ventaja aparece durante la fase de decaimiento de la tasa de aprendizaje. El modelo está publicado con licencia CC-BY-4.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (d=384, L=8, feed-forward de 5.376, embeddings desatados) |
| Parametros totales | 76.614.144 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con dimensión de modelo 384 y 8 bloques. La peculiaridad es la forma de las capas feed-forward, ensanchadas a 14 veces la anchura (5.376 unidades) en lugar de las 4 habituales, y los embeddings de entrada y salida desatados. Esta configuración se eligió deliberadamente para igualar el recuento de parámetros del modelo SR2-NP-L8 (ratio de 1,0003) sin alterar la dimensión del espacio semántico, por lo que el autor lo describe explícitamente como un control de parámetros y no como un baseline ajustado.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos de 32 secuencias de 512 tokens), siguiendo la misma planificación que el resto de la escalera. Se ejecutó en una única sesión de Colab sobre una A100 de 80 GB durante 3,9 horas a 0,43 segundos por paso, con 65 evaluaciones y una norma de gradiente global máxima de 0,74 en los pasos registrados. El decaimiento de la tasa de aprendizaje comienza en el paso 21.125. La model card no menciona RLHF, DPO ni ajuste por instrucciones; se trata de un modelo de preentrenamiento puro.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a la continuación de texto y a la medición de perplejidad.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni evaluación en tareas de razonamiento.
- Código: no se documenta soporte específico de generación de código.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna (sin modo thinking, sin visión, sin audio). Su función es servir de referencia experimental en estudios de ablación de mecanismos.

## Casos de uso

- Reproducción de experimentos de ablación: sirve para replicar la comparación entre el transformer convencional y los modelos conservativos de la familia Semantic Simulation con idéntico presupuesto de parámetros y tokens.
- Control en estudios de dinámica de entrenamiento: permite medir la ganancia del decaimiento de la tasa de aprendizaje y la relación entre el ruido de los momentos de AdamW y la reducción de pérdida.
- Investigación sobre forma de la red: útil para estudiar cómo un feed-forward de 14 veces la anchura, en lugar de 4, afecta a la perplejidad y a la trayectoria de profundidad.
- Medición de perplejidad de referencia: puede emplearse como punto de comparación en OpenWebText con bloques de 512 tokens para nuevos modelos del mismo orden de magnitud.
- Docencia y divulgación: ejemplo didáctico de cómo se iguala el presupuesto de parámetros entre arquitecturas distintas y de por qué la forma importa.
- Análisis de ruido del optimizador: la model card guarda un checkpoint en el paso 25.000 que permite reproducir el cálculo de la ganancia de decaimiento predicha frente a la medida.
- No es adecuado para despliegue en producto: no hay ajuste por instrucciones, ni contexto largo, ni soporte multilingüe.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad con bloque de 512 y media de las tres últimas evaluaciones de 500 pasos:

| Modelo | Parametros | Perplejidad asentada | Diferencia frente a este modelo |
|---|---:|---:|---:|
| Este modelo (GPT-2, d=384, L=8, FF 5.376, desatado) | 76.614.144 | 44,07 | — |
| GPT-2 W2 (FF 1.536, atado, mismo calendario) | 33.691.776 | 48,37 | +9,8% |
| GPT-2 con calendario coseno (modelo de W2 con pico 6e-4) | 33.691.776 | 49,81 | +13,0% |
| SR2-NP-L8 (Semantic Simulation, núcleo conservativo a 8 capas, desatado) | 76.594.057 | 49,27 | +11,8% |

Evolución de la perplejidad de validación por paso:

| Paso | SR2-NP-L8 | W2 | Este modelo | SR2-NP-L8 frente a este modelo |
|---:|---:|---:|---:|---:|
| 5.000 | 94,44 | 88,16 | 88,83 | 1,063 |
| 10.000 | 70,30 | 74,30 | 72,01 | 0,976 |
| 15.000 | 63,50 | 70,94 | 67,50 | 0,941 |
| 20.000 | 58,76 | 67,94 | 64,93 | 0,905 |
| 24.000 | 57,21 | 64,33 | 60,73 | 0,942 |
| 26.000 | 52,92 | 60,10 | 55,76 | 0,949 |
| 28.000 | 51,05 | 54,93 | 50,39 | 1,013 |
| 30.000 | 49,34 | 50,67 | 46,29 | 1,066 |
| 32.500 | 49,19 | 48,14 | 43,83 | 1,122 |

Ganancia del decaimiento de la tasa de aprendizaje (media del log de perplejidad entre los pasos 19.000 y 21.000 menos la perplejidad asentada, en nats):

| Modelo | Perplejidad antes del decaimiento | Asentada | Ganancia (nats) |
|---|---:|---:|---:|
| SR2-NP-L8 | 59,21 | 49,27 | 0,184 |
| W2 | 68,01 | 48,37 | 0,341 |
| Este modelo (FF14) | 64,52 | 44,07 | 0,381 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,6 millones de parámetros, en fp32 ocupa aproximadamente 0,3 GB de pesos; en fp16 unos 0,15 GB. El repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el entrenamiento se realizó en una A100 de 80 GB por comodidad de sesión, no por necesidad.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: al ser un modelo PyTorch sin formato GGUF publicado, requiere carga directa con PyTorch o conversión manual a llama.cpp/Ollama si se desea. vLLM y TGI son viables tras exportar los pesos a un formato compatible.
- Latencia y throughput: no se publican mediciones de inferencia. El dato de entrenamiento es de 0,43 segundos por paso con lote de 32 secuencias de 512 tokens en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (FF14) | 76,6 M | No disponible (entrenado a 512) | 44,07 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (Semantic Simulation) | 76,6 M | No disponible | 49,27 | No disponible en la información | Hugging Face |
| GPT-2 W2 (matched) | 33,7 M | No disponible | 48,37 | No disponible en la información | Hugging Face |
| GPT-2 original (124 M) | 124 M | 1.024 | No disponible en esta comparación | MIT | Hugging Face / OpenAI |

La comparación relevante es interna a la escalera de ablación: mismos tokens, mismo calendario y parámetros igualados. Frente a GPT-2 original no hay medición directa en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no ha pasado por ajuste por instrucciones ni por RLHF/DPO, por lo que no es fiable como asistente conversacional.
- Solo inglés; no se documenta soporte de otros idiomas.
- Contexto corto: el entrenamiento usa bloques de 512 tokens y no se declara una ventana mayor.
- Riesgo de alucinación y de generar contenido sesgado o tóxico, propio de un modelo preentrenado sobre OpenWebText sin filtrado posterior documentado.
- La perplejidad declarada (44,07) está marcada como no verificada en el model-index.
- La forma de la red (feed-forward de 14 veces la anchura) es atípica y no representa un baseline ajustado; sus conclusiones no se extrapolan sin cautela a configuraciones GPT-2 estándar.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al no ser un modelo ajustado no se recomienda su uso en producción.
- El autor describe el modelo como control de parámetros; cualquier comparación con modelos conservativos debe hacerse con el mismo calendario y presupuesto de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Modelo SR2-NP-L8 de referencia: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 W2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- GPT-2 con calendario coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Semantic Simulation Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre decaimiento y ruido: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
