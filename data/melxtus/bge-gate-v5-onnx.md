# Melxtus/bge-gate-v5-onnx

## Resumen

BGE-Gate v5 es una familia de tres modelos encoder de tipo BERT (derivados de `BAAI/bge-small-en-v1.5`) destilados y podados para funcionar como clasificadores de intención de coste casi nulo en CPU. El autor, Melxtus, parte de un teacher de 12 capas y 33M de parámetros, identifica mediante perfilado de influencia por bloques que seis capas intermedias (L1 a L6) aportan menos de 0,008 de desplazamiento coseno cada una, y las elimina quirúrgicamente. Sobre el modelo resultante aplica poda conjunta L2 en la anchura de la FFN (de 1536 a 768), destilación desde el teacher original y exportación a ONNX con cuantización INT8 por canal.

El resultado son tres variantes con 2, 4 y 6 capas y FFN de 768 o 1536, con pesos de entre 13,8 MB y 21,9 MB en INT8. El objetivo declarado es servir como «gate» de intención zero-shot en entornos sin GPU, con latencias de milisegundos o submilisegundo por petición en un solo núcleo de CPU. La relevancia práctica está en el coste: permite preclasificar intenciones antes de invocar un LLM mayor, reduciendo llamadas y latencia en pipelines de agentes y enrutadores.

El modelo se publica bajo licencia Apache 2.0, en formato ONNX INT8, y está orientado exclusivamente a clasificación zero-shot de etiquetas de texto en inglés. No es un modelo generativo: su función es puntuar la afinidad entre un texto y un conjunto de etiquetas candidatas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (derivado de `BAAI/bge-small-en-v1.5`), con poda de capas y de anchura FFN |
| Parametros totales | No disponible con cifra exacta; BGE-Nano-2L declara 2,37M de parámetros entrenables; el resto de variantes no lo especifica |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base bge-small-en-v1.5 soporta 512 tokens, pero la model card no lo confirma para estas variantes) |
| Tipos de cuantizacion | INT8 por canal (ONNX) |
| Idiomas soportados | No disponible; los benchmarks son en inglés (Bitext-27, BANKING77) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

Variantes de la familia:

| Variante | Capas / FFN | Tamano INT8 | p50 1 nucleo | p50 4 nucleos |
|---|---|---|---|---|
| BGE-Nano-2L | 2L / 768 | 13,8 MB | 0,91 ms | 0,86 ms (p95 0,97) |
| BGE-Flash-4L | 4L / 1536 | 18,4 MB | 2,14 ms | 1,80 ms |
| BGE-Slim-6L | 6L / 1536 | 21,9 MB | 3,19 ms | 2,69 ms |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de la familia BERT, obtenido por cirugía estructural sobre el teacher `BGE-Gate-33M v5` (12 capas, basado en `bge-small-en-v1.5`). El perfilado de influencia por bloques mostró que las capas L1 a L6 contribuían con menos de 0,008 de desplazamiento coseno cada una, por lo que se eliminaron. Sobre el modelo podado se aplicó poda conjunta L2 en la anchura de la FFN (1536 a 768 en la variante Nano) y se destiló desde el teacher de 12 capas original para recuperar capacidad.

Los datos de entrenamiento no se detallan en la model card más allá de que la mezcla incluyó el split de entrenamiento de BANKING77, mientras que Bitext-27 se mantuvo estrictamente fuera (zero-shot). No se especifica el número de tokens, la composición completa del dataset ni si hubo RLHF o DPO (no aplica a un encoder de clasificación). La innovación técnica destacable es la combinación de perfilado de influencia por bloques, poda de capas y anchura, destilación y exportación a ONNX INT8 por canal, con verificación de invariancia al orden de las opciones (0,00% de deriva en 50 permutaciones aleatorias, deriva máxima de 3,0e-08).

## Capacidades

- Clasificación de intención zero-shot: puntúa la afinidad entre un texto y un conjunto de etiquetas candidatas sin entrenamiento específico por tarea.
- Clasificación zero-shot multi-etiqueta mediante embeddings de etiquetas de texto («Dynamic») o mediante matriz de pesos logística calibrada («Calibrated Matrix»).
- Enrutamiento y gating: pensado para decidir qué rama o modelo mayor invocar en un pipeline.
- Inferencia en CPU sin GPU, con latencias de 0,86 a 3,19 ms p50 según variante y núcleos.
- Invariancia al orden de las opciones verificada (deriva máxima 3,0e-08 en 50 permutaciones).
- No soporta generación de texto, tool calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles; la evaluación es exclusivamente en inglés.

## Casos de uso

- Enrutador previo a LLM: usar BGE-Nano-2L para clasificar la intención de cada consulta en menos de 1 ms y decidir si se responde con una plantilla, se consulta una base de datos o se invoca un modelo grande, reduciendo coste por petición.
- Clasificación de tickets de soporte: con BGE-Slim-6L se obtiene un 85,0% zero-shot en Bitext-27 (N=100) en 2,69 ms por consulta en 4 núcleos, suficiente para preetiquetar colas de atención al cliente antes de revisión humana.
- Detección de intención en asistentes de voz o chatbots de baja latencia: la variante Nano a 0,86 ms p50 permite clasificar en el mismo hilo de ejecución sin añadir latencia perceptible.
- Filtrado y moderación de contenido por categorías: clasificación zero-shot contra un conjunto de etiquetas de política, ejecutable en el servidor de aplicación sin GPU dedicada.
- Enrutamiento en sistemas RAG: decidir si una consulta requiere recuperación documental, cálculo o respuesta directa, usando la matriz calibrada de BANKING77 (94,0% en N=100) como referencia de precisión en dominios con etiquetas conocidas.
- Despliegue en dispositivos edge o contenedores ligeros: con 13,8 MB en INT8 y sin dependencia de CUDA, cabe en entornos con memoria muy limitada y arranque rápido.
- Preclasificación en pipelines de agentes multi-paso: reducir el número de llamadas a modelos mayores seleccionando la herramienta o subagente adecuado en cada turno.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (INT8 ONNX, CPU):

