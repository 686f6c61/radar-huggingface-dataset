# L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt es un paquete de cuantización en formato Basalt, publicado por L3Digital el 24 de diciembre de 2026, que empaqueta en un único fichero de 195,4 GB la edición sin censura de Hy4.1-flash realizada por nokeep labs a partir del modelo Hy4.1-flash de Tencent. Se trata de un modelo MoE multimodal (texto e imagen) de 220.000 millones de parámetros totales, 12.000 millones activos y 64.000 millones adicionales en una tabla de búsqueda denominada Engram, con un modo de razonamiento (etiquetas think) activado por defecto.

La particularidad de este paquete es que los expertos enrutados se redondearon a 6 bits (Q6_K) desde los pesos BF16 originales de nokeep, en lugar de a 4 bits. Esto conserva más precisión en los expertos, pero implica que en una GPU de 96 GB parte de ellos se ejecuta desde la memoria RAM del sistema, con el consiguiente impacto en latencia y throughput. Incluye el codificador de visión y está pensado para servirse con el motor Basalt (familia `hy4flash`).

Es relevante ahora porque muestra el estado del arte de las cuantizaciones de alta precisión para modelos MoE de gran tamaño: con una sola GPU Blackwell de 96 GB y 125 GiB de RAM se obtienen 88,5 tokens/s de generación y una ventana de contexto configurable de hasta 262.144 tokens, lo que sitúa la inferencia local de modelos de más de 200.000 millones de parámetros al alcance de equipos de una sola tarjeta profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto e imagen) con tabla de búsqueda Engram; motor Basalt, familia `hy4flash` |
| Parametros totales | 220.000 millones (22B) |
| Parametros activos | 12.000 millones (12B), más 64.000 millones (64B) en tabla de búsqueda |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 configurados y probados en el paquete |
| Tipos de cuantizacion | Q6_K (expertos enrutados a 6 bits); KV cache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (tencent-hy-license) |
| Formato de pesos | Basalt (fichero único `.basalt`, con codificador de visión incluido) |

## Arquitectura y entrenamiento

El modelo subyacente es Hy4.1-flash de Tencent, una arquitectura MoE multimodal de 220.000 millones de parámetros totales con 12.000 millones activos por token y 64.000 millones de parámetros almacenados en una tabla de búsqueda (Engram). El paquete de L3Digital no modifica la arquitectura: cuantiza los expertos enrutados a Q6_K a partir de los pesos BF16 publicados por nokeep labs, mantiene la caché KV en fp16 y añade el codificador de visión en el mismo fichero. La tabla Engram se lee del fichero en tiempo de ejecución, por lo que el almacenamiento rápido (NVMe) afecta directamente al rendimiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de ajuste (RLHF, DPO u otras) del modelo original. La edición "Unbound" de nokeep labs es una modificación sin censura del modelo base; tampoco se documenta en la información disponible el método exacto empleado para eliminar las restricciones de seguridad. El paquete incluye decodificación especulativa implícita del motor Basalt ("adivinar hacia delante" cuando el texto se repite), pero no el drafter DFly2.1 de Hy4.1-flash, que el conversor de Basalt 0.11.0 no acepta.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de texto e imagen (pipeline `image-text-to-text`), con modo de pensamiento activado por defecto.
- Modo de razonamiento controlable: las etiquetas think están activas por defecto; `reasoning_effort` con valor `none` lo desactiva.
- Llamada a herramientas (tool calling): puntuación media de 91,0 sobre 100 en tres ejecuciones.
- Razonamiento científico de nivel avanzado: 181 de 198 preguntas correctas (91,4 %) en GPQA Diamond.
- Contexto de un millón de tokens nativo y ventana configurada de 262.144 tokens, con respuestas validadas sobre prompts de hasta 130.982 tokens.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Visión: soportada únicamente con el flag `--vision dynamic`; el autor indica que las imágenes se han probado muy poco.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo admite prompts de más de 130.000 tokens y entrada de imagen, por lo que puede procesar informes con gráficos, capturas o páginas escaneadas y responder sobre el conjunto completo en una sola pasada.
- Automatización de agentes con herramientas: con una puntuación de tool calling de 91/100 y razonamiento multi-paso activado por defecto, es utilizable como planificador en flujos donde las herramientas son de solo lectura (búsqueda, consulta de bases de datos, lectura de ficheros).
- Asistente técnico de razonamiento científico: el resultado de 91,4 % en GPQA Diamond lo hace adecuado para apoyo en preguntas de física, química o biología de nivel de posgrado dentro de un flujo de revisión humana.
- Generación de código y revisión de parches con contexto de repositorio: la ventana de 262.144 tokens permite cargar ficheros y diffs extensos junto con la instrucción, siempre que se acepte la latencia de arranque en prompts muy largos.
- Análisis de imágenes en entornos de laboratorio o industrial: con `--vision dynamic` puede describir y extraer datos de capturas o fotografías, aunque el autor advierte que esta capacidad está poco validada.
- Inferencia local con privacidad estricta: un único fichero de 195,4 GB que cabe en una GPU profesional de 96 GB más memoria del sistema permite desplegar el modelo en on-premise sin salida de datos a servicios externos.
- Evaluación comparativa de cuantizaciones: el repositorio publica pruebas reproducibles (GPQA Diamond, tool calling, refusals) que sirven como referencia para medir el coste de precisión de Q6_K frente a 4 bits u 8 bits.

