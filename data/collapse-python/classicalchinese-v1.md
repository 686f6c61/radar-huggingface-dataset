# collapse-python/ClassicalChinese-V1

## Resumen
ClassicalChinese-V1 es un modelo de lenguaje a nivel de carácter (character-level) especializado en chino clásico (文言文), desarrollado por collapse-python. Está construido sobre la arquitectura del decodificador de texto de Muse-Glimmer y cuenta con aproximadamente 74,86 millones de parámetros (0,075B), lo que lo sitúa en la categoría de modelos muy pequeños, aptos para ejecución en CPU o GPU de gama baja.

El modelo resuelve una tarea muy concreta: la lectura de texto en chino clásico en sus variantes tradicional y simplificada, y la generación de respuestas en chino clásico tradicional. El repositorio se distribuye exclusivamente en formato GGUF con cuatro variantes de cuantización (NVFP4, Q4_K_M, Q8_0 y F32), e incluye una plantilla de chat embebida que formatea automáticamente la entrada del usuario como "問：{contenido}" y prefija la respuesta con "答：", añadiendo la instrucción "以繁體文言答。" sin necesidad de system prompt externo.

Es relevante para quienes necesitan un modelo ligero, de menos de 0,5 GB de repositorio, para experimentar con generación en chino clásico, prototipado de asistentes conversacionales en registro arcaico o fine-tuning educativo, siempre asumiendo sus fuertes limitaciones de conocimiento y de longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de texto tipo transformer basado en Muse-Glimmer, modelo a nivel de carácter |
| Parámetros totales | 74.861.568 (aproximadamente 0,075B según metadatos del Hub; la model card indica 74.860.032) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en los metadatos; el ejemplo de despliegue usa `-c 512` |
| Tipos de cuantización | NVFP4 QAT (83,03 MiB), Q4_K_M (46,04 MiB), Q8_0 (76,49 MiB), F32 (227,40 MiB) |
| Idiomas soportados | Chino (`zh`), en variantes tradicional y simplificada |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura del decodificador de texto de Muse-Glimmer y opera a nivel de carácter, es decir, tokeniza y genera unidades individuales del chino clásico en lugar de subpalabras BPE. Con 74,86 millones de parámetros, se trata de un modelo de escala muy reducida, coherente con su distribución en ficheros GGUF de entre 46 y 227 MiB según la cuantización.

La model card no detalla el número de tokens de entrenamiento, la composición del corpus, los datos de entrenamiento ni si se aplicaron etapas de RLHF o DPO. El único indicio técnico adicional es que la variante NVFP4 es una versión de despliegue con cuantización NVFP4 QAT (quantization-aware training), lo que implica que el autor realizó entrenamiento consciente de la cuantización para esa variante. También se incluye un fichero F32 que actúa como referencia y fuente de las cuantizaciones.

