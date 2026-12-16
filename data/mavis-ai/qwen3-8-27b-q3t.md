# mavis-ai/Qwen3.8-27B-Q3T

## Resumen

mavis-ai/Qwen3.8-27B-Q3T es una cuantización derivada del modelo multimodal Qwen3.8-27B de Alibaba (Qwen Team), publicada por mavis-ai para su sistema R.E.V.I.S., un "Cognitive OS" local orientado a IA multiagente en Apple silicon. No es un fine-tune: se trata de una conversión sin datos de calibración (data-free) del checkpoint oficial en BF16, redistribuida bajo Apache 2.0.

El modelo base es un transformer denso multimodal de 27B parámetros con 64 capas (48 Gated DeltaNet y 16 de atención completa), tamaño oculto 5120, MLP intermedio de 17408, vocabulario de 248320 tokens y contexto de 262144 tokens. Acepta texto, imágenes y vídeo. La cuantización Q3T combina MLP en 3 bits con codificación trellis (K3) y proyecciones en 6 bits afines, reduciendo los pesos a 15,99 GB (14,9 GiB).

Su relevancia radica en que demuestra una receta de cuantización agresiva (3 bits en MLP) sin calibración, empaquetada con borradores de decodificación especulativa (DFlash 2 y MTP) para acelerar la inferencia. La contrapartida es que los tensores trellis requieren kernels propios de Q.E.L.V.A.R.I. y no funcionan en mlx-lm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal híbrido: 64 capas (48 Gated DeltaNet + 16 full attention), hidden size 5120, MLP intermedio 17408 |
| Parametros totales | 27B (modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q3T: MLP 3-bit trellis (K3, codebook MCG estilo EXL3, receta v3-gss115) + proyecciones 6-bit affine (grupo 64) + embeddings/LM head 8-bit affine + tensores BF16 (vision tower, conv1d, A_log, dt_bias, norms, in_proj_a/b); KV cache 8-bit en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core 9,56 GB + 8 ficheros trellis de 0,80 GB), con borradores en subcarpeta drafts/ |
| Tamano de pesos | 15,99 GB decimales (14,9 GiB); borradores 3,41 GB adicionales |
| Vocabulario | 248320 tokens |
| Modalidades de entrada | Texto, imágenes, vídeo |
| Libreria | trellis (motor Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.0+) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso con una arquitectura híbrida: 48 capas de Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa, con tamaño oculto 5120 y MLP de 17408. Incluye una torre de visión para procesar imágenes y vídeo, y un vocabulario de 248320 tokens. El contexto alcanza 262144 tokens. Se desconoce el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO, ya que la model card disponible no lo detalla.

La cuantización Q3T es una receta fija y data-free: no usa conjunto de calibración, redondeo Hessiano, matriz de importancia ni QAT. Las 192 matrices MLP (gate, up, down de las 64 capas) se almacenan como códigos trellis de 3 bits con rotación Hadamard de 128 puntos y vectores de signo por canal (suh, svh); la codificación minimiza el MSE de los pesos rotados. Las proyecciones de atención y de Gated DeltaNet se cuantizan a 6 bits afines con grupo 64 mediante `mx.quantize`. La regla R1 eleva a 8 bits afines cualquier tensor cuyo error relativo MSE en trellis supere 1,5 veces la mediana de su clase (afecta a out_proj de capas 0 y 1 y a atención). El paquete incluye dos borradores de decodificación especulativa: DFlash 2 (bloque, 8-bit affine, 2,35 GB) y MTP con ProposalHead (0,50 + 0,56 GB).

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de texto, imagen y vídeo.
- Comprensión de imágenes y vídeo mediante torre de visión en BF16.
- Contexto largo de hasta 262144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa integrada mediante borradores DFlash 2 y MTP, con cabecera de propuesta para el borrador MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con privacidad total: el modelo corre íntegramente en Apple silicon dentro de R.E.V.I.S., sin llamadas a la nube, gracias a los 15,99 GB de pesos y al KV cache de 8 bits que reduce el consumo de memoria en contextos largos.
- Análisis de documentos extensos: con 262144 tokens de contexto puede procesar informes, contratos o bases de código completas en una sola pasada, manteniendo coherencia entre secciones.
- Procesamiento de imágenes y vídeo en flujo local: la torre de visión en BF16 permite describir, resumir o extraer información de capturas, fotografías y clips sin salir del equipo.
- Orquestación multiagente: al estar diseñado para R.E.V.I.S., encaja como modelo principal en pipelines de agentes locales donde varios subagentes comparten el mismo motor Q.E.L.V.A.R.I.
- Inferencia acelerada con decodificación especulativa: los borradores DFlash 2 y MTP incluidos permiten reducir la latencia de generación en tareas de texto repetitivo o de contexto largo.
- Evaluación de técnicas de cuantización extrema: útil para investigadores que estudian cuantización trellis sin calibración (K3) y su impacto en calidad frente a formatos afines convencionales.
- Prototipado de aplicaciones multimodales en escritorio: integración en herramientas locales de edición, accesibilidad o automatización de escritorio que requieran texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pesos de 15,99 GB (14,9 GiB) más borradores de 3,41 GB; el KV cache en 8 bits añade consumo variable según la longitud de contexto. En la práctica, se recomienda al menos 24-32 GB de memoria unificada para contexto moderado.
- GPU recomendadas: el modelo está orientado a Apple silicon (memoria unificada de chips M-series con 32 GB o más). No se indica compatibilidad con GPU NVIDIA.
- GPU de consumo: no disponible para NVIDIA; en Apple silicon, equipos con 32 GB o más de memoria unificada.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.0 o superior con el motor Q.E.L.V.A.R.I. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM por los tensores trellis.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y MTP está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q3T | 27B (base) | 262144 | Q3T (trellis 3-bit MLP + 6-bit proyecciones) | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| Qwen/Qwen3.8-27B | 27B | 262144 | BF16 | Apache 2.0 | transformers, vLLM, mlx-lm, mlx-vlm |
| mlx-community/Qwen3.8-27B-bf16 | 27B | 262144 | BF16 (MLX) | Apache 2.0 | mlx-lm, mlx-vlm |

El modelo cuantizado reduce el tamaño de pesos respecto al BF16 original a cambio de perder compatibilidad con los motores estándar, quedando restringido a R.E.V.I.S. No se dispone de datos de benchmarks para comparar calidad frente a las versiones BF16.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores trellis (.trellis, .suh, .svh) requieren los kernels de Q.E.L.V.A.R.I.; el modelo no carga en mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantización agresiva: el MLP en 3 bits puede degradar la calidad en tareas sensibles; no se publican evaluaciones que lo confirmen o desmientan.
- Sin calibración: la receta data-free no usa datos de evaluación ni QAT, por lo que el impacto en precisión es incierto.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos para esta cuantización.
- Idiomas soportados: no disponibles; se desconoce el rendimiento en castellano.
- Tool calling y agentes: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los borradores (DFlash de Z-Lab) tienen sus propias condiciones; conviene revisar la licencia del checkpoint original.
- Recuento de parámetros sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Verificación: la conversión comprobó los bytes almacenados frente a la especificación, pero no se documenta una pasada forward de Q.E.L.V.A.R.I. en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversión BF16 MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv): https://arxiv.org/abs/2602.06036
