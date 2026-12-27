# avinash2468/SmolVLM-256M-GUI-Grounding

## Resumen

SmolVLM-256M-GUI-Grounding es un modelo vision-lenguaje de 251,2 millones de parámetros afinado por el usuario avinash2468 a partir de HuggingFaceTB/SmolVLM-256M-Instruct. Su tarea es el grounding de interfaces gráficas: recibe una captura de pantalla y una instrucción en lenguaje natural ("pulsa el botón de exportar") y devuelve las coordenadas (x, y) del punto que hay que clicar, expresadas como porcentaje del ancho y alto de la imagen con enteros de 0 a 100.

El modelo resuelve el problema de la localización de elementos de interfaz para agentes de ordenador (computer-use): convertir una descripción textual en una acción precisa sobre píxeles, algo que los modelos base de este tamaño no hacen en absoluto (SmolVLM-256M-Instruct zero-shot obtiene un 2,1 % en ScreenSpot-v2). La relevancia actual radica en que consigue cifras utilizables con un modelo de 0,5 GB optimizado para portátiles y dispositivos locales, con la salvedad de que en pantallas profesionales de alta resolución el rendimiento a una pasada es bajo (14,3 % en ScreenSpot-Pro) y depende de procedimientos de refinamiento en varias pasadas que el autor no ha publicado.

La arquitectura combina un codificador de visión SigLIP-B/16 con el modelo de lenguaje SmolLM2-135M, se distribuye en safetensors bf16 bajo licencia Apache 2.0 y solo admite instrucciones en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo Idefics3 (codificador SigLIP-B/16 + modelo de lenguaje SmolLM2-135M) |
| Parametros totales | 251.176.512 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors; el autor no documenta quantizaciones) |
| Idiomas soportados | Inglés (instrucciones); las capturas pueden contener texto en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, aproximadamente 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full-parameter supervised fine-tuning) de SmolVLM-256M-Instruct, que a su vez integra un codificador de visión SigLIP-B/16 y un modelo de lenguaje SmolLM2-135M. El entrenamiento se realizó en varias etapas sobre datos públicos de interfaces gráficas y de pointing, sin RLHF ni DPO documentados. El coste declarado es de unas 30 horas de GPU en una única NVIDIA H100 de 80 GB.

La salida está restringida a un par de coordenadas (x, y) con enteros entre 0 y 100 que representan porcentajes del ancho y alto de la imagen, lo que evita depender de la resolución nativa de la captura. El autor menciona que un hermano mayor, avinash2468/SmolVLM2-500M-GUI-Grounding, se entrenó con la misma receta. No se documenta la composición del conjunto de datos, el número de tokens vistos, el uso de decodificación especulativa ni innovaciones de atención.

## Capacidades

- Localización de elementos de interfaz (GUI grounding): devuelve coordenadas (x, y) normalizadas a partir de una captura y una instrucción en inglés.
- Comprensión de pantallas con texto: identificaciones que requieren lectura, como "clic en la celda B21" de una hoja de cálculo o "activa la alarma de las 3:15".
- Discriminación entre iconos repetidos: selecciona un icono concreto entre varios idénticos a partir de la fila o contexto al que pertenece (por ejemplo, el menú de tres puntos junto a una entrada concreta del historial).
- Tolerancia a instrucciones con erratas y a etiquetas con caracteres especiales (por ejemplo, "opnvkarte" frente a "ÖPNVKarte").
- Manejo de diálogos apilados y ventanas superpuestas: localiza iconos pequeños dentro de un diálogo sobre otras ventanas.
- Formato de salida estricto: coordenadas únicas en el formato (x, y), pensado para parsearse directamente.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes autónomos, modo thinking, visión avanzada distinta de la localización ni audio.

## Casos de uso

- Automatización de pruebas de interfaz: dado un caso de prueba descrito en lenguaje natural, el modelo localiza el control a pulsar sobre la captura y permite a un arnés de pruebas generar clics sobre aplicaciones de escritorio o web.
- Agentes de escritorio locales: integrado en un bucle de agente que captura la pantalla, obtiene unas coordenadas y ejecuta la acción, con la ventaja de que el modelo cabe en 0,5 GB y puede ejecutarse en el propio portátil del usuario.
- Asistentes de accesibilidad: traducir instrucciones verbales ("abre el ajuste de brillo") en clics sobre la interfaz para usuarios con dificultades motrices, ejecutando el modelo en local sin enviar capturas a la nube.
- RPA sobre aplicaciones heredadas: localizar botones y campos en interfaces sin API ni identificadores estables, usando la descripción semántica en lugar de coordenadas fijas que se rompen con cada actualización.
- Automatización de hojas de cálculo y herramientas ofimáticas: instrucciones del tipo "clic en la celda B21" o "pulsa el icono de ayuda del diálogo de guardar", resueltas por lectura de la cuadrícula o del diálogo.
- Verificación de regresiones visuales: comprobar que un elemento descrito sigue existiendo y en la posición esperada tras un rediseño, comparando la predicción con la caja objetivo.
- Prototipado de agentes de navegador: extracción de coordenadas sobre capturas de páginas web para menús, pestañas y controles, en un entorno de desarrollo con una GPU de gama media.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero). Se considera correcta una predicción cuando el punto cae dentro de la caja del elemento objetivo.

| Inferencia | ScreenSpot-v2 (n = 1.272) | ScreenSpot-Pro (n = 1.581) | OSWorld-G (n = 510) |
|---|---:|---:|---:|
| SmolVLM-256M-Instruct base, zero-shot | 2,1 | ~0 | ~0 |
| Este modelo, 1 pasada | 74,8 | 14,3 | 33,3 |
| Este modelo, 4 pasadas | 76,0 | 37,3 | 44,7 |
| Este modelo, 12 pasadas | 77,8 | 40,0 | 44,9 |

Las filas de 4 y 12 pasadas emplean un procedimiento de refinamiento en tiempo de prueba que reexamina la pantalla antes de responder; el autor indica que dicho procedimiento no está incluido en esta publicación y que esas cifras se ofrecen solo como referencia. Según la model card, 12 pasadas de un modelo de 256M cuestan aproximadamente lo mismo que una pasada de un modelo de 3B, por lo que las cifras de 12 pasadas deben compararse con modelos de unos 3B a igual cómputo. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan unos 0,5 GB; con activaciones y el procesador de imagen, la inferencia en bf16 requiere aproximadamente 1-2 GB de VRAM. En cuantización de 8 o 4 bits (no documentada por el autor, pero aplicable con herramientas estándar) cabría en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3050 o superiores. El entrenamiento se realizó en una H100 de 80 GB, pero la inferencia no necesita hardware de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también en CPU, dado el tamaño, y en dispositivos con 0,5 GB de almacenamiento libre para los pesos.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers >= 5.0` mediante `AutoModelForImageTextToText` y `AutoProcessor`; el repositorio está marcado como compatible con endpoints. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, y al usar la arquitectura Idefics3 conviene comprobar la compatibilidad antes de desplegar.
- Latencia y throughput: no disponibles. El autor solo señala el coste relativo de las 12 pasadas frente a un modelo de 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM-256M-GUI-Grounding | 251,2M | No disponible | ScreenSpot-v2 74,8 (1 pasada); ScreenSpot-Pro 14,3 (1 pasada) | Apache 2.0 | Hugging Face, 752 descargas |
| SmolVLM-256M-Instruct (base) | 251M | No disponible | ScreenSpot-v2 2,1 zero-shot; ~0 en ScreenSpot-Pro y OSWorld-G | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolVLM2-500M-GUI-Grounding | Aproximadamente 500M | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (avinash2468) |

No se dispone de datos de otros modelos comparables de grounding de interfaz en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en pantallas profesionales de alta resolución: 14,3 % en ScreenSpot-Pro a una pasada y 33,3 % en OSWorld-G. Las cifras altas dependen de 4 o 12 pasadas con un procedimiento de refinamiento que no se ha publicado.
- Solo instrucciones en inglés; no se documenta soporte multilingüe en las indicaciones del usuario.
- Riesgo de alucinación de coordenadas: el modelo devuelve siempre un par (x, y) aunque el elemento no exista en la pantalla; un agente debe validar la acción antes de ejecutarla.
- No se documenta la longitud de contexto ni la resolución máxima manejada; las pantallas densas con texto muy pequeño pueden degradar la precisión.
- El código de evaluación, los datos de entrenamiento y el informe técnico están anunciados como "próximamente", por lo que los resultados no son reproducibles con la información actual.
- Los benchmarks son declarados por el autor y no han sido verificados por terceros.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y la procedencia de los datos de ajuste, no documentada.
- Al ser un ajuste fino de solo supervisión, sin RLHF, la robustez ante instrucciones ambiguas o contradictorias no ha sido medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avinash2468/SmolVLM-256M-GUI-Grounding
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Hermano mayor (SmolVLM2-500M-GUI-Grounding): https://huggingface.co/avinash2468/SmolVLM2-500M-GUI-Grounding
- Perfil del autor: https://huggingface.co/avinash2468
