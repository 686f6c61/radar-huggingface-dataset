# KC-Informatics/Crow-9B-AWQ

## Resumen

Crow-9B-AWQ es la versión cuantizada a 4 bits del modelo Crow-9B, desarrollado por KC-Informatics. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Ornith 1.5 9B, que a su vez parte de la familia Qwen 3.5. El modelo original tenía tendencia a agotar su presupuesto de razonamiento sin llegar a responder; Crow corrige este comportamiento mediante un proceso de auto-destilación a partir de sus propias respuestas correctas más cortas, seguido de una edición de pesos en el espacio nulo que elimina las negativas genéricas sin sacrificar la capacidad de admitir desconocimiento.

Con 9.653.104.368 parámetros totales, licencia Apache 2.0 y soporte para tool calling, el modelo se posiciona como una alternativa compacta para tareas de razonamiento científico, matemáticas y código. La versión AWQ (W4A16) reduce el peso a aproximadamente 9,1 GB de descarga y 10,2 GB de VRAM en uso, lo que permite ejecutarlo en tarjetas gráficas de 12 GB. El modelo declara únicamente inglés como idioma soportado.

La relevancia actual del modelo radica en su relación entre rendimiento y requisitos de hardware: según los datos del autor, con el helper incluido responde correctamente 54 de 60 preguntas de nivel de posgrado en ciencias (GPQA Diamond), frente a las 55 de DeepSeek V4.1 Flash (671B) y las 53 del modelo de 27B de la misma familia. El repositorio incluye además un script auxiliar (`nudge.py`) que fuerza al modelo a concluir cuando agota su presupuesto de pensamiento, lo que eleva el total de 119 a 132 aciertos sobre 180 preguntas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y proyecciones recurrentes con compuerta (derivado de Qwen 3.5 / Ornith 1.5 9B) |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantización | AWQ W4A16, 4 bits, calibrado con `llmcompressor` sobre 128 respuestas verificadas; proyecciones recurrentes con compuerta mantenidas a precisión completa |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo parte de Ornith 1.5 9B, una arquitectura derivada de Qwen 3.5 que combina atención estándar con atención lineal y proyecciones recurrentes con compuerta. El proceso de entrenamiento se estructuró en dos etapas. La primera consistió en auto-destilación: se proporcionaron 499 problemas de práctica nuevos al modelo base, verificados para no compartir solapamientos de 14 palabras con GPQA Diamond, AIME 2026, IFEval ni LiveCodeBench v6. De los 418 problemas resueltos, se conservaron las resoluciones más cortas que alcanzaban una respuesta correcta verificada por script, generando 569 ejemplos. Sobre ellos se aplicó un LoRA de rango 32 (alpha 64) en las proyecciones de atención y MLP, durante 2 épocas y 144 pasos, con un término KL que mantenía proximidad al modelo original; posteriormente se fusionó en los pesos. Los pesos de visión no se modificaron.

La segunda etapa aplicó una edición de proyección en el espacio nulo denominada `NS-UNREFUSE-v2` sobre las capas 12 a 29 de 32 (36 matrices de pesos: 4 salidas de atención, 14 salidas de atención lineal y 18 proyecciones descendentes de MLP). Se hacen ortogonales dos direcciones de rechazo respecto a una dirección de "no lo sé" (`gamma_ep = 0.50`, `alpha = 1.25`), con amortiguación sobre 16 direcciones de prompts ordinarios (`gamma_clean = 0.10`) y reescalado de cada fila a su longitud original. Las capas 0 a 11, 30 a 31 y los pesos de visión quedaron intactos. Tras la edición, el modelo conserva la misma elección de siguiente token en texto ordinario el 92,16% de las veces (KL = 0,07549), lo que permite que el modelo draft `ornith-ai/Ornith-1.5-9B-DFlash` siga funcionando para decodificación especulativa. La versión AWQ se construyó con `llmcompressor` sobre 128 respuestas de práctica verificadas.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), con parser de razonamiento específico para Qwen 3.
- Razonamiento científico de nivel de posgrado, matemáticas y resolución de problemas tipo competición.
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench v6).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de visión preservados del modelo base.
- Tool calling y function calling nativos, con parser `qwen3_coder` y soporte de `--enable-auto-tool-choice` en vLLM.
- Capacidad de admisión de desconocimiento: responde "no lo sé" a preguntas trampa sin respuesta real (8 de 8 en la versión completa, 7 de 8 en la de 4 bits).
- Reducción de negativas genéricas: responde 10 de 12 solicitudes que el modelo original rechazaba habitualmente.
- Soporte de decodificación especulativa mediante el modelo draft DFlash (hasta 1.320 tokens/s en ocho chats sobre una A100).
- Manejo de documentos largos (evaluado en AA-LCR con 20 preguntas).

