# Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF

## Resumen
Karo Glimmer 30B es una cuantización agresiva (formato propietario de baja precisión, etiquetado como "1-bit") del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el desarrollador Karo-Gore (autor del agente de código KaroX). El objetivo es ejecutar un modelo de unos 30.000 millones de parámetros con visión y una ventana de 200.000 tokens dentro de 6 GB de VRAM, es decir, en tarjetas de 8 GB como la GeForce GTX 1080.

El paquete incluye pesos (unos 5,1 GB, frente a los 15,7 GB de la versión INT4 oficial), el codificador de visión y los buffers de contexto, todo residente en memoria de vídeo sin descarga de capas a RAM ni disco. No obstante, requiere un runtime propio, una bifurcación modificada de llama.cpp distribuida solo como binarios para Windows y sin código fuente.

Es relevante porque demuestra la viabilidad de inferencia local multimodal con contexto muy largo en hardware de consumo antiguo (la GTX 1080 es de 2016), a costa de una pérdida medible de conocimiento y de recuperación de hechos en textos largos. El proyecto está en desarrollo activo (versión v13, 31 de diciembre de 2026) y solo se ha verificado en GTX 1080 bajo Windows.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; runtime tipo llama.cpp) |
| Parámetros totales | no disponible (el ID y el nombre del modelo indican 30B; dato no verificado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 200.000 tokens (configuraciones de inicio de 32k y 200k) |
| Tipos de cuantización | formato propietario de baja precisión ("1-bit" según tags; 5,1 GB frente a 15,7 GB de INT4) |
| Idiomas soportados | inglés y ruso (en, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato GGUF propio, incompatible con llama.cpp estándar, Ollama y LM Studio |

## Arquitectura y entrenamiento
El modelo base es meta-models/Muse-Glimmer-1.5-30B, un modelo de pipeline image-text-to-text con licencia Apache 2.0. Karo-Gore no ha publicado detalles de la arquitectura interna ni del entrenamiento del modelo original en la model card disponible.

La contribución del autor consiste en una cuantización calibrada contra el modelo original hacia un formato de baja precisión propio, acompañada de un runtime derivado de llama.cpp con optimizaciones de decodificación (el registro menciona generación anticipada de pasajes repetidos, que eleva la velocidad de edición de archivos a unos 52 tokens/s frente a 30-33 en escritura libre). La calibración usó preguntas de conjuntos públicos de entrenamiento de tipos similares (por ejemplo, la partición de entrenamiento de MATH), eliminando toda pregunta que compartiera ocho palabras consecutivas con las tareas de evaluación. El proyecto evoluciona por versiones: la v10 mejoró matemáticas de competición (106 a 122 de 140), la v12.2 sustituyó el runtime (escritura de 17 a 30 y lectura de 51 a 164 tokens/s) y la v13 reintrenó una parte de los pesos para acercar las salidas al original.

## Capacidades
- Generación de texto y razonamiento, con modo de razonamiento (etiquetas think) que el autor trunca a 3.000 tokens en sus mediciones.
- Comprensión de imágenes: pipeline image-text-to-text con el codificador de visión cargado íntegramente en VRAM.
- Contexto largo de hasta 200.000 tokens, con las salvedades de recuperación de hechos descritas más abajo.
- Matemáticas: aritmética y matemáticas de competición (niveles 3 a 5 de MATH-500).
- Generación de código (HumanEval) e instrucciones complejas (IFEval).
- Multilingüismo limitado a inglés y ruso (incluye evaluación de matemáticas en ruso, MGSM).
- Sin soporte documentado de tool calling, function calling ni uso como agente.

## Casos de uso
- Inferencia local en GPU de gama media o antigua: usuarios con tarjetas de 8 GB (por ejemplo, GTX 1080) pueden ejecutar un modelo multimodal de 30B sin cuantización externa ni descarga de capas a RAM, siempre que acepten el runtime propietario en Windows.
- Asistente de código local: con unos 30 tokens/s en escritura y 52 en edición repetitiva a 6.135 MiB, es viable para completado y edición de archivos en un entorno de escritorio sin conexión a la nube.
- Análisis de documentos e imágenes en local: el codificador de visión y el contexto de 200k permiten procesar capturas, diagramas y textos extensos en una sola máquina, aunque la precisión en búsquedas exactas dentro de textos muy largos es baja (32 % frente al 73 % de INT4).
- Experimento académico sobre cuantización extrema: la model card documenta metodología de calibración, métricas de memoria y diferencias frente a INT4, lo que lo convierte en material de estudio sobre el compromiso entre tamaño y conocimiento (208 de 281 preguntas de MMLU-Pro frente a 244 en INT4).
- Evaluación comparativa de hardware: el script `test.bat` y el fichero `result.txt` permiten generar informes reproducibles de velocidad y memoria en distintas tarjetas, que el autor solicita.
- Asistente multilingüe inglés-ruso en entornos aislados: el servidor escucha solo en localhost y no envía datos al exterior, un requisito habitual en entornos con datos sensibles o air-gapped.
- Entrenamiento de flujos de trabajo con agentes de línea de comandos: el autor planea probar KaroX sobre este modelo, así que es un caso en exploración y no una capacidad verificada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 706 tareas fijas (GSM8K 55, MATH-500 niveles 3 a 5 36, MGSM ruso 88, HumanEval 143, MMLU-Pro 281, IFEval 103), versión v13 frente a INT4 oficial:

| Métrica | Karo Glimmer v13 (6 GB) | INT4 oficial | Nota |
|---|---:|---:|---|
| Tareas resueltas (total) | 601 de 706 | 656 de 706 | Prompts idénticos |
| Conocimiento (MMLU-Pro) | 208 de 281 | 244 de 281 | Mayor brecha |
| Recuperación de hechos en textos muy largos | 32 % | 73 % | 280 preguntas, versión 7 |
| Memoria pico de VRAM | 6.135 MiB | no disponible (15,7 GB de archivo) | GTX 1080, Windows 11 |
| Escritura | 30,1-33,4 tokens/s | no disponible | 51,8 tokens/s en edición de archivos |
| Lectura | 138 tokens/s (174 en otra ejecución) | no disponible | Texto de 7.500 tokens, GPU en caliente |

Advertencias metodológicas del propio autor: la comparación no es exacta (el proyecto detiene el razonamiento a 3.000 tokens y muestrea respuestas; INT4 usa decodificación greedy sin detener el razonamiento), hubo una sola ejecución por tarea y los números individuales llevan error aleatorio. El llenado completo de la ventana de 200k tarda 20 minutos o más.

## Requisitos de hardware
- Requisito mínimo verificado: GPU con 8 GB de VRAM y unos 6,1 GB libres, más 6 GB de disco y Windows 10 u 11.
- Consumo real medido: pico de 6.135 MiB (objetivo < 6.144 MiB) en una GeForce GTX 1080, más 129 MiB de memoria de sistema compartida contabilizada por Windows.
- El modelo base oficial INT4 está recomendado por el autor para GPUs de 16 GB o más.
- VRAM estimada según otras cuantizaciones del mismo modelo: no disponible.
- Despliegue: solo el paquete `windows/` del repositorio (binarios de llama.cpp modificado sin código fuente, `tune.bat`, `start-32k.bat`, `start-200k.bat`). No funciona con llama.cpp estándar, Ollama, LM Studio ni vLLM hasta donde indica la documentación.
- Latencia y throughput medidos: 30,1-33,4 tokens/s en escritura, 51,8 en edición con repetición, 138-174 tokens/s de lectura y más de 20 minutos para llenar la ventana de 200k.
- Radeon, Intel y Linux figuran como no comprobados o pendientes en la hoja de ruta.

## Comparativa con modelos similares

| Modelo | Tamaño/VRAM | Contexto | Rendimiento (mismas 706 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karo Glimmer 30B v13 | 5,1 GB de archivo; 6.135 MiB de VRAM | 200.000 tokens | 601 de 706 | Apache 2.0 | Windows, solo runtime propio |
| Muse Glimmer 1.5 30B INT4 oficial | 15,7 GB de archivo; requiere GPU de 16 GB o más | no disponible | 656 de 706 | Apache 2.0 | llama.cpp estándar y similares |
| Muse Glimmer 1.5 30B FP original | no disponible | no disponible | no disponible | Apache 2.0 | formato estándar |

## Limitaciones y advertencias
- Pérdida de conocimiento medible frente a INT4: 208 de 281 en MMLU-Pro frente a 244.
- Recuperación de hechos en textos muy largos muy degradada: 32 % frente a 73 % en INT4. La ventana de 200k funciona, pero no es fiable para búsqueda exacta.
- Solo funciona con los binarios propios del repositorio; no hay código fuente y los ejecutables no están firmados, por lo que Windows puede mostrar advertencias. Los checksums están en `SHA256.txt`.
- Verificado únicamente en GeForce GTX 1080 bajo Windows 11; sin comprobar en Radeon, Intel ni Linux.
- Idiomas limitados a inglés y ruso; cualquier otro idioma queda fuera de lo evaluado.
- La comparación de benchmarks con INT4 no es exacta y se basa en una sola ejecución por tarea; el autor lo reconoce explícitamente.
- La licencia Apache 2.0 se hereda del modelo base, pero el runtime y el formato de pesos modificados añaden dependencias prácticas más allá de la licencia (binarios de terceros sin fuente).
- Las cifras de parámetros (30B) provienen del nombre y el ID del modelo; la model card indica que el recuento de parámetros no está verificado.
- El llenado completo del contexto de 200k supera los 20 minutos, lo que limita su uso interactivo con documentos muy largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF
- Carpeta de descarga para Windows: https://huggingface.co/Karo-Gore/Muse-Glimmer-1.5-30B-6GB-GGUF/tree/main/windows
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyecto KaroX: https://github.com/kar0777/KaroX
