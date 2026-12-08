# makai891124/QuatSO4-QuantumAgent-350M

## Resumen

QuatSO4-QuantumAgent-350M es un modelo de lenguaje especializado de 353.193.912 parámetros (aproximadamente 353M) desarrollado por el usuario makai891124, orientado a la ejecución de herramientas científicas y matemáticas con verificación exacta en bucle cerrado. Se construye sobre la arquitectura propietaria QuatSO4-v2, que combina un backbone de cuaterniones SO(4) con compuertas Matchgate de Clifford y canales CPTP de Bloch, entrenado sobre una base de 2.0002B tokens con Muon y AdamW en GPUs A100 de Google Cloud Vertex AI.

El modelo resuelve un problema concreto: la adquisición continua de nuevas herramientas (tool acquisition) sin degradar las capacidades previamente aprendidas. Para ello incorpora siete verificadores deterministas exactos y el motor Q-EvoEngine v2, basado en adaptadores modulares de grupo de Lie proyectados sobre el espacio nulo SVD, con rollback estricto y pruebas formales en Lean 4. Es relevante porque aborda el olvido catastrófico en agentes de herramientas con una garantía formal de cero violaciones de anclaje, un enfoque poco habitual en modelos de este tamaño.

El modelo está pensado exclusivamente para ejecución de herramientas cuánticas y matemáticas verificadas, no para generación de texto libre ni chat bilingüe general; para esos fines el autor publica un modelo compañero, QuatSO4-General-350M. Su licencia es Apache 2.0 y soporta inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | QuatSO4-v2: cuaterniones SO(4) + Cl(2d) Matchgate + CPTP Bloch-channel backbone, con verificación determinista y adaptadores de grupo de Lie |
| Parámetros totales | 353.193.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se reporta decodificación con T=16.000 en A100, pero no se especifica la ventana máxima oficial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura QuatSO4-v2 sustituye el backbone transformer convencional por una combinación de álgebra de cuaterniones en SO(4), compuertas Matchgate sobre el álgebra de Clifford Cl(2d) y canales CPTP de Bloch. Esta elección busca que el modelo respete restricciones físicas cuánticas de forma nativa, algo que el autor audita explícitamente con una prueba de "physicality" (CPTP, Matchgate, SO(4)) que reporta `all_passed = True`. El entrenamiento base se realizó sobre 2.0002B tokens con los optimizadores Muon y AdamW en A100 de Google Cloud Vertex AI.

El componente distintivo es Q-EvoEngine v2, un mecanismo de aprendizaje continuo que añade adaptadores modulares de rango 12/32 sobre el álgebra so(4) más un adaptador de tangente de salida (839,7K parámetros por etapa, el 0,24% del modelo). Estos adaptadores se proyectan sobre el espacio nulo SVD (P_perp = I - U_core U_core^T) y se activan con un rollback estricto, con pruebas formales en Lean 4 que garantizan cero violaciones de anclaje. El modelo incluye además siete verificadores deterministas exactos: qsv_simulate, qec513_verify (corrección de errores cuánticos estabilizadora [[5,1,3]]), a5_word_reduce (álgebra de espinores icosaédrica binaria A5/2I), so4_group_eval, clifford_t_bloch, matchgate_lightcone (hasta 1024+ qubits) y python_math_verify.

## Capacidades

- Ejecución de herramientas cuánticas y matemáticas verificadas en bucle cerrado con siete verificadores deterministas exactos.
- Simulación de estados cuánticos (por ejemplo, estados GHZ de 4 qubits con probabilidades y expectaciones Z).
- Verificación de corrección de errores cuánticos con el código estabilizador [[5,1,3]].
- Reducción de palabras en el grupo A5 y álgebra de espinores icosaédrica binaria.
- Evaluación de grupos SO(4) y canales CPTP de Bloch.
- Cálculo de conos de luz de compuertas Matchgate hasta 1024+ qubits.
- Verificación matemática en Python (`python_math_verify`).
- Adquisición continua de nuevas herramientas sin olvido catastrófico mediante Q-EvoEngine v2 (demostrado con pauli_commutator_eval y bell_chsh_verify).
- Soporte bilingüe inglés-chino en las suites de evaluación de herramientas.
- No soporta de forma nativa generación de texto libre, chat general ni codificación Python sin herramientas; para ello existe el modelo compañero.

## Casos de uso

- Simulación cuántica verificada en investigación: el modelo puede generar y ejecutar simulaciones de estados (por ejemplo, GHZ) y devolver probabilidades y expectaciones con verificación determinista, lo que reduce el riesgo de resultados alucinados en entornos de laboratorio.
- Verificación de códigos de corrección de errores: con qec513_verify integrado, se puede usar para comprobar la validez de circuitos estabilizadores [[5,1,3]] en pipelines de diseño de QEC.
- Álgebra de grupos y espinores: útil para calcular reducciones de palabras en A5 y manipulaciones de espinores icosaédricos en trabajos de teoría de grupos y física matemática.
- Cálculo de conos de luz de Matchgate: para estudiar la propagación de información en circuitos de hasta 1024+ qubits, el modelo ejecuta matchgate_lightcone de forma exacta.
- Adquisición incremental de herramientas en producción: equipos que necesiten añadir nuevas herramientas cuánticas sin reentrenar el modelo completo pueden usar Q-EvoEngine v2, que añade solo el 0,24% de parámetros por etapa con cero violaciones de anclaje.
- Agente de razonamiento matemático con verificación: con python_math_verify, se puede integrar en pipelines donde cada paso matemático deba validarse antes de continuar, por ejemplo en asistentes de demostración o tutoría técnica.
- Evaluación de canales cuánticos: clifford_t_bloch y so4_group_eval permiten auditar transformaciones de Bloch y canales CPTP en flujos de validación de hardware cuántico.
- Despliegue en hardware de consumo: con 1,02 GB de VRAM en RTX 4070 Ti SUPER y 316,3 tok/s, es viable para prototipos locales de agentes cuánticos.

