# Cyronius/memdraft

## Resumen

MemDraft es un método de decodificación especulativa para llama.cpp que no requiere un modelo borrador independiente. En lugar de ejecutar una red neuronal auxiliar para proponer tokens candidatos, utiliza una tabla de búsqueda (`.mdt`) que almacena, para cada contexto de 1 a 6 tokens, el token que el modelo objetivo escribió con más frecuencia a continuación, junto con la tasa de acierto observada en texto de validación. El modelo objetivo verifica cada propuesta como en cualquier decodificación especulativa, de modo que el texto generado es siempre el del modelo grande.

Lo desarrolla Cyronius y se publica bajo licencia Apache 2.0. El repositorio incluye un drafter preconstruido para Qwen3.5-9B orientado a código, con una tabla de 256 MiB y un reranker de 124 MiB. La innovación clave es el coste: un paso de borrador cuesta unos 60 µs con reranker y 3 µs sin él, lo que permite que incluso aciertos parciales se traduzcan en aceleración neta.

El interés actual reside en que elimina la necesidad de alojar un segundo modelo en memoria, algo crítico en despliegues con VRAM ajustada o en hardware integrado. Las mediciones publicadas sobre un mini PC con AMD Strix Halo muestran aceleraciones de hasta 3,04× en HumanEval con Qwen3.5-4B, manteniendo la distribución de salida del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plugin de decodificación especulativa basada en tabla de búsqueda (lookup) más reranker MLP opcional; no es un modelo transformer autónomo |
| Parametros totales | No aplica (tabla de 256 MiB y reranker de 124 MiB para el drafter de Qwen3.5-9B) |
| Parametros activos | No aplica |
| Longitud de contexto | Depende del modelo objetivo; la tabla indexa contextos de 1 a 6 tokens |
| Tipos de cuantizacion | No aplica al drafter; los modelos objetivo medidos usan Q4_K_M |
| Idiomas soportados | No disponible (el drafter publicado está orientado a código y texto de chat/matemáticas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mdt` (tabla de búsqueda) y `.mdr` (reranker); plugin `libmemdraft.so` para llama.cpp |

## Arquitectura y entrenamiento

MemDraft no es un modelo generativo, sino un mecanismo de borrador que se integra en llama.cpp mediante el flag `--spec-type plugin`. En cada paso propone tokens desde dos fuentes: una tabla estática cargada al arrancar, que para cada uno de los últimos 1 a 6 tokens almacena el siguiente token más probable y su tasa de acierto en texto reservado, y una tabla dinámica construida durante la propia petición sobre el prompt y los tokens ya generados. Un reranker opcional, un MLP pequeño que opera sobre las propuestas y proyecciones de 64 dimensiones de los embeddings de tokens del modelo objetivo, selecciona entre candidatos. El sistema siempre redacta un número fijo de tokens (`pad=1`), lo que evita reconstruir el grafo de cómputo de llama.cpp.

El drafter publicado para Qwen3.5-9B se construyó offline a partir de unos 40M de tokens generados, con 77,5M de tokens contados en la tabla y 14,8M de entradas conservadas (contextos vistos al menos 3 veces). La composición incluye respuestas del propio Qwen3.5-9B a unas 74.000 prompts de Magicoder-OSS-Instruct-75K con temperatura 0 y thinking desactivado, las soluciones gpt-3.5 de ese mismo dataset (excluyendo los prompts reservados) y texto de chat y matemáticas generado por el 9B a partir de GSM8K, MATH, OpenThoughts y UltraChat. El reranker se ajustó sobre posiciones de código del 9B. La tabla es compatible con cualquier modelo que comparta el tokenizador de la familia Qwen3.5/3.6/3.8 (248.070 tokens), verificado mediante un hash de vocabulario que el plugin comprueba y rechaza si no coincide.

## Capacidades

- Aceleración de decodificación sin modelo borrador adicional: propone tokens mediante búsqueda en tabla y deja la verificación al modelo objetivo.
- Compatibilidad con el drafter `ngram-simple` de llama.cpp, que captura copias largas del prompt (hasta 48 tokens tras una coincidencia de 12); MemDraft actúa cuando `ngram-simple` no encuentra coincidencia.
- Integración opcional con la cabeza de predicción multi-token (MTP) de Qwen3.5 para el primer token, continuando MemDraft desde ahí.
- Funcionamiento con modelos cuantizados Q4_K_M sobre backend Vulkan de llama.cpp.
- Reutilización de un único drafter en varios tamaños de la misma familia (medido en 0.8B, 2B, 4B y 9B).
- Construcción de drafters personalizados para otros modelos mediante scripts offline (no se construyen durante el servicio).
- Salida idéntica en distribución a la del modelo objetivo, ya que este verifica cada token propuesto.

## Casos de uso

- Servicio de generación de código en producción: el drafter de código para Qwen3.5-9B acelera entre 1,84× y 2,96× en prompts de programación y HumanEval, reduciendo el coste por token en endpoints de autocompletado o generación de funciones.
- Despliegue en hardware integrado o de gama baja: al no requerir un segundo modelo en memoria, encaja en mini PCs con GPU integrada como el Ryzen AI Max+ 395, donde alojar un borrador neuronal independiente competiría por los 128 GB de memoria compartida.
- Inferencia en el borde con llama.cpp: el plugin se carga con `--spec-type plugin` y funciona sobre Vulkan, lo que permite acelerar modelos Q4_K_M en equipos sin GPU dedicada de datacenter.
- Reducción de latencia en asistentes de código interactivos: la decodificación especulativa con 3 tokens de borrador disminuye el tiempo hasta el primer bloque completo en tareas de generación de funciones, donde las respuestas copian con frecuencia fragmentos del prompt.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir el equilibrio entre coste de borrador y tasa de aceptación en distintos tamaños de modelo.
- Sustitución de drafters neuronales en pipelines existentes de llama.cpp: equipos que ya usan decodificación especulativa con un modelo borrador pueden cambiar a MemDraft para liberar VRAM y simplificar el despliegue, manteniendo el modelo objetivo sin cambios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un mini PC AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, 128 GB compartidos), modelos Q4_K_M, backend Vulkan, decodificación greedy, 12 prompts de código OSS-Instruct reservados y problemas 0-11 de HumanEval:

| Modelo | Decodificación simple | Prompts de código | HumanEval |
|---|---:|---:|---:|
| Qwen3.5-0.8B | 244 tok/s | 451 tok/s (1,85×) | 626 tok/s (2,54×) |
| Qwen3.5-2B | 136 tok/s | 248 tok/s (1,83×) | 352 tok/s (2,58×) |
| Qwen3.5-4B | 65 tok/s | 110 tok/s (1,69×) | 199 tok/s (3,04×) |
| Qwen3.5-9B | 38 tok/s | 70 tok/s (1,84×) | 113 tok/s (2,96×) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval pass@1, GSM8K) en la información disponible; las cifras anteriores miden velocidad de decodificación, no precisión.

## Requisitos de hardware

- VRAM adicional para el drafter: 256 MiB (tabla) más 124 MiB (reranker) en el caso de Qwen3.5-9B, frente a los varios GB que ocuparía un modelo borrador neuronal.
- GPU recomendadas: cualquier GPU compatible con el backend Vulkan de llama.cpp; las mediciones se hicieron en una Radeon 8060S integrada.
- Cabe en GPU de consumo: sí, el drafter añade menos de 400 MiB; el límite lo marca el modelo objetivo (Qwen3.5-9B en Q4_K_M requiere aproximadamente 5-6 GB).
- Opciones de despliegue: llama.cpp con el parche del repositorio de GitHub y el plugin `libmemdraft.so` cargado mediante `--spec-type plugin`; compatible con el drafter `ngram-simple` y con la cabeza MTP de Qwen3.5.
- Latencia del paso de borrador: unos 60 µs con reranker y 3 µs sin él.
- Throughput medido: de 38 a 244 tok/s en decodificación simple según tamaño, y de 70 a 626 tok/s con MemDraft según tamaño y conjunto de prompts.

## Comparativa con modelos similares

| Alternativa | Tipo | Coste de borrador | Modelos compatibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemDraft | Tabla de búsqueda más reranker MLP | 60 µs con reranker, 3 µs sin él | Familia Qwen3.5/3.6/3.8 (mismo tokenizador) | Apache 2.0 | Hugging Face y GitHub |
| `ngram-simple` (llama.cpp) | Búsqueda de n-gramas en la propia petición | Muy bajo | Cualquier modelo en llama.cpp | MIT (llama.cpp) | Incluido en llama.cpp |
| Modelo borrador neuronal (p. ej. Qwen3.5-0.8B como drafter de 9B) | Transformer pequeño | Milisegundos por paso | Requiere emparejamiento específico | Según el modelo | Hugging Face |
| Cabeza MTP de Qwen3.5 | Capa adicional del propio modelo | Bajo | Solo modelos que la incluyen | Según el modelo | Incluida en el modelo |

No se dispone de datos comparativos de aceleración frente a drafters neuronales en la información proporcionada.

## Limitaciones y advertencias

- Cobertura limitada: solo se ha medido con modelos Qwen3.5 y únicamente en código; los tamaños 27B y 35B-A3B no están medidos.
- En conversación general, una tabla anterior solo alcanzó 1,09× de aceleración, por lo que el beneficio fuera de código es marginal.
- La tabla está atada al tokenizador mediante `vocab_hash`; cualquier modelo con otro vocabulario es rechazado por el plugin.
- Requiere un parche de llama.cpp y compilar el plugin `libmemdraft.so`; no funciona con llama.cpp estándar sin modificaciones.
- La construcción de drafters nuevos es un proceso offline costoso: el drafter publicado consumió unos 40M de tokens generados, con 14 horas en una A40 alquilada.
- El reranker se entrenó contra el 9B; ayuda en los tamaños menores, pero no está optimizado para ellos.
- Las mediciones proceden de un único entorno (una GPU integrada, backend Vulkan, decodificación greedy) y podrían no trasladarse a otras configuraciones.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento y la calidad dependen del modelo objetivo subyacente y de sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/memdraft
- Carpeta del drafter para Qwen3.5-9B: https://huggingface.co/Cyronius/memdraft/tree/main/qwen3.5-9b
- Repositorio GitHub: https://github.com/Cyronius/memdraft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
