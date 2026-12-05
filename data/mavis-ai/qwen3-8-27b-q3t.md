# mavis-ai/Qwen3.8-27B-Q3T

## Resumen

Qwen3.8-27B-Q3T es una cuantizacion derivada del modelo multimodal Qwen3.8-27B, publicada por mavis-ai. No se trata de un ajuste fino ni de un modelo entrenado desde cero: es una conversion sin datos (data-free) del checkpoint oficial en BF16, redistribuida bajo licencia Apache 2.0 y pensada para ejecutarse en Apple Silicon dentro de R.E.V.I.S., un entorno cognitivo local para IA multiagente en Mac.

El modelo base es un transformer denso multimodal de 64 capas que combina 48 capas Gated DeltaNet (atencion lineal con estado recurrente) y 16 capas de atencion completa, con tamano oculto 5120, tamano intermedio de MLP 17408, vocabulario de 248320 tokens y una longitud de contexto de 262144 tokens. Acepta texto, imagenes y video como entrada.

La particularidad de esta build es su esquema de cuantizacion Q3T: las proyecciones MLP de las 64 capas se almacenan como codigos trellis de 3 bits (K3, estilo EXL3 con codebook MCG), mientras que las proyecciones de atencion y Gated DeltaNet usan 6 bits afines con grupo 64. El paquete incluye ademas dos drafters de decodificacion especulativa (DFlash 2 y MTP) y requiere el motor de inferencia propietario de R.E.V.I.S. v1.3.0 o superior, por lo que no funciona en mlx-lm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 48 capas Gated DeltaNet + 16 capas de atencion completa (64 capas totales) |
| Parametros totales | 13.456.936.176 (segun safetensors del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q3T: MLP en trellis 3 bits (K3), proyecciones en 6 bits afines (grupo 64), embeddings y LM head en 8 bits, tensores seleccionados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (trellis-coded para MLP; afines para el resto) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que intercala 48 capas Gated DeltaNet con 16 capas de atencion completa. Gated DeltaNet es un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en contextos largos, mientras que las capas de atencion completa preservan la capacidad de recuperacion exacta. El modelo incluye una torre de vision para procesar imagenes y video, con tamano oculto 5120, MLP intermedio de 17408 y vocabulario de 248320 tokens.

Esta build concreta no aplica ningun entrenamiento: es una cuantizacion data-free del checkpoint BF16, leida a traves de la conversion MLX `mlx-community/Qwen3.8-27B-bf16`. La receta Q3T es fija y no depende de datos de calibracion ni de matrices de importancia. Las proyecciones MLP se codifican con trellis de 3 bits (receta `v3-gss115`, codebook MCG estilo EXL3) tras una rotacion Hadamard de 128 puntos y vectores de signo por canal; la codificacion minimiza el MSE sobre pesos rotados. Las proyecciones de atencion y Gated DeltaNet usan cuantizacion afine de 6 bits con grupo 64 mediante `mx.quantize`. Una regla fija (R1) promueve a 8 bits cualquier tensor cuya tasa de error relativo supere 1,5 veces la mediana de su clase, lo que afecta a las `out_proj` de Gated DeltaNet de las capas 0 y 1 y a la `o_proj` de atencion de la capa 3. Los tensores de seleccion (`in_proj_a`, `in_proj_b`), `conv1d`, `A_log`, `dt_bias`, las normas y la torre de vision se mantienen en BF16.

El paquete incorpora dos drafters de decodificacion especulativa: DFlash 2 (block drafter de 8 bits, 2,35 GB) y MTP (0,50 GB) con su ProposalHead (0,56 GB). La cache KV en tiempo de ejecucion se almacena en 8 bits.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 262144 tokens.
- Procesamiento multimodal de entrada: texto, imagenes y video (pipeline image-text-to-text).
- Razonamiento paso a paso y tareas de varios pasos, con soporte de decodificacion especulativa para acelerar la generacion.
- Capacidades multilingues: no se especifican los idiomas cubiertos en la informacion disponible.
- Integracion en flujos multiagente a traves de R.E.V.I.S., el entorno para el que se empaqueta.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac para desarrollo: el modelo puede ejecutarse integramente en Apple Silicon dentro de R.E.V.I.S., sin enviar datos a la nube, lo que resulta adecuado para equipos que trabajan con codigo propietario o datos sensibles.
- Analisis de documentos con imagenes y texto: la torre de vision en BF16 y el contexto de 262144 tokens permiten procesar capturas, diagramas o paginas escaneadas junto con instrucciones largas en una sola pasada.
- Procesamiento de video para resumenes o extraccion de informacion: el modelo acepta video como entrada y puede generar descripciones o responder preguntas sobre el contenido.
- Agentes multi-paso en local: R.E.V.I.S. esta disenado para IA multiagente, de modo que el modelo puede orquestar subtareas con contexto largo y decodificacion especulativa para reducir latencia.
- Razonamiento sobre bases de codigo extensas: la ventana de 262144 tokens permite incluir varios ficheros y el historial de conversacion en una misma peticion, util para revision de codigo o explicacion de arquitecturas.
- Prototipado de investigación en cuantizacion: el paquete incluye manifiestos (`quantization_policy.json`, `q4t_manifest.json`, `q4t_sources.json`) que documentan la receta, util para estudiar esquemas trellis frente a afines.
- Despliegue en portatiles Mac de gama alta: el peso total de 15,99 GB (14,9 GiB) mas 3,41 GB de drafters permite cargar el modelo en equipos con memoria unificada de 32 GB o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 15,99 GB (14,9 GiB) para los pesos del modelo, mas 3,41 GB de drafters y la cache KV en 8 bits, cuyo tamano depende de la longitud de contexto utilizada.
- Plataforma objetivo: Apple Silicon con memoria unificada. Se recomienda un minimo de 32 GB para margen operativo con contexto moderado; 64 GB o mas para aprovechar contextos largos.
- GPU CUDA: no soportado en la version actual, ya que el motor de inferencia con kernels trellis solo existe en R.E.V.I.S. v1.3.0 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o posterior. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles. La presencia de decodificacion especulativa (DFlash 2 y MTP) sugiere una aceleracion respecto a la generacion autoregresiva estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q3T | 13,46 B (segun safetensors) | 262144 | Texto, imagen, video | Apache 2.0 | Solo R.E.V.I.S. en Apple Silicon |
| Qwen/Qwen3.8-27B (base) | No disponible en la informacion | 262144 | Texto, imagen, video | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) |
| mlx-community/Qwen3.8-27B-bf16 | No disponible en la informacion | 262144 | Texto, imagen, video | Apache 2.0 | mlx-lm / mlx-vlm en Apple Silicon |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP en formato trellis requieren kernels especificos que solo estan disponibles en R.E.V.I.S. v1.3.0 o superior. No es posible ejecutar el modelo en mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantizacion agresiva: el MLP en 3 bits puede degradar la calidad respecto al BF16 original, especialmente en tareas de razonamiento numerico o generacion de codigo. No se publican evaluaciones comparativas.
- Sin datos de calibracion: la receta es data-free, lo que simplifica la reproducibilidad pero puede no ser optima para dominios especificos.
- Idiomas no documentados: la model card no especifica la cobertura linguistica, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta build.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Soporte de tool calling no confirmado: la model card no lo menciona explicitamente.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente pertenecen a los autores originales de Qwen3.8-27B; mavis-ai declara no reclamar la propiedad.
- Dependencia de un ecosistema propietario: el valor practico del paquete esta ligado a R.E.V.I.S., lo que limita la portabilidad a otros entornos.
- Verificacion: los manifiestos del conversor indican que la validacion cubre los bytes almacenados frente a la especificacion, no una pasada completa del motor de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversion MLX BF16 de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
