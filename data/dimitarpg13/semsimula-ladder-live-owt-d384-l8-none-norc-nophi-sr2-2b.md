# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

SR2-NP-L8-2B es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer convencional. El modelo es la versión entrenada con 2.130 millones de tokens del modelo SR2-NP-L8, que a su vez es un modelo de ocho capas sin fuerza de pares ("no pair force"), con potencial escalar compartido y canales de contexto compartidos a lo largo de la profundidad. No emplea atención ni mecanismo transformer: es un modelo libre de atención, con integrador exacto y formulación en espacio de Fock.

El interés de este modelo es fundamentalmente científico: sirve como punto de comparación controlado frente a un GPT-2 "emparejado" (misma profundidad de ocho capas, anchura 384, mismo presupuesto de tokens y mismo calendario de learning rate) para medir si una formulación física conservativa puede competir con un transformer a igualdad de condiciones experimentales. Con 76,6 millones de parámetros y un presupuesto de entrenamiento de aproximadamente 28 tokens por parámetro, el modelo alcanza una perplejidad de validación de 38,90 en OpenWebText (bloque 512), un 8,9% por debajo del GPT-2 emparejado de 2B tokens (42,69), aunque este último tiene solo 33,7 millones de parámetros.

El modelo no está pensado para uso en producción ni para aplicaciones de usuario final: es un artefacto de investigación con auditorías de fuga pre-registradas, estudio de ablación de mecanismos y llamadas pre-registradas (CP1-CP15, FL1-FL5). Su relevancia actual radica en que documenta de forma rigurosa si las arquitecturas no-transformer de tipo conservativo escalan con el presupuesto de tokens de manera comparable a los transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (scalar potential, Lagrangian mechanics), libre de atención, no-transformer, integrador exacto, espacio de Fock |
| Parámetros totales | 76.594.057 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; pesos probablemente en .pt/.bin, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es un modelo conservativo basado en un potencial escalar y mecánica lagrangiana, con integración exacta (integrador BAOAB y formulación CFC), geometría riemanniana con geodésicas y métrica de Jacobi, y potencial gaussiano anisotrópico. No utiliza atención ni bloques transformer. El modelo tiene ocho capas, pero el potencial, los canales de contexto y los embeddings están compartidos a lo largo de la profundidad; las ocho capas solo difieren en sus códigos de profundidad y puertas de registro (register gates). La variante "none" indica ausencia de fuerza de pares ("no pair force"), y "norc" indica canal inverso desactivado, de modo que las puertas de registro no tienen camino hacia los tokens.

El entrenamiento se realizó sobre OpenWebText con exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), aproximadamente 28 tokens por parámetro, con el mismo calendario de learning rate que la versión de 0,53B tokens estirado a la duración mayor. El run se ejecutó en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), con reanudación desde autosave incluyendo estado del optimizador y batch sampler. Se registró un paso saltado (59.034) por gradiente no finito debido a un underflow en el readout de registro sin camino a los tokens. Se realizaron 26 auditorías de fuga SCAF cada 5.000 pasos: 25 limpias y una con veredicto LEAK por redondeo en TF32 (τ = −1,37e-3 nats, en dirección no-fuga), corregida posteriormente con auditorías en float32/float64 y TF32 desactivado desde el paso 90.000.

## Capacidades

- Generación de texto en inglés: el modelo es un generador de texto autoregresivo entrenado sobre OpenWebText.
- Modelado de lenguaje y evaluación de perplejidad: su uso principal es la comparación controlada de perplejidad frente a transformers emparejados.
- Razonamiento de siguiente token: no se documentan capacidades de razonamiento multi-paso, matemáticas o código.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de referencia para estudiar si formulaciones conservativas basadas en mecánica lagrangiana escalan con el presupuesto de tokens de forma comparable a transformers de igual profundidad y anchura.
- Estudios de ablación de mecanismos: al compartir potencial, canales de contexto y embeddings a través de la profundidad, permite aislar el efecto de la profundidad frente al efecto de la parametrización en experimentos controlados.
- Comparación de perplejidad a igualdad de presupuesto: útil para replicar la comparación SR2-NP-L8-2B frente a GPT-2 emparejado (42,69) y frente a FF14 (44,07 a 0,53B) en condiciones idénticas de datos y calendario.
- Reproducción de auditorías de fuga: el modelo y su registro de auditorías SCAF permiten estudiar metodologías de detección de fuga de datos en entrenamiento a gran escala.
- Docencia e investigación en modelos físicos: sirve para ilustrar la implementación práctica de integradores BAOAB, formulación CFC y geometría riemanniana en modelos de lenguaje.
- Benchmarking de eficiencia no-transformer: permite medir coste computacional y convergencia de un modelo libre de atención de 76,6M de parámetros en hardware consumer y de datacenter.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Tokens | Parámetros | PPL (OpenWebText, bloque 512) | Relación con este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (mismo modelo a 0,53B) | 0,53B | 76,6M | 49,27 | −21,0% |
| SR2-2B (dos capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | −19,9% |
| GPT-2 emparejado a 2B (G2B, ocho capas) | 2,13B | 33,7M | 42,69 | −8,9% |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6% |
| FF14 (GPT-2 emparejado en parámetros) a 0,53B | 0,53B | 76,6M | 44,07 | −11,7% |

La perplejidad "settled" de 38,90 es la media de las tres últimas evaluaciones (38,81, 39,36, 38,53); la mejor fue 37,91 en el paso 126.500 y la final 38,53. El autor señala que la paridad a igual tamaño de parámetros no está decidida: FF14 a 2B tokens no se ha entrenado, y esa comparación (CP14, CP15) queda pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,6M de parámetros, en float32 son aproximadamente 0,3 GB de pesos; en float16 unos 0,15 GB. El repo ocupa 1,2 GB, lo que sugiere pesos en float32 más estados auxiliares.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en A100 80 GB y en una G4.
- GPU consumer: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo PyTorch no-transformer, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; requiere el código de inferencia propio del proyecto semsimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B | 76,6M | no disponible (bloques 512) | 38,90 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | no disponible | 42,69 | no disponible | Hugging Face (dimitarpg13) |
| FF14 (GPT-2 emparejado en parámetros) | 76,6M | no disponible | 44,07 (a 0,53B) | no disponible | Hugging Face (dimitarpg13) |
| SR2-2B (dos capas con fuerza de pares) | 76,6M | no disponible | 48,58 | CC-BY-4.0 | Hugging Face (dimitarpg13) |

No se dispone de comparación con modelos de propósito general de tamaño similar (por ejemplo, GPT-2 small o Pythia-70M) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción, aplicaciones de usuario ni despliegue comercial.
- Solo inglés: entrenado exclusivamente sobre OpenWebText en inglés.
- Contexto limitado: entrenado con bloques de 512 tokens; no se documenta una ventana de contexto mayor.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar texto plausible pero falso; no se han realizado evaluaciones de factualidad.
- Sesgos: no se documentan análisis de sesgo; OpenWebText hereda los sesgos de los textos web enlazados desde Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para ello y no hay garantías de calidad.
- Tooling limitado: al no ser transformer, no es compatible con el ecosistema estándar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que dificulta su integración.
- Paridad a igual tamaño no resuelta: el autor reconoce que la comparación con FF14 a 2B tokens está pendiente, por lo que la superioridad frente a transformers de igual número de parámetros no está demostrada.
- Benchmarks no verificados: los resultados de perplejidad son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Modelo base SR2-NP-L8 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (dos capas con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14 (GPT-2 emparejado en parámetros): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (0,53B tokens): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
