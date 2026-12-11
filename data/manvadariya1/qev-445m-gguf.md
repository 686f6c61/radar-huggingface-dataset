# manvadariya1/Qev-445M-GGUF

## Resumen

Qev 445M es un modelo de decisión tipada (typed decision model) en inglés desarrollado por manvadariya1, afinado a partir de answerdotai/ModernBERT-large. No es un modelo generativo: recibe un estado (texto o JSON), una pregunta de decisión y las descripciones de los resultados permitidos, y devuelve la opción seleccionada junto con una distribución de probabilidad sobre todas las alternativas. Está pensado para enrutamiento de flujos de trabajo, clasificación de intenciones y puntuación mediante rúbricas ordinales en entornos locales.

El modelo cuenta con 445.697.025 parámetros y una ventana de 4.096 tokens por decisión. Soporta tres tipos de pregunta: elección entre 2 y 160 opciones nombradas, respuesta booleana bajo una regla suministrada y puntuación ordinal de 2 a 10 niveles. Cada petición puede contener hasta 64 preguntas sobre un mismo estado, lo que permite resolver varias decisiones en una sola pasada.

Su relevancia radica en el formato de salida estructurado y calibrado, poco habitual en clasificadores encoder: devuelve probabilidades por opción y una confianza explícita, lo que facilita la integración en pipelines deterministas. El checkpoint se distribuye en GGUF con arquitectura personalizada `qev`, por lo que requiere el runtime propio del autor y no es compatible con llama.cpp ni Ollama estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de decisión Qev: dos capas de decisión de contexto completo, dos capas sobre marcadores de opción y un scorer de opciones compartido |
| Parámetros totales | 445.697.025 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por decisión |
| Tipos de cuantización | BF16 (GGUF BF16 empaquetado); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qev-445M-BF16.gguf`) con tokenizer y ficheros de calibración incluidos; runtime PyTorch propio |

## Arquitectura y entrenamiento

El modelo parte del backbone ModernBERT-large y añade una cabeza de decisión específica que puntúa las opciones suministradas en una única pasada forward por pregunta, con batching gestionado por el runtime. La cabeza combina dos capas de decisión sobre el contexto completo, dos capas sobre los marcadores de opción y un scorer compartido de opciones. La salida es estructurada: identificador ganador, distribución de probabilidad sobre los identificadores aportados y confianza (probabilidad de la opción ganadora). Se aplica una temperatura distinta por tipo de pregunta.

El entrenamiento se desarrolló en tres fases. Primero, destilación de Clef-Flash con replay supervisado sobre un pool de 1.103.762 decisiones, reutilizando 84.478 distribuciones del profesor y aplicando la pérdida del profesor solo cuando su opción principal coincidía con la etiqueta de referencia; el checkpoint seleccionado corresponde al paso 10.500, tras 252.000 decisiones muestreadas (50,01% elegibles para pérdida del profesor), con contexto de 1.024 tokens, batch 24 y BF16 sobre NVIDIA H100. Segundo, continuación supervisada de contexto largo hasta 4.096 tokens con un pool de 10.724 decisiones (4.500 ejemplos generados y 6.224 de ocho familias procedimentales de Tasksource), 480 pasos con AdamW, batch efectivo de ocho, BF16 sobre NVIDIA L40S, learning rates de 1e-5 para el backbone y 3e-5 para la cabeza, semilla 54159, y objetivo de entropía cruzada más penalización ordinal ponderada a 0,2. Tercero, interpolación de pesos (75% continuación, 25% padre) y calibración, con la fracción de interpolación seleccionada sobre validación.

## Capacidades

- Clasificación de intenciones y enrutamiento de flujos de trabajo entre 2 y 160 opciones con descripción libre.
- Respuesta a preguntas booleanas bajo una regla explícita, con probabilidad de "sí" y ganador booleano.
- Puntuación ordinal sobre rúbricas de 2 a 10 niveles, con nivel esperado (base cero), nivel más probable y leyenda.
- Resolución de hasta 64 preguntas sobre un mismo estado en una sola petición.
- Entrada de estado en texto libre o JSON estructurado.
- Salida con distribución de probabilidad completa y confianza por respuesta.
- Razonamiento procedimental sobre políticas de precedencia, búsquedas multi-salto en registros, plazos, juicio sumario y compromisos restringidos (capacidades inducidas por los datos de entrenamiento).
- No soporta generación de texto libre, tool calling, agentes ni multimodalidad.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket y las descripciones de los equipos disponibles, el modelo devuelve el equipo asignado con su probabilidad, lo que permite derivar a revisión humana los casos de baja confianza.
- Clasificación de intenciones en asistentes conversacionales: con hasta 160 opciones nombradas por pregunta, se puede mapear una utterance a una intención concreta dentro de un catálogo amplio en una sola pasada.
- Puntuación de urgencia o calidad: la rúbrica ordinal de 2 a 10 niveles permite puntuar items de forma consistente y devolver el nivel esperado, útil para priorización o control de calidad.
- Verificación de reglas de negocio: el tipo booleano con regla suministrada sirve para comprobar condiciones como "¿el importe supera el límite?" o "¿el pedido cumple la política de devolución?" con una probabilidad asociada.
- Evaluación de respuestas en pipelines de anotación: el modelo puede actuar como juez local de rúbricas sobre pares pregunta-respuesta, con la ventaja de ejecutarse en CPU o GPU de consumo.
- Clasificación multi-etiqueta por lotes: al admitir hasta 64 preguntas por estado, un único forward batch puede resolver todas las decisiones de un registro (cola, prioridad, categoría, sentimiento) sin repetir el contexto.
- Filtrado previo en sistemas RAG o de moderación: decidir si una consulta entra en un flujo permitido antes de invocar un LLM generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Modelo | Benchmark | Métrica | Valor |
|---|---|---|---|
| Qev 445M | JevBench public text (231 casos) | Top-choice accuracy (%) | 67,53 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares. El dato de JevBench procede del model-index de la model card y está marcado como no verificado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 para los pesos (tamaño del repo), más overhead de activaciones y tokenizer; el runtime usa CUDA cuando está disponible y, en su defecto, CPU.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100 y L40S; para inferencia, cualquier GPU con al menos 2 GB de VRAM libre en BF16 es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes, así como en CPU.
- Opciones de despliegue: únicamente el runtime PyTorch propio del autor (`qev.inference.Predictor`), con Python 3.11–3.13. llama.cpp y Ollama estándar no son compatibles con la arquitectura `qev`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qev 445M | 445,7 M | 4.096 | Decisión tipada, intención, rúbrica ordinal | Apache 2.0 | GGUF + runtime propio |
| ModernBERT-large (base) | ~395 M | 8.192 | Clasificación y retrieval de propósito general | Apache 2.0 | safetensors, transformers |
| Clasificadores BERT-base afinados | ~110 M | 512 | Clasificación de intenciones | Apache 2.0 / MIT | safetensors, transformers |

La comparación con ModernBERT-large es directa por herencia del backbone: Qev añade la cabeza de decisión y el formato de salida estructurado, pero reduce el contexto efectivo a 4.096 tokens por decisión y restringe el uso a tareas de clasificación tipada. Frente a clasificadores BERT-base, Qev ofrece mayor contexto y salida probabilística multi-opción, a cambio de un runtime no estándar. No se dispone de datos de rendimiento comparativos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe, por lo que su uso en castellano u otros idiomas no está validado.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso autónomo.
- Riesgo de calibración: la confianza devuelta depende de la calibración aplicada; el único benchmark disponible (67,53% de accuracy top-choice en JevBench) está marcado como no verificado.
- Dependencia de runtime propietario: la arquitectura `qev` no carga en llama.cpp ni Ollama, lo que limita portabilidad y opciones de despliegue en producción.
- Sesgos: no se documentan análisis de sesgo; los datos de entrenamiento incluyen datasets de atención al cliente, QA y preferencias (HelpSteer2, OASST), lo que puede introducir sesgos de dominio y de anotación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados antes de un despliegue comercial.
- Límite de opciones: entre 2 y 160 opciones por pregunta y hasta 64 preguntas por estado; fuera de esos rangos el modelo no está diseñado para operar.
- Orden de niveles ordinales: las rúbricas deben suministrarse de menor a mayor; un orden incorrecto invalida la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manvadariya1/Qev-445M-GGUF
- Modelo base ModernBERT-large (revisión fijada): https://huggingface.co/answerdotai/ModernBERT-large/tree/45bb4654a4d5aaff24dd11d4781fa46d39bf8c13
- Profesor Clef-Flash (revisión fijada): https://huggingface.co/Cloudflare/clef-flash/tree/22b75507981345858dd152fbd9a6f8c0c4068b0a
- Dataset procedimental de entrenamiento (revisión fijada): https://huggingface.co/datasets/tasksource/procedural-typed-decisions/tree/05ca1d0388f57461a634a7caed67145d28e2eca7
- Selector de instalación de PyTorch: https://pytorch.org/get-started/locally/
- Paper de referencia citado (arxiv:2109.01903): https://arxiv.org/abs/2109.01903