## Benchmarks y rendimiento

| Suite de evaluación | QuatSO4-QuantumAgent-350M | RoPE-Transformer-350M-Agent (control) |
|---|---:|---:|
| Suite de 210 prompts EN+ZH, 7 herramientas (`exact_args`) | 100,0% (210/210) | 100,0% (210/210) |
| Suite de 210 prompts EN+ZH, 7 herramientas (`grounded`) | 100,0% (210/210) | 100,0% (210/210) |
| 70 paráfrasis OOD estrictamente no vistas (`exact_args` / `grounded`) | 88,57% / 95,71% (run de 2600 pasos: 95,71% / 100,0%) | 100,0% / 100,0% |
| Núcleo local RTX 4070 Ti SUPER (5) + OOD no vistas (3) | 5/5 núcleo + 3/3 OOD verificadas | — |
| Decodificación A100 CUDA-Graph B=1, T=16.000 | 103,6 tok/s (3,20× más rápido) | 32,4 tok/s |
| Decodificación RTX 4070 Ti SUPER CUDA-Graph B=1, T=512 | 316,3 tok/s (1,02 GB VRAM) | — |
| Auditoría de fisicalidad cuántica (CPTP, Matchgate, SO(4)) | all_passed = True | — |

Aprendizaje continuo secuencial de 2 herramientas (4 vías):

| Método | Violaciones de anclaje | Deriva acumulada de anclaje | Retención núcleo-7 (`exact_args`) | Etapa 1 Pauli (`exact_args`) | Etapa 2 CHSH (`exact_args`) |
|---|---:|---:|---:|---:|---:|
| Base estática | 0 | 0,00000 | 100,0% | 0,0% | 0,0% |
| Fine-tuning online de pesos completos | 56 | +4,9650 | 0,0% (colapso) | 0,0% (olvidado) | 100,0% |
| Adaptador de Lie online no verificado | 47 | +1,5576 | 0,0% (colapso) | 0,0% (olvidado) | 100,0% |
| Q-EvoEngine v2 subespacio-ortogonal (propuesto) | 0 (probado en Lean 4) | +0,00079 | 96,43% (27/28) | 100,0% (30/30) | 100,0% (30/30) |

GSM8K-100 con herramientas multi-paso: 3,0% de coincidencia exacta frente al 5,0% del control RoPE de 350M emparejado.

## Requisitos de hardware

- VRAM estimada: 1,02 GB en RTX 4070 Ti SUPER para decodificación con B=1, T=512 y CUDA-Graph; el repo pesa 1,4 GB en safetensors.
- GPU recomendadas: A100 para decodificación con contexto largo (T=16.000) y para el entrenamiento base; RTX 4070 Ti SUPER validada para inferencia local.
- Cabe en GPU de consumo: sí, al menos en RTX 4070 Ti SUPER con 1,02 GB de VRAM; no se especifican requisitos para otras consumer GPU.
- Opciones de despliegue: el modelo se carga vía `transformers` con `snapshot_download` y el CLI `agent_cli_v6.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 103,6 tok/s en A100 con B=1 y T=16.000 (3,20× el control); 316,3 tok/s en RTX 4070 Ti SUPER con B=1 y T=512.
- Se requiere código personalizado (`custom_code`) y el repositorio de GitHub del autor para kernels CUDA fusionados y pruebas Lean 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuatSO4-QuantumAgent-350M | 353M | no disponible | 100% en suite de 7 herramientas; 88,57-95,71% en OOD; 3,0% GSM8K-100 con herramientas | Apache 2.0 | Hugging Face |
| RoPE-Transformer-350M-Agent (control del autor) | ~350M | no disponible | 100% en suite de 7 herramientas; 100% en OOD; 5,0% GSM8K-100 con herramientas | no disponible | no disponible (control interno) |
| QuatSO4-General-350M (modelo compañero) | ~350M | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en ejecución de herramientas cuánticas y matemáticas verificadas; para completado de texto libre, chat bilingüe o codificación Python sin herramientas debe usarse QuatSO4-General-350M.
- El rendimiento en GSM8K-100 multi-paso con herramientas es bajo (3,0% de coincidencia exacta), limitado por la capacidad de 353M parámetros y 2.0002B tokens de preentrenamiento.
- En paráfrasis OOD estrictamente no vistas, el modelo rinde por debajo del control (88,57% y 95,71% frente a 100%), aunque mejora con un run de 2600 pasos.
- Solo soporta inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible.
- La longitud máxima de contexto no está documentada oficialmente; el uso de T=16.000 en benchmarks no implica que sea la ventana de entrenamiento.
- Requiere código personalizado y dependencias del repositorio del autor (kernels CUDA, CLI), lo que complica el despliegue estándar en servidores de inferencia convencionales.
- Licencia Apache 2.0 permite uso comercial, pero las garantías formales Lean 4 y los verificadores dependen del repositorio del autor; no se detallan restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-350M
- Modelo compañero: https://huggingface.co/makai891124/QuatSO4-General-350M
- Repositorio GitHub (pruebas Lean 4, kernels CUDA, monografía): https://github.com/makai891124-prog/quat-qft-sim (etiqueta v6.0.0-quatso4-v2-350m)
