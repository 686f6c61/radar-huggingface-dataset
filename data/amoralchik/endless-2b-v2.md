# Amoralchik/endless-2b-v2

## Resumen

Endless 2B v2 es un ajuste fino por LoRA, fusionado y convertido a GGUF, del modelo Qwen3.5 2B, desarrollado por Amoralchik. Está especializado en corrección de errores tipográficos y gramaticales, y en reescritura de mensajes para cambiar su estilo, en inglés, ucraniano y ruso. Se distribuye principalmente para su uso con llama.cpp dentro de la aplicación Endless Write, que ejecuta el modelo localmente en el ordenador del usuario.

El modelo cuenta con aproximadamente 1.882 millones de parámetros totales y un repositorio de 3,3 GB que incluye dos cuantizaciones GGUF: Q4_K_M (1,3 GB) y Q8_0 (2,0 GB). Su relevancia actual radica en su enfoque en la edición de texto personal y privada, con una mejora clave respecto a la primera versión: deja intacto el texto ya correcto con mucha más frecuencia, lo que reduce las ediciones innecesarias en un modelo de solo 2B.

Los objetivos de uso son la corrección conservadora de mensajes escritos por personas y la reescritura siguiendo instrucciones, priorizando la preservación del significado y del estilo original. El modelo requiere desactivar las etiquetas think en la inferencia y aplicar límites de longitud para evitar bucles de repetición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino LoRA fusionado de Qwen3.5 2B; detalles de arquitectura no disponibles) |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (1,3 GB) y Q8_0 (2,0 GB) |
| Idiomas soportados | Inglés (en), ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde pesos fusionados; safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B y se ha ajustado mediante LoRA, posteriormente fusionado en los pesos base y convertido a GGUF para su uso con llama.cpp. La model card no detalla la arquitectura interna del modelo base (tipo de atención, posición de las capas, etc.), pero al tratarse de Qwen3.5 2B se asume una arquitectura transformer de tipo decoder-only.

El entrenamiento se centró en dos tareas: corrección de gramática y tipografía, y reescritura de texto según instrucciones de estilo. Los datos de entrenamiento citados incluyen las frases de Tatoeba (CC BY 2.0 FR), UA-GEC de Grammarly (CC BY 4.0), CoEdIT de Grammarly (Apache 2.0), Surzhyk Correction (CC BY 4.0) y un conjunto de errores gramaticales en ruso cuya entrada aparece truncada en la información disponible. No se han publicado datos sobre número total de tokens, proporción por idioma, ni uso de RLHF o DPO en la información disponible.

Una innovación destacable del uso es la desactivación de las etiquetas think mediante el parámetro `--reasoning-budget 0` o `enable_thinking: false`, lo que mejora la estabilidad de las respuestas en tareas de corrección. Además, el modelo se encuadra en un flujo de trabajo que se ejecuta localmente, con el texto permaneciendo en el equipo del usuario.

## Capacidades

- Corrección de errores tipográficos y gramaticales conservadora: corrige formas verbales, tiempos, artículos, preposiciones, concordancia, palabras omitidas, ortografía y mayúsculas, dejando intacto el texto correcto, las jergas, los enlaces y las líneas de separación.
- Reescritura de texto para cambiar su estilo (por ejemplo, hacerlo más corto o educado) siguiendo instrucciones específicas del usuario.
- Soporte multilingüe en inglés, ucraniano y ruso, con capacidad de conversión de surzhyk (mezcla ucraniano-ruso) a ucraniano.
- Generación de texto de tipo conversacional, con un formato de entrada mediante etiquetas `<text>...</text>`.
- Capacidad de razonamiento desactivable mediante etiquetas think, para reducir latencia y evitar divagaciones en tareas de edición.
- Adecuado para procesar texto real escrito por personas, incluidos mensajes breves y textos largos.
- No dispone de visión, audio, tool calling/function calling ni capacidades de agentes multipaso (no mencionadas en la model card).

## Casos de uso

