# JayKayDude/Notesmith-4B-MLX-DWQ-4bit

## Resumen

Notesmith-4B-MLX-DWQ-4bit es una cuantización de 4 bits en formato MLX del modelo Notesmith-4B, un modelo de 4.000 millones de parámetros especializado en la generación de notas estructuradas a partir de transcripciones de reuniones, clases, charlas y memorandos de voz. Lo desarrolla el autor JayKayDude como pieza central de la aplicación iOS Notesmith, donde se ejecuta íntegramente en el dispositivo. El modelo parte de TokenRhythm/NeoHorse-1-4B, un post-entrenamiento de Qwen/Qwen3.5-4B, y aplica un ajuste fino específico para tareas de resumen y extracción fiel de información.

La relevancia de esta variante concreta reside en su tamaño: el repositorio ocupa 2,4 GB gracias a la cuantización DWQ de 4 bits, lo que permite ejecutar un modelo de 4B en hardware Apple Silicon con memoria unificada limitada, incluidos iPhone y iPad. Frente al modelo base, el ajuste reduce los errores por nota de 4,28 a 1,55 y las afirmaciones inventadas de 81 a 6 en una evaluación ciega sobre 60 grabaciones.

La arquitectura subyacente es Qwen3.5, con 32 capas que combinan 8 capas de atención completa y 24 de atención lineal (Gated DeltaNet). El contexto de entrenamiento alcanza los 32.000 tokens, aunque la arquitectura admite hasta 262.000. La licencia es Apache 2.0 y los idiomas soportados son inglés y español, este último con un entrenamiento ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer híbrido: 32 capas, 8 de atención completa y 24 de atención lineal Gated DeltaNet) |
| Parametros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens en entrenamiento; la arquitectura admite hasta 262.000 |
| Tipos de cuantizacion | MLX 4-bit DWQ (esta variante); también existe bf16 safetensors y GGUF Q4_K_M |
| Idiomas soportados | Inglés; español con entrenamiento ligero |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2,4 GB); bf16 safetensors (8,4 GB); GGUF Q4_K_M (2,7 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5, un transformer híbrido que alterna capas de atención completa con capas de atención lineal basadas en Gated DeltaNet. De las 32 capas totales, 8 emplean atención completa y 24 atención lineal, lo que reduce el coste computacional y de memoria en secuencias largas respecto a un transformer denso convencional. Esta combinación es la que permite manejar contextos de hasta 262.000 tokens en la arquitectura, aunque el entrenamiento se realizó con ejemplos de hasta 32.000 tokens.

El ajuste fino se hizo sobre TokenRhythm/NeoHorse-1-4B, un post-entrenamiento de Qwen/Qwen3.5-4B. El entrenamiento de Notesmith emplea un prompt de sistema específico por tipo de nota (reunión, clase, charla, conversación, terapia, memorando de voz y general) y se orienta a la fidelidad extractiva: conservar nombres, números, fechas y términos técnicos exactamente como se dijeron, omitir charla trivial y marcar como "(unclear)" lo que no se entiende. El modo de razonamiento (thinking) está desactivado en todas las tareas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización DWQ (Dynamic Weight Quantization) de 4 bits es una técnica de cuantización de pesos en MLX que reduce el modelo de 8,4 GB en bf16 a 2,4 GB, con el objetivo de que quepa en memoria de dispositivos Apple. No se dispone de datos sobre la pérdida de calidad introducida por esta cuantización concreta frente al modelo en bf16.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones: resumen inicial, secciones por tema, decisiones con responsable, y elementos de acción con propietario y fecha límite.
- Extracción fiel de entidades: nombres, cifras, importes, fechas y términos técnicos tal como aparecen en la transcripción.
- Soporte de múltiples tipos de grabación mediante prompt de sistema: reunión, clase, charla, conversación, terapia, memorando de voz y general.
- Procesamiento de fuentes adjuntas: el modelo puede combinar la transcripción con documentos adjuntos (por ejemplo, diapositivas o apuntes) sin confundir lo dicho con lo escrito.
- Respuesta a preguntas sobre una nota generada y edición de selecciones (expandir, acortar, definir, extraer elementos de acción).
- Modo de razonamiento desactivado de forma explícita (`enable_thinking=False`), lo que reduce la latencia y evita divagaciones en tareas extractivas.
- Capacidad multilingüe limitada: inglés como idioma principal y español con entrenamiento ligero.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Notas de reuniones de trabajo: el modelo recibe la transcripción con un turno de hablante por línea y devuelve un resumen, secciones por tema, decisiones con su responsable y elementos de acción con propietario y plazo. Es adecuado porque el ajuste fino se entrenó específicamente con el prompt de tipo "Meeting" y prioriza la fidelidad de cifras y nombres.
- Apuntes de clases y conferencias: con el prompt de tipo "Lecture", el modelo extrae conceptos clave con definiciones breves, fórmulas, ejemplos resueltos, lo que el ponente destacó y tareas con fecha de entrega. La ventana de 32.000 tokens permite procesar grabaciones de clase completas.
- Memorandos de voz: para grabaciones divagantes, el modelo genera una nota limpia y breve. El prompt de tipo "Voice memo" está diseñado para descartar saludos, relleno y repeticiones.
- Notas a partir de grabación más diapositivas: el modelo acepta documentos adjuntos tras una línea `---`, cada uno con su cabecera, y los integra sin mezclar lo dicho con lo escrito. Útil en presentaciones con material de apoyo.
- Preguntas y edición posterior sobre una nota: el modelo puede responder preguntas sobre el contenido de una nota generada y editar selecciones (expandir, acortar, definir, extraer elementos de acción), lo que cubre el flujo de revisión posterior a la reunión.
- Aplicación móvil con procesamiento en el dispositivo: la variante MLX de 4 bits ocupa 2,4 GB y está pensada para ejecutarse en iPhone y iPad dentro de la app Notesmith, sin enviar transcripciones a la nube. Es adecuada para entornos con requisitos de privacidad.
- Generación de notas en español: aunque el entrenamiento en español es ligero, el modelo declara soporte para este idioma, por lo que puede usarse en reuniones y clases en español con la advertencia de que la calidad puede ser inferior a la del inglés.

## Benchmarks y rendimiento

Evaluación ciega sobre 60 grabaciones reservadas, repartidas entre los siete tipos de nota, con un juez LLM que no conocía el modelo autor de cada nota:

| Metrica | NeoHorse-1-4B (base) | Notesmith-4B |
|---|---|---|
| Cobertura de hechos clave | 89,6% | 93,5% |
| Errores por nota | 4,28 | 1,55 |
| Errores graves por nota | 0,82 | 0,18 |
| Afirmaciones inventadas (60 notas) | 81 | 6 |
| Utilidad (1–5) | 3,95 | 4,50 |
| Posición media (de 4 modelos) | 2,12 | 1,10 |

La cobertura de hechos clave mide la proporción de hechos de referencia de cada grabación que la nota menciona. Los resultados corresponden al modelo Notesmith-4B; no se dispone de una evaluación separada de la variante cuantizada MLX DWQ de 4 bits, por lo que no se conoce la pérdida de calidad atribuible a la cuantización.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio de la variante MLX 4-bit ocupa 2,4 GB, por lo que la inferencia requiere en torno a esa cifra más el espacio de la caché KV y el contexto. El modelo en bf16 ocupa 8,4 GB y el GGUF Q4_K_M 2,7 GB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) para la variante MLX, incluidos iPhone y iPad con memoria unificada suficiente. Para la variante GGUF, cualquier GPU compatible con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM para la cuantización de 4 bits; en bf16 requiere alrededor de 10 GB o más.
- Opciones de despliegue: MLX (`mlx_lm`) para Apple Silicon, llama.cpp (`llama-server`) para GGUF, y Transformers con `torch_dtype="bfloat16"` para el modelo completo.
- Parámetros de generación recomendados: temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5, hasta 4.096 tokens nuevos (8.192 para grabaciones muy largas) y `enable_thinking=False`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Notesmith-4B-MLX-DWQ-4bit | 4B | 32.000 en entrenamiento; 262.000 en arquitectura | Apache 2.0 | MLX 4-bit | Ajustado para notas; 2,4 GB |
| Notesmith-4B (bf16) | 4B | 32.000 en entrenamiento; 262.000 en arquitectura | Apache 2.0 | bf16 safetensors | Mismo modelo sin cuantizar; 8,4 GB |
| NeoHorse-1-4B (base) | 4B | no disponible | no disponible | safetensors | Modelo base; 4,28 errores por nota frente a 1,55 |
| Notesmith-Lite-1.7B | 1,7B | no disponible | no disponible | no disponible | Variante ligera del mismo autor; sin datos de rendimiento en la información disponible |

