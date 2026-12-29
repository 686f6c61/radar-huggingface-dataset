# anathemaforge/Anathema-Qwen4-35B-A3B-Heretic

## Resumen
Anathema-Qwen4-35B-A3B-Heretic es una cuantización mixta de precisión, orientada al hardware, del modelo Qwen4-35B-A3B-Uncensored-Heretic-v3 (un MoE de 35.000 millones de parámetros totales con 3.000 millones activos). Lo desarrolla el usuario anathemaforge y está empaquetado específicamente para el motor de inferencia Basalt, con una asignación heterogénea de precisión (NVFP4, MXFP8, INT8, FP8) pensada para ejecutarse en un portátil con una GPU RTX 4060 de 8 GB de VRAM dedicada.

El objetivo declarado no es maximizar la profundidad de bits, sino obtener la mayor precisión práctica por unidad de latencia mediante cuantización selectiva por capas, conversión nativa desde el checkpoint BF16 original, aprovechamiento de memoria heterogénea (VRAM, RAM del sistema y NVMe) y decodificación especulativa MTP con un drafter DFlash2 embebido. El paquete ocupa 33,78 GiB.

Su relevancia actual radica en que demuestra una ventana de contexto operativa configurada de 655.360 tokens (640K) y validada experimentalmente hasta 786.432 tokens (768K) sobre 8 GB de VRAM, cinco veces la capacidad de referencia original de 128K, sin reentrenamiento ni cambios en los pesos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con pesos densos y expert expert enrutados; componente de visión retenido |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 655.360 tokens operativo (640K); 786.432 (768K) validado experimentalmente; 131.072 (128K) en benchmarks originales |
| Tipos de cuantizacion | Mixta selectiva Q4.5 nominal: NVFP4 en 35 de 40 capas expert enrutadas; MXFP8 en capas 30-34 (índice cero); INT8 en pesos densos y cabeza de salida; FP8 en hiperconexiones; caché KV INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete nativo Basalt (basalt), convertido desde BF16; incluye assets de drafter DFlash2; no es GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer MoE derivado del checkpoint Qwen4-35B-A3B-Uncensored-Heretic-v3 en BF16. Anathema no reentrena los pesos: realiza una conversión nativa directamente desde el checkpoint BF16 original (no desde un GGUF) y aplica una asignación de precisión heterogénea por capas. Las 40 capas expert enrutadas se reparten entre NVFP4 (35 de ellas) y MXFP8 (capas 30 a 34, índice cero), mientras que los pesos densos y la cabeza de salida usan INT8 y las hiperconexiones usan FP8. La etiqueta Q4.5 es una denominación nominal de la asignación selectiva, no una medida de bits por peso del modelo completo.

El proceso de optimización evaluó configuraciones de Q4 a Q8, configuraciones de precisión fraccionaria, ocho asignaciones contiguas de capas selectivas y refinamientos dirigidos. El candidato ganador (A7) se eligió con un compuesto normalizado ponderado al 60% por precisión medida en tareas y al 40% por rendimiento de generación de prosa a 128K. Se incluyen decodificación especulativa MTP nativa, assets de drafter DFlash2 embebidos y caché KV INT8 con uso escalonado de VRAM, RAM del sistema y NVMe. Los componentes de visión se conservan y la visión dinámica superó una prueba local de humo, aunque el perfil de referencia original desactiva la visión.

## Capacidades
- Generación de texto y razonamiento en contextos extremadamente largos (hasta 640K tokens operativos).
- Comprensión de código (40/40 en la evaluación sintética del autor; no acredita corrección de código ejecutable).
- Decisiones de uso de herramientas (30/30 en la evaluación sintética del autor), compatible con tool calling.
- Recuperación en contexto largo (29/30 en la evaluación sintética del autor; 117/117 en pruebas distribuidas de recuperación y aritmética hasta 768K).
- Conversación multi-turno (15/15 en la evaluación sintética del autor).
- Capacidades de visión retenidas (componentes presentes, visión dinámica validada con prueba de humo local; el perfil de referencia original la desactiva).
- Decodificación especulativa MTP y drafter DFlash2 embebido para acelerar la generación.
- Capacidades multilingües: no disponible.

