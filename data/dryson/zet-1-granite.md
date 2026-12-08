# dryson/zet-1-granite

## Resumen

zet-1-granite es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `ibm-granite/granite-4.2-3b` de IBM. Lo desarrolla el usuario dryson y esta especializado en una tarea concreta: revision de codigo automatizada. Dado un fragmento de codigo, el adaptador localiza el defecto concreto, lo explica con precision, muestra la version corregida y termina con una breve nota de animo sobre ingenieria cuidadosa.

No es un modelo autonomo: el repositorio contiene unicamente los pesos del adaptador (0,1 GB), que deben cargarse sobre Granite 4.2-3B. El modelo base no se ha modificado y conserva su licencia Apache-2.0. El entrenamiento se hizo sobre 2.700 pares sintacticamente validados en Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y estilo SWE (issue-to-fix).

Su relevancia es acotada pero clara: demuestra como un adaptador de bajo rango (31,1 millones de parametros entrenables, el 0,84 % del modelo) puede especializar un modelo de 3B en un flujo de revision de codigo estructurado y breve. El propio autor advierte de sobreajuste al estilo de entrenamiento y de que no se han ejecutado benchmarks estandar, por lo que debe evaluarse como prototipo, no como herramienta de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4 bits) sobre transformer decoder-only (Granite 4.2-3B) |
| Parametros totales | 3B (modelo base) + 31.129.600 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso maximo 512 tokens) |
| Tipos de cuantizacion | NF4 con doble cuantizacion para el entrenamiento; el adaptador se publica en safetensors y se puede combinar con el base en bf16/fp16 o 4 bits |
| Idiomas soportados | no disponible (las explicaciones de entrenamiento son en ingles) |
| Licencia | Apache-2.0 (heredada del modelo base); dataset de entrenamiento MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Granite 4.2-3B, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento uso QLoRA en 4 bits (NF4 con doble cuantizacion), rango r=16, alpha=32 y dropout de 0,05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrenaron 31.129.600 parametros, el 0,84 % del total, en una unica NVIDIA T4 de 16 GB durante 200 pasos (batch 1, acumulacion de gradiente 4), con learning rate 2e-4 y AdamW.

Los datos provienen del dataset `dryson/zet-1-data-v2`: 2.700 pares validados sintacticamente en Python, Node.js, HTML, Rust y shell, con tareas de seguridad en terminal y estilo SWE. Solo se usaron los campos de explicacion en ingles como objetivo de entrenamiento, aunque las lineas bilingues de coaching tambien forman parte de las dianas. La perdida de entrenamiento cayo de 8,78 a 0,0025, un valor muy bajo que el propio autor interpreta como senal de sobreajuste al estilo. No se documento ninguna innovacion arquitectonica adicional (ni decodificacion especulativa ni atencion lineal); el interes esta en la especializacion via LoRA.

## Capacidades

- Revision de codigo: identifica el defecto concreto en un fragmento y lo explica con precision.
- Generacion de parches: devuelve la version corregida del codigo, no solo la descripcion del fallo.
- Cobertura de lenguajes: Python, Node.js, HTML, Rust y shell, segun los datos de entrenamiento.
- Tareas estilo SWE: resolucion de pares issue-to-fix.
- Seguridad en terminal: deteccion de patrones peligrosos en comandos de shell (contenido defensivo).
- Formato de respuesta estructurado: explicacion, correccion y nota de animo final, segun el system prompt de la model card.
- Conversacional y text-generation: pipeline declarado `text-generation`, compatible con plantilla de chat de Granite.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el flujo es de un solo turno de revision.
- Capacidades multilingues: no disponible; las explicaciones se entrenaron en ingles.
- Modo thinking: la model card usa `enable_thinking=False` en el ejemplo, pero no se documenta un modo de razonamiento extendido propio del adaptador.

## Casos de uso

