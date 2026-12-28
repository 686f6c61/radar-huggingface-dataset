# AmaLS367/MiniMax-H3-Pruned-AmaFloat

## Resumen

MiniMax-H3-Pruned-AmaFloat es una versión podada y recomprimida del modelo de generación de vídeo con audio MiniMax H3, publicada por el usuario AmaLS367. El modelo original lo desarrolla MiniMaxAI y esta variante se distribuye en un formato propio denominado AmaFloat, que mantiene los pesos comprimidos en VRAM y restaura cada capa a sus valores BF16 exactos justo antes de ejecutarla. El resultado es una reducción del 30,7 % en el tamaño de los pesos: de 40,2 GB en BF16 a 27,9 GB.

La relevancia inmediata es de despliegue: el modelo cabe en una GPU con 32 GB de VRAM (como una RTX 5090) manteniendo los pesos comprimidos en memoria durante toda la inferencia, algo que el BF16 completo no permite. El repositorio ofrece dos variantes de flujo de trabajo: FL2VA (texto y primer/último fotograma a vídeo con audio) y Ref2VA (vídeo con referencia a partir de una imagen), ambas integradas en ComfyUI.

Se trata de un modelo de difusión para texto-a-vídeo con generación de sonido integrada, con tamaño de 33B en su versión completa y del que esta publicación solo cubre la variante podada (AdaLN-pruned). La información pública no detalla la arquitectura interna más allá de la naturaleza de difusión y del mecanismo de poda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-video con audio), variante podada AdaLN del MiniMax H3 |
| Parámetros totales | 33B en la versión completa de MiniMax H3; no disponible el recuento exacto tras la poda |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de difusión) |
| Tipos de cuantización | AmaFloat (compresión sin pérdida sobre BF16); referencia a BF16 como formato base |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | `.amaf.safetensors` (formato propio AmaFloat sobre safetensors) |

## Arquitectura y entrenamiento

MiniMax H3 es un modelo de difusión para generación de vídeo con audio, distribuido originalmente por MiniMaxAI y por Comfy-Org. Esta variante concreta aplica una poda de bloques AdaLN (Adaptive Layer Normalization) sobre el modelo base y recomprime los pesos con AmaFloat. AmaFloat almacena los tensores comprimidos en VRAM y los restaura a su valor BF16 exacto capa por capa antes de la ejecución, de modo que la inferencia es, según el autor, sin pérdida respecto al modelo podado en BF16.

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco detalla el mecanismo de difusión (por ejemplo, DiT o UNet) ni la integración exacta del audio. La única innovación técnica documentada es el propio formato AmaFloat y la poda AdaLN, que reducen el tamaño de 40,2 GB a 27,9 GB sin pérdida verificada de tensores.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), con flujo de primer y último fotograma (FL2VA).
- Generación de vídeo a partir de una imagen de referencia (Ref2VA), con prompts que referencian elementos como la imagen de entrada.
- Generación de audio integrada: los vídeos incluyen banda sonora propia del modelo (por ejemplo, "overall_soundscape" descrito en el prompt).
- Control de cámara y cinematografía mediante prompts de texto detallados (travelling, profundidad de campo, plano medio, etc.).
- Integración con ComfyUI mediante archivos de checkpoint en formato AmaFloat.
- Inferencia con pesos comprimidos residentes en VRAM, apta para GPUs de 32 GB.
- No se documentan capacidades de razonamiento, código, matemáticas, tool calling ni agentes; no procede para este tipo de modelo.

## Casos de uso

- Producción de vídeo corto publicitario: generación de clips de 960 × 544 y 124 fotogramas en 6-7 minutos por clip, lo que permite iterar sobre prompts de cámara e iluminación sin salir de ComfyUI.
- Creación de contenido editorial con audio nativo: el modelo genera sonido ambiente junto con la imagen, útil para piezas que antes requerían una segunda etapa de generación de audio.
- Anclaje de continuidad entre planos con FL2VA: usar el primer y último fotograma para mantener coherencia de personaje o escenario entre tomas adyacentes de una secuencia.
- Consistencia de personaje con Ref2VA: a partir de una única imagen de referencia se generan nuevas escenas del mismo sujeto, útil para prototipar una serie con un personaje recurrente.
- Prototipado rápido de guiones gráficos: convertir descripciones textuales en previsualizaciones animadas antes de pasar a producción con cámaras o render 3D.
- Demostraciones en entornos con VRAM limitada: gracias a los 27,9 GB de pesos, el modelo puede ejecutarse en estaciones con una sola GPU de 32 GB, sin necesidad de repartir el modelo entre varios dispositivos.
- Investigación en compresión y cuantización de modelos de difusión: la variante sirve como caso de estudio del formato AmaFloat frente al BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento de inferencia sí documentados por el autor, en una NVIDIA L40S limitada a 32 607 MiB para simular una RTX 5090:

| Métrica | FL2VA | Ref2VA |
|---|---|---|
| Resolución y duración | 960 × 544, 124 fotogramas, 50 pasos | 960 × 544, 124 fotogramas, 50 pasos |
| Tiempo por paso de denoising | 7,1 s | 7,7 s |
| Tiempo total (prompt a MP4) | 6-7 min | 7 min |

El autor advierte de que estas cifras proceden de una L40S y no de una RTX 5090 real, por lo que la velocidad en esta última diferirá. No se probaron vídeos más largos ni de mayor resolución.

## Requisitos de hardware

- VRAM: los pesos en AmaFloat ocupan 27,9 GB (frente a 40,2 GB en BF16). Conviene reservar margen adicional para el decodificador, activaciones y el propio sistema operativo.
- GPU de 32 GB: el autor verificó inferencia con el modelo limitado a 32 607 MiB (memoria de una RTX 5090), lo que confirma compatibilidad con GPUs de 32 GB en el caso de clips de 960 × 544 y 124 fotogramas.
- GPUs recomendadas: RTX 5090 (32 GB) como caso verificado; NVIDIA L40S para las mediciones de referencia.
- ¿Cabe en GPU de consumo? Sí, en GPUs con 32 GB o más de VRAM como la RTX 5090. En GPUs de 24 GB (RTX 4090, RTX 3090) no hay datos que confirmen que el modelo completo quepa sin técnicas adicionales; no se ha probado.
- Opciones de despliegue: ComfyUI con los checkpoints `minimax_h3_fl2va_pruned_bf16.amaf.safetensors` y `minimax_h3_ref2va_pruned_bf16.amaf.safetensors`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 7,1-7,7 s por paso de denoising y 6-7 minutos por clip de 124 fotogramas y 50 pasos en L40S limitada a 32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Formato / tamaño | Licencia |
|---|---|---|---|---|
| MiniMax-H3-Pruned-AmaFloat (este) | No disponible tras poda (base 33B) | Texto a vídeo con audio | AmaFloat, 27,9 GB | MiniMax H3 Community License |
| MiniMax-H3 (AmaFloat completo) | 33B | Texto a vídeo con audio | AmaFloat | MiniMax H3 Community License |
| MiniMax H3 Pruned (BF16) | No disponible | Texto a vídeo con audio | BF16, 40,2 GB | MiniMax H3 Community License |

Los tres comparten base, licencia y modalidad; la diferencia clave es el formato y el tamaño de los pesos, que en esta variante permiten inferencia en 32 GB de VRAM. No se dispone de datos de otros modelos de vídeo con audio comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricción geográfica de licencia: la licencia de MiniMax H3 excluye su uso en la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. La restricción afecta tanto a los pesos como a los vídeos generados con ellos. Es un bloqueo relevante para cualquier despliegue en España o en la UE.
- Naturaleza experimental de la publicación: autor individual, 0 descargas y 4 likes en el momento de la consulta; no hay revisión por pares ni validación independiente del formato AmaFloat.
- Formato propio: los archivos `.amaf` requieren herramientas específicas (AmaFloat y ComfyUI); no son compatibles directamente con difusiones estándar (vLLM, llama.cpp, pipelines de PyTorch convencionales).
- Rendimiento medido en hardware distinto al real: las cifras se obtuvieron en una L40S con memoria limitada por software, no en una RTX 5090 física; en un equipo de escritorio parte de la VRAM queda reservada para el sistema operativo.
- Cobertura de pruebas limitada: solo se verificaron clips de 960 × 544 y 124 fotogramas; no hay datos para resoluciones mayores, secuencias más largas ni otros valores de pasos.
- Modelo de difusión: no tiene ventana de contexto ni capacidades de razonamiento, código o tool calling; los prompts deben ser descriptivos y cinematográficos.
- Riesgo de artefactos y sesgos: al ser un modelo de generación video, puede producir contenido incoherente o sesgado; no se ha publicado documentación sobre sesgos conocidos.
- Etiquetas think: la model card no menciona etiquetas think explícitas; aun así, el modelo no está diseñado para modo de pensamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat
- Formato AmaFloat (repositorio): https://github.com/AmaLS367/AmaFloat
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Distribución de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Versión completa en AmaFloat: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat
