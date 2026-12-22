# Arkazzae/KMINI-1

## Resumen

KMINI-1 es un modelo de clasificación de intenciones y selección de acciones desarrollado por Arkazzae, diseñado para ejecutarse en dispositivos con recursos muy limitados (TinyML). Su funcionamiento es el de un cross-encoder de clasificación zero-shot: recibe una petición corta en inglés y un menú de opciones en texto plano, y devuelve una probabilidad para cada opción y para la categoría "ninguna de estas". Las opciones pueden cambiar en cada llamada sin reentrenamiento.

Con 2,4 millones de parámetros y un archivo de 2,5 MB a 8 bits por peso, el modelo está pensado para microcontroladores como el ESP8266 (4 MB de flash), donde responde en torno a un segundo por petición con 32,7 KB de memoria de trabajo. Su relevancia radica en que demuestra que es posible obtener una precisión competitiva (87,4% en su test de decisiones) con un modelo tres órdenes de magnitud menor que alternativas como all-MiniLM-L6-v2, habilitando clasificación de intenciones directamente en el dispositivo sin conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder ligero: vectores hashed de n-gramas de palabras y caracteres, una capa convolucional y una capa de self-attention |
| Parametros totales | 2,4M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 24 palabras de petición y 8 palabras por opción; se descartan palabras adicionales |
| Tipos de cuantizacion | Exportación a 8 bits por peso (archivo de 2,5 MB) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | Binario propietario (`kmini1.bin`); runtime en C en el repositorio del autor |

## Arquitectura y entrenamiento

KMINI-1 utiliza una arquitectura compacta basada en representaciones hashed de n-gramas de palabras y caracteres, seguidas de una capa convolucional y una capa de self-attention. El entrenamiento se realizó desde pesos aleatorios en dos fases: primero, un preentrenamiento general de inglés con 4,5 millones de textos cortos procedentes de GooAQ (Apache-2.0) y C4 (ODC-BY), ajustando para imitar los embeddings de `sentence-transformers/all-MiniLM-L6-v2`; después, un ajuste específico para la tarea con 17.520 peticiones humanas de CLINC150 (CC BY 3.0) y HWU64 (CC BY 4.0), más unas 54.000 peticiones sintéticas generadas usando un cross-encoder de 33M parámetros como profesor.

El modelo incorpora un umbral de decisión almacenado en el propio archivo (0,39 por defecto) que determina si la mejor opción se considera acción válida o se descarta como "ninguna de estas". Incluye una comprobación de integridad del archivo al arranque (0,7 s en ESP8266). El runtime en C soporta hasta 32 opciones por llamada, mientras que la evaluación en Python permite menús de hasta 55 opciones.

## Capacidades

- Clasificación de intenciones zero-shot: selecciona la opción más probable de un menú arbitrario sin reentrenamiento.
- Selección de acciones con umbral configurable: devuelve probabilidades por opción y una categoría explícita "ninguna de estas".
- Procesamiento de peticiones cortas en inglés (hasta 24 palabras) con menús de 2 a 32 opciones en el runtime C.
- Detección de peticiones fuera de dominio mediante la probabilidad de "ninguna de estas".
- Ejecución en microcontroladores (ESP8266EX a 160 MHz) con 32,7 KB de memoria de trabajo.
- No genera texto, no extrae valores (como "twenty minutes") ni razona sobre reglas o JSON.
- No soporta tool calling, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Control de domótica por voz o texto en dispositivos embebidos: el modelo clasifica peticiones como "turn the heating down a bit" en opciones de menú (bajar temperatura, subir temperatura, encender luces, poner temporizador) directamente en un ESP8266, sin necesidad de conexión a la nube ni de un modelo grande.
- Asistentes de voz offline para electrodomésticos: con 1,0 s de media por petición en ESP8266 y 32,7 KB de RAM, es viable integrarlo en firmware de dispositivos con menús de acciones fijos o semi-dinámicos.
- Enrutamiento de intenciones en chatbots de bajo coste: en el benchmark HINT3 (consultas reales de chatbots con 20 a 55 opciones) acierta entre el 48% y el 54%, un rendimiento comparable a all-MiniLM-L6-v2 con una décima parte de parámetros, adecuado para prefiltrar o clasificar consultas antes de un modelo mayor.
- Sistemas de menú interactivo en quioscos o paneles: permite cambiar las opciones disponibles en cada llamada sin reentrenar, útil para interfaces que adaptan sus opciones según el contexto del usuario.
- Clasificación de comandos en dispositivos IoT con restricciones de privacidad: al ejecutarse localmente y no requerir red, evita enviar datos de usuario a servidores externos.
- Detección de peticiones fuera de dominio: la categoría "ninguna de estas" permite rechazar peticiones no cubiertas por el menú; con umbral 0,78 el modelo actúa en solo el 3% de los menús sin opción correcta manteniendo un 76% de aciertos donde sí la hay.
- Filtrado previo en pipelines de NLU: como primera etapa para descartar o enrutar peticiones antes de invocar modelos de mayor tamaño, reduciendo coste computacional en producción.

