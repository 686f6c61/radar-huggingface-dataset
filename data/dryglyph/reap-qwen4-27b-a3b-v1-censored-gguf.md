# DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF

## Resumen

Reap-Qwen4-27B-A3B-V1-Censored-GGUF es una conversión a GGUF de un modelo Qwen4-35B-A3B podado mediante REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999), una técnica de poda one-shot que reduce los expertos enrutados de cada capa MoE de 256 a 192, eliminando un 25 % de los expertos y dejando el modelo en unos 27B de parámetros totales con un cómputo activo de clase A3B (top-8 expertos enrutados más un experto compartido). El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de Qwen, y esta versión ha sido construida y mantenida por DRYGLYPH como una vía de compresión local, no como un lanzamiento oficial de Qwen.

La ficha resulta relevante porque documenta un caso real de poda agresiva de un MoE de gran tamaño para despliegue en hardware de consumo: el repo publica tres niveles de cuantización (Q4_K_M, Q8_0 y BF16) más un proyector de visión externo, con pesos MTP (Multi-Token Prediction) embebidos para decodificación especulativa. La etiqueta "V1 Censored" indica que la postura de rechazo se hereda tal cual del post-entrenamiento del modelo base, sin cirugía de alineación. El contexto declarado en los metadatos GGUF es de 400 000 tokens (frente al techo nativo de 1 048 576 del base), aunque el autor reporta ~200k como cifra cómoda de servicio en su banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con poda REAP de expertos enrutados (256 → 192 por capa), más MTP embebido (`nextn_predict_layers = 1`) |
| Parametros totales | ~27B tras la poda (48 116 926 336 parámetros en metadatos del Hub para el repo completo; el base Qwen4-35B-A3B parte de 35B) |
| Parametros activos | Clase A3B: top-8 expertos enrutados + 1 experto compartido (`qwen4exp.expert_used_count = 8`) |
| Longitud de contexto | 400 000 tokens en metadatos GGUF (`qwen4exp.context_length = 400000`); techo nativo del base: 1 048 576; cifra cómoda reportada en servicio: ~200 000 |
| Tipos de cuantizacion | Q4_K_M (floor), Q8_0, BF16 (f16). Q2_K y Q3_K_M fueron construidos y retirados por debajo del umbral de coherencia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en GGUF BF16 separado |

Tamaños exactos de los ficheros publicados:

| Fichero | Cuantización | Tamaño (bytes) |
|---|---|---|
| `Reap-Qwen4-27B-A3B-V1-Censored-GGUF-Q4_K_M.gguf` | Q4_K_M (floor) | 30 958 896 736 |
| `Reap-Qwen4-27B-A3B-V1-Censored-GGUF-Q8_0.gguf` | Q8_0 | 51 201 446 240 |
| `Reap-Qwen4-27B-A3B-V1-Censored-GGUF-BF16.gguf` | BF16 | 96 280 711 872 |
| `mmproj-Qwen4-35B-A3B-BF16.gguf` | Proyector de visión (BF16) | 902 822 528 |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts derivado de Qwen4-35B-A3B. La modificación principal es la poda REAP (Router-weighted Expert Activation Pruning), descrita en arXiv:2510.13999 (Cerebras): un procedimiento one-shot que puntúa los expertos enrutados según su activación ponderada por el router y elimina los menos relevantes. En esta bake se pasa de 256 a 192 expertos enrutados por capa MoE (factor 0,25), manteniendo el patrón de cómputo activo de clase A3B (top-8 enrutados más experto compartido). El resultado son ~27B de parámetros totales con un coste de inferencia por token similar al de un modelo A3B.

No se ha realizado ningún entrenamiento adicional ni cirugía de alineación sobre el modelo base: los pesos son los del Qwen4-35B-A3B podado y convertido a GGUF. La postura de rechazo ("V1 Censored") se hereda verbatim del post-entrenamiento del base. Cada GGUF principal incluye los pesos MTP en el propio fichero (tensores `blk.40.nextn.*`, `nextn_predict_layers = 1`), lo que permite decodificación especulativa sin fichero auxiliar. El proyector de visión es externo y no se ve afectado por la poda, ya que la torre de visión no se modifica.

## Capacidades

- Generación de texto conversacional con modo razonamiento activado por defecto: el chat template embebido fija `reasoning_effort="high"` y `preserve_thinking`, de modo que el modelo razona antes de responder y conserva la cadena. Se puede ajustar el esfuerzo (`xhigh` / `high` / `low` / `off`) si el framework expone los kwargs; `enable_thinking=False` equivale a `off`.
- Tool calling y function calling nativos, heredados del post-entrenamiento de Qwen4 para flujos agénticos. El autor reporta sesiones de agente en producción con LM Studio y stacks tipo Bionic desde diciembre de 2026, con la capacidad intacta tras la poda.
- Razonamiento multi-paso y planificación de llamadas a herramientas sin andamiaje adicional.
- Capacidad de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`; cualquier mmproj de clase 35B de Qwen4 es compatible.
- Decodificación especulativa mediante los pesos MTP embebidos en cada GGUF principal.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local con contexto largo: con 400 000 tokens declarados y ~200 000 cómodos en servicio, el modelo puede mantener sesiones de análisis sobre documentos extensos (informes, bases de código, expedientes) sin truncar, usando el modo razonamiento activado por defecto.
- Agente con tool calling en producción: el modelo planifica, invoca funciones y mantiene estructura multi-paso; se integra en stacks tipo LM Studio/Bionic o mediante el template estándar de function calling de Qwen4 sin fine-tuning adicional.
- Generación de código asistida en IDE o pipeline: el modelo hereda las capacidades de código del base Qwen4 y puede invocarse como backend GGUF en llama.cpp con decodificación especulativa MTP para reducir latencia en generación de código.
- Análisis de documentos con imágenes: emparejando el GGUF principal con el mmproj de visión se pueden procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información de PDFs o revisión de interfaces.
- Despliegue en estación de trabajo con GPU de consumo: el tier Q4_K_M (30,9 GB) cabe en configuraciones con una RTX 4090 de 24 GB más RAM del sistema mediante offload parcial, como demuestra el propio autor en su banco de pruebas (4090 24 GB + 192 GB RAM).
- Sustitución de un MoE de 35B en entornos con presupuesto de memoria ajustado: la poda reduce el peso en disco y en VRAM un 25 % aproximadamente respecto al base, manteniendo el patrón de cómputo activo A3B, lo que permite servir el modelo en nodos donde el 35B completo no entra.
- Servicio de chat conversacional con razonamiento auditable: al conservar la cadena de pensamiento (`preserve_thinking`), el modelo es adecuado para casos donde se necesita inspeccionar el razonamiento intermedio antes de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los benchmarks agénticos del modelo base no se han vuelto a ejecutar sobre esta bake y que las puntuaciones deben tratarse como heredadas, no medidas aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: el tier Q4_K_M ocupa 30,96 GB en disco; con offload parcial cabe en una RTX 4090 de 24 GB más RAM del sistema. El tier Q8_0 ocupa 51,2 GB y el BF16 96,3 GB, ambos requieren múltiples GPU o configuración con offload a RAM.
- GPU recomendadas: el autor ha validado el modelo en una RTX 4090 de 24 GB con 192 GB de RAM del sistema en LM Studio. Para carga completa sin offload se necesitan GPUs de 48 GB o más (A6000, A100 80 GB, H100) según el tier.
- Cabe en GPU de consumo: sí, el tier Q4_K_M con offload parcial en una RTX 4090 de 24 GB; el Q8_0 y el BF16 no caben en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (librería declarada), LM Studio (validado por el autor), y cualquier motor compatible con GGUF y con lectura de metadatos de sampling embebidos. El repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles cifras medidas. El autor recomienda mantener al menos ~4 GB de VRAM libres con el modo razonamiento activado y vigilar el commit de memoria del sistema en sesiones de contexto grande.
- Ajustes de sampling validados por la comunidad en esta bake: temperature 1.0, top_k 20, top_p 0.95, min_p 0.05, repeat_penalty 1.1, 8 expertos computados (constante A3B, no subir). Los valores de temperature, top_k y top_p están embebidos en los metadatos GGUF; min_p y repeat_penalty deben fijarse en tiempo de ejecución. Evitar decodificación greedy. Referencia oficial para modo sin razonamiento: t=0.7, top_p=0.80, top_k=20, min_p=0.0, presence_penalty=1.5, repetition_penalty=1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reap-Qwen4-27B-A3B-V1-Censored-GGUF | ~27B totales, A3B activos (MoE podado) | 400 000 en metadatos; ~200k cómodos | apache-2.0 | GGUF en Hugging Face (DRYGLYPH) | Poda REAP 0.25; MTP embebido; visión con mmproj externo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, A3B activos | 1 048 576 nativo | apache-2.0 | Pesos originales en Hugging Face (Qwen) | Sin poda; mayor peso en disco y VRAM; benchmarks agénticos de referencia |
| Otros MoE podados con REAP (no disponibles en la información proporcionada) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

La única comparación directa documentada es con el modelo base Qwen4-35B-A3B: esta bake reduce los expertos enrutados un 25 % (256 → 192) y el tamaño total a ~27B, a cambio de perder el techo de contexto nativo (1 048 576 → 400 000 en metadatos) y de asumir el riesgo de degradación por poda que el autor documenta al retirar los tiers sub-4-bit.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del base Qwen4-35B-A3B sin modificación.
- Riesgo de alucinación: el autor documenta que la poda a este nivel degrada la coherencia en cuantizaciones bajas; Q2_K colapsó en incoherencia total con comandos fabricados y bucles tangentes, y Q3_K_M mostró alucinaciones, confabulación y rechazos no provocados, por lo que ambos tiers fueron retirados. Q4_K_M es el suelo publicado.
- Limitaciones de contexto: el contexto declarado (400 000) es un techo de configuración, no una promesa de servicio diario; el autor reporta ~200 000 como cifra cómoda en su banco de pruebas y advierte de que el `n_ctx` real lo gobiernan los recursos de hardware. En sesiones largas con razonamiento activado hay que vigilar el commit de memoria del sistema.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero al ser una bake no oficial de DRYGLYPH sobre un modelo de Qwen, conviene verificar la licencia del base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Caveat de producción: los benchmarks del modelo base no se han re-ejecutado sobre esta poda; las puntuaciones deben tratarse como heredadas, no medidas. La capacidad agéntica se ha validado en sesiones prácticas, no con evaluación estandarizada.
- La etiqueta "V1 Censored" indica que la postura de rechazo del base se mantiene sin cambios; no es un modelo "uncensored".
- El proyector de visión es un fichero separado: sin él, el modelo no procesa imágenes.
- No subir el número de expertos computados por encima de 8: es la constante de diseño A3B y el metadato embebido `qwen4exp.expert_used_count = 8`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP (Cerebras): https://arxiv.org/abs/2510.13999
