# Austriani/Inkling-2-Mini-Unbound-ik_llama.cpp

## Resumen

Inkling-2-Mini-Unbound-ik_llama.cpp es una cuantización GGUF del modelo Inkling-2-Mini-Unbound, publicada por el usuario Austriani y distribuida exclusivamente en formato compatible con ik_llama.cpp. El modelo base, desarrollado por nokeepai, es un transformer con arquitectura de mezcla de expertos (MoE) "looped": 26.070.385.152 parámetros totales organizados en 128 expertos, con capacidades multimodales (image-text-to-text) y una ventana de contexto declarada de hasta 1 millón de tokens. La variante "Unbound" indica que se ha aplicado un proceso de abliteración (eliminación de rechazos) sobre el modelo original.

El interés de esta ficha reside en dos factores. Primero, la arquitectura looped MoE, que reutiliza bloques de cómputo de forma iterativa en lugar de apilar capas independientes, lo que reduce el coste de memoria frente a un transformer denso de tamaño equivalente. Segundo, la cuantización en formato ik_llama.cpp con calibración específica para código (imatrix coding-calibration), orientada a preservar la calidad en tareas de programación y razonamiento a pesar de la compresión.

La licencia declarada es Apache 2.0 y el modelo solo soporta inglés según los metadatos. El repositorio ocupa 92,8 GB y acumula 4.479 descargas. Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: todas las capacidades heredan del checkpoint base y la innovación técnica de esta publicación es la pipeline de cuantización, no el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques looped (looped-transformer, looped-moe) |
| Parámetros totales | 26.070.385.152 (26B) |
| Parámetros activos | no disponible (128 expertos declarados; ratio de activación no especificado) |
| Longitud de contexto | hasta 1M tokens (según tags de la model card) |
| Tipos de cuantización | GGUF con esquemas IQK (ik_llama.cpp), trellis-quant, imatrix |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 128 expertos y un patrón de procesamiento "looped": los bloques del transformer se reutilizan en varias pasadas en lugar de disponer de una capa distinta por bloque. Este diseño se asocia habitualmente a una mayor profundidad efectiva con un coste de parámetros menor, aunque el número de iteraciones y el ratio de expertos activos por token no se especifican en la información disponible. La pipeline es multimodal (image-text-to-text), lo que implica un codificador visual integrado que no se detalla en la model card.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La variante "Unbound" indica que el checkpoint base ha sido sometido a abliteración, es decir, a la supresión de la dirección de activación asociada a rechazos, lo que elimina las respuestas de negativa del modelo. Esta publicación concreta es una cuantización: la model card documenta el uso de imatrix con calibración orientada a código (coding-calibration), esquemas IQK de ik_llama.cpp y el formato trellis-quant, pero no detalla los bits por peso de cada variante publicada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" declarado en los tags.
- Generación de código y asistencia a la programación, con calibración de cuantización específica para este dominio.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno con contexto largo (hasta 1M tokens según la model card).
- Capacidades de agente y razonamiento encadenado, implícitas en el tag "reasoning".
- Respuestas sin rechazos por abliteración: el modelo no aplica negativas de seguridad aprendidas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Asistencia a la programación en local: la cuantización con imatrix calibrada para código permite ejecutar un modelo de 26B en hardware de gama alta de consumo, generando y revisando código sin depender de API externa.
- Análisis de repositorios completos: con una ventana declarada de hasta 1M tokens, el modelo puede ingerir árboles de código extensos y responder preguntas sobre dependencias o arquitectura sin trocear el contexto.
- Procesamiento de documentación técnica con imágenes: al ser multimodal, admite diagramas de arquitectura, capturas de pantalla y tablas escaneadas junto con texto para generar resúmenes o guías.
- Razonamiento encadenado en investigación: el modo thinking permite obtener trazas de razonamiento intermedias útiles para depurar prompts o estudiar el comportamiento del modelo.
- Despliegue en entornos aislados: el formato GGUF con ik_llama.cpp permite inferencia en máquinas sin GPU de datacenter ni conectividad, relevante para laboratorios con requisitos de confidencialidad.
- Generación de contenido sin restricciones de rechazo: la abliteración hace que el modelo no bloquee solicitudes por política de seguridad, útil en investigación sobre alineación o en dominios creativos adultos, siempre con las advertencias legales correspondientes.
- Prototipado de agentes conversacionales en inglés: el contexto largo y el razonamiento multi-paso permiten mantener estado de conversación prolongado en asistentes técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que la model card no detalla los bits por peso de cada variante. Como referencia, un modelo de 26B en GGUF de 4 bits ronda los 14-16 GB, y en 8 bits los 26-28 GB; el repositorio completo ocupa 92,8 GB, lo que sugiere que incluye múltiples niveles de cuantización.
- GPU recomendadas: no especificadas por el autor. Para variantes de 4-5 bits, una RTX 4090 (24 GB) o RTX 3090 deberían ser suficientes; para variantes de mayor precisión se requeriría A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: probablemente en las cuantizaciones más agresivas (4 bits o inferiores) sobre GPU con 16-24 GB, aunque el dato exacto no está confirmado.
- Opciones de despliegue: ik_llama.cpp es el runtime de referencia; no se declara compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar, y el tag "endpoints_compatible" sugiere algún soporte de endpoint HTTP no detallado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Unbound (esta ficha) | 26B (MoE, 128 expertos) | hasta 1M | Apache 2.0 | GGUF ik_llama.cpp |
| Modelo base nokeepai/Inkling-2-Mini-Unbound | 26B (MoE) | hasta 1M | Apache 2.0 | pesos originales (no detallado) |
| Alternativas de 20-30B densas o MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría con datos verificables en la documentación proporcionada. La comparación más directa es con el checkpoint base del que deriva esta cuantización.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o NSFW sin filtro. No es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado por el autor.
- La ventana de 1M tokens es una declaración de la model card; no se aportan evaluaciones de recuperación en contextos largos (needle-in-a-haystack u otras).
- El número de parámetros activos y el ratio de expertos no se especifican, lo que dificulta estimar el coste real de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría arrastrar obligaciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del checkpoint original.
- El formato GGUF está atado a ik_llama.cpp; la portabilidad a otros runtimes no está confirmada.
- El repositorio de 92,8 GB implica requisitos de almacenamiento considerables y descargas lentas.
- El modelo tiene 1 like y 4.479 descargas en el momento de la consulta: es una publicación reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/Inkling-2-Mini-Unbound-ik_llama.cpp
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio ik_llama.cpp: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
