# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun

## Resumen

SO-CODE-VTUN es un modelo de lenguaje de investigación de 76,5 millones de parámetros desarrollado por dimitarpg13 dentro de la familia SemSimula. No es un transformer: es un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin bloques de atención, que genera texto mediante dinámica de gradiente sobre una función de energía. Se entrenó sobre código Python del corpus CodeParrot Clean con exactamente 315.392.000 tokens.

El modelo es el control (sin sexto canal de contexto) de un experimento de ablación sobre "pozos muertos" en el banco de potenciales V_θ. La variante introduce una normalización unitaria de las entradas a dicho banco (unit-norm input), un parche pensado para evitar que los pozos del potencial dejen de recibir gradiente y colapsen. El resultado es negativo: la normalización cuesta un 5,8 % de perplejidad a un modelo sano (6,34 frente a 6,00 de la línea base SO-CODE), por lo que se concluye que es un remedio para modelos dañados, no un valor por defecto.

Su relevancia es metodológica: forma parte de un estudio pre-registrado con presupuesto de tokens emparejado y evaluación paso a paso, útil para investigadores que estudian alternativas no-transformer y modelos basados en energía. El modelo está orientado a investigación y no a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no-transformer, sin bloques de atención), con potencial escalar anisotrópico gaussiano, mecánica lagrangiana y métrica de Jacobi sobre geodésicas riemannianas; integrador BAOAB |
| Parametros totales | 76.572.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer: no hay bloques de atención. El modelo se formula como un sistema conservativo con un potencial escalar (anisotropic Gaussian potential) y dinámica lagrangiana, integrada mediante el esquema BAOAB sobre geodésicas riemannianas con métrica de Jacobi. El banco de pozos V_θ actúa como mecanismo de memoria contextual a través de canales de contexto; en esta variante (VTUN) cada canal de contexto se escala a norma unitaria antes de que el banco V_θ lo lea, lo que no añade parámetros (76.572.109, idénticos a SO-CODE).

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de `codeparrot/codeparrot-clean-train`, con el esquema WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos del estudio parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones están emparejadas. No se reporta RLHF ni DPO. Se auditaron fugas con el monitor SCAF (CLEAN en las 4 auditorías) y el run completó 19.250 pasos en 6,1 h con 0 activaciones del watchdog.

## Capacidades

- Generación de texto autoregresiva orientada a código Python, entrenada sobre CodeParrot Clean.
- Modelado de lenguaje y evaluación por perplejidad en bloques de 512 tokens.
- Investigación de mecanismos: ablación de canales de contexto, diagnóstico de pozos del potencial V_θ y coste de eliminación de acoplamientos.
- Estudio pre-registrado con presupuesto de tokens emparejado y comparación paso a paso frente a variantes del mismo diseño.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio y modo de razonamiento (thinking): no disponible.

## Casos de uso

- Reproducción de experimentos de ablación: sirve como control emparejado de la línea base SO-CODE para medir el efecto aislado de la normalización unitaria de entradas a V_θ sin cambiar el número de parámetros ni los tokens de entrenamiento.
- Investigación de modelos no-transformer: permite estudiar la viabilidad de modelos de lenguaje basados en energía y mecánica lagrangiana frente a arquitecturas con atención clásica en tareas de código.
- Diagnóstico de "pozos muertos": el modelo se usa para validar métricas de ocupación y coste de eliminación de acoplamientos en el banco de potenciales V_θ.
- Evaluación comparativa de perplejidad en código Python: referencia reproducible sobre los primeros 2M de tokens de validación de CodeParrot Clean con un split a nivel de fichero.
- Docencia y formación en física computacional aplicada a machine learning: ejemplo de integrador BAOAB y geodésicas riemannianas con métrica de Jacobi.
- Validación de protocolos pre-registrados: caso práctico de predicciones registradas antes del run y puntuadas a posteriori (VU1-VU4), útil para metodología de registro de hipótesis.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, estabilizado) | CodeParrot clean (Python), validacion | 6,3418 |
| Perplejidad mejor (paso 18.000) | CodeParrot clean (Python), validacion | 6,23 |

