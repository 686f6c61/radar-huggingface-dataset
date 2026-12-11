# ankounabe114/gemma-4-26b-a4b-lean4-lora

## Resumen

El modelo `ankounabe114/gemma-4-26b-a4b-lean4-lora` es un adaptador LoRA sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el usuario ankounabe114 para la competición WhiteCircle Halo (pista `ft-gemma`). Su propósito es especializar el modelo base en la generación de demostraciones completas en Lean 4 a partir de un enunciado de teorema, una tarea central en la verificación formal de matemáticas asistida por IA. El adaptador se entrenó con la herramienta Halo y se distribuye con licencia Apache-2.0, heredada del modelo base.

El modelo base Gemma 4 26B-A4B es una arquitectura Mixture of Experts (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, según la nomenclatura A4B. El adaptador LoRA se aplica sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo de lenguaje, con rango 64 y alpha 128. El repositorio ocupa solo 0,1 GB, lo que refleja que únicamente contiene los pesos del adaptador, no el modelo completo.

La relevancia de esta ficha radica en que ejemplifica el patrón actual de especialización de modelos fundacionales mediante LoRA para dominios técnicos concretos (en este caso, demostración automática de teoremas), con resultados medibles en el benchmark miniF2F y un pipeline de evaluación reproducible con Lean 4.9.0-rc1 y Mathlib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26B (modelo base); adaptador LoRA de rango 64 sobre 4 proyecciones de atención |
| Parametros activos | ~4B (modelo base, nomenclatura A4B) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM; no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es multilingüe; el adaptador se especializa en Lean 4, que es un lenguaje formal) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `google/gemma-4-26B-A4B-it`, una arquitectura Mixture of Experts con 26B parámetros totales y ~4B activos. El LoRA se inserta en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del bloque de lenguaje, con rango 64, alpha 128 y dropout 0.05. No se modifica el resto de la arquitectura del modelo base.

El entrenamiento utilizó 29.681 demostraciones del dataset `ankounabe114/lean-workbook-proofs-minif2f-filtered`, construido a partir de Goedel-LM/Lean-workbook-proofs excluyendo las pruebas que coinciden con problemas de miniF2F para evitar contaminación. Se usó learning rate 1e-4 con schedule coseno, 20 pasos de warm-up, batch size 1 con 4 pasos de acumulación, filas empaquetadas a 4.096 tokens y semilla 42. El entrenamiento se realizó en una H100 en Modal (imagen `halo:hopper-1.3.0`), con 2.894 pasos en dos épocas: 3.445 s la primera y 2.905 s la segunda. La segunda época es un reinicio en caliente desde el último checkpoint de la primera, sin estado del optimizador, con el learning rate siguiendo el coseno de dos épocas desde 5e-5.

## Capacidades

- Generación de demostraciones completas en Lean 4: dado un enunciado de teorema y el archivo Lean hasta `:= by`, el modelo devuelve el archivo completo con la prueba.
- Razonamiento matemático formal: especializado en tácticas de competición y demostraciones cortas verificables por Lean.
- Salida estructurada: responde con un único bloque `lean4` sin explicación adicional, según el prompt de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.
- Capacidades multilingües: no evaluadas ni documentadas para este adaptador.

## Casos de uso

- Demostración automática de teoremas en competición: el modelo genera pruebas completas para enunciados de estilo miniF2F, verificables con Lean 4.9.0-rc1 y Mathlib, lo que permite automatizar la resolución de problemas en entornos de benchmark.
- Asistencia en formalización matemática: un investigador puede usar el adaptador para obtener una primera prueba candidata que luego revisa y refina manualmente, reduciendo el tiempo de formalización.
- Generación de datos sintéticos de entrenamiento: las pruebas generadas y verificadas por Lean pueden servir como datos adicionales para entrenar otros modelos o adaptadores de demostración.
- Integración en pipelines de CI para matemáticas formales: el adaptador puede incorporarse en un flujo que reciba enunciados, genere pruebas y las valide automáticamente con Lean, marcando las que fallan para revisión.
- Evaluación comparativa de modelos de razonamiento formal: sirve como referencia especializada para medir pass@1 en miniF2F frente a modelos generalistas o adaptadores similares.
- Educación y divulgación: permite mostrar ejemplos de pruebas formales generadas por IA y verificadas mecánicamente, útil en cursos de lógica o verificación formal.