No se dispone de comparativas con otros modelos de notas o resumen de transcripciones fuera de la familia Notesmith y su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el ajuste reduce las afirmaciones inventadas de 81 a 6 en 60 notas, pero el riesgo no es cero. El prompt de sistema pide marcar como "(unclear)" lo que no se entienda, lo que mitiga pero no elimina el problema.
- Limitación de idioma: el inglés es el idioma principal; el español tiene entrenamiento ligero, por lo que la calidad en español puede ser inferior y no está cuantificada.
- Contexto: el entrenamiento se hizo con ejemplos de hasta 32.000 tokens. Aunque la arquitectura admite 262.000, no hay evidencia de que el modelo mantenga calidad más allá de los 32.000 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (TokenRhythm/NeoHorse-1-4B y Qwen/Qwen3.5-4B), cuya licencia no se detalla en la información disponible.
- Cuantización: no se ha publicado una evaluación de la variante MLX DWQ 4-bit frente al modelo en bf16, por lo que la pérdida de calidad por cuantización es desconocida.
- Modo de razonamiento: debe desactivarse explícitamente (`enable_thinking=False`); si se deja activado, el comportamiento no está documentado.
- Uso previsto: el modelo está ajustado para generar notas a partir de transcripciones con un formato de prompt concreto; usarlo fuera de ese dominio o sin el prompt de sistema puede degradar los resultados.
- Recuento de parámetros: el tamaño de 4B proviene del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayKayDude/Notesmith-4B-MLX-DWQ-4bit
- Modelo completo en bf16: https://huggingface.co/JayKayDude/Notesmith-4B
- Variante GGUF: https://huggingface.co/JayKayDude/Notesmith-4B-GGUF
- Variante ligera: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Modelo base NeoHorse-1-4B: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
