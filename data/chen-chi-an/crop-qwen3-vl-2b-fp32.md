# Chen-Chi-An/CROP-Qwen3-VL-2B-FP32

## Resumen

CROP-Qwen3-VL-2B-FP32 es un ajuste fino (fine-tuning) del modelo vision-language Qwen3-VL-2B-Instruct de Alibaba, especializado en reconocimiento fino de cultivos y enfermedades de plantas para el ambito agricola. Lo desarrolla el usuario Chen-Chi-An y se distribuye a traves de Hugging Face bajo acceso restringido (gated), requiriendo la aceptacion previa de condiciones.

El modelo parte de la arquitectura Qwen3-VL (transformer multimodal con torre de vision y LLM decoder) con 2.127.532.032 parametros, y ha sido entrenado sobre el dataset propio Chen-Chi-An/CROP-Agricultural-SFT para tareas de image-text-to-text orientadas a diagnostico fitosanitario. Su relevancia actual reside en el creciente interes por aplicar modelos de vision-lenguaje de bajo coste computacional a la agricultura de precision, permitiendo clasificacion e interpretacion de imagenes de cultivos en entornos con recursos limitados.

Al estar construido sobre un modelo de 2B de parametros, es desplegable en GPUs de consumo y en entornos edge, lo que lo hace adecuado para inspeccion en campo mediante dispositivos moviles o estaciones de bajo perfil. El repositorio pesa 8,5 GB, coherente con una distribucion en precision FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (Qwen3-VL): torre de vision + decoder transformer |
| Parametros totales | 2.127.532.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision FP32 en el checkpoint publicado; no se listan cuantizaciones GGUF o AWQ |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-2B-Instruct, un vision-language transformer que combina una torre de codificacion de imagen con un modelo de lenguaje autoregresivo para tareas de image-text-to-text conversacional. El ajuste fino se ha realizado sobre el dataset Chen-Chi-An/CROP-Agricultural-SFT, orientado a reconocimiento fino de cultivos, diagnosis de enfermedades y clasificacion agricola.

La informacion publicada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada adicionales mas alla del SFT indicado. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) ni los hiperparametros del ajuste fino. El checkpoint se distribuye en FP32 sin cuantizacion, lo que explica el tamano del repositorio (8,5 GB) frente a los ~4,3 GB esperables en FP16.

## Capacidades

- Generacion de texto conversacional multimodal en ingles.
- Reconocimiento fino de cultivos y plantas a partir de imagenes.
- Identificacion y clasificacion de enfermedades o condiciones fitosanitarias.
- Comprension de imagenes con descripcion textual asociada (image-text-to-text).
- Soporte de formato caracteristico de Qwen3-VL para conversaciones multi-turno con imagenes.
- Integracion con la libreria `transformers` y la pipeline `image-text-to-text`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso estructurado, vision de video, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Diagnostico de enfermedades en campo: un agricultor fotografia una hoja o planta y el modelo responde con la posible patologia y descripcion, gracias a su tarea especializada en reconocimiento fitosanitario.
- Clasificacion de cultivos en inventario agricola: procesado batch de imagenes de parcelas para etiquetar tipos de cultivo en sistemas de gestion agraria.
- Asistente conversacional para tecnicos agricolas: dialogos multi-turno en los que se adjuntan imagenes de sintomas y se consultan recomendaciones en lenguaje natural.
- Analisis de calidad en post-cosecha: revision de imagenes de frutos o productos para detectar danos o alteraciones mediante el reconocimiento fino entrenado.
- Integracion en aplicaciones moviles de bajo perfil: al ser un modelo de 2B parametros, puede ejecutarse en GPUs de consumo o en estaciones edge dentro de instalaciones rurales.
- Monitorizacion automatica con drones o camaras: pipeline de captura de imagenes de cultivos que envia cada fotograma al modelo para detectar anomalias y generar informes textuales.
- Investigacion agronomica: generacion de descripciones textuales de muestras fotografiadas para anotacion semiautomatica de datasets o apoyo en estudios fenotipicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 8,5 GB solo para pesos, mas memoria para la torre de vision, cache KV y overhead de activaciones; se situa en el rango de 10-12 GB segun el contexto efectivo.
- VRAM estimada en FP16 (si se convierte manualmente): aproximadamente 4,3 GB de pesos, en torno a 6-7 GB totales en inferencia.
- GPU recomendadas para FP32: no cabe en GPUs de consumo con menos de 12 GB; util en A10, L4, A100 40 GB o H100 80 GB.
- GPU recomendadas para FP16 o cuantizacion: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4060 Ti de 16 GB, o GPUs equivalentes con 8-12 GB si se aplica cuantizacion de 8 bits.
- Cabe en consumer GPU: si, en RTX 4090 y RTX 4080 en FP32 limitando el contexto; en GPUs de 16 GB en FP16; no entra en GPUs de 8 GB sin cuantizar.
- Opciones de despliegue: `transformers` (soporte nativo segun los tags), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte verificado en vLLM, llama.cpp o Ollama para este checkpoint concreto, aunque el formato safetensors es compatible con vLLM y TGI si el modelo base Qwen3-VL esta soportado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| CROP-Qwen3-VL-2B-FP32 | 2,13B | No disponible | No disponible | No disponible |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2,1B | No disponible | Licencia de Qwen (consultar en el modelo base) | No disponible en la informacion proporcionada |
| Qwen2-VL-2B-Instruct | ~2,1B | 32.768 tokens (segun el modelo base Qwen2-VL) | Licencia de Qwen | No disponible en la informacion proporcionada |
| Modelos especializados en agricultura de mayor tamano (por ejemplo variantes Llama 3.2 Vision) | ~11B | Variable | Licencia de Llama | No disponible en la informacion proporcionada |

Nota: los datos de la fila base y comparativas de Qwen2-VL y Llama se indican como referencia general; los valores concretos de Qwen3-VL-2B-Instruct no estan publicados en la informacion proporcionada, por lo que deben verificarse en la model card original.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia no disponible: no se especifica la licencia del ajuste fino, lo que impide confirmar el uso comercial; la licencia depende ademas de la del modelo base Qwen3-VL-2B-Instruct.
- Solo ingles: el modelo esta etiquetado unicamente para `en`; su uso en castellano u otros idiomas puede degradar la calidad de las respuestas.
- Especializacion estrecha: al estar ajustado exclusivamente en un dataset agricola, su rendimiento fuera del dominio puede ser inferior al del modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje visual de 2B, puede generar identificaciones erroneas de enfermedades o cultivos con alta confianza; no debe usarse como unico criterio en decisiones agronomicas criticas.
- Falta de benchmarks: no hay evaluaciones publicadas que confirmen la mejora sobre el modelo base ni su precision en tareas concretas.
- Tamano FP32: la distribucion en FP32 incrementa el almacenamiento (8,5 GB) y la VRAM necesaria; conviene convertir a FP16/BF16 o cuantizar para despliegues en produccion.
- No se documentan limitaciones de contexto concretas ni hiperparametros de entrenamiento; el integrador debe verificar la longitud maxima efectiva antes de producir.
- Posibles sesgos heredados del modelo base y del dataset CROP-Agricultural-SFT, no auditados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chen-Chi-An/CROP-Qwen3-VL-2B-FP32
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de SFT: https://huggingface.co/datasets/Chen-Chi-An/CROP-Agricultural-SFT
