# jabuticaba-ai/jabuticaba-contratos-1.7b-transformersjs

## Resumen

Jabuticaba Contracts 1.7B (Transformers.js layout) es una compilación especializada del modelo Qwen3-1.7B de Alibaba Qwen, publicada por jabuticaba-ai, orientada a la toma de decisiones tipadas sobre texto contractual y otras tareas de clasificación. El modelo no es un generador de texto al uso: incorpora cabezas de decisión (decision heads) entrenadas para tareas concretas como ContractNLI (inferencia de lenguaje natural sobre contratos), CLINC150 (clasificación de intenciones conversacionales) y SIB-200 (clasificación de temas multilingüe), y expone una arquitectura de doble sistema (system-1 / system-2) en la que una decisión rápida de un solo paso puede complementarse con generación de texto justificativa usando los mismos pesos.

La relevancia de esta ficha radica en su formato de despliegue: es una variante ONNX int4 pensada para ejecutarse en el navegador mediante Transformers.js y WebGPU, con un manifiesto propio y cabezas separadas. Esto permite integrar un clasificador contractual directamente en aplicaciones web sin backend, algo poco habitual en modelos de este tamaño. El repositorio ocupa 1.0 GB y la compilación es byte a byte idéntica en pesos al build de referencia basado en ONNX Runtime GenAI.

El modelo deriva directamente de Qwen3-1.7B (arquitectura transformer densa, aproximadamente 1.700 millones de parámetros) y hereda su tokenizador y su plantilla de chat. La licencia es CC BY-SA 4.0, condicionada por la inclusión de SIB-200 en los datos de entrenamiento. Está etiquetado para inglés y portugués, aunque el modelo base Qwen3 es multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) con cabezas de decisión adicionales |
| Parametros totales | Aproximadamente 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Int4 (ONNX, `onnx/model_q4.onnx`) |
| Idiomas soportados | Ingles, portugues (etiquetados); el modelo base Qwen3 es multilingue |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX int4 (`model_q4.onnx`), cabezas en `heads/`, manifiestos JSON, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3. Sobre esa base, el autor ha añadido cabezas de decisión separadas (archivos en `heads/`) que se aplican sobre los estados ocultos en posiciones de lectura específicas y producen distribuciones de probabilidad sobre opciones tipadas (por ejemplo, Entailment / Contradiction / Not mentioned para ContractNLI). El pipeline de decisión lo implementa la librería `s1s2`, que gestiona el prompt, las posiciones de lectura, la aplicación de la cabeza sobre `hidden_states` y el softmax. La inferencia generativa estándar (system-2) reutiliza los mismos pesos del modelo base.

El entrenamiento combina tres conjuntos de datos de clasificación: ContractNLI (licencia CC BY 4.0), CLINC150 (CC BY 3.0) y SIB-200 (CC BY-SA 4.0), lo que explica la licencia final ShareAlike. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el esquema de doble sistema: una decisión de un solo paso con confianza y margen medibles, complementable con una generación de texto explicativa cuando el margen es bajo, todo con los mismos pesos y sin cambiar de modelo.

## Capacidades

