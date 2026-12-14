# emee-ai/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantización mixta en formato oQh trellis del modelo Qwen4-35B-A3B, publicada por el usuario emee-ai. Se trata de un checkpoint para MLX (Apple Silicon) que empaqueta el modelo de lenguaje, el codificador de visión, una tabla de embeddings n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP) de 2B parámetros. El modelo base es un MoE vision-language con 35B parámetros totales y 3B activos, desarrollado por Qwen, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas.

La relevancia de esta publicación es la cuantización: aplica el formato oQh trellis, que según el autor reduce la divergencia KL respecto al modelo BF16 entre un 23% y un 61% frente al formato oQe estándar al mismo nivel de bits, a costa de un decodificado unos pocos por ciento más lento. El checkpoint completo ocupa 35,2 GB, con un promedio efectivo de 4,956 bits por peso (4,932 excluyendo la tabla n-gram).

Requiere oMLX 0.8.6rc2 o superior y activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuertas; incluye cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 56,823B (35,038B modelo de lenguaje + 20,480B embeddings n-gram + 0,447B vision + 0,859B cabeza MTP) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis mixta: trellis 4/5/6 bits con escala por fila, affine 4/6/8 bits con grupos 32/64/128, y BF16 en una fraccion de tensores; promedio 4,956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, orientado a tareas de imagen-texto a texto. Incorpora Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, combinado con Qwen Sparse Attention (QSA) para la atención dispersa, y flujos residuales con compuertas (Gated Residual streams). Además del modelo de lenguaje y el codificador de visión, el checkpoint incluye una cabeza de predicción multi-token (MTP) de 0,859B parámetros y una tabla de embeddings n-gram de 20,480B parámetros que actúa como componente auxiliar.

Esta publicación concreta no entrena el modelo: lo cuantiza. El planificador oQ asigna bits por tensor y almacena la mayoría de los pesos como códigos trellis en lugar de niveles equiespaciados, lo que según el autor conserva más calidad por bit. La distribución resultante reparte el 32,6% de los pesos lógicos en trellis de 5 bits, el 24,1% en trellis de 4 bits, el 36,0% en la tabla n-gram en affine 4 bits con grupo 32, y el resto en combinaciones de 6 y 8 bits más un 0,83% en BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen-texto a texto: el pipeline declarado es image-text-to-text, con codificador de visión incluido.
- Razonamiento multi-paso y decodificación especulativa mediante la cabeza MTP integrada.
- Capacidades de modelo de lenguaje de propósito general heredadas del base (código, matemáticas, instrucciones), si bien no hay evaluación específica publicada en esta ficha.
- Procesamiento de contexto largo: no se dispone de la longitud de contexto del modelo base en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): la model card menciona que las mediciones de calidad se hicieron con thinking desactivado, lo que implica que el modelo base dispone de un modo de pensamiento, aunque no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está diseñado para oMLX sobre Macs con memoria unificada; con el offload de la tabla n-gram a SSD, los pesos en memoria bajan a 22,4 GB (20,9 GiB), lo que permite ejecutarlo en equipos con 32 GB o más de memoria unificada.
- Análisis de documentos e imágenes en local: al incluir codificador de visión, puede procesar capturas, diagramas o páginas escaneadas junto con texto en un flujo privado sin conexión a la nube.
- Prototipado de asistentes multimodales: útil para desarrolladores que quieran validar pipelines de imagen-texto antes de desplegar en infraestructura mayor, gracias a la licencia Apache 2.0.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para comparar oQh trellis frente a oQe en tareas de código y multilingües mediante las métricas de divergencia KL publicadas.
- Generación asistida con decodificación especulativa: la cabeza MTP permite acelerar la generación en entornos MLX donde el cuello de botella es la latencia de decodificado.
- Investigación sobre arquitecturas híbridas: el uso de Gated DeltaNet más QSA lo hace adecuado para estudiar el comportamiento de atención lineal y dispersa en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente métricas de divergencia KL frente al modelo BF16, comparando oQe y oQh al mismo nivel de bits:

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL Codigo, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

Las mediciones usan 304 documentos en 7 idiomas (Aya) y 64 documentos Python (código), con thinking desactivado, y excluyen la tabla n-gram y la cabeza MTP del cómputo de tamaños.

## Requisitos de hardware

- Memoria: pesos en memoria de 22,4 GB (20,9 GiB) con SSD N-gram Offload activado; sin offload, el checkpoint completo son 35,2 GB (32,8 GiB) más caché KV y buffers de ejecución.
- La tabla n-gram de 12,8 GB puede permanecer en SSD si se activa el ajuste SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token.
- GPU: no aplica en el sentido tradicional; el checkpoint es para MLX sobre Apple Silicon con memoria unificada. No hay soporte declarado para CUDA, A100, H100 ni RTX 4090 en esta publicación.
- Consumer: viable en Macs con memoria unificada de 32 GB o superior usando offload; sin offload requiere alrededor de 48 GB o más para dejar margen a la caché KV.
- Despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato oQh trellis v2 y el código del tokenizador son específicos de oMLX.
- Latencia y throughput: no disponibles; el autor indica que el decodificado es unos pocos por ciento más lento que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (esta ficha) | 35B (3B activos) + 20B n-gram + 2B MTP | no disponible | oQh trellis MLX, 4,956 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B en oQe (mismo autor, referencia) | 35B (3B activos) | no disponible | MLX estándar, ~4 bits | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 35B (3B activos) | no disponible | GGUF Q4 | Apache 2.0 | no disponible en la información |

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no pueden cargar el formato oQh trellis v2.
- Requiere activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python del repositorio; esto implica un riesgo de seguridad si no se audita el código.
- Solo funciona en Apple Silicon vía MLX; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La cuantización a ~5 bits introduce divergencia respecto al BF16 (KL de 0,0672 en Aya y 0,00673 en código a nivel oQ4), lo que puede degradar tareas sensibles a la precisión.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta publicación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la evaluación de calidad cubre 7 idiomas pero no se detalla cuáles.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo de contexto largo con garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emee-ai/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
