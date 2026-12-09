# bethelhall/formafin

## Resumen

FormaFin es un adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct desarrollado por bethelhall que traduce cláusulas de covenants financieros (loan covenants) a fórmulas SMT-LIB2. El modelo no responde directamente sobre el cumplimiento, sino que genera una fórmula formal que un solver SMT como Z3 evalúa contra el certificado de cumplimiento del prestatario para decidir si se cumple el covenant, el margen de beneficios y la capacidad de deuda. Se trata, por tanto, de un caso de autoformalización aplicada al dominio financiero.

La relevancia del modelo reside en su tamano: al ser un adaptador de 7B de parámetros sobre un modelo base abierto, puede ejecutarse en una sola GPU, lo que permite mantener las cifras confidenciales dentro de la infraestructura de la entidad. El entrenamiento combina destilación supervisada sobre 789 fórmulas generadas por un modelo profesor y refinamiento con GRPO sobre 828 cláusulas adicionales sin fórmulas de referencia, usando como recompensa la proporción de tests del solver superados.

El modelo se publica bajo licencia MIT y solo declara soporte para inglés. FormaFin se posiciona como un artefacto de investigación para la formalización y verificación automática de covenants, no como asesoramiento financiero o legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parámetros totales | 7B (modelo base); tamano del adaptador no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo usa bfloat16) |
| Idiomas soportados | en |
| Licencia | MIT (adaptador); modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

FormaFin es un adaptador PEFT de tipo LoRA montado sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. El adaptador modifica el comportamiento del modelo base para que, dado un texto de cláusula de covenant y una lista exacta de parámetros, genere una directiva `set-logic` y una función `define-fun` llamada `covenant_holds` que devuelve un booleano. La lógica puede expresarse en QF_NRA, QF_LIA o QF_LRA según lo requiera la cláusula, e incluye comparaciones con `test_date` en formato entero YYYYMMDD para umbrales que varían en el tiempo.

El entrenamiento se realizó en dos fases: primero, ajuste supervisado sobre 789 fórmulas escritas por un modelo profesor y filtradas por validez; después, aprendizaje por refuerzo con GRPO sobre 828 cláusulas adicionales sin fórmulas de referencia. La recompensa es 0,3 + 0,7 × (proporción de tests del solver superados), y se asigna 0 a las fórmulas que no parsean con los parámetros exigidos. Los tests comprueban cada límite declarado en la cláusula justo por debajo, en y justo por encima del umbral, en distintas fechas y condiciones. El repositorio incluye varios adaptadores entrenados con semillas distintas (s42, s43, s44) y directorios `training/` con la configuración y los logs de recompensa.

## Capacidades

- Autoformalización de cláusulas de covenants financieros a SMT-LIB2.
- Generación de funciones `covenant_holds` con firma de parámetros estricta (uno `Real` por partida del certificado, `test_date` como `Int` y un `Bool` por condición).
- Razonamiento sobre umbrales que varían en el tiempo mediante comparaciones con `test_date`.
- Selección de la lógica SMT adecuada (QF_NRA, QF_LIA, QF_LRA).
- Integración con Z3 para la verificación automática del cumplimiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no disponible (no se documentan modo thinking, visión ni audio).

## Casos de uso

- Verificación automática de covenants en certificados de cumplimiento: el modelo genera la fórmula SMT a partir de la cláusula y Z3 la evalúa contra las cifras reportadas por el prestatario, devolviendo cumplimiento o incumplimiento con trazabilidad formal.
- Cálculo del margen de beneficios (earnings cushion): al formalizar el covenant, el solver puede determinar cuánto margen queda antes de incumplir, útil para el seguimiento continuo de la cartera de préstamos.
- Estimación de capacidad de deuda: la fórmula formal permite consultar al solver qué nivel de deuda adicional mantendría el cumplimiento, apoyando decisiones de refinanciación.
- Auditoría interna y revisión de contratos: el equipo legal o de riesgos puede contrastar la lectura humana de una cláusula con la fórmula formal generada, detectando ambigüedades.
- Despliegue en infraestructura propia para datos confidenciales: al caber en una sola GPU, las cifras del prestatario no salen de la entidad, lo que encaja con requisitos de confidencialidad financiera.
- Investigación en autoformalización: sirve como banco de pruebas para estudiar destilación más GRPO en dominios con verificación formal objetiva.
- Generación de tests de regresión sobre cláusulas: las fórmulas generadas pueden reutilizarse para construir conjuntos de pruebas automáticas en pipelines de validación de contratos.

