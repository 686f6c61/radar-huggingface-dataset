# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal AesCode-8B desarrollado por Microsoft, orientado a la generación de artefactos visuales ricos en información (presentaciones, pósteres, paneles de control, informes) como HTML/CSS estructurado, editable y verificable. El modelo parte de Qwen3-VL-8B-Instruct y se entrena mediante SFT de arranque en frío seguido de GDPO con siete canales de recompensa, separando requisitos semánticos de señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas.

La relevancia de esta variante concreta reside en su formato: mantiene intacta la torre de visión y comprime los pesos a 8 bits (8,993 bits por peso, grupo de tamaño 64, 9,2 GB en dos shards), lo que permite ejecutar el modelo en máquinas Apple Silicon de 16 GB mediante la librería mlx-vlm. El autor de la conversión es el usuario divinetribe, que solo ha realizado la cuantización; toda la calidad del modelo corresponde a los autores originales de Microsoft y al equipo de Qwen.

El modelo resuelve el problema de generar código visual estéticamente correcto y funcionalmente verificable a partir de una captura de pantalla o un diseño de referencia, una tarea en la que los modelos de lenguaje generalistas suelen fallar por no alinear los requisitos semánticos con las señales visuales. Cuenta con 8.767.123.696 parámetros reales según safetensors y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de visión qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (8,993 bits por peso, grupo de tamaño 64); existen variantes bf16 y 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards, 9,2 GB; repositorio de 9,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3VLForConditionalGeneration, compuesta por una torre de visión qwen3_vl que alimenta un decodificador de texto qwen3_vl_text. Esta es la misma arquitectura del modelo base Qwen3-VL-8B-Instruct del equipo Qwen, sobre la que Microsoft construyó AesCode-8B mediante un proceso de entrenamiento en dos fases: un SFT de arranque en frío y posteriormente GDPO (una variante de optimización de política con recompensas) a través de siete canales de recompensa. El entrenamiento separa explícitamente los requisitos semánticos de las señales visuales mediante supervisión estructurada en grafo y recompensas multimodales desacopladas, lo que constituye la innovación técnica central del modelo.

La conversión a 8 bits MLX es el único trabajo realizado en este repositorio: se mantiene la torre de visión intacta y se cuantizan los pesos a 8,993 bits por peso con grupo de tamaño 64. El autor verificó que la ruta de visión conserva su capacidad de lectura tras la cuantización mediante una prueba de control de calidad de pose sobre un fotograma real de un juego de movimiento, obteniendo una lectura equivalente a la versión bf16. No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

## Capacidades

