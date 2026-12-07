# Gray123ready/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal desarrollado por el equipo Qwen (Alibaba), presentado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embedding n-gram y 2.000 millones correspondientes a un modulo MTP (multi-token prediction). El repositorio aqui descrito es una cuantizacion GGUF publicada por el usuario Gray123ready, derivada de los GGUFs dinamicos de Unsloth y del modelo base Qwen/Qwen4-35B-A3B.

La propuesta central del modelo es combinar atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida. Incorpora ademas embeddings n-gram en la capa 2, lo que mejora la calidad sin incrementar el coste computacional ni la memoria del acelerador. El objetivo declarado es el de un asistente de trabajo capaz de sostener tareas agenticas de largo horizonte, con enfasis en codigo, desarrollo frontend, modelado 3D y videojuegos.

Este repositorio concreto es relevante para quienes quieran ejecutar el modelo en local: ofrece pesos GGUF con decodificacion especulativa MTP integrada y soporte de offload del modulo Engram a SSD, lo que permite, segun el autor de la cuantizacion, ejecutar una variante de 3 bits con 18 GB de RAM. La licencia es Apache 2.0. El modelo esta etiquetado como image-text-to-text, por lo que integra un codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE, embeddings n-gram y MTP |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); segun model card, 35B del LM + 20B de embedding n-gram + 2B de MTP |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (dinamicas v3.1 de Unsloth); se menciona explicitamente una variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base emplea safetensors |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es de 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. El bloque MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256. Se incluye una capa MTP entrenada con multiples pasos.

El modelo se entrena en dos fases, preentrenamiento y postentrenamiento, e incorpora un codificador de vision (tipo causal LM con vision encoder). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La innovacion tecnica mas destacable es la combinacion de atencion lineal y dispersa para reducir drasticamente la cache y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de computo o memoria, y la capa MTP, que habilita decodificacion especulativa opcional integrada en cada cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento (thinking) mas concisos y mejor separados segun la model card.
- Comprension de imagenes y texto (pipeline image-text-to-text): el modelo incluye un codificador de vision.
- Codigo y desarrollo de software, con enfasis declarado en entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: tareas sostenidas de multiples pasos y entregas prolongadas.
- Tool calling y function calling: la model card no lo detalla de forma explicita, pero el enfasis en uso agentico y la etiqueta endpoints_compatible apuntan a soporte de integracion en pipelines; no disponible como confirmacion formal.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas breve por ronda.
- Multilingue: no disponible (no se enumeran idiomas).

## Casos de uso

- Asistente de desarrollo frontend: generar y refactorizar componentes con contexto de repositorio completo gracias a la ventana de 1.048.576 tokens, sin trocear el codigo en fragmentos y perdiendo coherencia entre archivos.
- Agentes autonomos de larga duracion: ejecutar flujos de trabajo de varias horas (investigacion, extraccion, redaccion y verificacion) manteniendo el estado en contexto y reduciendo el numero de rondas necesarias gracias a la eficiencia de tokens.
- Analisis de documentos extensos con imagenes: procesar informes, contratos o manuales tecnicos que combinan texto y figuras, aprovechando el codificador de vision y el contexto largo.
- Generacion de codigo en produccion: integrar el modelo en pipelines de CI/CD como revisor o generador de parches, con la variante GGUF para entornos sin GPU dedicada y MTP para acelerar la decodificacion.
- Asistencia creativa en 3D y videojuegos: generar scripts de herramientas DCC, shaders o logica de juego a partir de descripciones y capturas, un escenario que la model card destaca explicitamente.
- Despliegue local en estaciones de trabajo: ejecutar la cuantizacion de 3 bits con offload del Engram a SSD en equipos con 18 GB de RAM, util para prototipado y evaluacion sin infraestructura cloud.
- Atencion al cliente con contexto largo: gestionar conversaciones multi-turno e historiales extensos manteniendo la coherencia y con menor coste por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que los resultados de Qwen4-35B-A3B estan pendientes de finalizacion y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio completo ocupa 734,9 GB, lo que refleja el conjunto de cuantizaciones publicadas, no una unica variante. La model card afirma que la variante de 3 bits puede ejecutarse con 18 GB de RAM mediante offload del Engram a SSD con Unsloth Desktop.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los pesos y el contexto nativo, el despliegue en GPU de gama alta (A100, H100) seria el escenario natural para contexto completo, pero no hay datos confirmados.
- GPU de consumo: la variante de 3 bits con offload apunta a equipos con 18 GB de RAM; no se confirma compatibilidad con GPUs de consumo concretas.
- Opciones de despliegue: llama.cpp y la aplicacion Unsloth Desktop (mencionados en la model card); el ecosistema GGUF permite tambien otros runners compatibles, aunque no se citan explicitamente.
- Latencia y throughput: no disponibles. La model card menciona mejoras de velocidad por la capa MTP (decodificacion especulativa) y por la reduccion de cache de la atencion hibrida, sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: el rendimiento real frente a alternativas no puede verificarse todavia.
- La model card no detalla la composicion del dataset de entrenamiento ni los idiomas soportados, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- El repositorio es una cuantizacion de terceros (Gray123ready) derivada del modelo base; la calidad y fidelidad de la cuantizacion no estan avaladas oficialmente por el equipo Qwen.
- El offload del Engram a SSD y la ejecucion con 18 GB de RAM dependen de Unsloth Desktop; en otros runners el comportamiento y los requisitos pueden diferir.
- Con 0 descargas y 0 likes, el repositorio no tiene validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gray123ready/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de MTP y decodificacion especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
