# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6` es un modelo de lenguaje experimental desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de investigación que explora modelos de lenguaje conservativos (basados en potencial escalar y mecánica lagrangiana) como alternativa a la arquitectura transformer. Este modelo concreto es un brazo del "well screen" de la generación 3: sustituye el banco de pozos de SR2 (8 pozos de rango 4, 32 direcciones) por 2 pozos de rango 6 (12 direcciones), reduciendo los parámetros del potencial V_θ de 35,4M a 11,8M.

El modelo tiene 52.955.336 parámetros totales, 2 capas, dimensión 384, y se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo que el resto de modelos de la escalera. Su relevancia radica en que permite aislar el efecto del tamaño del banco de pozos sobre la perplejidad final: el resultado (PPL 65,12) queda un 11,7% por encima del SR2 completo (58,32), lo que sugiere que reducir el banco degrada el rendimiento de forma consistente desde fases tempranas del entrenamiento.

Es un modelo de investigación, no un modelo de producción: su interés es científico (ablación de mecanismos pre-registrada) y su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo con potencial escalar V_θ y banco de pozos (2 pozos × rango 6, 12 direcciones); integrador exacto de osciladores amortiguados (BAOAB/CFC), formulación en espacio de Fock |
| Parametros totales | 52.955.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos: en lugar de atención, la dinámica del token se define mediante un potencial escalar V_θ que empuja el estado a lo largo de un conjunto de direcciones (el "banco de pozos"). En esta variante concreta, el banco tiene 2 pozos de rango 6, es decir, V_θ actúa sobre 12 direcciones en lugar de las 32 de SR2 (8 pozos de rango 4). Los modos rígidos se integran como osciladores amortiguados exactos (integrador BAOAB con CFC), lo que da lugar a una inferencia de memoria constante y sin atención. La formulación incluye geometría riemanniana (geodésicas, métrica de Jacobi) y un potencial gaussiano anisotrópico.

El entrenamiento se realizó sobre OpenWebText (Skylion007/openwebtext) con 532.480.000 tokens exactos (32.500 pasos × 32 de batch × 512 de bloque), el mismo corpus, tokenizador, semilla y lotes de validación que el resto de la escalera. El run no tuvo pasos saltados; la norma global del gradiente superó 1,0 en 7 de 650 pasos registrados, todos en el warm-up (pasos 300–700, máximo 1,45). Se entrenó en 7,85 h sobre una A100 80 GB (0,87 s por paso), con pico de memoria de 29,4 GB en entrenamiento y 28,8 GB en evaluación. Las predicciones KS6–KS9 y A1 se pre-registraron antes de entrenar; KS6, KS7 y KS8 fallaron y KS9 y A1 acertaron.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), con contexto de 512 tokens.
- Modelo de investigación orientado a ablación de mecanismos; no se documentan capacidades de razonamiento, código o matemáticas más allá de la generación de lenguaje.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- Sin modo de pensamiento, visión ni audio.
- Inferencia de memoria constante y sin atención (ventaja estructural de la arquitectura).
- Integrador exacto de osciladores amortiguados (BAOAB/CFC) y formulación conservativa completa.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos en la escalera de ablación pre-registrada para estudiar cómo el tamaño del banco de pozos afecta a la perplejidad; se usaría cargando los pesos PyTorch y evaluando sobre los mismos lotes de validación de OpenWebText.
- Reproducción de experimentos de física computacional aplicada a LM: permite verificar el integrador BAOAB/CFC y la formulación lagrangiana en un caso concreto con presupuesto de tokens fijo (532,48M) y métricas publicadas.
- Estudio de eficiencia de memoria en inferencia: al ser attention-free y de memoria constante, es adecuado para analizar el coste de inferencia frente a transformers de tamaño comparable en entornos con VRAM limitada.
- Benchmark de perplejidad en OpenWebText: con PPL de validación 65,12 en bloque 512, sirve como referencia para comparar variantes del banco de pozos (SR2, K4-R6, SR2-L1) bajo el mismo protocolo.
- Docencia y divulgación sobre modelos basados en energía: su formulación (potencial escalar, pozos, geodésicas) lo hace útil para explicar EBM y mecánica lagrangiana aplicada a generación de texto.
- Ablación de mecanismos con lecturas de eliminación: el modelo permite reproducir las lecturas de "removal" publicadas (por ejemplo, mantener solo el pozo más fuerte en la capa 0 produce +495% de perplejidad), útiles para estudiar qué componentes del banco sostienen el rendimiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, settled) | 65,12 |
| Detalle del settled | Media de las tres últimas evaluaciones de 500 pasos en bloque 512 (65,09; 65,12; 65,16) |
| Mejor perplejidad | 63,07 en el paso 31.000 |

