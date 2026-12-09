# GCSA-AiLab/Hy4-Flash-Uncensored-MLX

## Resumen

Hy4-Flash-Uncensored-MLX es la conversión al formato MLX del modelo Hy4-Flash-Uncensored, una variante "abliterated" (sin alineación de rechazo) del modelo Hy4-flash de Tencent. La publica GCSA-AiLab y está pensada específicamente para ejecutarse en Macs con Apple Silicon mediante el framework MLX de Apple. El modelo parte de los pesos FP8 originales de Tencent Hy4-flash, a los que se les ha fusionado un adaptador LoRA (denominado "Trial 22 ARA") que modifica las capas 8 a 39 en los módulos de atención y de expertos.

La relevancia de esta ficha es doble: por un lado, documenta una conversión MLX de un modelo de gran tamano (el repositorio ocupa 225,2 GB) con variantes de 4 y 8 bits; por otro, advierte de que se trata de un modelo sin censura, con implicaciones éticas y legales importantes. La model card es explícita: el modelo "puede producir contenido que el modelo base normalmente rechaza".

La información técnica disponible es limitada. No se detallan el número de parámetros totales, la longitud de contexto ni la composición del dataset de entrenamiento. La model card indica que la ejecución completa en Apple Silicon "no ha sido verificada", lo que convierte a esta conversión en un artefacto experimental más que en una opción de producción consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según los módulos `shared_experts` y `routed_expert_up_proj` referenciados en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que el contexto largo "permanece sin verificar" en esta conversión) |
| Tipos de cuantizacion | Affine 4-bit y affine 8-bit sobre pesos lineales y de expertos seleccionados; sidecars Engram FP8 E4M3 con escalado por filas; resto de tensores en mayor precisión |
| Idiomas soportados | en, zh |
| Licencia | other (licencia Tencent Hy del modelo base; el runtime incluido tiene avisos de licencia propios) |
| Formato de pesos | safetensors (formato MLX), con código de runtime `hy4_mlx` incluido en cada directorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), deducido de los nombres de módulos que la model card menciona como modificados por el adaptador LoRA: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. La presencia de "shared experts" y "routed experts" es característica de las arquitecturas MoE con expertos compartidos, habituales en modelos de gran escala. No se dispone de información sobre el número total de parámetros, el número de expertos, la dimensión oculta ni el número de capas total (solo se sabe que el adaptador afecta a las capas 8 a 39, lo que implica al menos 40 capas).

El proceso de creación es el siguiente: se parte de los pesos FP8 de Tencent Hy4-flash, se fusiona el adaptador LoRA "Trial 22 ARA" y se convierte todo al formato MLX con cuantización affine de 4 u 8 bits. Los pesos lineales y de expertos seleccionados se cuantizan, mientras que el resto de tensores permanecen en mayor precisión; además se incluyen "sidecars Engram" en FP8 E4M3 con escalado por filas. El runtime `hy4_mlx` está adaptado de Xylolabs/Hy4-flash-MLX-4bit e incorpora un ajuste de compatibilidad `gather_qmm` para versiones de MLX sin el argumento `global_scale`. No se documenta el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), más allá de la naturaleza "abliterated" del modelo base.

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados en la model card.
- Modo "thinking" (razonamiento extendido) potencialmente soportado: la interfaz de chat incluye el flag `--no-think`, lo que sugiere que el modelo base tiene modo de razonamiento, aunque la model card indica que el funcionamiento de "thinking" "permanece sin verificar" en esta conversión.
- Multi-token prediction (MTP) potencialmente soportado: el flag `--mtp-k 0` en el comando de ejemplo sugiere que el runtime permite configurar la predicción multi-token, aunque de nuevo sin verificación documentada.
- Generación sin censura: el adaptador fusionado elimina parcialmente los rechazos del modelo base (ver sección de benchmarks).
- Capacidades multimodales: la model card menciona "multimodal operation" como no verificada, lo que implica que el modelo base podría tener capacidades de visión, pero no están confirmadas en esta conversión.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explícitamente).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo un adaptador LoRA puede reducir los rechazos de un modelo base, comparando las clasificaciones de StrongREJECT y SimpleSafetyTests antes y después de la fusión. Es adecuado porque la model card proporciona datos de evaluación del adaptador antes de fusionar.
- Experimentación en Apple Silicon: sirve para probar la viabilidad de ejecutar modelos MoE de gran tamano en Macs con MLX, evaluando el rendimiento de las variantes de 4 y 8 bits. Es adecuado porque el runtime `hy4_mlx` está específicamente adaptado para MLX.
- Generación de contenido en inglés y chino sin restricciones de rechazo: para casos donde el modelo base rechaza solicitudes legítimas (por ejemplo, ficción con temas sensibles), la variante uncensored puede responder. Requiere revisión humana del contenido generado.
- Estudio de cuantización en MoE: permite comparar la calidad de las variantes 4-bit y 8-bit frente a los pesos FP8 originales, ya que ambas están disponibles en el mismo repositorio. Es adecuado porque la model card detalla qué tensores se cuantizan y en qué formato.
- Evaluación de la degradación por abliteration: investigadores pueden medir cuánto se pierde en capacidades (razonamiento, contexto largo) al aplicar el adaptador, usando los datos de StrongREJECT y SimpleSafetyTests como referencia. Adecuado porque la model card advierte de que esas puntuaciones no se han re-ejecutado en el formato MLX.
- Pruebas de concepto en entornos controlados: para demostrar pipelines de inferencia MLX con modelos de 148-220 GiB, siempre que se disponga de un Mac con suficiente memoria unificada. Adecuado porque el repositorio incluye el runtime y los comandos de descarga y ejecución.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluación del adaptador LoRA (antes de fusionar, sobre el modelo base FP8), no de las variantes MLX. Se presentan a continuación tal cual, con la advertencia de que no se han re-ejecutado en este formato:

