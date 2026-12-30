# ambitionmagician/drbrentallenjensen-soap-and-candles

## Resumen

`drbrentallenjensen-soap-and-candles` es un ajuste fino (LoRA, r8) del modelo base HuggingFaceTB/SmolLM2-1.7B, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. El modelo está especializado en un dominio muy concreto: la fabricación histórica y práctica de jabones y velas (lejía y grasas, saponificación, recuperación de glicerina, perfumado y coloreado de jabones, moldes, mechas, inmersión y sebo), a partir de textos de dominio público.

El autor lo presenta como el primer modelo de lenguaje publicado sobre esta materia. No es un modelo generalista: es un experimento de especialización vertical sobre un backbone pequeño y de uso extendido, lo que permite ejecutarlo en hardware muy modesto. El paquete de entrenamiento consta de 744 pares pregunta-respuesta de entrenamiento y 132 de validación, con auditoría de fuga contra un examen sellado de 50 preguntas.

Su relevancia es doble: muestra una metodología de fine-tuning extremadamente ajustada en recursos (LoRA r8 sobre proyecciones q/v) y documenta un protocolo de evaluación propio (token-set F1) con comparación frente al modelo base y frente a checkpoints intermedios. El repo ocupa 1,1 GB y distribuye una única cuantización Q4_K_M en formato GGUF de 1.055.608.896 bytes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B), ajuste fino LoRA (r8, proyecciones q/v) fusionado |
| Parámetros totales | 1.711.376.384 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base SmolLM2-1.7B) |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (pesos); textos fuente en dominio público; compilación, paquete de entrenamiento y entrenamiento © Dr. Brent Allen Jensen / Radical Blueprinting Research |
| Formato de pesos | GGUF (`soap-and-candles-Q4_K_M.gguf`) |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Pipeline | text-generation |
| Librería | gguf |
| Tamaño del repo | 1,1 GB |
| SHA-256 del GGUF | `3d40ae7ece6a3b86bd0adb597ac0ea81bfcecaad4f0394ab0c9e102966cc955d` |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1.711.376.384 parámetros. Sobre él se aplicó un ajuste fino LoRA con rango r8 limitado a las proyecciones q y v de la atención, que posteriormente se fusionó en los pesos base antes de convertirse a GGUF con el pipeline de publicación del autor. La cuantización final es Q4_K_M.

Los datos de entrenamiento proceden de tres obras en dominio público: *Modern Soaps, Candles and Glycerin* de Lamborn (la fabricación práctica), *Chemistry Applied to the Manufacture of Soap and Candles* de Morfit (la base química) y *Soap Making Manual* de Thomssen (manual de trabajo, fórmulas y práctica de fábrica). Se extrajeron 744 pares pregunta-respuesta de entrenamiento y 132 de validación mediante el pipeline QA Miner del autor, con una auditoría de fuga contra un examen sellado de 50 preguntas que confirmó solapamiento cero. El formato de entrenamiento es de instrucción/respuesta plano, sin formato de chat: el autor indica que se debe invocar como `Instruction: <pregunta>` seguido de `Response:`.

La evaluación se realizó con el protocolo propio del autor: 50 preguntas retenidas, métrica token-set F1, puntuando primero el modelo base y después cada checkpoint candidato. El modelo base obtiene 0,2494; el checkpoint final (ckpt-250) obtiene 0,3530. El umbral fijado por el autor era base + 0,05 (0,2994), superado en todos los casos.

## Capacidades

- Generación de texto en inglés dentro del dominio de jabones y velas: fórmulas, proporciones, procesos de saponificación y práctica de taller.
- Respuesta a preguntas técnicas en formato instrucción/respuesta cerrado.
- Recuperación de conocimiento químico y de oficio procedente de textos históricos (lejía, grasas, glicerina, perfumado, coloreado, moldes, mechas, inmersión, sebo).
- Ajuste a formato de instrucción con la plantilla `Instruction: ... / Response: ...`.
- Compatible con endpoints (tag `endpoints_compatible` del Hub).
- Capacidades multilingües: solo inglés.
- Sin soporte confirmado de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido (no se menciona en la model card).

## Casos de uso

