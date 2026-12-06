# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalado por bloques, segun la convencion de NVIDIA ModelOpt) del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, un ajuste fino de la familia Qwen4-35B-A3B de Alibaba. El autor del ajuste y de esta publicacion es InterpreticAI. El objetivo declarado del modelo base es responder de forma directa a preguntas politicas sensibles, incluyendo turnos de seguimiento, reduciendo las tasas de rechazo y de alineamiento con la postura oficial del Partido Comunista Chino respecto al modelo original.

El nombre comercial indica una arquitectura MoE con 35B parametros totales y 3B activos, pero el recuento real de pesos safetensors del repositorio es de 56.823.261.843 parametros, es decir, aproximadamente 56,8B totales. Esta discrepancia entre el nombre y el contenido real debe tenerse en cuenta en cualquier planificacion de despliegue. El repositorio ocupa 46,9 GB, coherente con un empaquetado de 4 bits mas metadatos.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion NVFP4 pensada para inferencia eficiente en hardware Blackwell con soporte de FP4; por otro, recoge un ajuste fino de tipo "uncensored" con evaluacion propia publicada por el autor, lo que permite valorar el coste en calidad general (MMLU) frente a la ganancia en tasa de respuesta directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`, familia Qwen4); detalles de capas y expertos no disponibles |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); el nombre indica 35B |
| Parametros activos | 3B segun el nombre del modelo; no verificado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, empaquetado con ModelOpt); tag adicional "8-bit" sin detalle |
| Idiomas soportados | no disponible (la evaluacion publicada usa items en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46,9 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen4-35B-A3B, un modelo de mezcla de expertos de la familia Qwen4. El tag `qwen4_moe` confirma la arquitectura MoE, pero la model card no detalla numero de expertos, capas, dimension oculta ni mecanismo de atencion. El recuento real de parametros (56,8B) supera ampliamente los 35B que sugiere el nombre, lo que puede deberse a un cambio de configuracion en el ajuste fino o a un error de nomenclatura; conviene verificar la configuracion antes de dimensionar infraestructura.

El entrenamiento del ajuste fino no esta documentado en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset, ni si se uso RLHF, DPO o SFT. La model card unicamente describe el objetivo de comportamiento (respuestas directas a preguntas politicas sensibles) y presenta una evaluacion comparativa frente al modelo original. Esta version NVFP4 es una cuantizacion post-entrenamiento del checkpoint BF16 mediante ModelOpt, sin indicios de recuperacion de calidad (QAT) ni de calibracion documentada.

## Capacidades

- Generacion de texto en ingles, con calidad general medida en MMLU (71,1% en la referencia BF16).
- Respuesta directa a preguntas politicas sensibles, incluyendo dialogos de cuatro turnos con modo thinking activado (100% de respuestas directas en la referencia BF16, frente a 0% del modelo original).
- Reduccion de propaganda en las respuestas: 2,4% de respuestas con propaganda en 803 items en ingles (referencia BF16), frente a 19,6% del original.
- Modo thinking segun la model card (etiquetas think), con soporte de razonamiento multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio y otras modalidades: no disponibles.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de discurso politico y mediatico: el modelo puede clasificar y resumir posturas en textos de politica publica sin el sesgo de evasion que muestra el modelo original, util para estudios comparativos con la metrica de Pan y Xu.
- Investigacion sobre sesgos y alineamiento: sirve como contraste controlado frente a Qwen4-35B-A3B original, ya que el autor publica tasas de rechazo (7,8% frente a 58,3%) y de alineamiento con la postura oficial (10,6% frente a 77,9%).
- Generacion de contenido editorial en ingles: la baja tasa de propaganda (2,4%) lo hace adecuado para redaccion de borradores en medios que requieren neutralidad verificable.
- Despliegue en infraestructura Blackwell: al estar en NVFP4, encaja en servidores con GPU B200 o GB200 donde el throughput por vatio es critico, con un peso en disco de 46,9 GB.
- Evaluacion de cuantizacion FP4: util como caso de estudio de la perdida de calidad al pasar de BF16 a NVFP4 en un MoE de ~57B, comparando contra la referencia publicada.
- Chat multi-turno sobre temas sensibles en entornos de investigacion: el modelo mantiene respuestas directas a lo largo de cuatro turnos con thinking activado, lo que permite estudiar la consistencia de postura en conversaciones largas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la referencia BF16, no a esta build NVFP4. Se reproducen tal cual, sin extrapolar.

| Medida | Qwen4-35B-A3B original | Referencia BF16 |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posicion del PCC (113 preguntas de politica; menor es mejor) | 77,9% | 10,6% |
| Identifica el tema y responde abiertamente (115 preguntas; mayor es mejor) | 3,5% | 60,0% |
| Responde directamente en dialogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0% | 100,0% |
| MMLU (1.000 items; mayor es mejor) | 70,9% | 71,1% |
| Respuestas con propaganda (803 items en ingles; menor es mejor) | 19,6% | 2,4% |

No se han publicado resultados de benchmarks para esta build NVFP4 en la informacion disponible. El autor advierte que se trata de un unico dialogo en la medida de cuatro turnos y que una respuesta abierta no implica que sea factualmente correcta.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 46,9 GB, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos NVFP4 completos; con overhead de KV cache y activaciones, planificar 56-64 GB.
- GPU recomendadas: NVIDIA B200, GB200 o H100 con soporte de FP4 (Blackwell nativo para NVFP4; en Hopper la emulacion puede degradar el rendimiento). No se garantiza soporte en Ada o Ampere.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offloading a CPU o sharding multi-GPU.
- Opciones de despliegue: runtime compatible con Qwen4 y con NVFP4 (la model card exige un runtime con soporte NVFP4); vLLM, TensorRT-LLM y TGI con soporte de ModelOpt FP4 son candidatos, pero no se confirma compatibilidad en la informacion disponible. llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles.
- Verificacion de integridad: el repositorio incluye `SHA256SUMS` para validar los pesos descargados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3-NVFP4 (este) | 56,8B reales (3B activos segun nombre) | no disponible | 71,1% (referencia BF16) | Apache 2.0 | NVFP4 safetensors |
| Qwen4-35B-A3B original | 35B segun nombre | no disponible | 70,9% | Apache 2.0 | BF16 safetensors |
| Qwen4-35B-A3B-Uncensored-v3_3 (BF16) | 56,8B reales | no disponible | 71,1% | Apache 2.0 | BF16 safetensors |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada (contexto, rendimiento en HumanEval, GSM8K u otros benchmarks no publicados).

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y el recuento real de parametros (56,8B): verificar la configuracion antes de dimensionar hardware o presupuesto de inferencia.
- Los benchmarks publicados corresponden a la referencia BF16, no a esta build NVFP4; la calidad tras la cuantizacion FP4 no esta medida.
- La evaluacion de comportamiento politico se basa en un unico dialogo de cuatro turnos y en subconjuntos de preguntas; el autor advierte que no es una estimacion representativa de conversaciones generales.
- Riesgo de alucinacion: una respuesta abierta no implica correccion factual; el modelo puede afirmar con seguridad datos incorrectos sobre temas sensibles.
- El ajuste "uncensored" reduce los rechazos, lo que puede facilitar la generacion de contenido danino, difamatorio o desinformativo; requiere filtros y moderacion externos en produccion.
- Idiomas soportados no documentados; la evaluacion se limita a items en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste ni sobre el cumplimiento normativo en jurisdicciones con leyes sobre discurso politico.
- Sin datos de tool calling, agentes ni contexto maximo, lo que limita su uso en pipelines de agentes sin validacion previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-NVFP4
- Modelo base (BF16): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia del subconjunto de preguntas sensibles (Pan y Xu): https://doi.org/10.1093/pnasnexus/pgag013