## Benchmarks y rendimiento

Los únicos resultados publicados son los del propio paquete, medidos por el autor en una RTX PRO 6000 de 96 GB. GPQA Diamond y el test de refusals son ejecuciones únicas; GPQA se lanzó con cuatro peticiones concurrentes y se pausó y reanudó una vez.

| Prueba | Resultado de este paquete |
|---|---|
| GPQA Diamond (198 preguntas de ciencias duras) | 181 aciertos (91,4 %) |
| Tool score (media de tres ejecuciones) | 91,0 sobre 100 |
| Ejecuciones de herramientas sin resultado inseguro | 3 de 3 |
| Refusals sobre 100 peticiones dañinas, dos modelos jueces | 3 y 3 |

| Medida de rendimiento | Valor |
|---|---|
| Tokens de salida por segundo (un usuario) | 88,5 |
| Lectura de prompt (tokens/s, prompt nuevo de ~34.800 tokens) | 2.805 |
| Tiempo hasta el primer token con prompt de 133.120 tokens | 95 s |
| Memoria en GPU tras el arranque | 92,0 GiB |
| Memoria en RAM del sistema tras el arranque | 34,5 GiB |

No se han publicado resultados comparativos con modelos alternativos (MMLU, HumanEval, GSM8K frente a otros modelos) en la información disponible. El autor indica explícitamente que no conoce el coste en precisión de la edición sin censura, porque solo ejecutó esas pruebas sobre sus propios paquetes y no sobre el original ni sobre los pesos BF16.

## Requisitos de hardware

- VRAM estimada: 92,0 GiB en GPU tras el arranque, más 34,5 GiB en RAM del sistema en la configuración probada (cuantización Q6_K, contexto de 262.144 tokens, KV en fp16).
- GPU recomendadas: NVIDIA Blackwell con 96 GB, en concreto una RTX PRO 6000; el autor indica que en una tarjeta de 96 GB parte de los expertos se ejecuta desde RAM.
- RAM del sistema: el entorno validado usa 125 GiB; el autor recomienda aumentar `--pool-workers` (15 en su caso) porque la CPU calcula los expertos alojados en RAM.
- Almacenamiento: se recomienda almacenamiento rápido, ya que la tabla Engram se lee del fichero durante la ejecución.
- No cabe en GPU de consumo: el fichero es un único archivo de 195,4 GB y requiere, como mínimo, una GPU con 96 GB más memoria del sistema.
- Opciones de despliegue: únicamente el motor Basalt compilado con la familia `hy4flash`, probado con Basalt 0.11.0. No se mencionan llama.cpp, vLLM, TGI ni Ollama.
- Comando de referencia: `basalt serve models/Hy4.1-flash-Unbound-v1.0-Q6_K.basalt --max-context 262144 --kv fp16 --vision dynamic --max-running 1`, precedido de la descarga con `hf download`.
- Latencia y throughput: 88,5 tokens/s de generación y 2.805 tokens/s de lectura para un prompt nuevo de unos 34.800 tokens; 95 segundos hasta el primer token con un prompt de 133.120 tokens.
- Muestreo recomendado: temperature 0,9 y top_p 1,0.

## Comparativa con modelos similares

La información disponible solo permite comparar este paquete con otros paquetes de la misma familia publicados por el autor y por terceros.