- Corrección ortográfica y gramatical de mensajes de chat: el modelo revisa mensajes cortos o largos, dejando intacto el texto correcto y aplicando solo los cambios mínimos necesarios, lo que encaja en conversaciones personales en inglés, ucraniano o ruso.
- Reescritura de correos electrónicos y mensajes profesionales: con una temperatura baja (0,2) y una instrucción como "hazlo más educado y breve", el modelo edita el texto preservando nombres, enlaces y formato.
- Asistencia a estudiantes de idiomas: el modelo puede corregir textos de aprendices de inglés, ucraniano o ruso con un enfoque conservador que no reescribe el estilo del usuario.
- Edición local y privada de texto desde la aplicación Endless Write: al ejecutarse con llama.cpp en la RTX 3060 del equipo del usuario, permite procesar texto sin enviarlo a servicios en la nube.
- Normalización de surzhyk a ucraniano: el modelo se ha entrenado específicamente para la conversión de surzhyk a ucraniano (F0.5 de 0,51 en v2, frente a 0,24 en la primera versión).
- Procesamiento en lote de textos de usuario para revisión previa al envío: su tamaño reducido (1,3 GB en Q4_K_M) permite ejecutarlo en tarjetas gráficas de consumo y procesar cientos de textos en una sola tanda, según el rendimiento medido en el repositorio.
- Integración en flujos locales de escritura o toma de notas: el modelo funciona con llama.cpp en Linux, Windows o macOS, sin requerir conexión a internet, con la limitación de desactivar las etiquetas think y fijar un límite de longitud de salida.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan a Endless 2B v2 con la versión anterior, Qwen3.5 4B sin ajuste y dos modelos de API (DeepSeek V4.1 Flash y Mistral 5 Flash). Las pruebas se realizaron con los archivos Q4_K_M en llama.cpp b10964, con las etiquetas think desactivadas y temperatura 0 para la corrección; los modelos de API se probaron en diciembre de 2026.

| Prueba | Endless 2B | **Endless 2B v2** | Qwen3.5 4B | DeepSeek V4.1 Flash | Mistral 5 Flash |
|---|---|---|---|---|---|
| Textos cortos correctos sin modificar | 563/600 | **590/600** | 475/600 | 564/600 | 545/600 |
| Textos largos correctos sin modificar | 79/100 | **98/100** | 51/100 | 73/100 | 61/100 |
| Textos correctos complejos sin modificar | 55/60 | **58/60** | 49/60 | 57/60 | 58/60 |
| Mensajes de chat manuscritos corregidos | 69/75 | **70/75** | 65/75 | 72/75 | 72/75 |
| Gramática corregida | 46/59 | **49/59** | 47/59 | 57/59 | 57/59 |
| Escritura no nativa corregida | 38/56 | **40/56** | – | 52/56 | 54/56 |
| Textos de aprendices reales corregidos | – | **99/300** | – | 165/300 | 148/300 |
| Textos largos desordenados, F0.5 | 0,74 | **0,84** | 0,77 | 0,95 | 0,92 |
| Surzhyk a ucraniano, F0.5 | 0,24 | **0,51** | 0,34 | 0,46 | 0,48 |
| Gramática rusa, F0.5 | 0,82 | **0,91** | 0,84 | 0,87 | 0,87 |
| JFLEG (inglés), GLEU | 0,604 | **0,607** | 0,607 | 0,624 | 0,644 |