## Capacidades
- Generación de texto en chino clásico (文言文) a nivel de carácter, con respuesta en chino clásico tradicional.
- Lectura y comprensión de texto en chino clásico en sus formas tradicional y simplificada.
- Plantilla de chat embebida en el GGUF: formatea la pregunta como "問：{contenido}" y añade "答：" al generar, sin requerir system prompt.
- Inyección automática de la instrucción "以繁體文言答。" para forzar el registro de respuesta.
- Conversación breve y puntual (caso "conversational" según los tags del Hub).
- Compatibilidad con llama.cpp / llama-server y con la API de endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Asistente de consulta terminológica en chino clásico: el modelo puede responder definiciones breves de términos en 文言文, aprovechando la plantilla de chat que fuerza el registro clásico y su naturaleza de carácter para mantener la forma arcaica.
- Herramienta educativa de práctica de lectura clásica: dado un fragmento en chino clásico simplificado o tradicional, el modelo puede generar una glosa o respuesta breve en registro clásico, útil en ejercicios de aula con contexto muy limitado (hasta ~512 tokens en el ejemplo de despliegue).
- Prototipado de chatbots temáticos de estética histórica: por su tamaño (~46-76 MiB en Q4_K_M/Q8_0), puede desplegarse en un servidor modesto con `llama-server` para demos de conversación breve en chino clásico.
- Integración en pipelines de generación de texto arcaico para juegos o ficción: sirve para producir diálogos breves de ambientación histórica china, controlando el registro con la temperatura baja sugerida (0,10) y `top-p` 0,90.
- Pruebas de cuantización y despliegue GGUF: al ofrecer NVFP4 QAT, Q4_K_M, Q8_0 y F32 del mismo modelo base, es un banco de pruebas útil para comparar calidad y tamaño entre cuantizaciones en un modelo diminuto.
- Investigación sobre modelos a nivel de carácter: su arquitectura carácter-a-carácter y su escala de 74,86M parámetros lo hacen apto para estudiar el comportamiento de modelos pequeños en lenguas con tokenización no estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna evaluación cuantitativa.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. Q4_K_M ocupa 46,04 MiB de fichero, Q8_0 76,49 MiB, NVFP4 83,03 MiB y F32 227,40 MiB; el consumo real de VRAM debe sumar la caché KV para el contexto configurado (512 tokens en el ejemplo del autor).
- GPU recomendadas: cualquier GPU con soporte de offload de capas en llama.cpp. El ejemplo oficial usa `-ngl 99`, es decir, descarga todas las capas en GPU; funciona en GPUs consumer muy modestas (por ejemplo, GTX 1650, RTX 3050, RTX 4060) e incluso en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluida una iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp mediante `llama-server` (ejemplo oficial con `--host 0.0.0.0 --port 8080 -ngl 99 -c 512 --alias ClassicalChinese --jinja --temp 0.10 --top-p 0.90 --top-k 40 --repeat-penalty 1.10 --repeat-last-n 128`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python) usando la plantilla Jinja embebida (`--jinja`). El tag `endpoints_compatible` indica compatibilidad con la API de endpoints del Hub.
- Latencia y throughput: no disponibles; dado el tamaño, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos carácter-nivel especializados en chino clásico de ~75M de parámetros). Como referencia de escala, cualquier modelo de 7B u 8B en GGUF Q4 ocupa del orden de 4-5 GB, dos órdenes de magnitud más que este modelo, pero no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

| Aspecto | ClassicalChinese-V1 | Alternativas comparables |
|---|---|---|
| Parámetros | ~0,075B (74,86M) | no disponible |
| Contexto | no disponible (ejemplo con -c 512) | no disponible |
| Licencia | AGPL-3.0 | no disponible |
| Formato | GGUF (NVFP4, Q4_K_M, Q8_0, F32) | no disponible |
| Benchmark | no publicado | no disponible |

## Limitaciones y advertencias
- Es un modelo carácter-nivel de ~0,075B: no garantiza conocimiento moderno, razonamiento largo ni precisión histórica, tal como advierte la propia model card.
- Entradas en chino vernáculo (白話) o no clásico pueden producir respuestas inestables.
- Riesgo alto de alucinación en contenidos factuales, fechas, nombres históricos y citas, dado el tamaño reducido y la ausencia de evaluaciones publicadas.
- No se ha documentado el corpus de entrenamiento, por lo que no se pueden evaluar sesgos de forma sistemática; en un modelo de este tamaño los sesgos del corpus son difíciles de mitigar.
- La ventana de contexto no está especificada; el ejemplo de despliegue usa 512 tokens, y el comportamiento más allá de esa longitud no está validado.
- Restricción de licencia: AGPL-3.0 es una licencia copyleft fuerte; cualquier uso en red o redistribución de una obra derivada puede obligar a liberar el código fuente bajo la misma licencia. Revisar implicaciones antes de integrar en productos propietarios.
- No soporta tool calling, agentes ni razonamiento multi-paso; limitar su uso a generación breve y complementar con modelos mayores para tareas complejas.
- Creado y actualizado el 2026-12-29, con 0 descargas y 0 likes en el Hub: no existe comunidad validando su calidad ni su plantilla.

## Enlaces
- Hugging Face: https://huggingface.co/collapse-python/ClassicalChinese-V1
- No se han encontrado paper, blog técnico, repositorio ni demo adicionales en la información proporcionada.
