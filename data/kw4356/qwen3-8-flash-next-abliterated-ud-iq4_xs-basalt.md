# kw4356/Qwen3.8-Flash-Next-Abliterated-UD-IQ4_XS-Basalt

## Resumen
Qwen3.8 Flash Next Abliterated-UD-IQ4_XS-Basalt es una conversion al formato Basalt de un pack GGUF (UD-IQ4_XS) del modelo Qwen3.8-Flash-Next-Abliterated publicado por el usuario SC117. El modelo original procede de la familia Qwen (equipo Qwen) y esta distribuido con la arquitectura de mezcla de expertos (MoE), con capacidad multimodal image-text-to-text. La variante "abliterated" es una edicion comunitaria que elimina o atenua direcciones de rechazo del modelo base Qwen3.8-Flash-Next.

La ficha corresponde a una cuantizacion IQ4_XS de 91 GB generada con Basalt-Ampere v0.11.0, orientada a ejecucion local en GPUs de gama consumer con memoria amplia o configuraciones multi-GPU. El punto de interes tecnico es la combinacion de una ventana de contexto configurable de hasta 262144 tokens, un borrador MTP (multi-token prediction) para decodificacion especulativa y procesamiento de vision con un proyector importado de Basalt.

No es un modelo para produccion directa: se trata de un artefacto de cuantizacion sin evaluacion publicada del autor ni benchmarks de calidad, por lo que su uso encaja mejor en experimentacion local, despliegue en entornos controlados y estudio de tecnicas de cuantizacion y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal image-text-to-text; familia Qwen3.8 Flash Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262144 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | IQ4_XS (formato Basalt), derivado de un pack GGUF UD (Unsloth Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para esta conversion; el modelo base Qwen3.8-Flash-Next se rige por Qwen Community License 1.0 |
| Formato de pesos | Basalt (biblioteca `basalt`), conversion desde GGUF |

Datos adicionales del repositorio: tamano de 97.6 GB (el autor indica 91 GB de ficheros), pipeline `image-text-to-text`, autor `kw4356`, 0 descargas y 2 likes en el momento de la consulta. Creado el 2026-12-28 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de mezcla de expertos de la familia Qwen3.8 Flash Next, segun las etiquetas del repositorio (`moe`, `qwen3.8`) y el propio nombre del modelo. El artefacto publicado anade tres piezas propias de Basalt: el proyector de vision, el tokenizador y una seccion de drafter MTP (multi-token prediction) que habilita decodificacion especulativa en inferencia. La conversion fue realizada con Basalt-Ampere v0.11.0 y cuantizada en IQ4_XS a partir del pack UD-GGUF de SC117.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base o la variante abliterated han pasado por RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla el metodo exacto de "abliteration" aplicado (habitualmente elimina o proyecta fuera la direccion de rechazo en las matrices de pesos). El modelo base original es Qwen/Qwen3.8-Flash-Next, del equipo Qwen.

## Capacidades
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto, mediante el proyector de vision incluido en el paquete.
- Generacion de texto de contexto largo: soporte configurable de hasta 262144 tokens, con modo de razonamiento de esfuerzo variable (`reasoning-effort`: medium/low/high) y presupuesto de tokens de razonamiento.
- Decodificacion especulativa: el paquete incluye un drafter MTP que permite acelerar la generacion en inferencia local.
- Razonamiento multi-paso y modo de razonamiento con etiquetas think, heredado del modelo Qwen3.8.
- Posible soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, ya que no aparece documentado en la ficha del autor.
- Multilingue: no disponible (no se detallan idiomas soportados).
- Ajustes de inferencia recomendados por el autor: KV cache int8 con `kv-pool`, prefill de 4096 tokens, `temperature` 1.0, `top-p` 0.95, `top-k` 20 y `repetition_penalty` 1.05.

## Casos de uso
- Laboratorio de cuantizacion: evaluar la calidad de IQ4_XS frente al GGUF original de SC117 en tareas de texto y vision, para decidir el nivel de calidad util en memoria consumer.
- Inferencia local multimodal en estaciones de trabajo: procesar imagenes y preguntas asociadas (analisis de capturas, graficos o documentos) con un modelo MoE cuantizado de 91 GB en configuraciones multi-GPU como la del autor (2 x RTX 3080 20 GB + 128 GB DDR4).
- Estudio de decodificacion especulativa: comparar throughput con y sin la seccion MTP del drafter en un contexto de 64K, donde el autor reporta 1500-1800 tps de prefill y 70-100 tps de decode.
- Desarrollo de aplicaciones con contexto muy largo: experimentar con conversaciones de hasta 262144 tokens, util para resumenes de corpus extensos o analisis de documentos, siempre que se valide la calidad en la cuantizacion.
- Base para ajuste fino o destilacion en investigacion academica: al estar liberado bajo Apache 2.0 en esta conversion, puede servir como punto de partida en entornos de investigacion sobre modelos sin alineamiento de rechazo.
- Integracion en pipelines de evaluacion de seguridad: comparar el comportamiento de la variante abliterated frente al modelo original en tareas de generacion de contenido sensible, para documentar riesgos y capacidades.
- Prototipado de agentes con razonamiento: usar el modo de razonamiento con presupuesto de 24000 tokens y el contexto largo para tareas de planificacion y ejecucion sobre herramientas, cuando se implementen en la capa de aplicacion.

## Benchmarks y rendimiento
La ficha del autor proporciona datos de rendimiento de inferencia, no de calidad. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la informacion disponible.

| Metrica | Resultado (contexto 64K) |
|---|---|
| Throughput de prefill | 1500-1800 tps |
| Throughput de decode | 70-100 tps |
| Hardware de la medicion | 2 x RTX 3080 20 GB + 128 GB DDR4, split, KV cache int8 |

## Requisitos de hardware
- VRAM estimada para inferencia: 91 GB de ficheros en disco; en GPU la cuantizacion IQ4_XS exige del orden de 45-55 GB de VRAM para caber los pesos en GPU, ademas de la KV cache (int8 configurada) y el proyector de vision. La configuracion del autor usa 2 x RTX 3080 20 GB (40 GB en GPU) con `gpu-mode: split`, `resident-experts: true` y 128 GB de DDR4 como apoyo; es un dato de hardware recomendado, no una estimacion oficial.
- GPUs recomendadas: configuraciones multi-GPU de 24-48 GB o superiores para ejecucion comoda (2 x RTX 3090, 2 x RTX 4090, A6000, A100 40/80 GB, H100), o bien descomposicion GPU+RAM como en el ejemplo.
- Cabe en consumer GPU: si, con dos o mas RTX 3080 20 GB como en la configuracion de referencia; una unica GPU de 24 GB no es suficiente para los pesos completos en GPU y requeriria descarga a RAM.
- Opciones de despliegue: el paquete esta en formato Basalt, que requiere la libreria `basalt` (no compatible directamente con vLLM, llama.cpp u Ollama sin reconversion previa). Es posible partir del GGUF original SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF para usar llama.cpp u Ollama.
- Latencia y throughput: prefill 1500-1800 tps y decode 70-100 tps a 64K de contexto en la configuracion descrita, con `prefill: 4096`, `spec: 6` y `max-running: 1`.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados con datos cuantitativos en la informacion proporcionada. Las referencias mas directas son los dos artefactos de los que deriva este paquete:

| Modelo | Formato | Tamano | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| kw4356/Qwen3.8-Flash-Next-Abliterated-UD-IQ4_XS-Basalt | Basalt, IQ4_XS | 91 GB | Apache 2.0 (conversion) | hasta 262144 tokens | Esta ficha; mediciones del autor |
| SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF | GGUF (UD) | no disponible | Apache 2.0 | no disponible | Modelo base de esta conversion |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | Qwen Community License 1.0 | no disponible | Modelo original del equipo Qwen |

## Limitaciones y advertencias
- La variante "abliterated" elimina o atenua los mecanismos de rechazo: aumenta el riesgo de generar contenido sensible, ilegal o danino y reduce la utilidad de las salvaguardas del modelo original. No es recomendable exponerla en productos de cara al publico sin filtros y evaluacion propios.
- No hay benchmarks de calidad publicados para esta cuantizacion: IQ4_XS puede introducir degradaciones notables en tareas de razonamiento y vision frente al modelo original en precision completa.
- Riesgo de alucinacion: no se documenta la tasa de alucinacion; el modelo base es de 2026 y no hay evaluaciones publicadas en la informacion disponible.
- Idiomas y datos de entrenamiento: no disponibles; no se confirma que el modelo este optimizado para castellano.
- Licencia: la conversion se publica bajo Apache 2.0, pero el modelo base Qwen3.8-Flash-Next mantiene la Qwen Community License 1.0, que puede imponer condiciones adicionales (incluidos requisitos de atribucion y umbrales de uso comercial) que el conversor no puede relajar. Verificar antes de uso comercial.
- Soporte de tool calling/function calling no confirmado en la informacion disponible.
- Requiere la libreria `basalt`; no es directamente compatible con los servidores de inferencia mas habituales (vLLM, TGI, llama.cpp, Ollama) sin reconversion.
- Tamano del repositorio de 97.6 GB (frente a los 91 GB declarados de ficheros): verificar integridad de las descargas.
- Repositorio con 0 descargas y 2 likes: sin validacion comunitaria ni mantenimiento garantizado.
- El modo de razonamiento y la etiqueta think deben supervisarse en produccion para controlar costes de tokens y latencia.

## Enlaces
- Hugging Face de esta cuantizacion: https://huggingface.co/kw4356/Qwen3.8-Flash-Next-Abliterated-UD-IQ4_XS-Basalt
- Modelo base GGUF: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Sin paper, blog ni demo adicionales en la informacion disponible.
