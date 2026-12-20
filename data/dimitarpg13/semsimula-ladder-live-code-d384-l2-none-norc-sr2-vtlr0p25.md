# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula y etiquetado como "conservative language model" con formulación de mecánica lagrangiana. No es un transformer: se describe como un modelo sin atención (*attention-free*) basado en un potencial escalar `V_θ` y geometría riemanniana (geodésicas de Jacobi), con inferencia de memoria constante. Está entrenado específicamente sobre código Python del corpus CodeParrot.

El modelo tiene 76.572.109 parámetros (idénticos a su línea base SO-CODE) y fue entrenado exactamente con 315.392.000 tokens (19.250 pasos × 32 × 512) usando un schedule WSD. Su propósito concreto es servir como **control experimental**: aplica una tasa de aprendizaje reducida (×0,25) al banco de potenciales `V_θ` para demostrar que esta ralentización corrige el fallo de "pozos muertos" (*dead wells*) observado al añadir un sexto canal de contexto, pero que dicho sexto canal no aporta mejora real en código.

Su relevancia es puramente investigadora: forma parte de un estudio pre-registrado ("ladder study") sobre mecanismos de ablación, con experimentos pareados paso a paso contra otros modelos de la misma familia. No está pensado para uso productivo general, sino para validar hipótesis sobre estabilidad de gradientes en modelos conservativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, "conservative language model" con potencial escalar `V_θ`, mecánica lagrangiana, geometría riemanniana (geodésicas de Jacobi), banco de potenciales en espacio de Fock |
| Parámetros totales | 76.572.109 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, librería declarada); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, una línea de investigación sobre modelos de lenguaje "conservativos" que sustituyen la atención por un formalismo físico: un potencial escalar `V_θ` que define fuerzas sobre los estados, integradas mediante un esquema de dinámica de Langevin (etiquetas `baoab`, `cfc`). La arquitectura se describe como *fully-conservative*, sin atención, con memoria constante durante la inferencia, y con un banco de potenciales `V_θ` compartido entre capas. El modelo tiene 2 capas (`l2`) y un ancho `d384`, con 5 canales de contexto (frente a los 6 de las variantes XI6).

El entrenamiento usó exactamente 315.392.000 tokens sobre `codeparrot/codeparrot-clean-train`, con 19.250 pasos de tamaño de lote 32 y bloque 512. El schedule es WSD durante 16.250 pasos, seguido de 3.000 pasos a la tasa mínima. La innovación concreta de esta variante (`vtlr0p25`) es reducir la tasa de aprendizaje de `V_θ` a ×0,25 respecto a la línea base SO-CODE, manteniendo el resto del optimizador y la arquitectura sin cambios. Todos los modelos de la comparativa parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones son pareadas paso a paso. El estudio está pre-registrado con predicciones explícitas (VT1–VT4) publicadas antes del entrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada al dominio de código Python (entrenado sobre CodeParrot clean).
- Modelado de lenguaje de código: la única métrica reportada es perplejidad en validación.
- Inferencia de memoria constante, sin mecanismo de atención, lo que en principio permite secuencias largas sin crecimiento cuadrático de memoria (aunque no se reporta longitud de contexto soportada).
- No se documenta soporte de *tool calling*, *function calling*, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- **Validación de hipótesis sobre estabilidad de gradientes**: el modelo sirve como control experimental para verificar si reducir la tasa de aprendizaje de `V_θ` evita la muerte de pozos (*dead wells*) en el banco de potenciales. Es su uso principal y está documentado en el estudio pre-registrado.
- **Ablación de mecanismos en investigación de arquitecturas no-transformer**: permite comparar, con presupuesto de tokens idéntico y lotes pareados, el efecto de cambios de optimizador frente a cambios arquitectónicos (canales de contexto, normalización de entrada).
- **Reproducción de experimentos pre-registrados**: el modelo se entrenó en una única sesión de 5,98 h con 0 activaciones de watchdog y una subida máxima de pérdida de 0,074 entre pasos registrados, lo que lo hace adecuado para replicar resultados de forma controlada.
- **Estudio de modelos de lenguaje conservativos aplicados a código**: como punto de referencia para medir perplejidad en Python (6,09 en bloque 512) frente a líneas base de la misma familia y frente a un GPT-2 emparejado (4,96).
- **Análisis de coste de eliminación de acoplamiento** (*coupling removal cost*): el modelo reporta un coste de eliminación de +272 %, útil para estudiar la contribución real de los pozos de potencial en la capa 1.
- **Benchmark interno de la familia SemSimula**: sirve como término de comparación en la tabla de la colección "dead wells" junto a SO-CODE (6,00), screen A (5,95), screen B (5,98) y SO-CODE-VTUN (6,34).

