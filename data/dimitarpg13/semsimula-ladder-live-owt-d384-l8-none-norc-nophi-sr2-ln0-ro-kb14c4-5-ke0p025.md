# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "semsimula" (Semantic Simulation, generación 3). No es un transformer: se trata de un modelo de lenguaje conservativo (scalar-potential, lagrangian-mechanics) sin atención, entrenado sobre OpenWebText, que representa la profundidad de cómputo como una caminata integrada numéricamente sobre las capas 1 a 7 (la capa 0 mantiene un único paso entrenado).

El modelo es el brazo experimental "KB-KE" del estudio de escalera (ladder study) de profundidad variable: parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y entrena hasta el paso 32.500 añadiendo una penalización de energía cinética (λ = 0,025) al pase fino de la caminata. El objetivo del experimento es comprobar si dicha penalización hace que las caminatas gruesas (4 o 5 pasos) se acerquen más a la caminata fina (14 pasos), es decir, si "afila el mando de profundidad".

El resultado publicado es que la penalización actúa según la teoría (reduce la energía cinética un tercio y acerca las caminatas gruesas a la fina entre un 15 y un 21 %), pero no mejora el mando: todos los recuentos de pasos excepto 7 son entre 0,002 y 0,004 nats peores que el brazo KB de referencia. Por eso el autor recomienda usar arm KB para uso real y publica este modelo como registro del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención (scalar-potential, lagrangian mechanics, integrador exacto BAOAB en espacio de Fock) |
| Parametros totales | no disponible (dimensión d=384 y 8 capas según el identificador; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoint PyTorch (librería pytorch); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,3 GB |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Metrica | perplexity |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con geometría riemanniana (geodésicas de Riemann, métrica de Jacobi) y un integrador exacto tipo BAOAB. No emplea atención ni bloques transformer. La profundidad es una variable continua: la capa 0 aplica un paso entrenado y las capas 1 a 7 se recorren en N pasos (atributo `depth_walk`), de modo que N = 7 reproduce la caminata del modelo base SR2-NP-L8-LN0. El identificador indica d=384, 8 capas, sin LayerNorm (ln0), sin par-force (nophi), sin recorte (norc) y con potencial gaussiano anisotrópico.

El entrenamiento parte del checkpoint de SR2-NP-L8-LN0 en el paso 22.500 y continúa hasta el paso 32.500 sobre los mismos lotes, con presupuesto de tokens emparejado (matched-token-budget). En cada paso de optimizador se recorre cada lote dos veces: una caminata fina de 14 pasos con la pérdida de lenguaje más λ·E, donde E = Σ‖Δh‖² / (d·τ) promediado sobre tokens con λ = 0,025, y una caminata gruesa de 4 o 5 pasos con 0,3 veces su propia pérdida más la divergencia KL respecto a la caminata fina. La innovación destacable es precisamente esta penalización de energía cinética, inspirada en la regularización de flujos continuos para abaratar su integración (Finlay et al., ICML 2020).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Razonamiento de lenguaje modelado mediante simulación física conservativa, no mediante atención.
- Profundidad de cómputo ajustable en inferencia mediante el atributo `depth_walk` (N pasos sobre las capas 1 a 7).
- Integrador exacto con re-codificación de velocidad (`reencode_velocity = True` por defecto; la caminata es incorrecta sin ella).
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve para estudiar si los modelos conservativos sin atención pueden modelar lenguaje y cómo se comporta la perplejidad al variar la profundidad de integración.
- Estudios de ablación de mecanismos: comparar este brazo (KB-KE) con arm KB y SR2-NP-L8-LN0 permite aislar el efecto de la penalización de energía cinética sobre la caminata de capas.
- Análisis de eficiencia de cómputo adaptativo: con `depth_walk` se puede evaluar el compromiso entre número de pasos (4, 5, 7, 10, 14, 21, 28) y perplejidad (de 49,48 a 48,84 en el mejor checkpoint), útil para investigar early-exit y cómputo variable.
- Reproducción de experimentos pre-registrados: el modelo documenta tres predicciones registradas de antemano, por lo que es adecuado para validar metodologías de ciencia reproducible en ML.
- Docencia y divulgación de modelos basados en energía: ilustra cómo se entrena y evalúa un energy-based language model con integradores simplécticos.
- Línea base para futuros desarrollos de la familia semsimula: permite comparar nuevas variantes de potencial, métrica o integrador contra un punto de referencia con métricas publicadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el mejor checkpoint (paso 31.000), evaluados en CPU sobre 12 lotes de 4 × 512 tokens de validación (celda 6b-7 del cuaderno de diagnóstico). La métrica es perplejidad (menor es mejor) y la energía cinética E.

| Pasos N sobre capas 1-7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, perplejidad | 49,48 | 49,09 | 49,64 | 48,84 | 48,84 | 48,93 | 48,98 |
| Arm KB, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| Este modelo por encima de arm KB (nats) | 0,0022 | 0,0026 | 0,0004 | 0,0033 | 0,0034 | 0,0036 | 0,0035 |
| Este modelo por encima de SR2-NP-L8-LN0 a 7 pasos (nats) | 0,018 | 0,010 | 0,022 | 0,005 | 0,005 | 0,007 | 0,008 |
| Este modelo, energía cinética | 0,441 | 0,452 | 0,425 | 0,468 | 0,463 | 0,439 | 0,432 |
| Arm KB, energía cinética | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |

Brecha respecto a la caminata propia de 14 pasos, en nats:

| Pasos | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo | 0,0082 | 0,0164 | 0,0028 | 0,0010 | 0,0001 | 0,0002 |
| Arm KB | 0,0110 | 0,0194 | 0,0035 | 0,0016 | 0,0002 | 0,0003 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el checkpoint en precisión nativa cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; el autor evaluó las caminatas en CPU, por lo que el modelo es ejecutable sin GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, dado el tamaño del repositorio.
- Opciones de despliegue: PyTorch (librería declarada); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser una arquitectura no-transformer con integrador propio.
- Latencia y throughput estimados: no disponibles; la evaluación publicada se realizó en CPU sobre lotes de 4 × 512 tokens, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (14 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (KB-KE) | no disponible (d=384, 8 capas) | no disponible | 48,84 | cc-by-4.0 | Hugging Face |
| Arm KB (SR2-NP-L8-LN0-kb14c4-5) | no disponible (d=384, 8 capas) | no disponible | 48,67 | cc-by-4.0 | Hugging Face |
| SR2-NP-L8-LN0 (base) | no disponible (d=384, 8 capas) | no disponible | no disponible (solo diferencia: +0,005 nats a 10-14 pasos) | cc-by-4.0 | Hugging Face |

Los tres modelos pertenecen a la misma colección de profundidad variable del autor y comparten arquitectura; la comparación con transformers convencionales de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor recomienda usar arm KB para uso real, ya que este brazo es peor en todos los recuentos de pasos excepto 7.
- Solo inglés: el entrenamiento se realizó exclusivamente sobre OpenWebText.
- Perplejidad alta (en torno a 48-50) en comparación con modelos de lenguaje de producción, lo que indica una calidad de generación limitada.
- Riesgo de alucinación no evaluado; no hay datos de seguridad, sesgos ni filtrado.
- La profundidad `depth_walk` no se guarda con los pesos: si se deja en `None`, el modelo ejecuta la caminata entrenada de 7 pasos, que es precisamente el recuento donde el mando falla.
- `reencode_velocity` debe permanecer en `True`; en caso contrario la caminata es incorrecta.
- Sin soporte documentado de cuantización, tool calling ni despliegue en servidores de inferencia estándar.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- No se han publicado recuentos exactos de parámetros ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025
- Arm KB (modelo de referencia recomendado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Colección de profundidad variable (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Cuaderno de diagnóstico (celda 6b-7): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper LayerDrop: https://arxiv.org/abs/1909.11556
- Paper LayerSkip: https://arxiv.org/abs/2404.16710
- Referencia sobre regularización de flujos continuos (Finlay et al., ICML 2020): no disponible como enlace en la información proporcionada