Comparación publicada en la model card (mismo presupuesto de tokens, corpus y lotes de validación):

| Modelo | Pozos × rango | Direcciones | Parámetros V_θ | PPL settled | Frente a SR2 | Frente a GPT-2 |
|---|---|---|---|---|---|---|
| Este modelo (K2-R6) | 2 × 6 | 12 | 11.810.306 | 65,12 | +11,7% | 1,307× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | — | 1,171× |
| K4-R6 (Gen 3) | 4 × 6 | 24 | 23.616.772 | 59,61 | +9,2% | 1,197× |
| SR2-L1 (Gen 3) | 8 × 4 | 32 | 35.425.160 | 69,15 | −5,8% | 1,388× |
| gpt2-matched | — | — | — | 49,81 | +30,7% | 1,000× |

Evolución de la perplejidad de validación por pasos (mismos lotes):

| Paso | Fase | SR2 | K4-R6 | Este modelo |
|---:|---|---:|---:|---:|
| 2.000 | estable | 152,73 | 152,90 | 157,81 |
| 5.000 | estable | 108,36 | 107,17 | 113,86 |
| 10.000 | estable | 85,96 | 82,84 | 92,23 |
| 21.000 | inicio de decay | 70,94 | 71,44 | 77,99 |
| 28.000 | decay | 60,72 | 61,73 | 67,40 |
| settled (31.500–32.500) | — | 58,32 | 59,61 | 65,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,4 GB y el entrenamiento usó 29,4 GB de pico en A100 80 GB (evaluación 28,8 GB), pero no se detalla el consumo de inferencia en otros formatos.
- GPU recomendadas: A100 80 GB (usada por el autor para entrenar, 0,87 s por paso); no se publican requisitos para otras GPU.
- Cabe en GPU consumer: no disponible (no se documenta cuantización ni despliegue en consumer).
- Opciones de despliegue: PyTorch (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (7,85 h para 32.500 pasos en una A100 80 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (K2-R6) | 52.955.336 | 512 | 65,12 | CC-BY-4.0 | Hugging Face (pesos PyTorch, 0,4 GB) |
| SR2 (Gen 3) | 76.572.110 (52.955.336 + 23.616.774) | 512 | 58,32 | CC-BY-4.0 | Hugging Face |
| K4-R6 (Gen 3) | 76.572.108 (estimado) | 512 | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2-L1 (Gen 3) | 52.955.336 (estimado) | 512 | 69,15 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | No disponible |

Nota: los parámetros de SR2 y K4-R6 se derivan de la diferencia publicada ("52.955.336 parámetros, 23.616.774 menos que SR2"); el resto de cifras de parámetros son estimaciones basadas en la misma tabla de la model card. No se dispone de comparativas con modelos externos a la familia SemSimula.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento usa OpenWebText, con los sesgos propios de ese corpus.
- Riesgo de alucinación: inherente a un modelo de lenguaje de 53M parámetros con PPL de 65,12; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto e idioma: contexto de 512 tokens y solo inglés; no apto para tareas que requieran ventanas largas ni multilingüismo.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no hay restricciones adicionales documentadas.
- Caveat de producción: es un modelo de investigación con resultados no verificados (`verified: false` en el model-index) y con predicciones pre-registradas que fallaron (KS6, KS7, KS8). No se documentan cuantizaciones, soporte de despliegue estándar ni rendimiento fuera del protocolo de evaluación del autor.
- Las lecturas de eliminación ("removal readings") sobreestiman la pérdida de un modelo entrenado con el banco pequeño, según advierte el propio autor.
- El modelo nunca estuvo por delante de SR2 en ningún punto del entrenamiento; la brecha se abrió pronto y se ensanchó en todas las fases.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- SR2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- K4-R6 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2-L1 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del well screen: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
