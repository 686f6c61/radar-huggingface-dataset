# dfwasfmdpwkjglnpwngwg/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo de lenguaje especializado publicado en Hugging Face por el usuario dfwasfmdpwkjglnpwngwg, derivado mediante ajuste fino del modelo base ibm-granite/granite-4.0-h-micro de IBM. Su tarea concreta es la compactación de sesiones de agentes de programación: recibe una sesión completa de hasta 120.000 tokens y produce un resumen estructurado en nueve encabezados que condensa el estado de la sesión. No es un modelo de propósito general, sino una pieza de infraestructura para pipelines de agentes que necesitan gestionar contexto largo de forma económica.

El modelo conserva la arquitectura híbrida GraniteMoeHybrid del base, con 3.191.396.096 parámetros totales (aproximadamente 3,2 mil millones) y pesos en formato safetensors con un tamaño de repositorio de 6,4 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia radica en el nicho: la compactación de sesiones de agentes es un problema operativo real en sistemas multi-turno con ventanas de contexto grandes, donde el coste de reenviar el historial completo es prohibitivo. Este modelo ofrece una solución dedicada y de tamaño contenido (3B), desplegable en hardware modesto, aunque con un nivel de validación pública aún muy limitado (cero descargas y cero likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (hereda de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 (~3,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (entrada de sesión; según model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 según recipe) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en el commit d5f01a3ea75f, un transformer híbrido de la familia Granite 4.0 de IBM que combina capas de atención con capas de estado recurrente (la etiqueta granitemoehybrid indica una arquitectura híbrida con componentes tipo MoE). Sobre esta base se aplicó un único entrenamiento LoRA; los checkpoints guardados tras 3.500, 4.000 y 4.500 muestras se fusionaron cada uno con el modelo base y los tres conjuntos de pesos resultantes se promediaron con pesos iguales en bf16, según training/recipe.json.

Los datos de entrenamiento provienen de tres fuentes: peticiones del dataset público de la arena microtensor-io/ctx-compress-3b-120k (split de entrenamiento), peticiones generadas por el propio generador de sesiones del autor, y peticiones extraídas de sesiones del pool de sistemas liberadas por la arena tras la primera ronda. Cada petición se emparejó con un resumen objetivo escrito por scripts propios del autor, descritos en training/data/data_card.md. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. El modelo está diseñado específicamente para la arena ctx_compress-3b-120k-dec, cuyo objetivo es la compactación de sesiones de agentes de programación en un resumen de nueve encabezados.

## Capacidades

- Compactación de sesiones de agentes: lee una sesión de hasta 120.000 tokens y genera un resumen estructurado en nueve encabezados.
- Procesamiento de contexto largo: ventana de entrada de 120.000 tokens, adecuada para historiales extensos de agentes de programación.
- Generación de resúmenes estructurados: salida con formato de encabezados fijos, pensada para ser consumida por otros componentes del pipeline.
- Herencia de capacidades del base Granite 4.0 h-micro: generación de texto, razonamiento y código (no validadas de forma independiente en este fine-tune).
- Tool calling y function calling: no disponible de forma explícita en la model card; se heredaría del base, sin verificación.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo recibe el historial completo de una sesión de codificación (hasta 120.000 tokens) y emite un resumen en nueve encabezados que otro agente puede usar como estado comprimido, reduciendo el coste de reenviar el historial íntegro en cada turno.
- Gestión de memoria en pipelines multi-agente: integrar el modelo como paso de compactación entre rondas de un agente orquestador, de modo que las sesiones largas se resuman antes de pasar el relevo a otro agente o a una nueva ventana de contexto.
- Reducción de costes de inferencia en producción: al sustituir historiales de decenas de miles de tokens por resúmenes compactos, se disminuye el consumo de tokens de entrada en los modelos principales del pipeline.
- Archivado y trazabilidad de sesiones: generar resúmenes normalizados de sesiones de desarrollo para almacenarlos en sistemas de auditoría o documentación interna, con estructura consistente gracias a los nueve encabezados fijos.
- Evaluación en la arena ctx_compress-3b-120k-dec: el modelo está construido específicamente para esta competición, por lo que sirve como referencia o línea base para participantes que quieran comparar sus compactadores.
- Investigación sobre compactación de contexto: al ser un fine-tune pequeño (3,2B) con receta de entrenamiento documentada en training/, es útil para estudiar técnicas de LoRA, merging de checkpoints y promediado de pesos en tareas de resumen estructurado.
- Despliegue en hardware modesto: con 3,2B parámetros y pesos bf16 (6,4 GB de repositorio), puede ejecutarse en una única GPU de consumo para tareas de compactación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a training/runs/L1/ para el resultado en el conjunto de validación (held out), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 120.000 tokens la KV cache puede ser considerable y exigir decenas de GB adicionales según la implementación.
- Cuantización: no se documentan versiones GGUF ni cuantizaciones publicadas; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: para contexto completo de 120.000 tokens, GPU de datacenter con 40-80 GB (A100, H100) o configuraciones multi-GPU; para contextos más cortos, una RTX 4090 (24 GB) podría bastar en bf16.
- GPU de consumo: el modelo cabe en GPUs de consumo para contextos moderados; el contexto máximo de 120.000 tokens probablemente no quepa en 24 GB sin cuantización agresiva o atención eficiente.
- Opciones de despliegue: AutoModelForCausalLM de Transformers (indicado en la model card); vLLM, TGI o llama.cpp no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | ~3,2B | 120.000 tokens (entrada) | Compactación de sesiones de agentes | Apache 2.0 | Hugging Face, 0 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (micro) | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face, ampliamente usado |
| Alternativas dedicadas a compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en compactación de sesiones de agentes con los que comparar directamente. El base Granite 4.0 h-micro es el referente inmediato, pero no está especializado en esta tarea.

## Limitaciones y advertencias

- Modelo de nicho: solo está entrenado para la tarea de compactación de sesiones en la arena ctx_compress-3b-120k-dec; su uso fuera de ese dominio no está validado.
- Validación pública nula: cero descargas y cero likes en el momento de la ficha; no hay evidencia independiente de calidad.
- Datos de entrenamiento sintéticos en parte: los resúmenes objetivo fueron escritos por scripts propios del autor, lo que puede introducir sesgos de estilo y cobertura.
- Idiomas no documentados: no se especifica qué idiomas soporta; no se recomienda asumir multilingüismo.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en los resúmenes; la estructura de nueve encabezados no garantiza fidelidad al historial.
- Contexto largo: aunque se declara una entrada de 120.000 tokens, no se documenta el rendimiento real en esa longitud ni la estrategia de atención empleada.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Granite 4.0 h-micro; conviene revisar la licencia del base.
- Sin benchmarks publicados: no hay cifras de MMLU, HumanEval u otras que permitan evaluar su calidad frente a alternativas.
- Formato: solo safetensors; no hay GGUF ni cuantizaciones listas para usar, lo que añade trabajo de conversión para despliegues en CPU o GPUs pequeñas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfwasfmdpwkjglnpwngwg/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Receta de entrenamiento: training/recipe.json (dentro del repositorio del modelo)
- Data card: training/data/data_card.md (dentro del repositorio del modelo)
- Resultados held out: training/runs/L1/ (dentro del repositorio del modelo)
