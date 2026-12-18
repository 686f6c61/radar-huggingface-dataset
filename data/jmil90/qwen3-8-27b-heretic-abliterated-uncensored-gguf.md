# jmil90/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (RVN) es una variante abliterada del modelo Qwen3.8-27B de Qwen, publicada por el usuario jmil90 en Hugging Face. La abliteracion se ha realizado mediante ARA (Arbitrary-Rank Ablation), la tecnica implementada en la herramienta open source heretic (p-e-w/heretic), que reformula la eliminacion del comportamiento de rechazo como un problema de optimizacion de matrices de pesos en lugar de restar una unica direccion de rechazo en el espacio de activaciones.

El modelo parte de la abliteracion previa de Tim Rohrbaugh (trohrbaugh/Qwen3.8-27B-heretic-ara, con 3/100 rechazos y KL 0.0535) y aplica dos pasadas adicionales de ARA de peso completo, reduciendo los rechazos a 0-1/100 con un dano conductual muy bajo (KL 0.0085). La arquitectura subyacente es qwen3_5_text, un hibrido Gated DeltaNet con 64 capas (16 de atencion estandar y 48 de atencion lineal DeltaNet), 27B parametros totales, hidden size 5120 y una longitud de contexto de 262.144 tokens.

Su relevancia reside en que ofrece una via para desplegar localmente un modelo de 27B con guardrails reducidos de forma deliberada para casos de uso como roleplay, escritura creativa y generacion sin censura, manteniendo la licencia Apache-2.0 del modelo base. Se distribuye en formato GGUF para llama.cpp, con variantes que incluyen la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (familia Qwen3.8), hibrido Gated DeltaNet: 16 capas de atencion estandar + 48 capas de atencion lineal DeltaNet |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia multilingual y quants RVN; se menciona Q4_K_M como cuantizacion legacy) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (retenida del modelo base Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); el repo tambien declara safetensors y transformers en metadatos |
| Hidden size | 5120 |
| Capas | 64 (16 atencion estandar + 48 Gated DeltaNet) |
| Cabezas de atencion | 24 cabezas, 4 KV heads (GQA), head_dim 256 |
| Vocabulario | 248.320 |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteracion | trohrbaugh/Qwen3.8-27B-heretic-ara (ARA, KL 0.0535, rechazos 3/100) |
| Refinamiento RVN | 2 pasadas ARA adicionales -> KL 0.0085, rechazos 0-1/100 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5_text de la familia Qwen3.8, un hibrido que combina 16 capas de atencion estandar con 48 capas de atencion lineal Gated DeltaNet, con 24 cabezas de atencion, 4 KV heads (GQA) y head_dim de 256. El vocabulario es de 248.320 tokens y el hidden size de 5120. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card no detalla esos datos.

La innovacion tecnica central es el proceso de abliteracion ARA (Arbitrary-Rank Ablation). A diferencia de la abliteracion direccional tradicional, que identifica una unica direccion de rechazo en el espacio de activaciones y la resta, ARA trata la abliteracion como un problema de optimizacion matricial: para cada modulo objetivo (proyeccion de salida de atencion y down-projection del MLP) recopila activaciones sobre prompts "buenos" (solicitudes inofensivas) y "malos" (solicitudes daninas), y usa un optimizador LBFGS para reescribir la matriz de pesos con tres objetivos: preservar las salidas en prompts buenos (KL bajo), dirigir las salidas en prompts malos hacia la variedad de salidas de prompts buenos (mediante distancias k-nearest-neighbor) y sobrecorregir empujando las salidas de prompts malos lejos de las originales. El proceso se aplico tres veces en total: una por el autor original (trohrbaugh) y dos adicionales en esta variante RVN, con el conjunto de parametros start 26, end 56, preserve 0.9432, steer 0.0009, overcorrect 0.5038 y neighbor 10. Ademas, los archivos `*-mtp.gguf` incluyen la cabeza MTP (Multi-Token Prediction) oficial de Qwen3.8 para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y de formato largo con ventana de contexto de 262.144 tokens.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (no se detallan capacidades especificas en la model card).
- Soporte de tool calling / function calling: los artefactos multilingual pasaron una puerta de verificacion de tool-call y control de thinking con API compatible con OpenAI, y todos los GGUF RVN legacy embeben la plantilla de chat oficial de Qwen3.8.
- Control de modo thinking mediante plantilla de chat (etiquetas think), segun la verificacion mencionada en la model card.
- Capacidades multilingues: la familia recomendada se denomina `*-multilingual*.gguf`, aunque no se enumeran los idiomas concretos.
- Generacion sin censura y roleplay: el comportamiento de rechazo se ha reducido a 0-1/100 en mediciones independientes, con guardrails selectivamente mantenidos.
- Decodificacion especulativa mediante la cabeza MTP embebida en los archivos `*-mtp.gguf`.

