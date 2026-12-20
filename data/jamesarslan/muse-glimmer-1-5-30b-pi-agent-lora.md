# jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA

## Resumen

Muse-Glimmer 1.5 30B Pi-Agent LoRA es un adaptador LoRA (PEFT) creado por James Arslan sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parámetros orientado a generación de texto en inglés. El adaptador está afinado específicamente para mejorar el comportamiento de tool calling y la gestión de agentes de codificación (el denominado "Pi coding agent") en inferencia local sobre una única GPU RTX 5090.

El objetivo del ajuste es refinar las decisiones del modelo sobre cuándo invocar una herramienta, cuándo solicitar información faltante y cuándo finalizar una respuesta. Según la model card, el adaptador consigue 18 aciertos adicionales sobre los mismos 488 ítems evaluados, con la mayor mejora en BFCL v3 (de 70/90 a 79/90) y un descenso menor en HumanEval+ (de 43/50 a 42/50).

El adaptador se publica en dos formatos: tensores PEFT en BF16 (safetensors) y un GGUF F16 para llama.cpp, pensado para combinarse con la cuantización UD-Q4_K_XL de Unsloth o con la versión Q4_K_M independiente para Metal. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens compartidos entre 4 slots (32.768 por slot) |
| Tipos de cuantizacion | BF16 (PEFT safetensors), F16 GGUF; compatible con UD-Q4_K_XL y Q4_K_M del base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 que cubre 416 módulos de texto del modelo base. Se entrenó con la técnica Dual-Gate OC-MC-DPOP y se combinaron tres ejecuciones mediante QR-SVD. Los ficheros PEFT raíz contienen tensores en BF16; el GGUF F16 es el adaptador para llama.cpp.

El modelo base Muse-Glimmer-1.5-30B no está descrito en detalle en la información disponible (datos de entrenamiento, composición del dataset o uso de RLHF/DPO no disponibles). El adaptador se centra en el comportamiento de agente: selección de herramientas, petición de información faltante y terminación de respuestas, evaluado con BFCL v3, HumanEval+, GPQA y un subconjunto específico de Pi.

## Capacidades

- Generación de texto en inglés con el modelo base de 30B.
- Tool calling y function calling, con mejora medida en BFCL v3 (+10 puntos porcentuales en el conjunto evaluado).
- Comportamiento de agente multi-paso orientado a tareas de codificación (Pi coding agent).
- Gestión de contexto largo: 131.072 tokens compartidos entre 4 slots en llama.cpp.
- Modos de esfuerzo configurables (high, xhigh) que ajustan el comportamiento de razonamiento.
- Integración con llama.cpp y llama-server para inferencia local.
- Soporte de cuantización GGUF para despliegue en GPU de consumo.

## Casos de uso

- Agente de codificación local en una RTX 5090: el adaptador mejora la decisión de invocar herramientas y pedir información, lo que reduce ciclos fallidos en tareas de edición de código ejecutadas con llama-server y el cliente Pi.
- Automatización de tool calling en pipelines de CI/CD: el incremento en BFCL v3 (de 70/90 a 79/90) lo hace adecuado para flujos donde el modelo debe elegir funciones correctamente antes de ejecutar comandos.
- Asistente de terminal con contexto largo: los 131.072 tokens compartidos entre 4 slots permiten mantener conversaciones multi-turno con historial extenso de repositorios.
- Evaluación de agentes en investigación: el adaptador y su receta reproducible (serve.py con presets daily) sirven para comparar configuraciones de esfuerzo (high vs xhigh) y número de slots.
- Generación de código asistida en local sin conexión: al ejecutarse con llama.cpp y cuantización Q4_K_XL, cabe en una GPU de consumo y evita enviar código a servicios externos.
- Prototipado de flujos multi-agente: los cuatro slots simultáneos con 32K de contexto cada uno permiten ejecutar varios workers en paralelo (se midieron 205,4 tokens/s de salida agregados en sondas cortas).
- Fine-tuning posterior: al ser un adaptador PEFT en BF16, se puede combinar o reentrenar sobre el mismo base sin duplicar los 30B de pesos.

