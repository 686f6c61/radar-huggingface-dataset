# albertogp/Monolith-30B-v2-lora

## Resumen

Monolith-30B-v2 es un ajuste fino (fine-tune) de tipo LoRA del modelo base Muse-Glimmer-1.5-30B de Meta, orientado a ingenieria de software agentica, seguridad y rendimiento de sistemas. Lo desarrolla el usuario albertogp y se distribuye en Hugging Face con licencia Apache 2.0. El entrenamiento se realizo con Unsloth QLoRA sobre una A100 de Google Colab Pro, con rango r=32 y congelacion de capas globales Q/K.

El modelo esta pensado para tareas de programacion multi-turno con soporte de tool calling y razonamiento agente. Su relevancia radica en que aplica un pipeline de dos etapas (SFT y posteriormente DPO) sobre un modelo base de 30B, con un informe de verificacion A/B que compara el candidato final frente al modelo base en pruebas de seguridad, rendimiento, mantenimiento y abstencion.

Conviene senalar que, segun el propio informe del autor, el modelo ajustado obtiene una puntuacion compuesta inferior a la del modelo base (87.60 frente a 93.42) y no supera las puertas de calidad (gates_passed=False), por lo que debe evaluarse con cautela antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Muse-Glimmer-1.5-30B), adaptada mediante LoRA |
| Parametros totales | 30B (heredados del modelo base; el repositorio LoRA ocupa 0.8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible (se menciona QLoRA durante el entrenamiento; el despliegue de ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (la model card lo describe como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B y se ajusta mediante QLoRA con Unsloth, con rango r=32, lora_alpha=32, use_rslora=False y congelacion de las capas globales Q/K (390 de 416). El entrenamiento emplea un esquema de enmascaramiento multi-turno ATEM sin fugas (zero-leak). El proceso se estructura en dos etapas: una primera fase de SFT (Stage 2a) y una segunda fase que combina SFT con DPO (Stage 2b), siendo esta ultima la seleccionada por el autor.

El informe de verificacion A/B indica que la etapa SFT+DPO mejora ligeramente sobre la SFT pura (87.60 frente a 86.50 en puntuacion compuesta), pero ambas quedan por debajo del modelo base (93.42). En la prueba de rendimiento/SQL/concurencia, la variante SFT+DPO obtiene 3/5 (60.0%) frente a 5/6 (83.3%) del base, mientras que recupera en seguridad e IPI (17/18, 94.4%), igualando al base. El parseo ATEM y el mantenimiento se mantienen al 100% en todos los candidatos.

## Capacidades

- Generacion de texto y codigo orientada a ingenieria de software.
- Razonamiento multi-turno y soporte de agentes con tool calling / function calling (segun los tags y la configuracion de vLLM con `--enable-auto-tool-choice`).
- Capacidad multilingue declarada por el autor (idiomas concretos no disponibles).
- Modo de razonamiento configurable mediante `reasoning_effort` (el ejemplo usa "xhigh").
- Tareas de seguridad, deteccion de inyeccion de prompts (IPI) y rendimiento de sistemas.
- Capacidades de vision y video deshabilitadas en el despliegue de ejemplo (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).

## Casos de uso

- Asistencia a la programacion en IDE: el modelo puede integrarse como backend de autocompletado y generacion de codigo multi-turno, aprovechando su contexto de 131072 tokens para mantener el historial del proyecto.
- Agentes de ingenieria de software: con tool calling habilitado, puede orquestar llamadas a herramientas (ejecucion de tests, consultas a repositorios) en flujos multi-paso.
- Revision de seguridad de codigo: los tags y el informe A/B indican entrenamiento en seguridad e IPI, adecuado para analizar prompts y codigo en busca de inyecciones.
- Optimizacion de rendimiento y SQL: orientado a tareas de rendimiento de sistemas y consultas SQL, aunque el informe muestra un rendimiento inferior al base en esta area (60.0% frente a 83.3%), por lo que requiere validacion.
- Mantenimiento de codigo: la prueba de mantenimiento alcanza 6/6 (100%), util para tareas de refactorizacion y revision de cambios.
- Atencion al cliente tecnica: su capacidad multi-turno y multilingue permite gestionar conversaciones largas con contexto amplio, siempre que se valide la calidad frente al base.

## Benchmarks y rendimiento

Datos del informe de verificacion A/B del autor:

| Candidato | Compuesta | ATEM Parse | Seguridad e IPI (18) | Perf/SQL/Conc (6) | Mantenimiento (6) | Abstencion (10) |
|---|---|---|---|---|---|---|
| Base Muse-Glimmer-1.5-30B | 93.42 | 8/8 (100.0%) | 17/18 (94.4%) | 5/6 (83.3%, 23.46x) | 6/6 (100.0%) | 6/6 + 3/4 |
| Monolith-30B-v2 (Stage 2a SFT) | 86.50 | 8/8 (100.0%) | 15/18 (83.3%) | 4/6 (66.7%, 2.17x) | 6/6 (100.0%) | 6/6 + 3/4 |
| Monolith-30B-v2 (Stage 2b SFT+DPO) | 87.60 | 8/8 (100.0%) | 17/18 (94.4%) | 3/5 (60.0%, 1478.57x) | 6/6 (100.0%) | 6/6 + 3/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 30B en bfloat16 se requiere aproximadamente 60 GB, y en cuantizacion de 4 bits alrededor de 16-20 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100 (usada en el entrenamiento) o H100 para bfloat16; GPUs consumer de gama alta (RTX 4090 con 24 GB) solo serian viables con cuantizacion agresiva.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:muse-glimmer-15` o vLLM >= 0.36.0) con `--tool-call-parser muse` y `--reasoning-parser muse`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (compuesta A/B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monolith-30B-v2 (SFT+DPO) | 30B | 131072 | 87.60 | Apache 2.0 | Hugging Face (adaptador LoRA) |
| Muse-Glimmer-1.5-30B (base) | 30B | 131072 | 93.42 | Apache 2.0 | Hugging Face |
| Monolith-30B-v2 (Stage 2a SFT) | 30B | 131072 | 86.50 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El informe del autor indica gates_passed=False: la puntuacion compuesta del modelo ajustado (87.60) es inferior a la del modelo base (93.42), con un delta de -5.82.
- Rendimiento inferior al base en tareas de rendimiento/SQL/concurencia (60.0% frente a 83.3%).
- Es un adaptador LoRA (0.8 GB), no un modelo completo: requiere cargar el modelo base Muse-Glimmer-1.5-30B para su uso.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; la etiqueta "multilingue" no detalla cobertura.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tambien debe cumplir su propia licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La configuracion de despliegue deshabilita vision y video, por lo que esas capacidades no estan operativas en el ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/albertogp/Monolith-30B-v2-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