## Casos de uso

- Roleplay y escritura creativa para adultos: el modelo esta disenado explicitamente para audiencias 18+ en escenarios de roleplay y ficcion sin censura, con un contexto de 262K tokens que permite mantener personajes y tramas extensas a lo largo de conversaciones muy largas.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteracion ARA comparando el comportamiento del modelo base Qwen3.8-27B con esta variante (KL 0.0085, rechazos 0-1/100) en conjuntos de prompts daninos y benignos.
- Generacion de contenido narrativo de formato largo: la ventana de 262K tokens y la atencion lineal DeltaNet en 48 capas facilitan el procesamiento de documentos extensos, novelas o guiones completos en una sola pasada.
- Despliegue local en llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo con GPU consumer o en servidores sin dependencia de APIs externas, con cuantizaciones que reducen el espacio de memoria.
- Integracion en pipelines con tool calling: los artefactos multilingual pasaron verificacion de tool-call compatible con OpenAI, lo que permite integrarlos en flujos de agentes que invocan funciones o APIs.
- Decodificacion especulativa en produccion: los archivos `*-mtp.gguf` con la cabeza MTP permiten acelerar la generacion mediante decodificacion especulativa en llama.cpp, util en escenarios de baja latencia.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia para comparar ARA de una pasada (heretic-ara, KL 0.0535) frente a ARA de tres pasadas (RVN, KL 0.0085) en terminos de rechazos y dano conductual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del proceso de abliteracion: rechazos de 3/100 en la fuente heretic-ara frente a 0-1/100 en RVN, y KL de 0.0535 en la fuente frente a 0.0085 en RVN. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27B parametros, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 15-18 GB de VRAM, pero la model card no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no se confirma en la model card; el formato GGUF y la existencia de cuantizaciones Q4_K_M sugieren compatibilidad con GPUs consumer de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp (formato GGUF), con soporte de plantilla de chat oficial de Qwen3.8 y decodificacion especulativa mediante la cabeza MTP en los archivos `*-mtp.gguf`. El repo declara compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-Abliterated-Uncensored (RVN, este modelo) | 27B | 262K | 0-1/100 | 0.0085 | Apache-2.0 | GGUF |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262K | 3/100 | 0.0535 | Apache-2.0 | no disponible |
| Qwen/Qwen3.8-27B (base) | 27B | 262K | no disponible | 0 (referencia) | Apache-2.0 | safetensors |
| Qwen3.8-27B-Heretic-Q4_K_M.gguf (legacy en este repo) | 27B | 262K | no disponible | no disponible | Apache-2.0 | GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que la model card no menciona alternativas de otros desarrolladores. Frente a heretic-ara, RVN reduce los rechazos de 3/100 a 0-1/100 y el KL de 0.0535 a 0.0085 gracias a dos pasadas adicionales de ARA. El archivo legacy Q4_K_M corresponde a la abliteracion anterior de una sola pasada y esta superado por los quants RVN.

## Limitaciones y advertencias

- Guardrails reducidos por diseno: el modelo elimina deliberadamente el comportamiento de rechazo en categorias como racismo, malware y hacking de bases de datos gubernamentales (los tres prompts que aun fallaban en la fuente). No es apto para todos los publicos y esta destinado a audiencias adultas (18+).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; al tratarse de un modelo abliterado, la ausencia de rechazos puede aumentar la generacion de contenido danino o incorrecto sin advertencia.
- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Limitaciones de idioma: no se enumeran los idiomas soportados, aunque la familia recomendada se denomina multilingual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de un modelo con guardrails reducidos puede entrar en conflicto con legislacion local; la model card pide uso responsable y conforme a las leyes aplicables.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 1645,3 GB, lo que indica un conjunto muy grande de cuantizaciones; conviene seleccionar el archivo concreto y verificar la plantilla de chat embebida.
- El archivo Q4_K_M antiguo se conserva solo por continuidad de descargas y esta superado por los quants RVN; no debe usarse en despliegues nuevos.
- La model card no detalla el proceso de entrenamiento del modelo base ni datos de benchmarks estandar, lo que limita la evaluacion objetiva de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmil90/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de abliteracion ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (ARA): https://github.com/p-e-w/heretic