## Benchmarks y rendimiento

| Comparativa pareada | Stock | v4 | Ganados / perdidos | Cambio | Holm p |
|---|---:|---:|---:|---:|---:|
| high | 393/488 | 411/488 | 21 / 3 | +3,69 pp | 0,00333 |
| low | 344/428 | 359/428 | 19 / 4 | +3,50 pp | 0,0286 |
| high BFCL v3 | 70/90 | 79/90 | 9 / 0 | +10,00 pp | 0,0391 |

Otros datos de la model card: HumanEval+ baja de 43/50 a 42/50; el subconjunto Pi se mantiene en 19/20; en modo xhigh con un slot y tope de salida de 24K el resultado global fue 406/488, con GPQA subiendo de 51/60 a 53/60. Throughput medido: 205,4 tokens/s de salida agregados con cuatro workers en sondas cortas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,5–21,8 GiB con DFlash-2, el proyector Q8 y el adaptador cargados.
- GPU recomendada: RTX 5090 (configuración de referencia del autor).
- Cabe en GPU de consumo: sí, en RTX 5090 con cuantización Q4_K_XL o Q4_K_M; no hay datos para GPUs de menor VRAM.
- Opciones de despliegue: llama.cpp / llama-server (GGUF), PEFT con transformers (safetensors BF16), receta serve.py del repositorio local-ai-coding-setup.
- Latencia y throughput: 205,4 tokens/s de salida agregados en cuatro workers con sondas cortas en modo high.
- Contexto: 4 slots comparten 131.072 tokens (32.768 por slot).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Pi-Agent LoRA (este) | 30B base + LoRA r16 | 131.072 (4 slots) | 411/488 high; BFCL v3 79/90 | Apache 2.0 | HF (adaptador) |
| Muse-Glimmer 1.5 30B (stock) | 30B | No disponible | 393/488 high; BFCL v3 70/90 | No disponible | HF (base) |
| Muse-Glimmer 1.5 30B GGUF (Unsloth UD-Q4_K_XL) | 30B cuantizado | No disponible | No disponible | No disponible | HF |
| Sabi Noema 1.5 Pi-Agent LoRA | No disponible | No disponible | No disponible | No disponible | HF |

No se dispone de datos de benchmarks para los modelos comparables distintos del stock, por lo que la comparación cuantitativa se limita al par stock vs v4 del mismo modelo base.

## Limitaciones y advertencias

- Los resultados son subconjuntos locales y evaluaciones de desarrollo; los modos reutilizan tareas y el estudio incluye un fallo de harness que afecta a seis casos de HumanEval+ y selección repetida de modelo.
- El adaptador solo cubre inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.
- El código generado y las herramientas de agente deben ejecutarse en un espacio aislado con permisos limitados.
- Hay que elegir un único formato (PEFT BF16 o GGUF F16); no se deben cargar ambos a la vez.
- El adaptador está orientado a tool calling y agentes; su efecto sobre otras tareas (por ejemplo, HumanEval+ cae ligeramente) puede ser negativo.
- El modelo base y sus datos de entrenamiento no están documentados en la información disponible; los sesgos heredados no se pueden evaluar.
- La licencia Apache 2.0 aplica al adaptador; la licencia del modelo base no está confirmada en la información disponible.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artículo de investigación: https://jamesarslan.com/rtx-5090-local-agents
- Receta de configuración: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/muse-glimmer-1.5
- Auditoría del estudio: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit
- Resultados por ítem: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit/items.csv
- Métodos estadísticos: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study
- Repositorio completo: https://github.com/jamesarslan/local-ai-coding-setup
- GGUF independiente Q4_K_M: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
- Cuantización base Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- LoRA relacionado (Sabi): https://huggingface.co/jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA
