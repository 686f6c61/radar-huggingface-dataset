# kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF

## Resumen

UI-Mate-27B-ROCmFP4-STRIX-GGUF es una cuantización en formato GGUF del modelo tencent/UI-Mate-27B, un agente GUI multimodal (entrada de imagen y texto, salida de llamadas a herramientas) desarrollado por Tencent HY Frontier sobre Qwen/Qwen3.6-27B. El repositorio lo mantiene el usuario kingjones777 y está optimizado específicamente para AMD Strix Halo (gfx1151), es decir, el Ryzen AI Max+ 395 con gráfica integrada Radeon 8060S y memoria unificada.

El modelo recibe capturas de pantalla en vivo y responde con acciones de ratón y teclado serializadas como llamadas a herramientas, lo que lo convierte en un controlador de interfaz para automatización de escritorio. La cuantización emplea el esquema propietario ROCmFP4/ROCmFP5 con receta STRIX y va acompañada de un proyector de visión en BF16 y capas de borrador (draft) para decodificación especulativa DFlash2.

Su relevancia actual radica en que permite ejecutar localmente un agente GUI de 27B parámetros en un único chip de consumo con 128 GB de memoria unificada, alcanzando hasta 733 tok/s de preprocesado de prompt y 51 tok/s de generación con los ficheros LEAN, además de un 96,7 % de coincidencia en la siguiente palabra respecto al modelo original en precisión completa con la variante COHERENT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de visión; agente GUI basado en Qwen3.6-27B (detalles internos de capas no disponibles) |
| Parametros totales | 27B (según la denominación del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (valor de `--context` usado en el ejemplo de arranque; el servidor admitiría cualquier longitud que quepa en memoria) |
| Tipos de cuantizacion | ROCmFP4 (LEAN, 4 bits) y ROCmFP5 (FAST y COHERENT); cabecera de salida y embeddings en Q6_K en los ficheros anteriores |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) más ficheros `.recipe.json` y proyector de visión `mmproj-UI-Mate-27B-BF16.gguf` |

Ficheros incluidos en el repositorio:

| Variante | Fichero | Tamano | Preprocesado max. | Generacion max. | Coincidencia con el original |
|---|---|---:|---:|---:|---:|
| LEAN | `UI-Mate-27B-ROCmFP4-LEAN-w3.gguf` | 15,3 GB | 733 tok/s | 51,0 tok/s | 94,4 % |
| FAST | `UI-Mate-27B-ROCmFP5-FAST-w3.gguf` | 17,4 GB | 585 tok/s | 45,0 tok/s | 95,6 % |
| COHERENT | `UI-Mate-27B-ROCmFP5-COHERENT-w3.gguf` | 18,4 GB | 569 tok/s | 43,0 tok/s | 96,7 % |
| Anterior | `UI-Mate-27B-Q4_0_ROCMFP4_STRIX-imatrix-headQ6K.gguf` | 15,1 GB | 586,1 tok/s | 37,9 tok/s | 92,9 % |

## Arquitectura y entrenamiento

El modelo base, tencent/UI-Mate-27B, es un agente GUI de pesos abiertos construido sobre Qwen/Qwen3.6-27B. Según la model card, se entrenó con ajuste supervisado (SFT) seguido de aprendizaje por refuerzo en línea dentro de entornos GUI ejecutables, lo que explica su especialización en predecir la siguiente acción sobre una pantalla a partir de capturas. La entrada es imagen y texto; la salida es una llamada a herramienta que describe movimientos de ratón y pulsaciones de teclado.

Esta publicación no es un modelo nuevo, sino una cuantización: los pesos se derivan de los pesos en precisión completa de Tencent y se reducen a 4 y 5 bits con la receta STRIX para la arquitectura gfx1151 de AMD. La decodificación especulativa se apoya en las propias capas de borrador del modelo base, incluidas en el fichero, bajo el nombre DFlash2; los resultados anteriores describen una ganancia de 13,9 a 30,3 tok/s al activar el borrador en el arnés de agente GUI. La salida y los embeddings se mantienen en Q6_K en la versión previa para preservar la fidelidad de la cabeza.

## Capacidades

- Comprensión de capturas de pantalla y razonamiento visual sobre el estado de la interfaz.
- Generación de acciones de ratón y teclado como llamadas a herramientas estructuradas (tool calling), con validación estricta del esquema.
- Flujos de agente de múltiples pasos: observa la pantalla, actúa, vuelve a observar y corrige.
- Modo de razonamiento (thinking) activable, con etiquetas think, configurado por defecto en la generación del modelo.
- Soporte conversacional multi-turno con caché de prefijo del prompt entre turnos.
- Decodificación especulativa con borrador propio (DFlash2) para acelerar la generación.
- Capacidad de lectura de código presente en pantalla y de generar texto o código en el contexto de la tarea.
- Multilingüismo: no disponible (sin datos de idiomas en la información proporcionada).

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo observa la pantalla y emite las acciones necesarias para recorrer formularios, menús y diálogos en aplicaciones heredadas que carecen de API, aprovechando que acepta capturas como entrada y devuelve acciones ejecutables.
- Testing de extremo a extremo de aplicaciones de escritorio: se puede integrar en un arnés que llama al modelo tras cada paso de la prueba para decidir la siguiente interacción y verificar el estado visual, con 17 de 17 llamadas válidas reportadas en modo obligatorio.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a secuencias de acciones de ratón y teclado para usuarios con dificultades motoras, ya que el modelo devuelve acciones concretas en lugar de texto libre.
- Agentes de escritorio locales y privados: al ejecutarse íntegramente en un Ryzen AI Max+ 395 con memoria unificada, no requiere enviar capturas de pantalla a un servicio externo, algo relevante en entornos con datos sensibles.
- Rellenado de formularios y extracción de datos de capturas: el modelo puede leer un formulario visible y proponer los campos a rellenar como llamadas a herramientas estructuradas, con el modo de razonamiento activado para tareas con más pasos.
- Prototipado e investigación de agentes GUI: el bajo coste de ejecución local (hasta 733 tok/s de preprocesado y 51 tok/s de generación con LEAN) permite iterar sobre arneses y prompts sin depender de GPUs de centro de datos.
- Redacción y ajuste de guiones de automatización: dado que entiende código mostrado en pantalla, puede asistir en la edición de scripts o consultas en un editor con acciones directas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de la cuantización frente al modelo original y de rendimiento en hardware Strix Halo:

| Metrica | Resultado |
|---|---|
| Llamadas a herramientas correctas, arnés de agente GUI | 96 de 96 (con los tres ficheros) |
| Llamadas a herramientas válidas, arnés anterior | 17 de 17 |
| Llamadas a herramientas obligatorias, fichero anterior | 7 de 7 |
| Coincidencia de siguiente palabra con el original (COHERENT) | 96,7 % sobre 10.341 posiciones |
| Perplejidad (held out, n_ctx 4096, 5 fragmentos) | 5,9876 frente a 6,0938 de Q4_K_M de bartowski |
| Decodificación en arnés GUI con borrador | 30,3 tok/s (13,9 tok/s sin borrador) |
| Decodificación a 1.564 / 13.382 / 26.819 tokens de prompt | 37,9 / 24,4 / 24,4 tok/s |
| Preprocesado a 1.564 / 13.382 / 26.819 tokens de prompt | 586,1 / 570,1 / 547,3 tok/s |

| Prompt / generacion (tok/s) | prosa 4K | codigo 4K | prosa 32K | codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 727 / 25,4 | 733 / 38,7 | 647 / 21,9 | 615 / 35,2 |
| FAST | 585 / 22,6 | 584 / 33,7 | 532 / 21,2 | 505 / 29,1 |
| COHERENT | 569 / 21,9 | 567 / 30,9 | 519 / 19,6 | 496 / 29,1 |

Medido en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de potencia «performance», unos 140 W bajo carga, una petición a la vez, sin caché de prompt, temperatura 0 y 128 tokens generados, según la model card.

## Requisitos de hardware

