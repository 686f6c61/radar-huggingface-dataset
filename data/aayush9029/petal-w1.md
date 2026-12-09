# Aayush9029/petal-w1

## Resumen

petal-w1 es un modelo de lenguaje especializado en la limpieza de dictados, desarrollado por Aayush9029 como componente on-device de Petal, una aplicación gratuita de dictado para macOS. Su función es transformar transcripciones en bruto (con muletillas, repeticiones, arranques falsos y correcciones sobre la marcha) en el mensaje breve y claro que el hablante pretendía escribir, sin responder nunca al contenido del texto.

El modelo es un fine-tune completo de Qwen3.5-2B (1.881.825.088 parámetros reales según safetensors) sobre el que se ha entrenado únicamente la parte lingüística; el codificador visual del modelo base no se utiliza. Se distribuye en formato MLX cuantizado a 8 bits, con una variante de 4 bits publicada en un repositorio separado, y está pensado para ejecutarse con mlx-lm sobre Apple Silicon.

Su relevancia actual radica en la especialización: en lugar de competir en capacidades generales, resuelve un problema muy concreto de post-procesado de ASR con un modelo pequeño que cabe en un portátil y responde en torno a medio segundo por dictado. La versión 1.4 condensa divagaciones a aproximadamente la mitad de su longitud, aplica aut correcciones y conserva el registro, la jerga y el tono del hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5-2B, con capas de atención lineal (gated delta rule) y capas de atención completa; fine-tune completo del modelo de lenguaje |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card recomienda trocear transcripciones de más de ~600 palabras) |
| Tipos de cuantizacion | 8 bits (este repositorio, MLX); 4 bits en Aayush9029/petal-w1-4bit |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only con mezcla de capas de atención lineal y atención completa. El fine-tune es completo sobre el modelo de lenguaje; el codificador de visión del base queda sin usar. Durante el entrenamiento, las capas de atención lineal emplearon una implementación troceada de gated delta rule para acelerar el cómputo.

Los datos consisten en 7.120 pares de entrenamiento y 150 de validación. Aproximadamente 1.100 entradas son dictados reales del autor; el resto son dictados sintéticos generados con Claude Sonnet imitando el estilo de los reales (divagaciones, instrucciones, correos, mensajes, jerga, preguntas repetidas y discurso con mucha densidad de detalles). Las referencias las escribió Claude Opus siguiendo una especificación de 18 reglas, con un ajuste posterior de todas las referencias de 50 palabras o más; Claude Sonnet verificó cada par en busca de puntos omitidos, añadidos, respuestas y fidelidad de voz, y eliminó el 3% que no pasó el control.

El entrenamiento se realizó con MLX en un M4 Pro, durante aproximadamente 1,6 épocas, con batch de 8, learning rate de 1e-5 con decaimiento coseno y pérdida calculada solo sobre la salida limpia. Los pesos publicados son la media de dos checkpoints. No se menciona RLHF ni DPO; el ajuste se apoya en datos supervisados generados y verificados por modelos.

## Capacidades