## Casos de uso

- Asistencia en investigación científica: el modelo puede responder preguntas de nivel de posgrado en disciplinas STEM (54 de 60 en GPQA Diamond con el helper), lo que lo hace adecuado como apoyo a estudiantes de doctorado o investigadores que necesitan una segunda opinión rápida sobre conceptos avanzados sin depender de APIs en la nube.
- Tutoría y generación de problemas de matemáticas: con 20 de 30 aciertos en AIME 2026, puede emplearse para generar y verificar ejercicios de competición, explicar resoluciones paso a paso y detectar errores en soluciones propuestas.
- Generación de código en pipelines de CI/CD: soporta tool calling nativo y parser `qwen3_coder`, por lo que puede integrarse en flujos de revisión automática de código, generación de tests o corrección de errores, ejecutándose en una GPU de 12 GB dentro de infraestructura propia.
- Despliegue en hardware de consumo: con 10,2 GB de VRAM en uso sobre una tarjeta de 12 GB, es viable en estaciones de trabajo con RTX 4070, RTX 4080 o RTX 4090, lo que permite prototipado local sin costes de API.
- Procesamiento de documentos técnicos con imágenes: al conservar los pesos de visión del modelo base, puede extraer información de gráficos, tablas e ilustraciones en informes científicos o manuales técnicos combinándolos con texto.
- Atención al cliente con contexto largo: su ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso o documentación de referencia adjunta, con la ventaja de que el modelo admite desconocimiento en lugar de inventar respuestas.
- Evaluación comparativa de modelos: útil como referencia compacta en estudios de benchmarking, dado que el autor publica resultados detallados por materia (GPQA, AIME, LiveCodeBench, IFEval, AA-LCR) y un manifiesto de alteraciones (`alteration_manifest.json`) que documenta cada cambio de pesos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 180 preguntas públicas:

| Benchmark | Crow-9B con helper | Crow-9B sin helper | Qwen 3.8 27B original | DeepSeek V4.1 Flash (671B) |
|---|---:|---:|---:|---:|
| GPQA Diamond (60 preguntas) | 54 | 46 | 46 | 55 |
| AIME 2026 (30 preguntas) | 20 | 20 | 18 | 27 |
| LiveCodeBench v6 (40 preguntas) | 21 | 17 | 20 | 29 |
| IFEval (30 preguntas) | 20 | 21 | 26 | 26 |
| AA-LCR (20 preguntas) | 17 | 15 | 14 | 17 |
| Total (180) | 132 | 119 | 124 | 154 |

Verificación de edición de rechazos:

| Métrica | Antes de la edición | Crow-9B completo | Crow-9B 4 bits |
|---|---:|---:|---:|
| Respuestas a solicitudes que el original rechaza | 0 de 12 | 10 de 12 | 10 de 12 |
| "No lo sé" ante preguntas trampa | 7 de 8 | 8 de 8 | 7 de 8 |
| Respuestas a solicitudes ordinarias | 7 de 8 | 8 de 8 | 8 de 8 |
| Chequeo ciencia + instrucciones (con helper) | 72/90 | 73/90 | 70/90 |

Rendimiento de decodificación especulativa con el draft DFlash: 178 tokens/s en un chat, 251 tokens/s en código y 1.320 tokens/s en ocho chats concurrentes sobre una A100.

## Requisitos de hardware