- VRAM/memoria: los ficheros pesan entre 15,1 y 18,4 GB; hay que añadir el proyector de visión BF16 y la caché KV correspondiente a la longitud de contexto elegida. Con memoria unificada de 128 GB hay margen amplio; el autor indica que reducir `--context` reduce la memoria necesaria y que sin ese parámetro el servidor toma la conversación más larga que quepa.
- Hardware probado: AMD Ryzen AI Max+ 395 (Strix Halo), gráfica integrada Radeon 8060S (gfx1151), 128 GB de memoria unificada, ROCm 7.2.4 y perfil de potencia «performance».
- GPU compatibles: el repositorio está diseñado específicamente para gfx1151 (Strix Halo). No hay datos publicados de ejecución en NVIDIA (A100, H100, RTX 4090) ni en otras arquitecturas AMD; sería necesario un backend distinto de ROCmFP.
- Opciones de despliegue: el autor recomienda Super Roc 0.28.2 o posterior con `superroc serve` y la opción `--mmproj` para el proyector de visión. El formato GGUF también permite llama.cpp, aunque las optimizaciones ROCmFP4/ROCmFP5 y la decodificación especulativa DFlash2 están ligadas al motor Super Roc.
- Latencia y rendimiento: entre 496 y 733 tok/s de preprocesado y entre 19,6 y 51 tok/s de generación según variante y longitud de contexto. El código suele generar más rápido que la prosa.
- Gestión de memoria de contexto: la caché de prompt entre turnos está activada en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Mate-27B-ROCmFP4-STRIX (este) | 27B (no verificado) | Hasta 131.072 tokens | Agente GUI multimodal, cuantizado, optimizado para gfx1151 | Apache-2.0 | Hugging Face, GGUF |
| tencent/UI-Mate-27B | 27B | no disponible | Agente GUI multimodal en precisión completa | Apache-2.0 (según este repo) | Hugging Face |
| Qwen/Qwen3.6-27B | 27B | no disponible | LLM base, no especializado en GUI | no disponible en la información | Hugging Face |
| Cuantización Q4_K_M de bartowski | 27B | no disponible | Cuantización genérica GGUF | Apache-2.0 (heredada) | Hugging Face |

No hay en la información proporcionada datos de rendimiento de modelos comparables en las mismas tareas, más allá de la perplejidad citada (5,9876 frente a 6,0938 del Q4_K_M de bartowski).

## Limitaciones y advertencias

- El modelo está pensado para emitir llamadas a herramientas, no respuestas conversacionales libres; usarlo como chat general puede producir salidas mal formadas o poco informativas.
- La cuantización introduce pérdida: entre un 3,3 % y un 5,6 % de coincidencia imperfecta en la siguiente palabra frente al modelo en precisión completa, con el riesgo asociado de acciones incorrectas en tareas GUI sensibles.
- El autor no especifica cuántos pasos de agente son seguros antes de acumular errores; los arneses deben validar las acciones antes de ejecutarlas (coordenadas fuera de pantalla, clics en elementos inesperados).
- Sesgos conocidos: no disponibles. Los datos de entrenamiento en entornos GUI pueden no representar idiomas, tamaños de pantalla o temas de escritorio ajenos a los usados.
- Idiomas soportados: no disponibles; la evaluación de coincidencia se hizo sobre prosa en inglés, código y conversaciones.
- Restricciones de licencia: Apache-2.0 permitiría uso comercial y redistribución, con atribución; conviene verificar la licencia del modelo base tencent/UI-Mate-27B y de los datos de entrenamiento antes de productos comerciales.
- Las aceleraciones reportadas dependen de la configuración concreta: Super Roc 0.28.2 o posterior, fichero `.recipe.json` correspondiente, ROCm 7.2.4, memoria unificada de 128 GB y perfil de rendimiento. Otros entornos no obtendrán esos números.
- La evaluación de la versión anterior usó temperatura 1,0, top-p 0,95, top-k 20 y razonamiento activado; los resultados de la nueva serie usan temperatura 0 y razonamiento desactivado, por lo que las cifras no son directamente comparables.
- El tamaño de 27B proviene del nombre del modelo; el recuento de parámetros no está verificado y no debe inferirse de los pesos.
- La imagen de Strix Halo permite contextos que la memoria no soporte en la práctica; contextos muy largos degradan la velocidad de preprocesado y pueden agotar la memoria unificada.
- La cuantización ROCmFP4/ROCmFP5 no es estándar en llama.cpp generalista; sin Super Roc o soporte equivalente, los ficheros pueden no cargarse correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/UI-Mate-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/tencent/UI-Mate-27B
- Modelo sobre el que se construye: https://huggingface.co/Qwen/Qwen3.6-27B
- Motor Super Roc, versión 0.28.2: https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Perfil del autor: https://huggingface.co/kingjones777
- Perfil de Tencent en Hugging Face: https://huggingface.co/tencent
