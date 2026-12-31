# Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.2-35B-A3B-FP8 es la variante cuantizada en FP8 del modelo multimodal Kvark-Sparkle-2.2-35B-A3B, desarrollado por Egzakta. Se trata de un modelo de arquitectura MoE (mezcla de expertos) orientado a tareas de razonamiento, generacion de codigo y agentes de programacion, con soporte de entrada imagen-texto y una ventana de contexto de 131.072 tokens. El checkpoint ocupa 56,1 GB en disco (60,2 GB de repositorio) y segun la model card esta pensado para ejecutarse en una unica GPU de 80 GB o superior.

Su relevancia actual radica en que combina tres elementos poco habituales en un mismo paquete: pesos FP8 listos para produccion en vLLM y SGLang, una cabeza borrador MTP-3 integrada para decodificacion especulativa, y entrenamiento especifico para "harnesses" de agentes de codigo (la card menciona 10 adaptadores y evaluacion en vivo sobre 5 harnesses). Ademas, cubre un conjunto de idiomas poco representado en modelos generalistas: ingles, serbio, croata, bosnio, bulgaro, macedonio y esloveno.

Los metadatos del Hub indican 56.823.261.843 parametros totales en los ficheros de pesos, cifra que no coincide con la convencion de nombres "35B-A3B" y que se explica por la inclusion de los tensores del cabezal borrador MTP en el repositorio. Los datos de parametros activos y de cuantizacion no se detallan mas alla de la etiqueta FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), multimodal imagen-texto, con cabeza MTP-3 |
| Parametros totales | 56.823.261.843 (metadatos del Hub, incluye cabezal borrador); el nombre del modelo indica 35B |
| Parametros activos | 3B (segun el sufijo "A3B" del nombre; no detallado en la model card) |
| Longitud de contexto | 131.072 tokens (via `--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 para los pesos; KV cache en FP8; versiones adicionales en BF16, GGUF, MLX 4/6/8 bits |
| Idiomas soportados | Ingles, serbio, croata, bosnio, bulgaro, macedonio, esloveno |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura de mezcla de expertos de tipo `qwen4_moe` (la familia Qwen4 actua como referencia en los graficos comparativos de la card), con un cabezal multimodal para entrada imagen-texto y un modo de razonamiento controlable mediante el parametro `reasoning_effort`, que admite los valores `off`, `low`, `high` (por defecto) y `xhigh`. Incorpora una cabeza borrador MTP de tres tokens (MTP-3) pensada para decodificacion especulativa en vLLM y SGLang, con `num_speculative_tokens: 3`.

La model card menciona entrenamiento nativo para harnesses de agentes ("harness-native training across 10 adapters") y evaluacion en 5 harnesses, lo que sugiere un ajuste especifico para flujos de agentes de codigo. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineacion. Tampoco se detalla la innovacion tras la cuantizacion FP8 mas alla de la propia receta de cuantizacion y la inclusion del cabezal borrador.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo (`off`, `low`, `high`, `xhigh`).
- Generacion y edicion de codigo, con etiquetado especifico para "coding-agents".
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Soporte de tool calling y function calling, con parser `qwen4` configurable en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Razonamiento en varios pasos y flujos de agente, con parser de razonamiento `qwen4`.
- Capacidad de limitar la fase de razonamiento mediante un tope de 20.480 tokens y una segunda pasada de 2.048 tokens para la respuesta (documentado como "20K think cap").
- Soporte multilingue en ingles y siete idiomas del entorno balcanico: serbio, croata, bosnio, bulgaro, macedonio y esloveno.
- Decodificacion especulativa integrada mediante MTP-3 para acelerar la inferencia.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y despliegue en vLLM y SGLang.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta entrenado especificamente para harnesses de agentes de codigo y expone tool calling con parser nativo, lo que permite integrarlo en bucles de edicion de repositorio, ejecucion de pruebas y refactorizacion automatizada.
- Asistentes de codigo en IDE con ventana larga: con 131.072 tokens de contexto puede cargar ficheros completos y varios modulos del repositorio en una sola peticion, evitando troceados agresivos.
- Revision de codigo y pull requests: la combinacion de razonamiento configurable y salida estructurada permite generar comentarios de revision con distinto nivel de profundidad segun el caso, ajustando `reasoning_effort`.
- Atencion al cliente multilingue en la region balcanica: cubre serbio, croata, bosnio, bulgaro, macedonio y esloveno ademas de ingles, lo que lo hace util para soporte regional con conversaciones multi-turno y contexto largo.
- Procesamiento de documentos con imagenes: al aceptar imagen y texto en la misma entrada, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados.
- Analisis de matematicas y problemas cuantitativos con trazas de razonamiento: el control de esfuerzo permite forzar cadenas de razonamiento largas en tareas de calculo y verificar el proceso, por ejemplo en consultas como contar primos en un rango.
- Inferencia en produccion con un solo servidor: los pesos FP8 de 56,1 GB caben en una GPU de 80 GB, lo que reduce el coste de infraestructura frente a la variante BF16 para despliegues internos.
- Evaluacion comparativa de eficiencia: la card incluye graficos de frontera de eficiencia frente a Qwen4-35B-A3B, util como referencia para seleccionar modelo en funcion del throughput y la calidad de razonamiento.

## Benchmarks y rendimiento

La model card muestra graficos (por ejemplo, "Efficiency frontier: Qwen4-35B-A3B vs. Sparkle 2.2" y "Inference throughput on 1x H200 FP8") pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada. La card remite explicitamente a la ficha del modelo base (Kvark-Sparkle-2.2-35B-A3B, seccion "evaluation methodology") para los benchmarks completos y la metodologia de evaluacion.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 56,1 GB en disco, por lo que se necesita una GPU con al menos 80 GB para cargar pesos y KV cache en FP8 con contexto largo. El modelo base en BF16 requiere aproximadamente el doble de memoria para los pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 141 GB (la card incluye un grafico de throughput sobre 1x H200 en FP8).
- Cabe en GPU de consumo: no en su configuracion FP8 completa; para RTX 4090 (24 GB) o similares habria que recurrir a las variantes GGUF o MLX del modelo.
- Opciones de despliegue: vLLM y SGLang para FP8 con decodificacion especulativa MTP; llama.cpp, Ollama y LM Studio con los GGUFs; Apple Silicon con las variantes MLX de 4, 6 y 8 bits; transformers como libreria base.
- Latencia y throughput: la card incluye un grafico de velocidad de servicio en 1x H200 FP8, pero no se proporcionan cifras concretas en la informacion disponible. Si se documenta un beneficio de la decodificacion especulativa MTP-3 (`num_speculative_tokens: 3`) sin cuantificar la mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-FP8 | 35B totales / 3B activos (MoE; 56,8B en metadatos de pesos) | 131.072 tokens | Apache 2.0 | safetensors FP8, GGUF, MLX | Multimodal, MTP-3, agentes de codigo, 7 idiomas balcanicos |
| Kvark-Sparkle-2.2-35B-A3B (BF16) | 35B totales / 3B activos (MoE) | 131.072 tokens | Apache 2.0 | safetensors BF16 | Modelo base; incluye benchmarks completos |
| Kvark-Sparkle-2.2-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible en la informacion | Apache 2.0 | GGUF | Orientado a llama.cpp, Ollama y LM Studio |
| Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Referencia de comparacion en los graficos de frontera de eficiencia de la card |

Los modelos comparables directos son las otras variantes del mismo modelo (BF16, GGUF y MLX), ya que no se aprician en la informacion disponible otros modelos de terceros de la misma familia con datos de rendimiento.

## Limitaciones y advertencias

- No hay resultados numericos de benchmarks en esta ficha; cualquier afirmacion de rendimiento relativo a Qwen4-35B-A3B requiere consultar la ficha del modelo base.
- La model card no documenta sesgos conocidos ni datos demográficos del dataset de entrenamiento.
- Riesgo de alucinacion: al ser un modelo multimodal de razonamiento con ventana de 131.072 tokens, la generacion larga aumenta la exposure a errores factuales; no se han publicado tasas de alucinacion.
- El modo de razonamiento puede consumir hasta 20.480 tokens por consulta si no se limita, con un impacto directo en latencia y coste; conviene fijar `reasoning_effort` de forma explicita.
- Cobertura linguistica limitada a ingles y siete idiomas balcanicos: no hay soporte declarado para espanol ni para otras lenguas europeas principales.
- Los 35B parametros totales (56,8B segun metadatos del Hub, incluyendo el cabezal borrador) implican una huella de memoria de 56,1 GB en FP8, incompatible con GPU de consumo de 24 GB sin recurrir a las variantes GGUF o MLX.
- El uso de cuantizacion FP8 puede degradar ligeramente la calidad frente a la version BF16; no se documenta el impacto medido.
- La licencia Apache 2.0 permite uso comercial, pero los checksums solo estan listados en el repositorio (`SHA256SUMS`), sin verificacion independiente publicada.
- No se detalla la metodologia de evaluacion en esta ficha; el autor remite al modelo base para el detalle, lo que dificulta la reproducibilidad sin descargar los repositorios adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- Modelo base (BF16 y benchmarks completos): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Version GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Version MLX 4 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- Version MLX 6 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- Version MLX 8 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- DFlash-2 drafter: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-DFlash2