| Modelo | Bitext-27 0-shot (N=100 / 1k) | BANKING77 Dynamic (N=100 / 3k) | BANKING77 Calibrated (N=100 / 3k) |
|---|---|---|---|
| BGE-Nano-2L | 72,0% / 71,70% | 92,0% / 91,72% | 94,0% / 92,44% |
| BGE-Flash-4L | 80,0% / 79,70% | 92,0% / 92,24% | 92,0% / 92,92% |
| BGE-Slim-6L | 85,0% / 82,40% | 89,0% / 91,69% | 92,0% / 92,63% |
| sarvam-prism (API, 0-shot) | 100,0% / - | 93,0% / - | - |
| clef (API, 0-shot) | 84,0% / - | 94,0% / - | - |
| MiniLM-L6-v2 (FT, fixed) | - | - | - / 92,73% |
| DistilBERT-base (FT, fixed) | - | - | - / 92,99% |

Advertencias del propio autor: Bitext-27 es estrictamente zero-shot (ninguna fila vista en entrenamiento ni destilación); BANKING77 incluyó el split de entrenamiento en la mezcla, por lo que sus cifras no son comparables en igualdad de condiciones con las de sarvam-prism y clef, que se consultaron zero-shot. La columna «Calibrated Matrix» sustituye la matriz de opciones en caché por una matriz de pesos logística ajustada sobre embeddings de entrenamiento de BANKING77, sin coste extra de inferencia (0,00 ms).

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusivamente en CPU.
- Memoria RAM: el modelo más grande ocupa 21,9 MB en INT8, por lo que cabe en cualquier entorno con decenas de MB libres.
- GPU recomendadas: no aplica; el diseño es para CPU. Cualquier GPU puede ejecutar ONNX Runtime, pero no aporta ventaja frente al diseño previsto.
- Cabe en cualquier CPU consumer, incluidos dispositivos de un solo núcleo; el benchmark de 1 núcleo da 0,91 ms (Nano) a 3,19 ms (Slim).
- Opciones de despliegue: ONNX Runtime (CPU), con soporte de ejecución multihilo (los benchmarks comparan 1 y 4 núcleos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: p50 de 0,86 ms (Nano, 4 núcleos), 1,80 ms (Flash) y 2,69 ms (Slim); p95 de 0,97 ms para Nano en 4 núcleos.
- Throughput: no disponible con cifra explícita; a partir de las latencias p50 se puede estimar en el orden de centenares a más de mil peticiones por segundo y núcleo, pero el autor no lo declara.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Bitext-27 0-shot | BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BGE-Nano-2L | 2,37M entr. / 13,8 MB INT8 | No disponible | 72,0% (N=100) | 94,0% calibrado (N=100) | Apache 2.0 | Hugging Face, ONNX |
| BGE-Flash-4L | No disponible / 18,4 MB INT8 | No disponible | 80,0% (N=100) | 92,0% calibrado (N=100) | Apache 2.0 | Hugging Face, ONNX |
| BGE-Slim-6L | No disponible / 21,9 MB INT8 | No disponible | 85,0% (N=100) | 92,0% calibrado (N=100) | Apache 2.0 | Hugging Face, ONNX |
| MiniLM-L6-v2 (FT) | 6L / 24,9 MB | No disponible | - | 92,73% (N=3k) | MIT (modelo base) | Hugging Face |
| DistilBERT-base (FT) | 6L / 73,5 MB | No disponible | - | 92,99% (N=3k) | Apache 2.0 (modelo base) | Hugging Face |
| sarvam-prism (API) | 105B MoE / 106 GB FP8 | No disponible | 100,0% (N=100) | 93,0% (N=100) | No disponible | API |
| clef (API) | Multimodal | No disponible | 84,0% (N=100) | 94,0% (N=100) | No disponible | API |

Las cifras de BANKING77 de BGE-Gate v5 incluyen el split de entrenamiento en la mezcla, mientras que las de sarvam-prism, clef, MiniLM y DistilBERT se obtuvieron en condiciones distintas (zero-shot o fine-tuning fijo); la comparación directa no es homogénea, como advierte el propio autor.

## Limitaciones y advertencias

- Solo clasificación: no genera texto, no soporta tool calling, agentes multi-paso, visión ni audio.
- Idiomas: no se declara soporte multilingüe; toda la evaluación es en inglés y el modelo base es de inglés.
- Longitud de contexto: no confirmada en la model card; el modelo base admite 512 tokens, pero no se verifica para estas variantes podadas.
- Riesgo de sesgo: no se documenta análisis de sesgos; al derivar de bge-small-en-v1.5 hereda los sesgos de su corpus de entrenamiento, no auditados aquí.
- Riesgo de alucinación: no aplica a generación, pero la clasificación zero-shot puede asignar etiquetas con alta confianza a entradas fuera de distribución.
- Contaminación de benchmarks: BANKING77 train está incluido en la mezcla de entrenamiento, por lo que las cifras de esa columna no son comparables en igualdad de condiciones con evaluaciones zero-shot externas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.
- Madurez: repositorio creado y actualizado el mismo día (2026-12-11), sin historial de uso; conviene validar en el dominio propio antes de producción.
- Los benchmarks con N=100 tienen alta varianza; las cifras con N=1k y N=3k son más estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Melxtus/bge-gate-v5-onnx
- Modelo base del teacher: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset Bitext-27: no disponible en la información proporcionada
- Dataset BANKING77: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