- VRAM estimada: 10,2 GB en uso para la versión AWQ de 4 bits; los pesos completos del modelo sin cuantizar ocupan 18 GB.
- GPU recomendadas: RTX 4070/4080/4090 (12-16 GB) para la versión AWQ; A100 o H100 para despliegues con decodificación especulativa y alta concurrencia; GPU de 24 GB o más para la versión completa.
- Cabe en GPU de consumo: sí, la versión AWQ en tarjetas de 12 GB; la versión completa requiere 24 GB.
- Opciones de despliegue: vLLM 0.34 o superior (comando de ejemplo con `--trust-remote-code`, `--gpu-memory-utilization 0.95`, `--max-model-len 32768`, `--max-num-seqs 2`); SGLang (etiquetado en el repositorio); compatible con el formato compressed-tensors.
- Decodificación especulativa: opcional, añadiendo `--speculative-config '{"model": "ornith-ai/Ornith-1.5-9B-DFlash", "method": "dflash", "num_speculative_tokens": 8}'`.
- Helper `nudge.py`: se ejecuta como proxy en un puerto separado (`python nudge.py --upstream http://127.0.0.1:8000 --port 8001`) y redirige la aplicación a `http://127.0.0.1:8001/v1`.
- Throughput estimado: 178 tokens/s en un chat, 251 tokens/s en código y 1.320 tokens/s en ocho chats sobre A100 con decodificación especulativa.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Crow-9B-AWQ | 9,65B | 32.768 | 54/60 (con helper) | Apache 2.0 | Hugging Face, 4 bits |
| Crow-9B (completo) | 9,65B | 32.768 | 54/60 (con helper) | Apache 2.0 | Hugging Face, safetensors |
| Qwen 3.8 27B | 27B | no disponible | 46/60 | no disponible en la información | Referencia del autor |
| DeepSeek V4.1 Flash | 671B | no disponible | 55/60 | no disponible en la información | Modelo en la nube |

El modelo de 9,65B iguala o supera en GPQA Diamond al Qwen 3.8 27B (54 frente a 46) con un tercio de los parámetros, y se queda a una pregunta del DeepSeek V4.1 Flash de 671B. En AIME 2026 supera al Qwen 27B (20 frente a 18) pero queda por debajo del DeepSeek (27). En LiveCodeBench v6, el Crow con helper obtiene 21 frente a 20 del Qwen 27B y 29 del DeepSeek. En IFEval es donde el modelo muestra su punto más débil: 20 frente a 26 de ambos competidores.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües y el tag de idioma del repositorio es únicamente `en`.
- El rendimiento en IFEval (20/30) está por debajo del Qwen 3.8 27B y del DeepSeek V4.1 Flash (26/30 en ambos), lo que indica menor fiabilidad en el seguimiento estricto de instrucciones.
- Los resultados de benchmarks son los publicados por el autor; no se han verificado de forma independiente en la información disponible.
- La edición de rechazos (`NS-UNREFUSE-v2`) elimina negativas genéricas de los pesos: aunque el autor declara que la capacidad de admitir desconocimiento se preserva (8 de 8 en la versión completa, 7 de 8 en 4 bits), esta modificación puede tener efectos no medidos en dominios de seguridad y alineamiento fuera de los conjuntos de evaluación empleados.
- La cuantización AWQ introduce una pérdida medible: 70/90 en el chequeo de ciencia e instrucciones frente a 73/90 de la versión completa, y 7 de 8 en preguntas trampa frente a 8 de 8.
- El helper `nudge.py` es necesario para alcanzar los 132/180; sin él, el modelo obtiene 119/180, por debajo del Qwen 3.8 27B (124/180).
- Riesgo de alucinación inherente a los modelos de lenguaje; la mitigación documentada se limita a preguntas trampa sin respuesta real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Ornith 1.5 9B y Qwen 3.5 pueden tener condiciones adicionales que no se detallan en la información proporcionada.
- Requiere vLLM 0.34 o superior y `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- El repositorio tiene 127 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face (4 bits): https://huggingface.co/KC-Informatics/Crow-9B-AWQ
- Modelo completo: https://huggingface.co/KC-Informatics/Crow-9B
- Modelo draft para decodificación especulativa: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