## Benchmarks y rendimiento

Precisión sobre 143 covenants reservados (2.527 preguntas), promediada sobre covenants y tres semillas de entrenamiento:

| Modelo | Precisión (%) |
|---|---|
| Qwen2.5-Coder-7B respondiendo directamente | 64,8 |
| Llama-3.3-70B (4-bit) respondiendo directamente | 79,1 |
| Qwen2.5-Coder-32B respondiendo directamente | 85,8 |
| Qwen3.8-27B respondiendo directamente | 88,8 |
| FormaFin (Qwen2.5-Coder-7B) + Z3 | 94,8 ± 1,0 |

Precisión por adaptador y modelo base:

| Carpeta | Modelo base | Precisión (%) |
|---|---|---|
| `rl_sched_s42` (por defecto), `_s43`, `_s44` | Qwen2.5-Coder-7B-Instruct | 93,8 / 94,9 / 95,9 |
| `llama_rl_sched_s42`, `_s43`, `_s44` | Llama-3.1-8B-Instruct | 96,9 / 97,8 / 95,7 |
| `mistral_rl_sched_s42`, `_s43`, `_s44` | Mistral-7B-Instruct-v0.3 | 91,1 / 93,2 / 93,6 |
| `sft789` (solo SFT) | Qwen2.5-Coder-7B-Instruct | 85,8 |
| `rl_v2_s42`, `_s43`, `_s44` | Qwen2.5-Coder-7B-Instruct | 95,0 / 96,2 / 93,8 |
| `rl_v1` (sin comprobación de parámetros) | Qwen2.5-Coder-7B-Instruct | 58,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo usa bfloat16 con `device_map="auto"`, lo que para un modelo de 7B implica del orden de 14-16 GB de pesos, más memoria para el adaptador y el contexto.
- GPU recomendadas: una sola GPU es suficiente según el autor; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado; un modelo de 7B en bfloat16 encaja ajustadamente en GPUs de 16-24 GB, pero el autor no lo declara.
- Opciones de despliegue: transformers + peft (documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FormaFin (Qwen2.5-Coder-7B) + Z3 | 7B + adaptador | no disponible | 94,8 ± 1,0 | MIT (adaptador) | Hugging Face |
| Qwen2.5-Coder-7B directo | 7B | no disponible | 64,8 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B directo | 32B | no disponible | 85,8 | Apache 2.0 | Hugging Face |
| Llama-3.3-70B (4-bit) directo | 70B | no disponible | 79,1 | Llama 3.1 Community License | Hugging Face |

La comparación no es estrictamente equivalente: los modelos de la tabla responden directamente, mientras que FormaFin genera una fórmula que verifica Z3. No se han identificado otros adaptadores de autoformalización de covenants comparables en la información disponible.

## Limitaciones y advertencias

- Los certificados del benchmark son construidos y las referencias son lecturas concordantes de dos LLM, no anotaciones de expertos.
- El modelo toma cada partida como un importe reportado y no aplica las definiciones del contrato a estados financieros en bruto.
- Las fórmulas deben revisarse antes de su uso; es un artefacto de investigación, no asesoramiento financiero ni legal.
- Riesgo de alucinación en la generación de fórmulas: si la fórmula no parsea con los parámetros exigidos, la recompensa es cero, pero en producción puede producirse una fórmula sintácticamente válida y semánticamente incorrecta.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- La licencia MIT cubre el adaptador; los modelos base conservan sus propios términos (Apache 2.0 para Qwen2.5-Coder y Mistral, Llama 3.1 Community License para Llama).
- Las cláusulas de entrenamiento provienen del corpus de acuerdos de préstamo de Ganglmair y Wardlaw (CC BY 4.0).
- No se documentan sesgos específicos ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/bethelhall/formafin
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Corpus de acuerdos de préstamo de Ganglmair y Wardlaw (CC BY 4.0): no disponible como enlace directo en la información proporcionada
- Z3 solver (`pip install z3-solver`): no disponible como enlace directo en la información proporcionada
