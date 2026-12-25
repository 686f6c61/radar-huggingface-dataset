# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen
Qwen3.8-27B-Uncensored-MLX-8bit es un derivado cuantizado a 8 bits en formato MLX de Qwen/Qwen3.8-27B, un modelo denso nativo de vision-lenguaje de la familia Qwen. La cuantizacion y el ajuste han sido realizados por el autor de la comunidad hletrd (Jiyong Youn), que elimina los rechazos mediante una proyeccion sin entrenamiento sobre el modelo de lenguaje mientras mantiene intacto el codificador de vision en BF16.

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros con 64 capas y un diseno hibrido que combina Gated DeltaNet (atencion lineal) y Gated Attention clasica, lo que le permite mantener una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Incluye soporte nativo de imagen y video, control flexible del modo de razonamiento (etiquetas think activables por peticion) y capacidades agenticas orientadas a tareas de larga duracion.

Su relevancia actual reside en que ofrece, en una sola pieza de 29,50 GB, un modelo de vision-lenguaje sin restricciones de rechazo para usuarios de Apple Silicon con memoria unificada, con una divergencia KL media de 0,0012 frente a la version BF16 sin censura, lo que supone una perdida de precision practicamente despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; layout hibrido 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (recuento declarado por el autor del modelo base; sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 8 bits en MLX (existe tambien build de 4 bits: 17,74 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (7 archivos, 29,50 GB) |

Datos adicionales de configuracion del modelo base: dimension oculta 5120, embedding de tokens 248.320 (con padding), 64 capas, Gated DeltaNet con 48 cabezas lineales de atencion para V y 16 para QK (dimension de cabeza 128), Gated Attention con 24 cabezas Q y 4 KV (dimension de cabeza 256, RoPE 64) y FFN con dimension intermedia 17.408. Incluye MTP (Multi-Token Prediction) entrenado en varios pasos.

## Arquitectura y entrenamiento
La arquitectura es un transformer denso hibrido: de cada 16 bloques, 3 usan Gated DeltaNet (atencion lineal con 48 y 16 cabezas) y 1 usa Gated Attention clasica con atencion agrupada (24 cabezas Q frente a 4 KV). Esta mezcla reduce el coste computacional del contexto largo sin renunciar a la calidad recuperativa de la atencion estandar, y explica la ventana nativa de 262.144 tokens. El codificador de vision del modelo base procesa imagenes y videos, incluidos diagramas STEM, documentos y videos de hasta una hora de duracion.

Sobre el proceso de entrenamiento original no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; la model card solo indica que el modelo base paso por preentrenamiento y postentrenamiento, con razonamiento por defecto activable y aproximacion multi-paso en MTP. La modificacion de hletrd es una proyeccion sin entrenamiento para eliminar rechazos sobre el modelo de lenguaje; el codificador de vision permanece en BF16 sin cambios. La build de 8 bits se valido en PyTorch sobre una NVIDIA H200 frente a la version BF16 sin censura, con ventanas de 512 tokens: KL media de 0,0012 (WikiText-2 0,0010, chat 0,0017, held-out 0,0010) y 98,73% de coincidencia top-1, frente a 0,0256 de KL y 93,35% de top-1 en la build de 4 bits. La build se reconstruyo el 22-12-2026 con una pasada de eliminacion de rechazos mas cercana al modelo upstream e incluye el codificador de vision para su uso en `mlx-vlm`.

## Capacidades
- Generacion de texto, razonamiento, codigo y tareas de trabajo profesional y de investigacion.
- Comprension nativa de imagen y video: diagramas STEM, documentos y videos de hasta una hora.
- Razonamiento prolongado con modo de pensamiento activado por defecto (etiquetas think), desactivable por peticion, con control de profundidad mediante `reasoning_effort` y `preserve_thinking` para retener el razonamiento de mensajes previos.
- Capacidades agenticas: planificacion autonoma, manejo de retroalimentacion del entorno y ejecucion de tareas multi-paso de larga duracion.
- Integracion con harnesses y herramientas de desarrollo populares.
- Compatibilidad de inferencia mediante `mlx-vlm` (entorno MLX/Apple Silicon).
- Prediccion multi-token (MTP) entrenada en varios pasos.
- Idiomas soportados y soporte explicito de tool calling en la informacion disponible: no disponibles.

## Casos de uso
- Analisis de documentos y diagramas tecnicos: el modelo procesa documentos y diagramas STEM de forma nativa con su codificador de vision, por lo que puede extraer informacion de manuales o papers en una sola pasada sin OCR externo.
- Resumen y consulta de videos largos: con soporte nativo de videos de hasta una hora y 262.144 tokens de contexto, resulta adecuado para revision de grabaciones de reuniones, clases o demostraciones tecnicas.
- Asistente de codigo en local para Apple Silicon: la build MLX de 8 bits se ejecuta con `mlx-vlm` en Macs de memoria unificada, permitiendo asistencia de programacion sin depender de APIs externas.
- Tareas agenticas multi-paso: el modelo esta disenado para planificacion autonoma y respuesta a retroalimentacion del entorno, lo que lo hace apto para agentes que ejecutan secuencias de herramientas y pasos encadenados.
- Investigacion sobre alineacion y rechazos: el emparejamiento de builds censurada y sin censura del mismo modelo base, con metricas KL y tasas de rechazo documentadas, lo convierte en una referencia para estudiar los efectos de la eliminacion de rechazos.
- Procesamiento de contexto de gran longitud: la ventana ampliable hasta 1.000.000 tokens permite analizar repositorios completos, libros tecnicos o registros extensos en una sola conversacion.
- Razonamiento configurable por coste: con `reasoning_effort` y la posibilidad de desactivar el modo de pensamiento, se puede ajustar la profundidad de razonamiento por peticion segun el presupuesto de latencia.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion: KL media y coincidencia top-1 frente a la version BF16 sin censura (medido en PyTorch sobre H200, ventanas de 512 tokens).

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |

Evaluacion del efecto de la eliminacion de rechazos, medida en BF16 antes de la cuantizacion y con el modo de pensamiento desactivado:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

No se han publicado en la informacion disponible resultados de benchmarks de otros modelos comparables ni datos de latencia o throughput.

## Requisitos de hardware
- Memoria unificada recomendada: al menos 48 GB en Mac con Apple Silicon; los pesos ocupan 29,50 GB y `mlx-vlm` necesita margen adicional para el contexto y el estado de inferencia.
- GPU compatibles: solo Apple Silicon via MLX. No se distribuyen pesos para CUDA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta con 48 GB o mas de memoria unificada. No es ejecutable en GPUs NVIDIA/AMD con este formato de pesos.
- Opciones de despliegue: `mlx-vlm>=0.8.6` mediante `python -m mlx_vlm.generate`. vLLM, llama.cpp, Ollama y TGI no son compatibles con pesos MLX; para esos entornos habria que usar la variante BF16 o las versiones Transformers del modelo base Qwen/Qwen3.8-27B.
- Latencia y throughput estimados: no disponibles.
- Para la build de 4 bits se requieren 17,74 GB, lo que reduce el minimo de memoria unificada a partir de unos 32-36 GB, a costa de bajar la coincidencia top-1 al 93,35%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B (denso) | 262.144 (hasta 1M) | 8 bits MLX | safetensors MLX | Apache-2.0 | KL 0,0012 vs BF16 sin censura; top-1 98,73% |
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B (denso) | 262.144 (hasta 1M) | 4 bits MLX | safetensors MLX | Apache-2.0 | KL 0,0256; top-1 93,35% |
| Qwen/Qwen3.8-27B (base oficial) | 27B (denso) | 262.144 (hasta 1M) | BF16 y cuantizaciones Transformers | safetensors Transformers | Apache-2.0 | MMLU 82,63%, GSM8K 88,63%, ARC-C 72,78%, HellaSwag 76,07%, IFEval 80,41% |
| Qwen3.8-27B-Uncensored (BF16) | 27B (denso) | 262.144 (hasta 1M) | BF16 | safetensors | Apache-2.0 | MMLU 82,92%, GSM8K 87,95%, ARC-C 72,44%, HellaSwag 78,13%, IFEval 82,62% |

Comparativa con modelos de otros fabricantes: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una derivacion de terceros, no oficial de Qwen; los problemas de calidad o seguridad derivados de la modificacion no estan cubiertos por el equipo del modelo base.
- La eliminacion de rechazos implica que el modelo puede generar contenido peligroso, ilegal o danino que el modelo original rechazaria; es responsabilidad del despliegador aplicar filtros o politicas propias antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones incorrectas; la eliminacion de rechazos puede incrementar la confianza en respuestas erroneas en dominios sensibles. No se han publicado tasas de alucinacion.
- La model card declara un efecto minimo en benchmarks medios (MMLU +0,29 puntos, GSM8K -0,68 puntos), pero no detalla el impacto en subconjuntos de seguridad ni en contenido bilingue.
- Idiomas soportados: no disponible. No se garantiza el comportamiento en idiomas distintos del ingles sin pruebas propias.
- Restricciones de licencia: Apache-2.0, igual que el modelo original, con permiso de uso comercial; deben conservarse los archivos LICENSE y NOTICE.
- Solo compatible con el runtime MLX de Apple Silicon; no es desplegable en infraestructura CUDA con vLLM, TGI o SGLang sin recurrir a las versiones Transformers del modelo base.
- El recuento de parametros (27B) es una declaracion del autor del modelo base y no ha sido verificado de forma independiente; no debe usarse para inferir tamanos de pesos o VRAM distintos de los 29,50 GB documentados.
- Contexto ampliable a 1.000.000 tokens: la extensibilidad mas alla de 262.144 es una capacidad declarada del modelo base, no validada por el autor de esta build; el uso a esas longitudes requiere memoria adicional considerable.
- El modelo no ha recibido actualizaciones ni comentarios de la comunidad (0 likes, 675 descargas en la fecha de consulta), por lo que el soporte y el seguimiento de errores son limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Version de 4 bits: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Version BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentacion de benchmarks y metodo: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Datos brutos de precision: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Manifiesto de sumas de comprobacion: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/MANIFEST
- Libro de licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/LICENSE
- Servicio hospedado oficial de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