## Casos de uso
- Análisis de repositorios y código en producción: con 640K de contexto operativo puede cargar módulos completos y múltiples ficheros en una única petición para revisión de código, extracción de interfaces o generación de documentación; la puntuación 40/40 en comprensión de código (sintética) sugiere solidez en esta tarea.
- Agentes con tool calling en flujos multi-paso: los 30/30 en decisiones de uso de herramientas indican que el modelo elige correctamente entre funciones expuestas; encaja en pipelines donde el modelo decide qué herramienta invocar y encadena llamadas.
- Búsqueda y síntesis sobre corpus extensos: los 117/117 en recuperación distribuidas de registros y aritmética simple hasta 768K lo hacen útil para consultas tipo RAG sobre volúmenes que superan la ventana habitual de 128K, por ejemplo informes anuales o expedientes completos.
- Atención al cliente con historial largo: la ventana de 640K permite mantener conversaciones con contexto acumulado extenso (tickets, correos previos, documentación) sin truncado agresivo; los 15/15 en conversación (sintético) sustentan este uso.
- Despliegue local en portátil: su diseño para una RTX 4060 Laptop de 8 GB con 64 GB de RAM lo hace apto para entornos de desarrollo sin GPU de datacenter; permite prototipar agentes y asistentes de código completamente en local.
- Evaluación y desarrollo de motores de inferencia: al ser un paquete nativo Basalt con cuantización selectiva documentada por capas, sirve como referencia para estudiar asignaciones NVFP4/MXFP8 en GPUs Ada Lovelace sin aceleración FP4 nativa.
- Generación de prosa larga a 128K: con 79,21 t/s en generation de prosa a 128K (fixture del autor) resulta adecuado para tareas de escritura larga, resumen de documentos extensos o expansión de especificaciones sin salida a la nube.

## Benchmarks y rendimiento
Los datos proceden de evaluaciones sintéticas propias del autor, no de benchmarks estándar de la industria. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

| Configuracion | Precision (155 tareas) | Prosa a 128K |
|---|---:|---:|
| Referencia original STRATA | 83,23% | 58,87 t/s |
| Basalt nativo Q4 | 88,39% | 80,85 t/s |
| Selectiva A6 | 92,90% | 71,83 t/s |
| Q5.4 | 91,61% | 67,76 t/s |
| Anathema v1 | 93,55% | 79,21 t/s |

| Capacidad de contexto | Prefill de prosa | Generacion de prosa |
|---|---:|---:|
| 64K | 3.231,84 t/s | 83,30 t/s |
| 128K | 3.121,19 t/s | 79,21 t/s |

| Categoria | Aciertos |
|---|---:|
| Razonamiento | 31/40 |
| Comprension de codigo | 40/40 |
| Decisiones de herramientas | 30/30 |
| Conversacion | 15/15 |
| Recuperacion en contexto largo | 29/30 |
| Combinado | 145/155 |

Evaluación independiente held-out: 53/55. Frente a la configuración STRATA original: 34,55% más de throughput de generación de prosa a 128K, 69,66% más de prefill medido, 10,32 puntos porcentuales más de precisión, 61,54% menos de respuestas incorrectas y 21,27% menos de tiempo total de evaluación. Anathema conserva aproximadamente el 98% del throughput de prosa de Q4 nativo con mayor precisión medida.

Validación de contexto extendido (diciembre de 2026):

| Capacidad configurada | Prompt probado aprox. | Recuperacion y aritmetica |
|---|---:|---:|
| 128K | 124.381 tokens | 13/13 |
| 256K | 248.623 tokens | 13/13 |
| 384K | 372.774 tokens | 13/13 |
| 512K | 496.798 tokens | 13/13 |
| 640K (operativo) | 620.981 tokens | 13/13 |
| 768K (experimental) | 745.646 tokens | 13/13 |