- Generación de artefactos visuales ricos en información (presentaciones, pósteres, paneles de control, informes) como HTML/CSS estructurado, editable y verificable.
- Comprensión de imágenes: lectura de diseños, capturas de pantalla y fotogramas para reconstruirlos o describirlos.
- Generación de código HTML/CSS a partir de una imagen de referencia.
- Generación de texto alt-text a partir de imágenes.
- Control de calidad visual: evaluación de poses, detección de extremidades extra o articulaciones mal colocadas en imágenes.
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Modo solo texto disponible (ejecutable con num_images=0 y sin argumento image).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de capturas de pantalla en HTML/CSS: el modelo recibe una imagen de una interfaz o diseño y devuelve un único archivo HTML con el CSS incorporado, lo que permite a diseñadores y desarrolladores convertir maquetas en código funcional sin escribir el marcado a mano.
- Generación de pósteres e infografías editables: a partir de una descripción o una referencia visual, el modelo produce HTML/CSS estructurado que puede editarse y verificarse programáticamente, adecuado para equipos de marketing que necesitan variaciones rápidas de material gráfico.
- Creación de paneles de control y informes: el modelo genera artefactos visuales con contenido estructurado (texto, gráficos, límites) que pueden renderizarse en navegador y validarse con comprobaciones automáticas, útil para herramientas internas de business intelligence.
- Generación de alt-text accesible: dado que la torre de visión se mantiene intacta, el modelo puede describir imágenes para cumplir requisitos de accesibilidad web en pipelines de publicación de contenido.
- Control de calidad visual automatizado: la prueba de pose documentada muestra que el modelo puede evaluar si una figura dibujada corresponde a una pose humana correcta y detectar extremidades extra, lo que se aplica a juegos de movimiento, realidad aumentada o validación de animaciones.
- Prototipado rápido en Apple Silicon: al ejecutarse con mlx-vlm en máquinas de 16 GB, permite a desarrolladores individuales iterar sobre diseños generados por IA sin depender de infraestructura GPU en la nube.
- Conversión de diseños a código en flujos de trabajo de front-end: el modelo puede integrarse en un pipeline que reciba una imagen de referencia y produzca el HTML/CSS base, reduciendo el trabajo manual de maquetación en equipos pequeños.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia de AesCode recogida en el paper *AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards* (arXiv:2610.18860): 300 prompts de infografía puntuados en una pista programática `Rule` (Text, Bound, Chart) y una lista de verificación `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin selección.

| Modelo | Overall | Rule | Notas |
|---|---|---|---|
| AesCode-8B | 82,94 | 90,07 | Mejora Visual en 31,1 puntos sobre su backbone Qwen3-VL-8B condicionado por referencia |
| GPT-5.5 (condicionado por referencia) | 81,28 | no disponible | Fila de la misma tabla del paper |
| Claude Opus 4.8 (condicionado por referencia) | 80,39 | no disponible | Fila de la misma tabla del paper |

El autor advierte que la cuantización a 8 bits intercambia algo de precisión por tamaño, por lo que las puntuaciones exactas de esta variante pueden variar ligeramente respecto a las del modelo original. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9,2 GB de pesos en dos shards; el repositorio completo ocupa 9,9 GB. Diseñado para máquinas Apple Silicon de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con al menos 16 GB de memoria unificada. No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en hardware de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada. Para GPU de consumo NVIDIA no aplica este formato; sería necesario usar la versión original de Microsoft en otro formato.
- Opciones de despliegue: mlx-vlm (librería declarada), con API de carga y generación en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Existen variantes del mismo autor en bf16 (calidad completa) y 4 bits (menor tamaño) para distintos perfiles de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-8bit (esta ficha) | 8,8B | no disponible | Generación de HTML/CSS visual desde imagen, cuantizado MLX 8 bits | Apache-2.0 | Hugging Face, mlx-vlm |
| microsoft/AesCode-8B | 8,8B | no disponible | Generación de HTML/CSS visual desde imagen, pesos originales | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | Modelo multimodal generalista base | no disponible en la información | Hugging Face |
| divinetribe/AesCode-8B-MLX-bf16 | 8,8B | no disponible | Misma tarea, calidad completa sin cuantizar | Apache-2.0 | Hugging Face |
| divinetribe/AesCode-8B-MLX-4bit | 8,8B | no disponible | Misma tarea, cuantización 4 bits para menor memoria | Apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, generadores de código visual de otros proveedores) no está disponible en la información proporcionada, salvo las filas de GPT-5.5 y Claude Opus 4.8 recogidas en la tabla de benchmarks del paper, que corresponden a evaluaciones condicionadas por referencia y no a especificaciones técnicas comparables.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida de precisión respecto al modelo bf16; el autor reconoce que las puntuaciones exactas pueden variar ligeramente y recomienda la versión bf16 cuando se requiera calidad completa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en entornos de servidor x86 convencionales.
- No se dispone de información sobre los idiomas soportados, la longitud de contexto ni el soporte de tool calling, lo que dificulta evaluar su idoneidad para aplicaciones multilingües o agentes.
- Riesgo de alucinación inherente a los modelos generativos: el HTML/CSS producido puede contener elementos visuales plausibles pero incorrectos respecto a la imagen de referencia, por lo que se recomienda validación programática (la propia evaluación del paper usa comprobaciones `Rule` y `Visual`).
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar la atribución correspondiente a Microsoft, al equipo Qwen y al autor de la cuantización.
- El modelo está especializado en generación de artefactos visuales y código HTML/CSS; su rendimiento en tareas generales de razonamiento, matemáticas o código de propósito general no está documentado en la información disponible.
- Las cifras de descargas y estrellas citadas en la model card (3,9k estrellas, 78,6k descargas agregadas) son datos promocionales del autor y no indican calidad técnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo base original: https://huggingface.co/microsoft/AesCode-8B
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Paper: https://arxiv.org/abs/2610.18860
- Página del proyecto: https://microsoft.github.io/AesCode/
- Código de Microsoft: https://github.com/microsoft/AesCode
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
