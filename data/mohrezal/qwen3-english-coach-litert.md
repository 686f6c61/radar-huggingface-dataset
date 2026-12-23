# mohrezal/qwen3-english-coach-litert

## Resumen

Qwen3 English Coach (LiteRT-LM INT4) es un ajuste fino de Qwen3-0.6B y Qwen3-1.7B orientado a la enseñanza de inglés hablado, publicado por el usuario mohrezal en Hugging Face. El objetivo declarado es ofrecer un coach de conversación en inglés con un tono calmado, estricto y estructurado: generación de frases cotidianas, evaluación de transcripciones orales mediante rúbricas tipo IELTS y comprobación del uso natural de expresiones.

El modelo se distribuye como bundles `.litertlm` cuantizados en INT4 para ejecución local en dispositivos móviles mediante LiteRT-LM, sin dependencia de la nube, cuentas ni coste de API. Se ofrecen dos variantes: una de 0.6B (aproximadamente 328 MB) y otra de 1.7B (aproximadamente 931 MB), ambas con ventana de caché de 4096 tokens y modo de razonamiento desactivado (`/no_think` / `enable_thinking=False`) para producir salidas deterministas en texto plano.

Su relevancia radica en el enfoque de despliegue: un modelo pequeño, con licencia Apache 2.0 y formato optimizado para on-device, que puede integrarse en aplicaciones de aprendizaje de idiomas sin infraestructura de servidor. La model card reporta mejoras sustanciales frente al modelo base en adherencia a esquemas de salida y en evaluación con validador estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), exportado a LiteRT-LM |
| Parametros totales | 0.6B (variante Lite) y 1.7B (variante Standard) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (tamaño de caché configurado en los bundles) |
| Tipos de cuantizacion | INT4 con bloques de 32 (`dynamic_wi4b32_afp32`: pesos INT4, activaciones FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

Detalles adicionales de los ficheros:

| Fichero | Modelo base | Cuantización | Caché | Tamaño | RAM recomendada |
|---|---|---|---:|---:|---:|
| `qwen3-0.6b-english-coach-int4.litertlm` | Qwen/Qwen3-0.6B | `dynamic_wi4b32_afp32` | 4096 | 343.670.784 bytes (~328 MB) | 4 GB+ |
| `qwen3-1.7b-english-coach-int4.litertlm` | Qwen/Qwen3-1.7B | `dynamic_wi4b32_afp32` | 4096 | 976.404.480 bytes (~931 MB) | 6-8 GB+ |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante densa de 0.6B y 1.7B parámetros. Sobre esos checkpoints se aplica un ajuste fino supervisado orientado a tres tareas concretas de coaching de inglés: generación de frases habladas cotidianas a partir de vocabulario, evaluación de transcripciones orales con rúbrica IELTS (bandas 4-8) y corrección de uso de expresiones objetivo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación principal es el pipeline de exportación a LiteRT-LM con cuantización INT4 en bloques de 32 y activaciones FP32, pensado para inferencia en dispositivo. El ajuste fino fuerza además un formato de salida en texto plano con esquemas fijos (`TITLE:`, listas numeradas, `USED: NO`, `FEEDBACK:`, `BETTER:`), eliminando bloques Markdown y etiquetas think. La model card indica que el modo de razonamiento se desactiva explícitamente para obtener respuestas rápidas y deterministas, y recomienda temperatura entre 0.0 y 0.3 con un máximo de 256-320 tokens nuevos.

## Capacidades

- Generación de frases en inglés hablado cotidiano (6-10 palabras) a partir de listas de vocabulario con definiciones.
- Evaluación de transcripciones orales según descriptores públicos de IELTS Speaking (bandas 4-8), con puntuación estricta y sin halagos.
- Coaching de uso de expresiones: detecta si el aprendiz usó la expresión objetivo, señala errores gramaticales o de preposición y propone una versión mejorada.
- Salida en texto plano con esquemas estrictos, sin bloques Markdown ni etiquetas think.
- Modo de razonamiento desactivable mediante `enable_thinking=False` o el sufijo `/no_think`.
- Capacidad multilingüe limitada al inglés (`en`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Aplicación móvil de práctica de vocabulario: el modelo genera frases naturales de 6-10 palabras para cada término de una lista, ejecutándose en el propio dispositivo con el bundle de 0.6B (~328 MB), lo que permite funcionar sin conexión y sin coste de API.
- Corrección de respuestas orales tipo IELTS: el aprendiz graba una respuesta, se transcribe y el modelo la evalúa con rúbrica de bandas 4-8, devolviendo una banda estimada y comentarios; la variante de 1.7B obtiene un 75,0% de aprobación en el validador estricto en esta tarea.
- Coach de expresiones en conversación guiada: dado un diálogo con una expresión objetivo (por ejemplo, `get out`), el modelo indica si se usó correctamente, explica el error y propone una reformulación; útil en apps de intercambio de idiomas.
- Tutor offline para zonas con conectividad limitada: al ejecutarse en LiteRT-LM sobre móvil, el modelo puede integrarse en aplicaciones educativas que operan sin red, con 4 GB de RAM en la variante Lite.
- Generación de material didáctico por lotes: profesores o creadores de contenido pueden producir listas de frases de ejemplo por tema (decks) con salida estructurada y parseable al 100% según la model card.
- Evaluación formativa en plataformas de e-learning: el modelo puede puntuar transcripciones con un error medio absoluto de banda de 0,21-0,23 en el conjunto de evaluación reportado, sirviendo como primera corrección automática antes de la revisión humana.
- Integración en pipelines de práctica diaria: con temperatura 0.0-0.3 y salida en esquema fijo, los resultados son deterministas y fáciles de parsear por el cliente móvil sin post-procesado complejo.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de validación bloqueado de 200 filas (80 de generación de frases, 80 de evaluación con rúbrica, 40 de coaching de expresiones), con decodificación greedy, `enable_thinking=False` y medidos sobre los checkpoints previos a la cuantización:

| Métrica | Base 0.6B | Fine-tuned 0.6B | Δ 0.6B | Base 1.7B | Fine-tuned 1.7B | Δ 1.7B |
|---|---:|---:|---:|---:|---:|---:|
| Esquema parseable | 24,5% (49/200) | 100,0% (200/200) | +75,5 pp | 74,5% (149/200) | 100,0% (200/200) | +25,5 pp |
| Validador estricto | 0,0% (0/200) | 65,5% (131/200) | +65,5 pp | 5,5% (11/200) | 75,5% (151/200) | +70,0 pp |
| Generación de frases (80) | 0,0% (0/80) | 77,5% (62/80) | +77,5 pp | 13,8% (11/80) | 76,2% (61/80) | +62,4 pp |
| Evaluación con rúbrica (80) | 0,0% (0/80) | 51,2% (41/80) | +51,2 pp | 0,0% (0/80) | 75,0% (60/80) | +75,0 pp |
| Coaching de expresiones (40) | 0,0% (0/40) | 70,0% (28/40) | +70,0 pp | 0,0% (0/40) | 75,0% (30/40) | +75,0 pp |
| MAE de banda (menor es mejor) | 1,88 | 0,23 | -1,65 | 1,64 | 0,21 | -1,43 |

La model card señala que la mayoría de fallos restantes del validador estricto en el modelo de 1.7B corresponden a inflexiones naturales de palabras (por ejemplo, `nation's` frente a `nation`, o `genuinely` frente a `genuine`) o a una palabra por encima de un límite blando de 12 palabras, con un 0% de fallos de esquema y un 0% de fugas de Markdown o etiquetas think. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4 GB+ para la variante de 0.6B (~328 MB de pesos) y 6-8 GB+ para la de 1.7B (~931 MB de pesos), según la model card.
- GPU recomendadas: no se especifican GPU de escritorio; el formato LiteRT-LM está orientado a aceleradores móviles (GPU/NPU de smartphone) y ejecución on-device.
- Compatibilidad con GPU de consumo: no se documenta; el despliegue previsto es en dispositivo móvil, no en tarjetas RTX/A100/H100.
- Opciones de despliegue: LiteRT-LM (librería `litert`), con descarga de los bundles mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que el modo de razonamiento desactivado produce salidas rápidas y deterministas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3 English Coach 0.6B (este) | 0.6B | 4096 | Coach de inglés hablado, on-device | Apache 2.0 | `.litertlm` INT4 |
| Qwen3 English Coach 1.7B (este) | 1.7B | 4096 | Coach de inglés hablado, on-device | Apache 2.0 | `.litertlm` INT4 |
| Qwen/Qwen3-0.6B (base) | 0.6B | No disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 | safetensors y otros |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 | safetensors y otros |

Frente a los modelos base, el ajuste fino sacrifica generalidad a cambio de adherencia estricta al esquema y especialización en tareas de coaching: pasa del 24,5% al 100% de salidas parseables en el caso de 0.6B y del 74,5% al 100% en el de 1.7B. No se dispone de datos de benchmarks estándar para comparar con otras alternativas especializadas en enseñanza de inglés.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para inglés; no se garantiza comportamiento correcto en otros idiomas.
- La evaluación reportada se realizó sobre los checkpoints previos a la cuantización INT4; el rendimiento tras la cuantización no se documenta.
- El conjunto de evaluación es pequeño (200 filas) y de dominio específico (coaching de inglés), por lo que las métricas no son extrapolables a tareas generales.
- La evaluación con rúbrica IELTS no sustituye a un examinador humano certificado; el MAE de banda de 0,21-0,23 indica desviación media, no ausencia de errores.
- El modelo puede alucinar en correcciones gramaticales o en la atribución de significados si se le presentan entradas fuera de dominio.
- La salida está fuertemente condicionada por las plantillas de prompt documentadas; desviarse de ellas reduce la adherencia al esquema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 tiene sus propios términos que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El formato `.litertlm` limita el despliegue a entornos compatibles con LiteRT-LM; no es directamente usable en servidores con vLLM o llama.cpp sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/mohrezal/qwen3-english-coach-litert
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