## Benchmarks y rendimiento

| Modelo | Canales de contexto | LR de `V_θ` | Pozos en capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (línea base) | 5 | × 1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | × 1 | muertos | 8,55 | +42,6 % |
| screen B (fix) | 6 | × 0,25 | vivos | 5,98 | −0,3 % |
| **SO-CODE-VTLR (este modelo)** | 5 | × 0,25 | vivos | **6,09** | +1,6 % |
| screen A (segundo fix, entrada unit-norm) | 6 | × 1 | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (control del segundo fix) | 5 | × 1 | vivos | 6,34 | +5,8 % |
| GPT-2 emparejado (mismos tokens de código) | — | — | — | 4,96 | — |

Métrica oficial declarada en el `model-index`: perplejidad de validación **6,0882** en bloque 512, media de las tres evaluaciones de 500 pasos en el paso final (valores individuales: 5,96 en paso 18.000, 6,11 en 18.500, 6,20 en 19.000; mejor 5,96). Evaluado sobre los primeros 2 M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El campo `verified` es `false`: son resultados declarados por el autor.

Verificación de predicciones pre-registradas: VT1 (asentarse en ±2 % de SO-CODE) → HIT, +1,6 %; VT2 (más de 5 % por delante en el paso 3.000) → HIT, −12,7 %; VT3 (pozos de capa 1 vivos) → HIT, ratio al pozo más cercano ≤ 1,03 en siete checkpoints, coste de eliminación +272 %; VT4 (screen B y este modelo dentro de ±2 %) → HIT, −1,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,57 M de parámetros, en FP32 ocuparía aproximadamente 306 MB de pesos; en FP16 unos 153 MB; en cuantización de 8 bits unos 77 MB (estimación derivada del tamaño, no reportada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (0,3 GB) y el número de parámetros; no confirmado por el autor.
- Opciones de despliegue: el modelo declara `library_name: pytorch` y pipeline `text-generation`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no-transformer y attention-free, es probable que no sea compatible con los runtimes estándar de inferencia.
- Latencia y throughput: no disponibles. El único dato de tiempo es el entrenamiento (19.250 pasos en 5,98 h en una sesión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SO-CODE-VTLR (este modelo) | 76.572.109 | No disponible | 6,09 | CC-BY-4.0 | Hugging Face |
| SO-CODE (línea base) | 76.572.109 | No disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| screen B (XI6 con LR reducida) | No disponible | No disponible | 5,98 | CC-BY-4.0 | Hugging Face |
| screen A (XI6 con entrada unit-norm) | No disponible | No disponible | 5,95 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | No disponible | No disponible | 4,96 | No disponible | No disponible |

La comparativa relevante es interna a la familia SemSimula, ya que no hay modelos externos comparables con la misma arquitectura conservativa. Frente a un GPT-2 emparejado en tokens, la familia SemSimula queda claramente por detrás en perplejidad (6,09 frente a 4,96).

## Limitaciones y advertencias

- **Modelo de investigación, no de producción**: su propósito es servir como control en un estudio de ablación; no está optimizado para calidad de generación ni para tareas reales.
- **Rendimiento inferior a líneas base convencionales**: perplejidad de 6,09 frente a 4,96 de un GPT-2 emparejado en los mismos tokens.
- **Solo inglés y solo código Python**: el entrenamiento se limita a CodeParrot clean; no hay evidencia de capacidad multilingüe ni de dominio general.
- **Riesgo de alucinación**: no evaluado ni documentado; al ser un modelo de lenguaje pequeño entrenado en un dominio estrecho, la generación libre fuera de distribución es poco fiable.
- **Longitud de contexto no documentada**: las evaluaciones usan bloques de 512 tokens; no se especifica la ventana máxima soportada.
- **Compatibilidad de despliegue limitada**: arquitectura no-transformer y attention-free; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero el modelo no está validado para aplicaciones productivas.
- **Resultados no verificados**: el `model-index` marca `verified: false`; los datos son declarados por el autor.
- **Dependencia de la familia experimental**: los pozos de potencial pueden morir durante el entrenamiento (fenómeno documentado en XI6-CODE); este modelo concreto mantiene los pozos vivos, pero la estabilidad depende del ajuste de la tasa de aprendizaje.
- **Tamaño de repo de 0,3 GB** frente a 76,57 M de parámetros: el repositorio incluye artefactos adicionales no detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Línea base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- screen B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de análisis "Dead_Wells_in_the_Joint_V_theta_Bank.md": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro "Code_Dead_Wells_and_Screens.md": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Nota "Coupling_Removal_Costs_CD.md": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
