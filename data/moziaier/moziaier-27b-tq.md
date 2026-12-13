# MoziAier/MoziAier-27B-TQ

## Resumen

MoziAier 27B-TQ es un modelo de lenguaje denso de 27 mil millones de parámetros publicado por MoziAier, derivado del modelo base Qwen/Qwen3.8-27B mediante una cuantización ternaria (pesos restringidos al conjunto {-1, 0, +1}) empaquetada en un contenedor PTQ1.0 con formato GGUF. Su propuesta central es reducir el peso de los pesos principales a 5,80 GiB, lo que permite ejecutar el modelo con una ventana de contexto de hasta 256K tokens en una única GPU de 16 GB de VRAM cuando se combina con caché KV cuantizada en q4_0.

El modelo está orientado a despliegue local privado con requisitos de contexto largo y alta velocidad de decodificación. Incorpora soporte de visión mediante un proyector multimodal mmproj en Q8_0 (600 MB) y conserva las capas MTP (multi-token prediction) para decodificación especulativa, que según el autor reporta una ganancia del 29,4% en la versión antigua del protocolo y alcanza 80,5 tok/s en una AMD Radeon AI PRO R9700 con backend Vulkan.

Es relevante porque demuestra que la cuantización ternaria extrema, combinada con decodificación especulativa, puede hacer viable un modelo de 27B con contexto de 250K en hardware de consumo profesional, un espacio que normalmente exige GPUs de 40-80 GB. La licencia es Apache-2.0 y los idiomas declarados son chino e inglés, con prioridad declarada del chino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), 65 capas incluyendo capa MTP, atención GQA con 24 cabezas de consulta y 4 cabezas KV, dimensión oculta 5.120, FFN 17.408 |
| Parametros totales | 27B (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) máximo |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} en contenedor PTQ1.0 (GGUF type 143); caché KV en q4_0; proyector visual en Q8_0; capas MTP en Q5_0 |
| Idiomas soportados | Chino (zh) e inglés (en), con prioridad declarada del chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), pesos principales de 6.232.822.592 bytes (5,80 GiB) más mmproj Q8_0 de 600 MB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3.8-27B, con 65 capas (una de ellas correspondiente a la cabeza MTP), atención con grouped-query attention de 24 cabezas de consulta y 4 cabezas KV, dimensión oculta de 5.120 y capa feed-forward de 17.408. Los pesos ternarios proceden, según la model card, de PrismML Ternary-Bonsai-2.5-27B, también Apache-2.0, y se empaquetan en el contenedor PTQ1.0 (tipo GGUF 143). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos deben considerarse no disponibles.

La innovación técnica principal es la cuantización ternaria post-entrenamiento que reduce el peso principal a 5,80 GiB, permitiendo que un modelo de 27B quepa íntegramente en VRAM de 16 GB junto con una caché KV de 250K tokens en q4_0 (unos 5,87 GB) y el proyector visual (0,63 GB), para un total medido de 12,89 GB. Además, el modelo conserva las capas MTP para decodificación especulativa, con un tamaño de borrador n_max=1, y el autor reporta una tasa de aceptación del 57,19% y una ganancia de +29,4% (de 47,3 a 61,2 tok/s) con el protocolo antiguo. El modelo requiere un build específico de llama.cpp con soporte de cuantización ternaria (linaje Prism, licencia MIT); el llama.cpp oficial no lo soporta.

## Capacidades

- Generación de texto en chino e inglés, con razonamiento estructurado mediante un esquema propietario de "siete dimensiones de pensamiento" que adapta la profundidad (2, 5 o 7 dimensiones) según la complejidad estimada de la tarea.
- Modo de agente con bucle iterativo (ejecutar, evaluar, ajustar, verificar) para tareas complejas, con criterios de salida y convergencia para evitar bucles infinitos.
- Soporte de tool calling / function calling con un formato de salida estructurado que los frameworks de agentes pueden parsear directamente.
- Capacidad multimodal de visión mediante el proyector mmproj Q8_0: lectura de capturas de pantalla, gráficos, diagramas y documentos escaneados.
- Contexto largo de hasta 256K tokens, adecuado para libros completos, contratos extensos o bases de código de tamaño medio.
- Decodificación especulativa con MTP que acelera la generación en hardware compatible.
- Comportamiento orientado a evitar la fabricación: el autor declara que el modelo responde "no lo encuentro" ante consultas sobre información inexistente, en lugar de inventar una respuesta.
- No se declaran capacidades de audio ni de generación de imágenes.

## Casos de uso

