# At1uri/active-inference-variational-engine

## Resumen

El modelo `At1uri/active-inference-variational-engine` es un artefacto de investigación publicado en Hugging Face por Ramprasad Atluri (usuario `At1uri`) que implementa un motor de inferencia activa y principio de energía libre (FEP) sobre un POMDP discreto. No es un modelo de lenguaje: es una representación serializada en `model.safetensors` de las matrices generativas de un proceso de decisión de Markov parcialmente observable (matrices A, B, C y D) junto con pesos de un codificador de reconocimiento amortizado. Su relevancia es académica: sirve como implementación de referencia para percepción variacional y planificación de políticas mediante energía libre esperada.

El artefacto contiene únicamente 357 parámetros reales (según el recuento de safetensors), lo que refleja que se trata de un POMDP de juguete con 8 estados ocultos (4 ubicaciones por 2 contextos), 5 observaciones y 4 acciones. El caso de uso demostrado en la model card es un laberinto en T (T-maze) con una señal de contexto (cue) que permite al agente resolver la incertidumbre inicial mediante exploración epistémica antes de actuar de forma pragmática.

Es relevante ahora como pieza didáctica y reproducible para quienes trabajan con inferencia activa, ya que expone de forma explícita las identidades matemáticas (energía libre variacional como cota superior del log-evidence, energía libre esperada como suma de riesgo pragmático y ambigüedad sensorial) y permite verificar numéricamente dichas identidades. No debe confundirse con un LLM ni usarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | POMDP discreto generativo con inferencia variacional y planificación por energía libre esperada (no es un transformer ni un modelo neuronal de lenguaje) |
| Parametros totales | 357 (recuento real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el estado es un POMDP de 8 estados ocultos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` con `pomdp.A`, `pomdp.B`, `pomdp.C`, `pomdp.D` y codificador de reconocimiento) |

## Arquitectura y entrenamiento

La arquitectura es un POMDP discreto con 8 estados ocultos (4 ubicaciones × 2 contextos), 5 observaciones y 4 acciones. El artefacto almacena las matrices generativas habituales del formalismo de inferencia activa: `A` (verosimilitud de observaciones dado estado), `B` (tensor de transición estado-acción-estado), `C` (log-preferencias previas sobre observaciones) y `D` (creencias iniciales sobre estados), además de pesos de un codificador de reconocimiento amortizado que aproxima la distribución posterior `q(s)`.

La percepción se formula como minimización de la energía libre variacional `F[q,o] = KL[q(s)||p(s)] - E_q[ln p(o|s)]`, que es una cota superior exacta del log-evidence negativo (surprisal). La selección de acción minimiza la energía libre esperada `G(π) = KL[q(o|π)||p_pref(o)] + E_q[H(p(o|s))]`, unificando riesgo pragmático y ambigüedad sensorial (exploración epistémica). La model card no documenta un proceso de entrenamiento supervisado con tokens ni RLHF/DPO: los parámetros son las matrices del POMDP y los pesos del codificador de reconocimiento, presumiblemente calibrados o ajustados para el benchmark declarado. No se especifica el número de tokens de entrenamiento ni la composición del dataset, porque no aplica a un modelo de este tipo.

## Capacidades

- Inferencia de estados ocultos mediante minimización de energía libre variacional (percepción).
- Selección de políticas mediante energía libre esperada, combinando riesgo pragmático y ganancia de información epistémica.
- Exploración epistémica dirigida: en el T-maze demostrado, el agente elige `VisitCue` (G = +2.6454) frente a brazos ciegos (G = +3.0449) para reducir la incertidumbre antes de actuar.
- Actualización de creencias tras observación: colapso de entropía posterior de 0.693 a 0.199 nats tras la señal de contexto.
- Verificación numérica de la identidad VFE-ELBO (error 0.00e+00 en el benchmark declarado).
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües, de visión, audio o thinking mode.

## Casos de uso

- Docencia e investigación en inferencia activa: el artefacto permite reproducir paso a paso la percepción variacional y la planificación por energía libre esperada en un POMDP pequeño, sirviendo como material de laboratorio verificable.
- Validación de implementaciones propias: al exponer matrices A, B, C y D y un codificador de reconocimiento, se puede comparar la identidad VFE-ELBO y el colapso de entropía con una implementación alternativa para detectar errores numéricos.
- Prototipado de agentes con exploración epistémica: el patrón `select_action(..., epistemic_weight=1.0)` es reutilizable como esqueleto para agentes que deban decidir cuándo explorar antes de explotar en entornos discretos.
- Benchmark de referencia para energía libre: el dataset `At1uri/free-energy-active-inference-benchmarks` y las métricas declaradas permiten integrar el motor en suites de evaluación de algoritmos FEP.
- Simulación de T-maze y tareas de navegación con contexto: el POMDP de 8 estados y 4 acciones es directamente reutilizable para experimentos de navegación con señal de contexto.
- Reproducibilidad de resultados publicados: al ser MIT y de tamaño mínimo (0.0 GB), se puede versionar y distribuir junto con artículos o cuadernos sin coste de infraestructura.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Tarea / dataset | Valor |
|---|---|---|
| VFE ELBO Identity Error \|F - (KL + Surprisal)\| (MAE) | POMDP Variational Inference & Policy Planning / `At1uri/free-energy-active-inference-benchmarks` | 0 |
| Stochastic Matrix Column Error (B) (MAE) | misma tarea y dataset | 0 |
| Post-Cue Entropy Reduction (nats) | misma tarea y dataset | 0.199 |

La model card añade datos cualitativos: `F = 1.0169 ≥ F* = 0.6931 ≡ -ln p(o)` y selección de `VisitCue` (G = +2.6454) frente a brazos ciegos (G = +3.0449). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a un modelo de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el repositorio ocupa 0.0 GB y el modelo tiene 357 parámetros.
- GPU recomendadas: no requiere GPU; ejecutable en CPU.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (incluido un portátil básico o un contenedor ligero).
- Opciones de despliegue: carga directa con `safetensors` y el módulo `active_inference_model.ActiveInferenceEngine` mostrado en la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican).
- Latencia y throughput: no disponibles; por el tamaño, la latencia vendrá dominada por el código Python de inferencia y no por el cómputo de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `At1uri/active-inference-variational-engine` | 357 | no aplica | POMDP + FEP | MIT | Hugging Face |
| Implementaciones de referencia de inferencia activa (p. ej. `pymdp`/`inferactively-pymdp`) | no disponible | no aplica | POMDP + FEP | MIT (según proyecto) | PyPI / GitHub |
| Librerías de agentes FEP genéricas | no disponible | no aplica | FEP | variable | GitHub |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas; la comparación es funcional, no de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona sobre lenguaje natural, no soporta tool calling ni agentes multi-paso en el sentido de un LLM.
- El POMDP es de juguete (8 estados, 5 observaciones, 4 acciones); no generaliza a entornos de mayor dimensionalidad sin rediseñar las matrices.
- Los resultados del model-index están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como reproducibles por terceros, no como validados de forma independiente.
- No se documentan sesgos, pero al ser un artefacto sintético y determinista, las preocupaciones habituales de sesgo de LLM no aplican; el riesgo principal es de mala interpretación de su alcance.
- Riesgo de alucinación: no aplica en el sentido de LLM; el riesgo es de sobreajuste a la tarea de T-maze demostrada.
- Licencia MIT: permite uso comercial y modificación con atribución; no hay restricciones adicionales documentadas.
- Para producción: no se recomienda como componente autónomo de sistemas reales sin validación adicional; su valor es didáctico y de referencia.
- No se documentan idiomas soportados ni cuantizaciones alternativas; el formato es únicamente safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/active-inference-variational-engine
- Dataset de benchmarks declarado: https://huggingface.co/datasets/At1uri/free-energy-active-inference-benchmarks
- Repositorio de referencia de inferencia activa (pymdp / inferactively-pymdp): https://github.com/infer-actively/pymdp
- No se han encontrado en la búsqueda web papers, blogs, repos ni demos adicionales asociados a este modelo concreto.