- Revision automatizada en pull requests: integrar el adaptador en un bot de CI que, ante un diff, devuelva la explicacion del defecto y el parche corregido. Es adecuado por su formato de salida fijo (defecto, explicacion, correccion) y su bajo coste de inferencia al ser un adaptador sobre 3B.
- Deteccion de bugs en Rust: el modelo identifico correctamente el panico por `unwrap()` en `s.chars().nth(0).unwrap()`, un caso clasico de robustez. Util como primera pasada en revisiones de codigo Rust.
- Revision de codigo Node.js: detecto el error de iterar con `for...in` sobre claves de array en lugar de indices. Aplicable a linters semantico en pipelines de JavaScript.
- Deteccion de perdida de orden por `list(set(...))` en Python: identifica cuando el uso de conjuntos destruye el orden esperado. Util en revisiones de scripts de datos y ETL.
- Auditoria de scripts de shell: gracias a los datos de seguridad en terminal, puede senalar comandos destructivos o patrones inseguros antes de ejecutarlos en entornos de produccion.
- Formacion y mentoring de desarrolladores junior: la salida incluye una nota de animo sobre escritura cuidadosa de codigo, lo que encaja en herramientas de feedback educativo o revision asistida en equipos.
- Prototipado rapido de asistentes de codigo especializados: al ser un adaptador de 0,1 GB sobre un base de 3B, permite experimentar con especializacion en revision de codigo en una sola GPU T4 o consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que TerminalBench y DeepSWE no se ejecutaron y que no se reclama ninguna mejora en benchmarks. La unica evaluacion es cualitativa, comparando con el modelo base mediante `disable_adapter()`:

| Evaluacion | Resultado descrito |
|---|---|
| In-sample | Revisiones mas cortas y precisas que el base; el base es verboso y ocasionalmente afirma hechos incorrectos |
| Out-of-distribution (3 bugs no vistos) | Identifico correctamente la perdida de orden por `list(set(...))`, el `for...in` sobre claves de array en Node.js y el panico por `unwrap()` en Rust |
| Out-of-distribution (fallo) | Una explicacion en Node.js contenia un comentario secundario inexacto |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Granite 4.2-3B en 4 bits ocupa aproximadamente 2-3 GB, y en bf16 alrededor de 6-7 GB. La configuracion de la model card (4 bits NF4, `device_map="auto"`) cabe en GPUs de 8 GB o menos.
- GPU recomendadas: NVIDIA T4 de 16 GB (la usada en entrenamiento), RTX 3060/4060 de 8-12 GB para inferencia en 4 bits, A100/H100 para despliegues con mayor throughput o bf16.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits; en bf16 requiere aproximadamente 8-10 GB.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM y TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-1-granite (este) | 3B + adaptador 31M | no disponible | Revision de codigo via LoRA | Apache-2.0 | Hugging Face, 0 descargas |
| ibm-granite/granite-4.2-3b | 3B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de revision de codigo (genericos) | variable | variable | Revision de codigo | variable | disponibles, sin datos comparables |
| Modelos de codigo de 7B (p. ej. family CodeLlama) | 7B | 16k (tipico) | Generacion y revision de codigo | licencia propia | Hugging Face |

La comparacion cuantitativa no es posible porque zet-1-granite no publica benchmarks y su evaluacion es cualitativa frente a su propio base. Frente a modelos de codigo de mayor tamano, la ventaja es el coste (adaptador de 0,1 GB sobre 3B) y la desventaja es la falta de validacion estandar y la diversidad limitada de entrenamiento.

## Limitaciones y advertencias

- Solo adaptador: no funciona sin el modelo base `ibm-granite/granite-4.2-3b`.
- Diversidad semantica limitada: entrenado sobre 18 patrones curados expandidos a 2.700 variantes, lo que reduce la cobertura de bugs novedosos.
- Sobreajuste al estilo: la perdida final de 0,0025 sugiere que el modelo imita el formato de entrenamiento mas que generalizar; puede fallar o repetir plantillas fuera de distribucion.
- Sin benchmarks: TerminalBench y DeepSWE no se ejecutaron; no hay evidencia cuantitativa de mejora frente al base.
- Idiomas: las explicaciones se entrenaron en ingles; el comportamiento en castellano no esta documentado.
- Contexto de entrenamiento corto: maximo 512 tokens, lo que limita la revision de fragmentos de codigo largos.
- Riesgo de alucinacion: en la evaluacion out-of-distribution se observo al menos una explicacion con un comentario secundario inexacto.
- Sesgos: no documentados por el autor; al heredar el base, puede arrastrar los sesgos de Granite 4.2-3B.
- Uso comercial: permitido por Apache-2.0, pero sin garantias de calidad para produccion; el contenido de ciberseguridad es solo defensivo.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; sin comunidad ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v2
- Paper, blog o demo adicionales: no disponible