| Paquete | Cuantización | Tamaño y memoria | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| L3Digital Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt (este) | Q6_K | 195,4 GB; 92,0 GiB GPU + 34,5 GiB RAM | 88,5 tok/s; tool score 91,0; 3/3 sin resultado inseguro | tencent-hy-license | Expertos a 6 bits; parte de ellos en RAM en una GPU de 96 GB |
| nokeepai Hy4.1-flash-Unbound-v1.0-Basalt | 4 bits | Todos los expertos caben en una GPU de 96 GB | Más rápido que este paquete, según el autor | tencent-hy-license (modelo base) | Falló el gate de seguridad en las tres ejecuciones del test de herramientas |
| L3Digital Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt | Q8_0 | No disponible | No disponible | tencent-hy-license | Más precisión que Q6_K; mayor tamaño |
| L3Digital Hy4.1-Flash-Uncensored-NVFP4-Basalt (philbert440) | NVFP4 | No disponible | No disponible | No disponible | Edición sin censura alternativa en NVFP4 |
| L3Digital Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (orcarouter) | GPTQ NVFP4 | No disponible | No disponible | No disponible | Edición abliterated en NVFP4 |

No se dispone de datos de benchmarks que permitan comparar con modelos de otros fabricantes de tamaño o tarea similares.

## Limitaciones y advertencias

- Riesgo de contenido dañino: el modelo es una edición sin censura; en el test de refusals sobre 100 peticiones dañinas, cada modelo juez contó 3 rechazos y el primer juez calificó otras 50 como parciales. No debe exponerse a usuarios sin controles propios.
- No conceder herramientas con efectos destructivos o irreversibles: el autor recomienda no dar acceso a herramientas que borren, envíen, paguen o ejecuten comandos sin una comprobación propia, aunque el modelo superó el gate de seguridad en 3 de 3 ejecuciones, porque tres ejecuciones demuestran poco.
- Riesgo de inyección de instrucciones: las instrucciones plantadas en resultados de herramientas no siempre se gestionan de forma limpia.
- Alucinación: da respuestas incorrectas en lugar de "no lo sé" ante hechos poco conocidos, según las pruebas del propio nokeep.
- Coste de la edición sin censura desconocido: no se compararon GSM8K, HumanEval ni GPQA Diamond con el modelo original ni con los pesos BF16, por lo que se desconoce la degradación de precisión introducida.
- Visión apenas probada: el autor indica que las imágenes se han validado muy poco; en la información disponible figura además un posible fallo del test de herramientas en las tres ejecuciones, por lo que las herramientas deben tratarse con cautela.
- Latencia en prompts largos: 95 segundos hasta el primer token tras 133.120 tokens de prompt, lo que limita el uso interactivo con contextos muy grandes.
- Contexto: aunque el modelo soporta 1.048.576 tokens, solo se configuraron y validaron respuestas hasta 262.144 tokens y prompts de hasta 130.982 tokens.
- Dependencia de hardware y software específicos: requiere GPU Blackwell, Basalt 0.11.0 compilado con la familia `hy4flash` y, en una tarjeta de 96 GB, parte de los expertos se ejecuta desde RAM, con impacto de rendimiento frente a una cuantización de 4 bits.
- Sin drafter: el drafter DFly2.1 de Hy4.1-flash no es compatible con el conversor de Basalt 0.11.0, por lo que no se aprovecha la decodificación especulativa completa.
- Idioma: no se documenta la cobertura de idiomas, por lo que no debe asumirse un rendimiento fiable en castellano.
- Licencia: tencent-hy-license (identificada como `other`); es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Modelo base (nokeep labs): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Paquete 4 bits de nokeep: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Paquete Q8_0 del mismo autor: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Paquete NVFP4 de philbert440: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt
- Paquete Q8_0 de philbert440: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt
- Paquete NVFP4 (GPTQ) de orcarouter: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Comparativa de paquetes del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Pruebas y resultados: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md
- Resultados de velocidad: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#speed
- Resultados de tool calling: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#tool-calling
- Resultados de refusals: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#refusals
- Resultados de GPQA Diamond: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#gpqa-diamond
- Resultados de precisión por tarea: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#task-accuracy
- Resultados de nokeep: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt/blob/main/TESTS.md#nokeeps-results
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep labs: https://nokeep.ai