- Análisis de documentos extensos: con 256K tokens de contexto y 12,89 GB de ocupación total en una GPU de 16 GB, el modelo puede procesar un libro completo, un contrato de cientos de páginas o un informe anual en una sola pasada sin fragmentación.
- Asistente local de atención al cliente: el soporte de tool calling y el bucle de agente permiten gestionar conversaciones multi-turno con acceso a sistemas externos (pedidos, cuentas) manteniendo el contexto de la sesión dentro de la ventana de 256K.
- Procesamiento de documentos escaneados y capturas: el proyector visual Q8_0 permite extraer datos de gráficos, tablas e imágenes de informes, útil en flujos de digitalización y auditoría documental.
- Agentes autónomos de múltiples pasos: el esquema de razonamiento en siete dimensiones y el bucle de ejecución-verificación encajan en pipelines de automatización donde el modelo debe planificar, ejecutar herramientas y validar resultados.
- Generación y revisión de código en local: aunque el modelo no declara benchmarks de código, su contexto largo permite cargar módulos completos y su soporte de tool calling facilita la integración con linters o ejecutores de tests en un flujo de CI local.
- Despliegue privado en estaciones de trabajo con GPU de 16 GB: equipos con RTX 4080/4090 o GPUs profesionales de 16 GB pueden ejecutar el modelo íntegramente en local sin depender de la nube, manteniendo los datos en la máquina.
- Investigación sobre cuantización extrema: el modelo sirve como referencia práctica para estudiar el impacto de la cuantización ternaria en la calidad de un modelo de 27B y para comparar el rendimiento de la decodificación especulativa MTP en distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. La model card únicamente reporta métricas de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Velocidad en AMD Radeon AI PRO R9700 (Vulkan, 250K, script puro) | 79,6 tok/s |
| Velocidad en AMD Radeon AI PRO R9700 (Vulkan, 250K, Studio con proyector visual) | 80,5 tok/s |
| Velocidad en 8060S (misma configuración, con K rotation desactivado) | 41,8 tok/s |
| Ganancia de MTP con protocolo antiguo | +29,4% (47,3 a 61,2 tok/s) |
| Tasa de aceptación de MTP | 57,19% |
| Ocupación total a 250K en GPU de 16 GB | 12,89 GB (pesos 6,23 GB, KV 5,87 GB, proyector 0,63 GB, runtime 0,16 GB) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones de capacidad.

## Requisitos de hardware

- VRAM para inferencia: 5,80 GiB para los pesos principales; la ocupación total medida a 250K tokens con caché KV q4_0 es de 12,89 GB, lo que cabe en una GPU de 16 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) para el máximo rendimiento reportado (79,6-80,5 tok/s); GPUs de 16 GB (RTX 4080, RTX 4090, profesionales de 16 GB) para contexto completo; el autor menciona también la 8060S con 41,8 tok/s.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más, siempre que se use caché KV cuantizada en q4_0 y Flash Attention.
- Opciones de despliegue: llama.cpp con build específico para cuantización ternaria (el oficial no lo soporta); servidor llama-server con flags `--spec-type draft-mtp` y `--spec-draft-n-max 1`; también disponible en ModelScope y GitCode. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 79,6-80,5 tok/s en R9700 con Vulkan y 41,8 tok/s en 8060S; el autor advierte que las métricas de velocidad usan backend Vulkan mientras que las evaluaciones de capacidad históricas usaron ROCm 7.13, por lo que no deben intercambiarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier 27B-TQ | 27B denso | 256K | Ternaria PTQ1.0 (5,80 GiB) | Apache-2.0 | Hugging Face, ModelScope, GitCode |
| MoziAier 9B-TQ (misma familia) | 9B denso | 256K | Ternaria PTQ1.0 | Apache-2.0 | Según model card de la familia |
| MoziAier 35B (misma familia) | 35B denso | no disponible | Ternaria PTQ1.0 | Apache-2.0 | Según model card de la familia |
| Versión Q4_K_M del mismo modelo | 27B denso | 256K | Q4_K_M (13,7 GB) | Apache-2.0 | Según model card |

La model card compara internamente con el 9B-TQ (3,75 veces más pequeño en peso, MTP con efecto negativo de -13,7%), con el 35B (mayor capacidad pero mayor umbral de hardware) y con la versión Q4_K_M del mismo modelo (13,7 GB, el doble de tamaño y decodificación varias veces más lenta). No se aportan comparaciones con modelos de otros autores ni datos de benchmarks que permitan una comparación de calidad objetiva.

## Limitaciones y advertencias

- La cuantización ternaria extrema puede degradar la calidad frente al modelo base Qwen3.8-27B en tareas de razonamiento complejo; no se publican benchmarks que cuantifiquen esta pérdida.
- El modelo solo declara soporte de chino e inglés, con prioridad del chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor declara mecanismos para rechazar respuestas inventadas, pero no hay evaluación independiente que lo respalde.
- Requiere un build específico de llama.cpp con soporte de cuantización ternaria; el llama.cpp oficial no lo soporta, lo que limita la portabilidad y el soporte de la comunidad.
- El uso de `--parallel 1` es obligatorio para no fragmentar el contexto de 256K; configuraciones con mayor paralelismo reducen la ventana efectiva por ranura.
- Las métricas de velocidad proceden del autor y de un único entorno de prueba (R9700 con Vulkan); no hay verificación independiente.
- La licencia Apache-2.0 permite uso comercial, pero la atribución debe respetarse según el archivo NOTICE del repositorio.
- El recuento de parámetros (27B) aparece marcado como no verificado en los metadatos de Hugging Face.
- El modelo base Qwen3.8-27B y los pesos ternarios de PrismML deben cumplir sus propias condiciones Apache-2.0; conviene revisar el NOTICE antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/MoziAier/MoziAier-27B-TQ
- ModelScope: https://modelscope.cn/models/MoziAier/MoziAier-27B-TQ
- GitCode (espejo recomendado por el autor): https://gitcode.com/MoziAier/MoziAier-27B-TQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Origen de los pesos ternarios (PrismML Ternary-Bonsai-2.5-27B): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponible
