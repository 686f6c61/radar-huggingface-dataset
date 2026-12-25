# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-4b

## Resumen

`dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-4b` es el modelo de referencia transformer del estudio escalonado (ladder study) SemSimula, una línea de investigación sobre modelos de lenguaje "conservadores" de inspiración física (potencial escalar, mecánica lagrangiana). Lo publica el usuario de Hugging Face dimitarpg13 y su función es servir como control paramétricamente emparejado frente al modelo conservador SR2-NP-L8-4B.

Se trata de un transformer tipo GPT-2 con anchura d = 384 y 8 bloques, ajustado para igualar el recuento de parámetros de SR2-NP-L8 (76.594.057) mediante capas feed-forward de 14 veces la anchura y embeddings sin atar, hasta alcanzar 76.614.144 parámetros (1,0003 veces el objetivo). Se ha entrenado sobre OpenWebText exactamente 4.259.840.000 tokens (260.000 pasos × 32 × 512), siguiendo el mismo presupuesto de tokens que el modelo conservador al que referencia.

Su relevancia es metodológica: con un budget de 4B tokens fija una perplejidad de validación "asentada" de 35,41 (bloque 512), un 4,6 % por debajo de los 37,10 de SR2-NP-L8-4B. Dos predicciones pre-registradas del plan de paridad conservadora (GN2 y PA2) fallaron, lo que convierte al modelo en evidencia experimental sobre la comparación entre arquitecturas conservadoras y transformers estándar con presupuesto igualado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (decodificador causal), d = 384, L = 8 bloques, feed-forward de 5.376 (14× la anchura), embeddings sin atar |
| Parametros totales | 76.614.144 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación); no se declara ventana mayor |
| Tipos de cuantizacion | no disponible (solo se informa de pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se distribuyen GGUF ni safetensors empaquetados de forma explícita en la información disponible |

## Arquitectura y entrenamiento

Transformer estándar de tipo GPT-2 con normalización pre-LN y atención causal, sin innovaciones arquitectónicas adicionales más allá del ajuste de parámetros: la capa feed-forward intermedia tiene dimensión 5.376 (14× d = 384) y las embeddings de entrada y salida están desatadas. El modelo se entrenó en una sesión sobre una A100 de 80 GB (0,43 s por paso, 21,2 h totales), con 260.000 pasos de batch 32 × 512 tokens, es decir, 4.259.840.000 tokens exactos. Los pasos 1 a 82.500 continúan desde el checkpoint completo de FF14-2B (pesos, estado de AdamW y estado del sampler), y a partir de ahí el muestreo toma ventanas aleatorias con reemplazo del pool de 4B tokens de OpenWebText (`openwebtext_train_4000M.npy`), con el conjunto de validación excluido. El pool se recorre aproximadamente 1,06 veces.

El ajuste de schedule respeta la continuación: el pico de learning rate termina en el paso 169.000 (frente a 84.500 en el run de 2B), de modo que el estado heredado de FF14-2B en el paso 82.500 cae dentro del propio schedule del run de 4B; solo difiere el warmup previo (6.500 pasos frente a los 13.000 de un run nuevo). Se realizaron 355 evaluaciones, una cada 500 pasos, sin huecos ni pasos omitidos; la mayor subida entre evaluaciones fue de +0,011 nats. La norma de gradiente global, registrada cada 200 pasos, superó 1,0 en 2 de 433 pasos registrados en el pico de LR (máximo 1,71) y en 183 de 455 pasos de decaimiento (máximo 2,91). No se menciona RLHF, DPO ni ajuste por preferencias: es un modelo solo preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana fija de 512 tokens.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento avanzado, matemáticas ni código más allá de lo que emerge de OpenWebText.
- No se documenta soporte de tool calling ni function calling.
- No se documenta uso como agente ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; el modelo se declara exclusivamente en inglés.
- No hay modo de razonamiento explícito, visión, audio ni etiquetas think.
- Función principal como línea base emparejada en parámetros y tokens para la ablación de mecanismo del estudio SemSimula.

## Casos de uso

- Línea base controlada en ablaciones de arquitectura: sirve para comparar el impacto de variantes conservadoras (potencial escalar, mecánica lagrangiana) frente a un transformer GPT-2 de igual número de parámetros y de tokens de entrenamiento, eliminando la confusión de variables.
- Evaluación de metodología experimental: permite comprobar empíricamente si las predicciones pre-registradas (GN2, PA2) se cumplen al cambiar de presupuesto (2B → 4B tokens), útil para investigadores que diseñan estudios de escalado con hipótesis fijadas de antemano.
- Reproducción de curvas de escalado en perplejidad: los checkpoints a 0,53B, 2,13B y 4,26B tokens (FF14, FF14-2B y este modelo) permiten trazar la curva de perplejidad frente a cómputo en un punto concreto del espacio de parámetros (76M).
- Investigación sobre dinámica de entrenamiento: los logs de evaluación (355 puntos, cada 500 pasos), la norma de gradiente y el comportamiento con reanudación desde checkpoint completo sirven para estudios de estabilidad en la transición de schedule de LR.
- Generación de texto corta y condicionada por prompt en inglés, en tareas de echo/continuación de hasta 512 tokens, como se establece en la definición del pipeline text-generation.
- Validación de pipelines de evaluación propios: la model card documenta la evaluación en `openwebtext_val_2M.npy` con un notebook propio, lo que facilita replicar la métrica de perplejidad asentada (media de las tres últimas evaluaciones a 500 pasos).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model-index de la model card:

| Tarea | Dataset (split) | Métrica | Valor |
|---|---|---|---|
| Text-generation | Skylion007/openwebtext (validation) | Perplexity (bloque 512, asentada: media de las tres últimas evaluaciones a 500 pasos) | 35,41 |

Comparación declarada en la model card con el modelo conservador de referencia y las etapas previas del ladder:

| Modelo en OpenWebText | Tokens | Parámetros | PPL asentada | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| Este modelo (GPT-2, d = 384, L = 8, FF 5.376, embeddings sin atar) | 4,26B | 76.614.144 | 35,41 | — |
| SR2-NP-L8-4B (Semantic Simulation, núcleo conservador, 8 capas, sin atar) | 4,26B | 76.594.057 | 37,10 | +4,8 % |
| FF14-2B (mismo modelo a 2,13B tokens, 130.000 pasos) | 2,13B | 76.614.144 | 37,22 | +5,1 % |
| FF14 (mismo modelo a 0,53B tokens, 32.500 pasos) | 0,53B | 76.614.144 | 44,07 | +24,5 % |

Predicciones pre-registradas del plan de paridad conservadora (`Conservative_Parity_at_2B_Plan.md`, §4.3):

| Llamada | Enunciado | Medido | Resultado |
|---|---|---|---|
| GN2 | El ratio de SR2-NP-L8 frente a FF14 a 4,26B es al menos 0,02 por debajo del ratio a 2,13B (1,045): como máximo 1,025, es decir, este modelo asienta en 36,19 o más | 1,048 | Fallo |
| PA2 | El ratio a 4,26B es como máximo 1,03: este modelo asienta en 36,02 o más | 35,41 | Fallo |

Detalle de la métrica: la PPL asentada es la media de las evaluaciones en los pasos 259.000, 259.500 y 260.000 (35,45; 35,36; 35,42). La mejor evaluación es 35,36 en el paso 259.500 y la última, 35,42. No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; con 76,6M de parámetros en pesos PyTorch de entrenamiento el modelo ocupa del orden de centenas de megas (el repo completo pesa 3,1 GB por incluir estados de optimizador y checkpoints de rama).
- GPU de entrenamiento declarada: A100 de 80 GB en una única sesión (0,43 s por paso, 21,2 h para 260.000 pasos; el run completo de las celdas del ladder también se cifra en 21,2 h).
- GPU recomendadas para inferencia: no disponibles explícitamente; cualquier GPU consumer con unos pocos GB de VRAM puede alojar un modelo de 77M de parámetros.
- Cabe en GPU consumer: sí, dado el tamaño (76,6M de parámetros); el modelo concreto no está validado en la información con tarjetas específicas.
- Opciones de despliegue: la model card solo indica la librería `pytorch`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ni hay publicación de pesos en GGUF.
- Latencia y throughput: solo se conoce la del entrenamiento (0,43 s por paso con batch 32 × 512 en A100 80 GB); no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | PPL OpenWebText (validación) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este modelo (semsimula-ladder-owt-d384-gpt2-matched-ff14-4b) | 76.614.144 | 512 | 4,26B | 35,41 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP-L8-4B (Semantic Simulation conservador, 8 capas) | 76.594.057 | no disponible | 4,26B | 37,10 | no disponible en la información | Hugging Face (dimitarpg13) |
| FF14-2B | 76.614.144 | 512 | 2,13B | 37,22 | no disponible en la información | Hugging Face (dimitarpg13) |
| GPT-2 small (referencia arquitectónica) | 124M | 1.024 | ~40B (WebText) | no disponible | MIT | Hugging Face, ampliamente distribuido |

Los modelos comparables más directos son las restantes celdas del ladder SemSimula (mismo autor, misma familia); frente a un GPT-2 estándar de tamaño similar no hay datos de perplejidad en la información proporcionada que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un modelo de investigación, no un asistente: no hay ajuste por instrucciones, RLHF, DPO ni alineamiento; el texto generado será continuación de OpenWebText y puede contener contenido sesgado o inapropiado.
- Contexto fijo de 512 tokens: inadecuado para tareas de contexto largo, RAG o conversaciones extensas.
- Solo inglés; cualquier uso en castellano carece de garantía de calidad.
- Riesgo de alucinación inherente a un modelo de 77M con 4,26B tokens: no tiene capacidad factual fiable ni razonamiento de múltiples pasos.
- Ajuste de parámetros no convencional: la capa feed-forward es 14× la anchura (lejos del 4× típico de GPT-2) y las embeddings están desatadas; la model card advierte explícitamente que es un control de parámetros, no una línea base ajustada.
- La métrica de perplejidad está declarada como no verificada (`verified: false`) en la model-index y procede del propio autor.
- Licencia Creative Commons BY 4.0: permite uso comercial con atribución; aun así, el modelo no está diseñado ni validado para producción.
- Disponibilidad: 0 descargas y 0 likes en el momento de la consulta; el repo incluye estado de optimizador (3,1 GB), no solo pesos de inferencia.
- El mejor checkpoint puntuó 3,5656 nats en `openwebtext_val_2M.npy` según la nota del autor; la PPL asentada (35,41) corresponde a la media de las tres últimas evaluaciones, no al mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-4b
- Modelo conservador de referencia (SR2-NP-L8-4B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b
- Etapa previa a 2B tokens (FF14-2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- Etapa previa a 0,53B tokens (FF14): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección "4B training tokens": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-4b-training-tokens-6b2b0988de0f4ed00b82b3fd
- Plan de paridad conservadora (documento de pre-registro): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Repositorio del paper SemSimula: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