## Benchmarks y rendimiento

| Modelo | Parámetros | Precisión de decisión |
|---|---|---|
| Cross-encoder profesor | 33M | 90,7% |
| KMINI-1 | 2,4M | 87,4% |
| all-MiniLM-L6-v2 | 22,7M | 85,6% |
| potion-base-8M | 7,6M | 82,8% |
| potion-base-2M | 1,9M | 78,9% |

Resultados por subconjunto del test (16.114 menús de 2 a 6 opciones, media de tres ejecuciones antes de la exportación a 8 bits):

| Menús | Decisiones correctas | Actúa cuando nada encaja |
|---|---|---|
| Todos | 87,4% | 16,9% |
| Intenciones conocidas, nueva redacción | 95,0% | 5,1% |
| Temas no vistos en entrenamiento | 89,7% | 11,1% |
| Dominio no visto en entrenamiento (banca) | 77,3% | 34,9% |

En un segundo conjunto de test de 16.218 menús mantenido sin leer hasta la publicación, las tres ejecuciones en 8 bits deciden correctamente el 87,7% de media y el archivo publicado el 87,5%.

En HINT3 (consultas reales de chatbots con 20 a 55 opciones, sin parte en entrenamiento), KMINI-1 obtiene: curekart 53,8%, powerplay11 47,5%, sofmattress 48,9%, frente a MiniLM-L6 (54,9%, 49,2%, 43,5%) y potion-2M (43,4%, 41,4%, 35,6%).

Rendimiento en ESP8266EX a 160 MHz: 1,0 s de media por petición con menús de 2 a 6 opciones (1,5 s para el 5% más lento), 3,1 s con 20 opciones, 32,7 KB de memoria de trabajo y 0,7 s de comprobación del archivo al arranque.

## Requisitos de hardware

- Inferencia en microcontrolador: ESP8266EX a 160 MHz con 4 MB de flash; el modelo (2,5 MB) permanece en flash y se lee en fragmentos pequeños.
- Memoria de trabajo: 32,7 KB en ESP8266.
- Inferencia en host: el runtime en C (`runtime/host.c`, `runtime/kmini.c`) compila con `cc -O2` y requiere únicamente la librería matemática (`-lm`); no necesita GPU.
- No requiere VRAM dedicada ni GPU; puede ejecutarse en cualquier CPU moderna con huella mínima.
- Opciones de despliegue: runtime en C del repositorio del autor (host y firmware ESP8266); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,0 s de media por petición en ESP8266; en host la latencia no está documentada, pero el tamaño del modelo sugiere tiempos de milisegundos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / menú | Precisión de decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KMINI-1 | 2,4M | Hasta 32 opciones (C), 24 palabras de petición | 87,4% | MIT | Hugging Face + GitHub |
| all-MiniLM-L6-v2 | 22,7M | Sin límite de opciones documentado | 85,6% | Apache-2.0 | sentence-transformers |
| potion-base-8M | 7,6M | Sin límite de opciones documentado | 82,8% | MIT | Hugging Face (minishlab) |
| potion-base-2M | 1,9M | Sin límite de opciones documentado | 78,9% | MIT | Hugging Face (minishlab) |

KMINI-1 ofrece la mayor precisión de decisión de la comparativa con el menor número de parámetros, a costa de un runtime propio en C y de limitaciones de longitud de entrada (24 palabras de petición, 8 por opción) que los embedders de frases no imponen.

## Limitaciones y advertencias

- Solo inglés y una petición a la vez; únicamente lee letras de la a a la z y dígitos.
- Selecciona de un menú; no genera texto, no extrae valores concretos (como "twenty minutes") ni razona sobre reglas o JSON.
- Es más débil lejos de sus datos de entrenamiento: en el dominio de banca actúa en el 35% de los menús donde nada encaja; se recomienda un umbral más estricto o confirmación cuando una acción errónea tenga coste.
- Las peticiones indirectas (por ejemplo, "my room feels like a sauna") suelen quedar sin respuesta.
- Límite de 32 opciones en el runtime C (la evaluación en Python admite hasta 55); las palabras por encima de 24 en la petición y 8 por opción se descartan.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en dominios alejados del entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- El modelo se distribuye como archivo binario propietario (`kmini1.bin`) y requiere el runtime en C del autor; no es directamente compatible con ecosistemas estándar como transformers o llama.cpp.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto en fase de vista previa según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Arkazzae/KMINI-1
- Repositorio GitHub (runtime en C y firmware ESP8266): https://github.com/Arkazzae/KMINI
- Dataset GooAQ: https://github.com/allenai/gooaq
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset CLINC150: https://github.com/clinc/oos-eval
- Dataset HWU64: https://github.com/xliuhw/NLU-Evaluation-Data
- Modelo de referencia all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