## Benchmarks y rendimiento

Resultados en miniF2F, una prueba por problema, media de pass@1 sobre semillas de muestreo 0, 1 y 2. Una prueba se considera válida si Lean la acepta.

| Modelo | valid (244) | test (244) |
|---|---|---|
| Modelo base | 0.0833 (22, 23, 16) | 0.0792 (20, 20, 18) |
| Una época | 0.2322 (58, 56, 56) | 0.2309 (59, 58, 52) |
| Dos épocas (este adaptador) | 0.2500 (58, 63, 62) | 0.2322 (59, 55, 56) |

Configuración de evaluación: temperatura 1.0, top_p 0.95, max_tokens 4096, vLLM 0.32.0 en una H100. Verificador Lean v4.9.0-rc1 con Mathlib en el commit `2f65ba7f1a9144b20c8e7358513548e317d26de1`, límite de 300 s por prueba; solo se aceptan pruebas que dependan exclusivamente de `propext`, `Classical.choice` y `Quot.sound`, de modo que `sorry` y `native_decide` fallan. Los problemas son el archivo miniF2F de DeepSeek-Prover-V1.5 en el commit `2c4ba9119eef74d0d611f494261b2c5bae98c69a`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 26B parámetros totales y ~4B activos, por lo que en precisión completa requiere del orden de 52 GB y en cuantización de 8 bits alrededor de 26 GB, aunque estos cálculos no están confirmados en la información proporcionada.
- GPU recomendadas: el autor usó una H100 para entrenamiento y evaluación; para inferencia con vLLM se requiere una GPU con suficiente memoria para el modelo base (A100 80 GB, H100, o varias GPUs consumer con cuantización).
- Cabe en GPU consumer: no confirmado; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no hay datos que lo respalden.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=64` (ejemplo proporcionado por el autor); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | miniF2F test (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 4 26B-A4B + LoRA) | 26B totales / ~4B activos | 8192 (config. vLLM) | 0.2322 | Apache-2.0 | Hugging Face |
| Modelo base Gemma 4 26B-A4B-it | 26B totales / ~4B activos | no disponible | 0.0792 | Apache-2.0 | Hugging Face |
| DeepSeek-Prover-V1.5 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos especializados en Lean 4 en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- Una sola ejecución de entrenamiento y una sola semilla de entrenamiento; las semillas de muestreo difieren hasta en 7 pruebas de 244.
- Solo se evalúa pass@1 de prueba completa: sin búsqueda, sin reintentos y sin retroalimentación de Lean.
- Alrededor de tres cuartas partes de miniF2F quedan sin resolver, y casi todos los fallos son errores de Lean en la prueba.
- La segunda época mejoró valid en 13 pruebas de 732 y test en 1, por lo que su ganancia en test está dentro del ruido de semilla.
- Las pruebas de entrenamiento son demostraciones tácticas cortas de enunciados de estilo competición; no se mide matemática de investigación, otras versiones de Lean o Mathlib, ni otros prompts.
- De las pruebas de entrenamiento, solo 50 muestreadas se rechequearon en el entorno de evaluación de Lean (49 pasaron, 1 agotó el tiempo); el resto no se rechequeó.
- Riesgo de alucinación: el modelo puede generar pruebas sintácticamente plausibles pero inválidas; la verificación con Lean es imprescindible.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones y sesgos del modelo base, no documentados aquí.
- No se documentan sesgos conocidos ni comportamiento multilingüe del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ankounabe114/gemma-4-26b-a4b-lean4-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ankounabe114/lean-workbook-proofs-minif2f-filtered
- Writeup de la competición: https://huggingface.co/spaces/ankounabe114/gemma4-lean4-halo-writeup
- Herramienta Halo: https://github.com/whitecircle/halo
- Dataset original Goedel-LM/Lean-workbook-proofs: https://huggingface.co/datasets/Goedel-LM/Lean-workbook-proofs
- miniF2F de DeepSeek-Prover-V1.5 (commit referenciado): https://github.com/deepseek-ai/DeepSeek-Prover-V1.5