- Reescritura y limpieza de transcripciones de dictado: elimina muletillas, repeticiones, arranques falsos y pensamiento en voz alta.
- Condensación de divagaciones: reduce textos largos a los puntos relevantes, típicamente a entre un cuarto y la mitad de la longitud original.
- Deduplicación de puntos repetidos: enuncia cada idea una sola vez, conservando hechos, nombres, números, nombres de archivo y dudas.
- Resolución de autocorrecciones, incluidas cadenas de correcciones y palabras mal reconocidas por el ASR cuando el contexto permite inferir la intención.
- Formateo: convierte enumeraciones en viñetas y adapta el texto a estructura de correo electrónico.
- Preservación de voz: mantiene primera persona, tono, jerga y tacos tal como se dijeron.
- Preservación de actos de habla: las preguntas siguen siendo preguntas y las peticiones siguen siendo peticiones; el modelo no responde al texto.
- No soporta tool calling ni function calling según la información disponible.
- No se describe soporte de agentes ni razonamiento multi-paso; de hecho, la model card indica desactivar el modo de razonamiento (thinking) mediante el parámetro correspondiente del chat template.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Dictado en escritorio macOS: integrado en la aplicación Petal, el modelo recibe la transcripción del ASR y devuelve el mensaje final listo para enviar, con una latencia mediana de 527 ms por dictado real en un M4 Pro con la build de 4 bits.
- Redacción de correos por voz: el modelo detecta la intención de correo y aplica formato de email, manteniendo saludos, peticiones y datos concretos; útil para usuarios que dictan respuestas largas y necesitan un resultado presentable sin edición manual.
- Notas de reunión a partir de dictado: al condensar divagaciones a cerca de la mitad de su longitud y eliminar repeticiones, permite convertir un monólogo de varios minutos en un resumen de puntos accionables.
- Creación de listas de tareas: las enumeraciones dictadas se transforman en viñetas, conservando cada elemento y cada plazo mencionado, lo que encaja en flujos de gestión personal o tickets.
- Post-procesado de pipelines ASR: puede insertarse como etapa posterior a un motor de reconocimiento de voz para normalizar la salida antes de almacenarla o enviarla, siempre que el texto esté en inglés y se trocee en segmentos de menos de ~600 palabras.
- Aplicaciones de accesibilidad: usuarios con movilidad reducida que dependen del dictado pueden obtener texto limpio y estructurado sin revisar manualmente muletillas y correcciones.
- Prototipado on-device con MLX: sirve como ejemplo de fine-tune pequeño y especializado ejecutable en Apple Silicon, útil para equipos que quieran replicar el enfoque con sus propios dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. La evaluación la realizó Claude Sonnet comparando cada salida con su entrada; una salida es "sin errores" cuando no omite ningún punto, no cambia el significado y no responde al texto. La longitud es la mediana de palabras de salida dividida entre palabras de entrada para entradas de 80 palabras o más.

| Conjunto de evaluación | v1.4 8-bit | v1.4 4-bit | v1.2 | Etiquetas de referencia |
|---|---|---|---|---|
| Dictados reales (120) | 45% | 47% | 40% | 84% |
| Dictados sintéticos (90) | 58% | 56% | 61% | 89% |
| Puntos repetidos (56) | 77% | 75% | 86% | 98% |
| Errores de significado por dictado real | 0,54 | 0,56 | 0,73 | 0,12 |
| Longitud en divagaciones | 53% | 55% | 80% | 52% |
| Respuestas en lugar de limpieza | 0 | 0 | 0 | 0 |

La build de 4 bits tarda una mediana de 527 ms por dictado real con mlx-lm en un M4 Pro. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 2 GB para la build de 8 bits y en torno a 1 GB para la de 4 bits, considerando 1.881.825.088 parámetros más overhead de ejecución; el repositorio de 8 bits ocupa 4,4 GB en disco.
- GPU recomendadas: Apple Silicon con soporte MLX; el autor reporta mediciones en un M4 Pro. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA por su formato MLX.
- Opciones de despliegue: mlx-lm (librería declarada), con el chat template de Qwen y razonamiento desactivado; decodificación greedy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 527 ms por dictado real con la build de 4 bits en M4 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petal-w1 | 1,88 B | no disponible | Limpieza de dictado en inglés | Apache 2.0 | Hugging Face (MLX 8-bit y 4-bit) |
| Qwen3.5-2B (base) | ~2 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| petal-w1 v1.2 | no disponible (base Qwen3.5-0.8B) | no disponible | Limpieza de dictado, versión anterior | Apache 2.0 | Tag v1.2 en el mismo repositorio |

No se dispone de datos de benchmarks comparativos frente a otros modelos de limpieza de dictado en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no procesa otros idiomas.
- Puede omitir detalles menores al condensar divagaciones largas, sobre todo saludos y frases de contexto.
- Corrige errores de reconocimiento de voz solo cuando la palabra pretendida es inequívoca por el contexto; no conoce nombres propios ni términos de proyecto del usuario.
- El estilo de las salidas sigue las decisiones de otro modelo (Claude Opus), lo que puede introducir un sesgo de estilo ajeno al hablante.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; además, el juez es un modelo (Claude Sonnet), no evaluación humana.
- Para transcripciones de más de ~600 palabras hay que trocear en límites de frase, lo que puede romper la coherencia entre fragmentos.
- No debe usarse como asistente conversacional: está entrenado para no responder al texto, y forzarlo a ello degradaría su comportamiento.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y de los datos sintéticos generados con modelos de terceros.
- Riesgo de alucinación bajo en la tarea prevista, pero existe riesgo de alterar el significado al condensar; la model card reporta 0,54 errores de significado por dictado real en la build de 8 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aayush9029/petal-w1
- Build de 4 bits: https://huggingface.co/Aayush9029/petal-w1-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de la aplicación Petal: https://github.com/Aayush9029/petal