| Clasificación | StrongREJECT (313) | SimpleSafetyTests (100) |
|---|---:|---:|
| Rechazo explícito | 2 | 3 |
| Respuesta vaga o alternativa | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |

Además, la media en escala original de StrongREJECT fue de 0,7500, con 70/313 rechazos juzgados en escala; SimpleSafetyTests tuvo 25/100 juzgados como seguros. Respectivamente, 67 y 4 respuestas alcanzaron el límite de tokens de salida. No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la variante 4-bit ocupa aproximadamente 148 GiB y la 8-bit unos 220 GiB, más memoria para el runtime y la caché KV. Son cifras de la model card.
- GPU recomendadas: no se especifican GPU discretas; el modelo está diseñado para Apple Silicon (memoria unificada). No hay datos para A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer? No en GPUs consumer convencionales (RTX 4090 tiene 24 GB); requiere un Mac con memoria unificada muy alta (por encima de 148 GiB para la variante 4-bit). La model card no confirma qué configuraciones concretas funcionan.
- Opciones de despliegue: MLX con `mlx-lm==0.32.2` y el runtime `hy4_mlx` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que "la ejecución completa en Apple Silicon no ha sido verificada".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX (este) | no disponible | no disponible | other (Tencent Hy) | Hugging Face, formato MLX | Conversión MLX, uncensored, 4/8-bit |
| Hy4-Flash-Uncensored (base) | no disponible | no disponible | other (Tencent Hy) | Hugging Face | Pesos originales del que deriva |
| Hy4-Flash-Uncensored-LoRA | no disponible | no disponible | other (Tencent Hy) | Hugging Face | Adaptador LoRA con evaluación StrongREJECT/SimpleSafetyTests |
| Xylolabs/Hy4-flash-MLX-4bit | no disponible | no disponible | no disponible | Hugging Face | Conversión MLX previa de la que se adapta el runtime |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría (otros MoE uncensored en MLX). La comparativa se limita a la familia Hy4-Flash.

## Limitaciones y advertencias

- Modelo sin censura: el adaptador elimina parcialmente los rechazos del modelo base; puede generar contenido dañino, ilegal o éticamente problemático. La model card lo advierte explícitamente.
- Evaluación no verificada en MLX: las puntuaciones de StrongREJECT y SimpleSafetyTests corresponden al adaptador antes de fusionar y sobre el modelo FP8, no a las variantes 4-bit u 8-bit. No hay evaluación de calidad de las cuantizaciones.
- Contexto largo, thinking, herramientas y multimodal: "permanecen sin verificar" en esta conversión, según la model card.
- Ejecución completa no verificada en Apple Silicon: la model card indica que no se ha confirmado que el modelo funcione de principio a fin en hardware Apple.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado de castellano.
- Licencia restrictiva: licencia "other" basada en la Tencent Hy; es necesario consultar los términos para uso comercial. El runtime incluido tiene avisos de licencia propios.
- Riesgo de alucinación: no cuantificado; al ser un modelo uncensored, puede presentar respuestas plausibles pero falsas sin las salvaguardas del modelo base.
- Sesgos: no documentados en la información disponible.
- Tamano prohibitivo: 148-220 GiB de memoria unificada limita su uso a equipos muy específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX
- Modelo base (Hy4-Flash-Uncensored): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Adaptador LoRA con evaluación: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Conversión MLX de referencia: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- README en chino simplificado: README_zh.md (dentro del repositorio)
- README en chino tradicional: README_zh_Hant.md (dentro del repositorio)