- Asistente de consulta para artesanos de jabón: el modelo responde sobre proporciones de lejía y grasas y sobre saponificación a partir de manuales de época, útiles cuando se necesita una referencia técnica breve sin buscar en textos extensos.
- Generación de fichas de fórmula: dada una petición concreta (tipo de grasa, método, cantidad), el modelo devuelve la estructura de la fórmula en el mismo formato instrucción/respuesta con el que fue entrenado.
- Recuperación de conocimiento histórico de oficio: consultas sobre prácticas descritas por Lamborn, Morfit o Thomssen, con vocabulario y terminología de la época.
- Herramienta de documentación para museos o archivos de oficios: ayuda a resumir o explicar procedimientos recogidos en textos en dominio público.
- Prototipado de asistentes de nicho en local: con 1,7 B de parámetros y cuantización Q4_K_M, se puede ejecutar en un portátil con Ollama o llama.cpp para demos sin GPU dedicada.
- Evaluación académica de la especialización vertical: sirve como caso de estudio reproducible de LoRA r8 sobre un backbone pequeño con protocolo de benchmark propio (token-set F1, train/validation/examen separados).
- Base para un RAG de dominio: usarlo como modelo de respuesta sobre documentos recuperados de manuales de jabonería y cerería, aunque con las precauciones de fidelidad propias de un modelo de 1,7 B.

## Benchmarks y rendimiento

El único benchmark publicado en la model card es el examen sellado del autor (50 preguntas retenidas, métrica token-set F1):

| Modelo | Puntuación |
|---|---|
| SmolLM2-1.7B (base) | 0,2494 |
| ckpt-200 | 0,3481 |
| ckpt-225 | 0,3424 |
| ckpt-250 (este modelo) | 0,3530 |
| ckpt-275 | 0,3496 |
| ckpt-300 | 0,3511 |

Mejora de este checkpoint sobre el base: +0,1036 en token-set F1. Umbral establecido por el autor: base + 0,05 (0,2994), superado. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M (1,055 GB de pesos): entre 1,5 y 2,5 GB, según la implementación y la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, A100 u H100 son sobradamente suficientes. No requiere GPU de centro de datos.
- Cabe en consumer GPU: sí, en todas las GPU actuales de 4 GB o más (incluso iGPU y algunas GPU integradas en Apple Silicon).
- Opciones de despliegue: Ollama (el autor publica `ambitionmagician/drbrentallenjensen-soap-and-candles`), llama.cpp, cualquier runtime compatible con GGUF; el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput estimados: no disponibles en la model card. Por el tamaño (1,7 B en Q4_K_M) se espera una inferencia fluida en CPU y muy rápida en GPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-soap-and-candles | 1,71 B (LoRA r8 sobre SmolLM2-1.7B) | no disponible | token-set F1 0,3530 (examen propio del autor) | Apache 2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM2-1.7B | 1,71 B | no disponible en la ficha | token-set F1 0,2494 (misma evaluación) | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | no disponible | no evaluado en este dominio | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360 M | no disponible | no evaluado en este dominio | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | no disponible | no evaluado en este dominio | Apache 2.0 | Hugging Face |

No se han identificado modelos comparables especializados en jabonería y cerería: el autor afirma que, según su verificación, este es el primer modelo de lenguaje publicado sobre el tema. La comparativa de rendimiento solo es válida contra SmolLM2-1.7B, ya que el examen sellado está construido y evaluado con el protocolo del autor.

## Limitaciones y advertencias

- Riesgo de alucinación relevante: es un modelo de 1,7 B ajustado con 744 pares de entrenamiento; puede generar proporciones, fórmulas o nombres de sustancias plausibles pero incorrectas. Las respuestas sobre saponificación (con implicaciones de seguridad en el manejo de lejía) deben verificarse siempre con fuentes primarias.
- Sin soporte de chat: espera el formato `Instruction: ... / Response: ...`. El uso como modelo conversacional fuera de esa plantilla puede degradar la calidad de forma notable.
- Solo inglés: no hay soporte declarado de otros idiomas, y la terminología histórica de los textos fuente puede resultar arcaica.
- Contexto: la model card no lo especifica; se hereda del base SmolLM2-1.7B, pero este dato no está documentado en la ficha.
- Sesgos: no se documentan evaluaciones de sesgo; los textos fuente son manuales industriales del siglo XIX y principios del XX, con la visión de su época.
- Licencia: los pesos son Apache 2.0 (siguiendo el base) y las obras fuente son de dominio público, pero la compilación, el paquete de entrenamiento y el entrenamiento están declarados como propiedad intelectual del autor. El uso comercial del modelo en sí no presenta restricción bajo Apache 2.0; cualquier uso de los materiales de entrenamiento (no publicados) sí requeriría consulta.
- Uso murado: el autor comercializa kits "Pro" con la biblioteca completa, embeddings y ejemplos en su tienda (Gumroad); la versión abierta no incluye esos recursos.
- Para producción no es un modelo generalista: todo lo que quede fuera de jabones y velas cae en el conocimiento del base SmolLM2-1.7B, sin garantía de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-soap-and-candles
- Ollama: `ambitionmagician/drbrentallenjensen-soap-and-candles`
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Fuentes citadas (dominio público): Lamborn, *Modern Soaps, Candles and Glycerin*; Morfit, *Chemistry Applied to the Manufacture of Soap and Candles*; Thomssen, *Soap Making Manual* (sin enlaces proporcionados en la model card).