En nueve pruebas de capacidad completadas pasaron 117/117 comprobaciones específicas. El experimento a 1M de tokens no está cualificado. A 640K con un prompt estructurado de unos 102K tokens, el tiempo frío hasta el primer token fue de 35,34 segundos; una petición de seguimiento con caché devolvió el primer token en 0,60 s y se completó en 1,79 s (141,0 t/s en decode frío y 169,1 t/s en seguimiento con caché, en un fixture estructurado corto no comparable con las cifras de prosa).

## Requisitos de hardware
- VRAM estimada: diseño objetivo de 8 GB dedicados (RTX 4060 Laptop, SM89 Ada Lovelace); el paquete de pesos ocupa 33,78 GiB, por lo que requiere uso escalonado de VRAM, RAM del sistema y NVMe.
- Hardware de referencia del autor: Dell G16 7630 con Intel Core i9-13900HX, RTX 4060 Laptop (8 GB), 64 GB de RAM, NVMe, CachyOS/Ubuntu, Basalt-Ada v0.7.2 y CUDA 13.5.
- Cabe en GPU de consumo: sí, en RTX 4060 Laptop de 8 GB con el runtime Basalt-Ada; no hay datos de otras GPU de consumo en la información disponible.
- Opciones de despliegue: Basalt-Ada v0.7.2 (runtime nativo para el que está empaquetado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato no es GGUF.
- Latencia y throughput: prefill de 3.121-3.232 t/s y generación de 79-83 t/s en prosa a 64K-128K (fixture del autor); 141,0 t/s en decode frío y 169,1 t/s en seguimiento con caché en el fixture estructurado a 640K; tiempo hasta primer token de 35,34 s en frío con prompt de ~102K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anathema-Qwen4-35B-A3B-Heretic | 35B MoE (3B activos) | 640K operativo / 768K experimental | 145/155 en evaluacion sintetica propia | Apache 2.0 | Hugging Face (110 descargas, 2 likes) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B MoE (3B activos) | no disponible | referencia BF16 del base | no disponible | Hugging Face (modelo base) |
| Configuracion STRATA (referencia del autor) | 35B MoE (3B activos) | 128K | 83,23% en las mismas 155 tareas | no disponible | sistema de referencia citado en la model card |
| Basalt nativo Q4 | 35B MoE (3B activos) | 128K | 88,39% en las mismas 155 tareas | no disponible | configuracion interna del runtime |

La comparación STRATA frente a Anathema es a nivel de sistema (distinto checkpoint Heretic y distinto runtime), no una comparación aislada de cuantización o motor.

## Limitaciones y advertencias
- Las cifras de precisión (93,55%, 145/155) proceden de evaluaciones sintéticas propias del autor, no de benchmarks estándar de la industria; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K de terceros.
- La puntuación de comprensión de código (40/40) no acredita corrección de código ejecutable.
- La puntuación combinada incluye tareas de la fase de ajuste, por lo que puede estar parcialmente sobreajustada.
- Las cifras de contexto (640K operativo, 768K experimental) miden capacidad configurada y se validan con fixtures sintéticos de recuperación de registros y aritmética simple, no con calidad de razonamiento amplia a todas las longitudes; el experimento a 1M de tokens no está cualificado.
- El throughput es específico del fixture y no está garantizado; las métricas de 141-169 t/s a 640K no son comparables con los benchmarks de prosa.
- El modelo deriva de un finetune "Uncensored-Heretic", lo que implica probabilidades de contenido no filtrado; el despliegue en producción exige controles externos de moderación.
- El paquete está diseñado exclusivamente para el runtime Basalt; no hay pesos GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere 64 GB de RAM del sistema y almacenamiento NVMe rápido además de los 8 GB de VRAM; sin ese entorno el rendimiento a 640K no está garantizado.
- El perfil de referencia original desactiva la visión, por lo que las capacidades de visión no están validadas en el perfil principal.
- Idiomas soportados no documentados.
- Licencia Apache 2.0: no restringe el uso comercial, pero conviene verificar la licencia del modelo base y del finetune intermedio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anathemaforge/Anathema-Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Informe de investigación y metodología asociado: citado en la model card sin URL disponible
- Repositorio del motor Basalt: no disponible