- Clasificación contractual: inferencia de lenguaje natural sobre contratos (ContractNLI) con opciones tipadas Entailment, Contradiction y Not mentioned.
- Clasificación de intenciones conversacionales: CLINC150 para enrutamiento de consultas en asistentes.
- Clasificación de temas multilingüe: SIB-200 en inglés y portugués.
- Decisiones tipadas con métricas de confianza: cada respuesta devuelve `choice`, `confidence` y `margin`, lo que permite umbrales de revisión.
- Generación de texto justificativa (system-2): el método `generate` produce explicaciones en dos frases o más usando los mismos pesos.
- Modo de razonamiento de doble sistema: decisión rápida (system-1) más generación de apoyo (system-2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: inglés y portugués etiquetados; herencia multilingüe de Qwen3 no verificada en esta compilación.
- Capacidades especiales: ejecución en navegador vía WebGPU y CPU (WASM), con paridad de decisiones entre ambos backends.

## Casos de uso

- Revisión automatizada de contratos en el navegador: una aplicación web puede cargar el modelo vía Transformers.js y evaluar si una cláusula concreta se infiere, contradice o no se menciona en el contrato, sin enviar el documento a un servidor. Adecuado por su despliegue int4 y su ejecución en WebGPU.
- Enrutamiento de consultas en asistentes conversacionales: usar CLINC150 para clasificar la intención del usuario en un chat y derivar a la habilidad o agente correspondiente, aprovechando las métricas de confianza para escalar a revisión humana.
- Triaje de documentos legales con umbral de margen: aplicar el patrón del ejemplo de la model card, donde un `margin` inferior a 0.2 dispara una generación explicativa (`generate`) para revisión, combinando clasificación rápida y justificación.
- Clasificación temática multilingüe en portugués e inglés: usar los manifiestos `sib_en.json` y `sib_pt.json` para etiquetar contenido editorial o de soporte en ambos idiomas.
- Asistencia a equipos de compliance: preclasificar cláusulas de confidencialidad, terminación y devolución de información antes de la revisión humana, reduciendo el volumen de lectura manual.
- Demos y prototipos sin infraestructura de GPU: al ejecutarse en CPU del navegador (WASM) a 3,6 s por decisión, permite validar flujos de clasificación contractual en entornos de desarrollo sin backend dedicado.
- Auditoría de decisiones con trazabilidad: registrar `choice`, `confidence` y `margin` por cada evaluación para construir un histórico auditable de clasificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de paridad entre builds: 20 de 20 decisiones iguales entre el build GenAI y este build Transformers.js en CPU de Node (estados ocultos y probabilidades de cabeza con diferencia máxima 0), y 10 de 10 decisiones iguales en WebGPU de Chrome 157 sobre Apple M2 Pro, con diferencia máxima de probabilidad de cabeza de 0.0026.

| Metrica de rendimiento | Valor medido |
|---|---|
| Decisiones por segundo (WebGPU, Chrome 157, Apple M2 Pro) | 0,27 s por decision |
| Memoria de pagina (WebGPU) | 0,6 GB (buffers de GPU no contabilizados) |
| Decisiones por segundo (CPU WASM, mismo equipo) | 3,6 s por decision |
| Memoria de pagina (CPU WASM) | 1,9 GB (pico de pestana 4,2 GB durante la carga) |
| Paridad de decisiones WebGPU vs CPU | 20 de 20 iguales |

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta VRAM; el modelo int4 ocupa 1,0 GB en repositorio y se ejecuta en memoria de página del navegador (0,6 GB en WebGPU, 1,9 GB en CPU WASM).
- GPU recomendadas: no se especifican modelos de GPU dedicada; las mediciones se realizaron en Apple M2 Pro con WebGPU.
- Cabe en GPU de consumo: sí, por su tamaño int4 y su orientación a WebGPU; no se detallan modelos concretos de GPU de consumo en la información disponible.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), librería `s1s2` (`@s1s2/web`), ONNX Runtime (build de referencia GenAI), navegador con WebGPU o CPU WASM; `pipeline("decision")` requiere el PR #1943 de transformers.js (borrador).
- Latencia y throughput: 0,27 s por decisión en WebGPU y 3,6 s por decisión en CPU WASM, medidos en Chrome 157 sobre Apple M2 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| jabuticaba-contratos-1.7b-transformersjs | ~1,7 B | No disponible | ONNX int4 | CC BY-SA 4.0 | Clasificacion contractual y de intenciones con cabezas de decision |
| Qwen/Qwen3-1.7B (base) | ~1,7 B | No disponible | Safetensors, GGUF, etc. | Apache 2.0 (segun modelo base) | Generacion de texto general |
| eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2 | ~1,7 B | No disponible | ONNX | No disponible | Mismo especialista en layout alternativo |

La comparativa con alternativas de la misma categoría (clasificadores contractuales ligeros o modelos de clasificación de intenciones) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cabezas de decisión son archivos separados en `heads/` y solo las aplica `s1s2`; Transformers.js por sí solo no las lee.
- `pipeline("decision")` lee logits de etiquetas de opción, no la cabeza entrenada, y solo coincide con la cabeza en 16 de 20 prompts de comprobación; se recomienda usar `s1s2`.
- El grafo tiene cambios respecto al build GenAI: dimensión de cabeza de caché KV fijada, filas de tokens leídas con operaciones ONNX estándar en lugar de `com.microsoft GatherBlockQuantized` y `lm_head` dividido en 5 partes por vocabulario para caber en memoria wasm32.
- La licencia CC BY-SA 4.0 es ShareAlike por la inclusión de SIB-200; el uso comercial exige cumplir las condiciones de atribución y compartición.
- Idiomas etiquetados limitados a inglés y portugués; el comportamiento en otros idiomas no está verificado en esta compilación.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un modelo de decisión con opciones cerradas, el riesgo principal es una confianza mal calibrada, mitigable con el umbral de `margin`.
- La longitud de contexto no se especifica; no se debe asumir la ventana de Qwen3-1.7B sin verificarla.
- El modelo tiene 14 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación comunitaria.
- El soporte de tool calling, agentes y razonamiento multi-paso no está documentado en esta compilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-1.7b-transformersjs
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Build de referencia (ONNX Runtime GenAI): https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-1.7b
- Publicación alternativa del mismo especialista: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Repositorio de la librería s1s2: https://github.com/eduardoworrel/s1s2
- Código de decisión en s1s2: https://github.com/eduardoworrel/s1s2/blob/1ecbd80d380a78d43056fa10e0c95745261194a5/src/decide.ts#L85-L139
- PR de transformers.js para `pipeline("decision")`: https://github.com/huggingface/transformers.js/pull/1943
- Paper referenciado (arXiv:2611.15302): https://arxiv.org/abs/2611.15302
