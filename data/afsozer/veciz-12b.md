# afsozer/Veciz-12B

## Resumen

Veciz-12B es un modelo de lenguaje de 11.959.730.224 parámetros (11,96 mil millones) desarrollado por el usuario afsozer a partir de un ajuste fino del modelo base `google/gemma-4-12B-it`. No es un asistente conversacional de propósito general, sino una herramienta especializada en reescritura y edición de texto en turco: transforma borradores artificiales, excesivamente formales o repletos de listas con negritas en párrafos fluidos y naturales, preservando cifras, fechas, importes, nombres propios y la orientación semántica del original.

El modelo aborda un problema concreto de la producción de contenido en turco: la proliferación de textos generados por IA con estilo ampuloso, viñetas redundantes y puntuación recargada. Veciz-12B reescribe esos textos en un registro moderno y llano, y evita modificar los que ya son claros. Está entrenado mediante LoRA y DPO sobre el modelo base, según se desprende de las etiquetas de la model card.

La relevancia actual del modelo es acotada pero específica: cubre una tarea de edición lingüística muy demandada en flujos editoriales, comunicación corporativa y redacción jurídica en turco. Su licencia Apache 2.0 y la disponibilidad de variantes GGUF y MLX 8-bit facilitan el despliegue local. El contexto y los detalles de entrenamiento no están publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-12B-it`, familia Gemma 4); detalles internos no disponibles |
| Parámetros totales | 11.959.730.224 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (repositorio `afsozer/Veciz-12B-GGUF`, orientado a Ollama, llama.cpp y LM Studio); MLX 8-bit (`afsozer/Veciz-12B-MLX-8bit`); pesos safetensors en precisión original |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal, 24,0 GB); GGUF y MLX 8-bit en repositorios derivados |

## Arquitectura y entrenamiento

Veciz-12B se construye sobre `google/gemma-4-12B-it`, un modelo transformer de la familia Gemma 4 con 11,96 mil millones de parámetros. El ajuste se realizó mediante LoRA seguido de DPO (Direct Preference Optimization), según las etiquetas declaradas por el autor, lo que sugiere un proceso en dos fases: adaptación supervisada al dominio de reescritura y alineamiento posterior con preferencias sobre pares de textos (borrador artificial frente a reescritura natural).

La model card no publica el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros del ajuste. La innovación técnica declarada no reside en la arquitectura, sino en el comportamiento aprendido: preservación estricta de entidades concretas (números, fechas, importes, abreviaturas, negaciones), uso de puntuación turca moderna sin guiones largos ni circunflejos, y una regla de no intervención sobre textos que ya son claros. El pipeline declarado es `image-text-to-text` en las etiquetas de Hugging Face, lo que sugiere herencia de capacidades multimodales del modelo base, aunque la model card no documenta uso de visión.

## Capacidades

- Reescritura de texto en turco: convierte borradores con viñetas en negrita, repeticiones o registro excesivamente formal en párrafos fluidos.
- Simplificación estilística: reduce ampulosidad, elimina estructuras de lista artificiales y unifica la puntuación.
- Preservación de hechos: mantiene cifras, fechas, importes, nombres propios, artículos de ley y la polaridad (negaciones) del original.
- Edición conservadora: no reescribe textos que ya son naturales y llanos.
- Adaptación de registro: transforma correos corporativos, anuncios internos, textos jurídicos y notas de prensa a un tono directo.
- Generación de texto conversacional (pipeline `text-generation`), aunque el autor advierte que no está diseñado como asistente general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a una tarea única de reescritura.
- Capacidades multilingües: limitadas al turco según la model card.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no documentado en la model card.

## Casos de uso

- Edición editorial de artículos en turco: el modelo recibe un borrador con listas y negritas y devuelve prosa continua, lo que reduce el trabajo de corrección manual en medios digitales y blogs.
- Comunicación corporativa interna: reescribe anuncios de equipo, avisos de mantenimiento y correos de dirección en un tono directo, conservando fechas, ventanas de servicio y cifras de presupuesto, como muestran los ejemplos de la model card.
- Redacción jurídica: simplifica párrafos de demandas y escritos manteniendo referencias a artículos de ley, fechas de contrato y nombres de las partes, útil para despachos que preparan versiones legibles de documentos.
- Atención al cliente por escrito: normaliza respuestas plantilla excesivamente rígidas antes de enviarlas, manteniendo importes y plazos de resolución.
- Preparación de contenidos para publicación web: convierte notas internas con viñetas en párrafos publicables, lo que encaja en un pipeline de CMS previo a revisión humana.
- Localización de plantillas turcas: adapta textos generados por otros modelos al estilo editorial de una organización, como paso de post-procesado en una cadena generativa.
- Documentación técnica: transforma notas de versión y avisos de despliegue en párrafos claros con las ventanas de mantenimiento y restricciones intactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,96 mil millones de parámetros, en FP16 se requieren aproximadamente 24 GB de VRAM; en cuantización de 8 bits, unos 12-13 GB; en 4 bits, unos 7-8 GB (estimaciones estándar para este tamaño, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o 8 bits con holgura; RTX 3090 y RTX 4080 para 8 bits.
- GPU de consumo: sí cabe en GPUs de consumo con cuantización; la variante MLX 8-bit está pensada para Apple Silicon.
- Opciones de despliegue: transformers (repo principal), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF, y MLX para Apple Silicon. vLLM y TGI no están documentados explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veciz-12B | 11,96 mil millones | No disponible | Turco | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX 8-bit) |
| google/gemma-4-12B-it (base) | 12 mil millones (aprox.) | No disponible | Multilingüe | Términos de Gemma | Hugging Face |
| Alternativas especializadas en reescritura en turco | No disponible | No disponible | Turco | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables directos en la información proporcionada; la comparación con el modelo base es estructural (mismo tamaño y arquitectura), no de rendimiento.

## Limitaciones y advertencias

- Especialización estrecha: no es un asistente general; su uso fuera de la reescritura y edición de texto en turco puede producir resultados deficientes.
- Idioma único: solo turco; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación: aunque el autor declara preservación de hechos, todo modelo generativo puede introducir o alterar datos; en contextos con cifras, fechas o referencias legales se requiere revisión humana.
- Sesgos: no documentados; al derivar de Gemma 4, puede heredar sesgos del corpus del modelo base.
- Longitud de contexto: no publicada, lo que impide planificar su uso con documentos largos sin pruebas previas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-12B-it`, cuyos términos pueden imponer restricciones adicionales.
- Madurez: el repositorio registra 0 descargas y 1 like en el momento de la consulta, con creación y actualización en diciembre de 2026; no hay evidencia de validación externa ni de evaluación independiente.
- Producción: sin benchmarks ni métricas de latencia publicadas, se recomienda una evaluación propia sobre el corpus objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsozer/Veciz-12B
- Variante GGUF: https://huggingface.co/afsozer/Veciz-12B-GGUF
- Variante MLX 8-bit: https://huggingface.co/afsozer/Veciz-12B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