La perplejidad estabilizada es la media de las evaluaciones de los pasos 18.000, 18.500 y 19.000 (6,23; 6,37; 6,43) sobre los primeros 2M de tokens de validación. Comparaciones dentro del estudio:

| Modelo | Canales de contexto | Cambio | Pozos capa 1 | Perplejidad | Frente a SO-CODE |
|---|---|---|---|---|---|
| SO-CODE (línea base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6 % |
| screen B | 6 | LR de V_θ × 0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR | 5 | LR de V_θ × 0,25 | vivos | 6,09 | +1,6 % |
| screen A | 6 | entrada unit-norm a V_θ | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (este modelo) | 5 | entrada unit-norm a V_θ | vivos | 6,34 | +5,8 % |

Un GPT-2 emparejado sobre los mismos tokens de código se estabiliza en 4,96. Predicciones pre-registradas (VU1-VU4): VU1, VU2 y VU3 falladas (coste +5,8 %, brecha emparejada +0,056 nats frente a +0,015 nats previsto, coste de eliminación 0,25 y +83 % frente a lo predicho); VU4 acertada (0,473 nats frente a umbral de 0,45).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 76,5M de parámetros en FP32 (≈0,3 GB de pesos, según el tamaño del repo) la inferencia cabría holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponibles; el tamaño del modelo no exige aceleradores de centro de datos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; el autor no publica soluciones de inferencia específicas.
- Opciones de despliegue: la model card utiliza la librería `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (19.250 pasos en 6,1 h).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Perplejidad (CodeParrot valid.) | Licencia |
|---|---|---|---|---|---|
| SO-CODE-VTUN (este) | 76.572.109 | Conservativa, sin atencion | No disponible (bloques 512) | 6,34 | CC-BY-4.0 |
| SO-CODE | 76.572.109 | Conservativa, sin atencion | No disponible | 6,00 | No indicada |
| screen A (SO-CODE-XI6-VTUN) | No disponible | Conservativa, 6 canales | No disponible | 5,95 | No indicada |
| GPT-2 emparejado | No disponible | Transformer | No disponible | 4,96 | No indicada |

Las variantes SO-CODE comparten exactamente el mismo presupuesto de tokens y largura del run, por lo que la comparación es directa. El GPT-2 emparejado, entrenado sobre los mismos tokens de código, obtiene una perplejidad sensiblemente mejor (4,96), lo que refleja la desventaja de las arquitecturas conservativas en esta tarea.

## Limitaciones y advertencias

- Resultado negativo por diseño: la normalización unitaria empeora la perplejidad un 5,8 % frente a la línea base; no debe adoptarse como configuración por defecto.
- Las métricas declaradas en el `model-index` están marcadas como no verificadas (`verified: false`).
- Modelo puramente de investigación, entrenado solo con código Python en inglés; no cubre otros dominios ni idiomas.
- Riesgo de alucinación y calidad de generación: la perplejidad de 6,34 es peor que la de un GPT-2 emparejado (4,96); el uso como generador en producción no está justificado.
- No se documentan sesgos, procedimiento de tokenización, tamaño de vocabulario ni longitud de contexto soportada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no cuenta con filtros de seguridad ni evaluaciones de uso responsable.
- La model card reporta varias hipótesis pre-registradas falladas (VU1-VU3); las conclusiones del estudio deben interpretarse con esa cautela.

## Enlaces

- [Hugging Face: dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun)
- [Colección: Semantic Simulation Gen 3 — Dead Wells in the V Bank](https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3)
- [SO-CODE (línea base)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2)
- [SO-CODE-VTLR](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25)
- [Screen A](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun)
- [Screen B](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25)
- [Nota de análisis: Dead_Wells_in_the_Joint_V_theta_Bank.md](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md)
- [Pre-registro: Code_Dead_Wells_and_Screens.md](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md)
- [Celdas de diagnóstico de la escalera](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md)
- [Costes de eliminación de acoplamientos](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md)
- [Experimentos de refinamiento y gates](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md)
- [Repositorio metodológico: semsimula-paper](https://github.com/dimitarpg13/semsimula-paper)