Notas del autor: en todas las filas, un valor mayor es mejor. El guion indica que el modelo no se sometió a esa prueba o que, al ejecutarse en línea, no dispone de archivo específico. Los modelos grandes corrigen más errores, pero modifican más a menudo el texto que ya era correcto. Las pruebas de surzhyk y ruso comparten conjuntos de datos con el entrenamiento de Endless 2B v2, y los textos largos desordenados se generaron de forma similar a algunos datos de entrenamiento, lo que favorece al modelo. Ningún texto de prueba se usó para entrenar. Las diferencias en mensajes de chat, gramática, escritura no nativa y JFLEG entre ambas versiones de Endless 2B son lo bastante pequeñas como para atribuirlas al azar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para Q4_K_M y 2,0 GB para Q8_0 en inferencia, más el espacio del contexto y los estados de atención. No se han publicado cifras precisas de VRAM.
- GPU recomendadas: el autor ejecutó las pruebas en una NVIDIA RTX 3060. Cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar el archivo Q4_K_M; una GPU con 8 GB o más puede ejecutar Q8_0 con comodidad.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y similares, y probablemente en GPUs integradas con suficiente memoria compartida, aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp (probado en la versión b10964), compatible con herramientas que consuman GGUF como Ollama o interfaces web basadas en llama.cpp. No se ha confirmado compatibilidad con vLLM o TGI para este formato de archivo.
- Latencia y throughput estimados: no disponibles. El autor solo indica que Q4_K_M es "más pequeño y rápido" y Q8_0 "más fiel al original, algo más lento"; no se especifican tokens por segundo.
- Requiere desactivar las etiquetas think (`--reasoning-budget 0` o `enable_thinking: false`) y fijar un límite de longitud de salida para evitar bucles de repetición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Endless 2B v2 | 1,88B | No disponible | Corrección y reescritura en inglés, ucraniano y ruso, local con llama.cpp | Apache 2.0 | Hugging Face (GGUF) |
| Endless 2B (v1) | 1,88B | No disponible | Versión anterior del mismo enfoque; deja intacto el texto correcto con menos frecuencia | Apache 2.0 | Hugging Face |
| Qwen3.5 4B | 4B (no confirmado) | No disponible | Modelo generalista sin ajuste; corrige más errores, pero modifica texto correcto con mayor frecuencia | Apache 2.0 (según la información disponible) | Hugging Face |
| DeepSeek V4.1 Flash | No disponible | No disponible | Modelo de API generalista; corrección de alta calidad, pero mayor tasa de modificación de texto correcto | No disponible | OpenRouter (API) |
| Mistral 5 Flash | No disponible | No disponible | Modelo de API generalista; buena corrección, con etiquetas think solo parcialmente desactivables | No disponible | OpenRouter (API) |

Endless 2B v2 destaca frente a los modelos de API en la preservación del texto correcto (590/600 en textos cortos y 98/100 en textos largos, frente a 564/600 y 73/100 de DeepSeek V4.1 Flash), pero queda por detrás en la corrección de errores reales (99/300 frente a 165/300 de DeepSeek V4.1 Flash en textos de aprendices reales y 0,51 frente a 0,95 en textos largos desordenados). Su ventaja principal es la ejecución 100% local con un archivo de 1,3 GB.

## Limitaciones y advertencias

- Bucles de repetición: el modelo puede quedarse repitiendo las mismas palabras hasta que se corta la generación. En las pruebas del autor, el archivo Q4_K_M lo hizo en 4 de aproximadamente 4.400 respuestas (2 en 210 reescrituras), y el Q8_0 en 2 de aproximadamente 1.700 respuestas (1 en una reescritura). Es obligatorio fijar un límite de longitud.
- Bajo rendimiento en textos de aprendices reales: solo corrigió correctamente 99 de 300 textos escritos por aprendices reales de idiomas, muy por debajo de modelos mucho más grandes.
- Cambio de significado: el modelo puede alterar el sentido del texto, por lo que se recomienda revisar la salida antes de enviarla o guardarla.
- Mejora de reescritura no clara: aunque se entrenó para mejorar la reescritura, en una comparación ciega con la versión anterior no se apreció una mejora clara en esa tarea.
- Sesgos de evaluación: las pruebas de surzhyk, gramática rusa y textos largos desordenados comparten datos con el entrenamiento, lo que puede inflar los resultados en esas categorías.
- Limitación de contexto: no se especifica la longitud máxima de contexto; para textos largos habrá que tener en cuenta la ventana del modelo base.
- Idiomas limitados: solo inglés, ucraniano y ruso; otros idiomas no están soportados explícitamente (el modelo indica "nunca traducir" en el mensaje de sistema de corrección).
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar los términos de los datos de entrenamiento derivados de terceros (Tatoeba, UA-GEC, CoEdIT, Surzhyk Correction) si se redistribuye el modelo o se usa comercialmente.
- No apto para tareas generales: su ajuste está orientado a corrección y reescritura; para generación abierta, razonamiento complejo o tool calling no se ha evaluado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Amoralchik/endless-2b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión anterior: https://huggingface.co/Amoralchik/endless-2b
- Aplicación Endless Write: https://github.com/Amoralchik/endless-write
- Tatoeba: https://tatoeba.org
- UA-GEC de Grammarly: https://github.com/grammarly/ua-gec
- CoEdIT de Grammarly: https://huggingface.co/datasets/grammarly/coedit
- Surzhyk Correction: https://huggingface.co/datasets/FashchilinA/surzhyk-correction
