# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime-Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen el 15 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura interna `qwen4exp`, 35B parámetros nominales en la nomenclatura del autor y un total real de 56.376.690.560 parámetros según los metadatos del Hub. La variante concreta que nos ocupa se etiqueta explícitamente como `failed-quality-gate`: es una sonda de investigación intermedia que no superó el control de calidad del propio autor y que no está recomendada para producción.

La relevancia de esta ficha es doble. Por un lado, documenta un punto de ruptura empírico en cuantización de expertos enrutados: bajar los expertos MoE hasta Q3_K sobre la receta densa de Mango produce una divergencia KL de 0,1516 ± 0,0064 frente al modelo original, aproximadamente seis veces por encima del umbral estricto de 0,024 que el autor exige para variantes exactas y alrededor de un 50 % por encima del presupuesto laxo de 0,10. Por otro lado, sirve de referencia para entender por qué las variantes publicadas de aidevgen (Cherry, Mango, Kiwi, Ternberry) se detienen en Q4_K para expertos en lugar de bajar a Q3_K.

El caso es interesante para desarrolladores e investigadores que trabajen con llama.cpp o ik_llama.cpp y quieran evaluar el compromiso entre tamaño en disco, velocidad y fidelidad de cuantización en modelos MoE. El repo ocupa 27,8 GB repartidos en dos ficheros (16,27 GB + 11,52 GB) y requiere llama.cpp b12969 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), identificador `qwen4exp` en GGUF |
| Parametros totales | 56.376.690.560 (metadatos Hub); nomenclatura comercial 35B-A3B |
| Parametros activos | No detallado en la informacion disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | GGUF k-quants: Q4_K en los 413 tensores densos, Q5_K en el grupo hyper-connection, Q3_K en los expertos enrutados; imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other` en Hub) |
| Formato de pesos | GGUF (dos particiones: 16,27 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura y el entrenamiento del base Qwen/Qwen4-35B-A3B; Lime solo aporta la cuantización. Internamente, el GGUF declara arquitectura `qwen4exp` con mezcla de expertos y grupos de tensores hyper-connection, que en esta receta se protegen a Q5_K para conservar la precisión de esa familia de pesos. Todos los tensores densos (413 en total) se cuantizan a Q4_K, mientras que los expertos enrutados se bajan un nivel adicional hasta Q3_K. Ese es el único cambio respecto a la receta densa de Mango y se aplicó de forma uniforme en todas las capas MoE.

No hay información sobre datos de entrenamiento, compposición del corpus, número de tokens, fases de RLHF o DPO, ni sobre innovaciones como decodificación especulativa de serie. La model card sí menciona el uso de MTP speculative decoding en el comando de ejecución recomendado, aunque lo describe como parte del stack de velocidad del motor aidevgen, no como una característica intrínseca del modelo base. Tampoco se documenta calibración específica más allá de la mención de `imatrix` en los tags.

## Capacidades

- Generación de texto conversacional en inglés, pipeline declarado `text-generation`.
- Soporte de razonamiento multi-turno vía plantilla Jinja (`--jinja` en llama-server).
- Compatible con endpoints HTTP (tag `endpoints_compatible`), apto para servirse tras un `llama-server`.
- Comportamiento de mixture-of-experts: activa solo un subconjunto de expertos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamaño.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información proporcionada.
- Multilingüe: únicamente inglés según el campo `language` de la model card.

## Casos de uso

- Evaluación de fidelidad de cuantización en pipelines de investigación: comparar el KL frente al modelo original con herramientas de medida de divergencia y decidir empíricamente dónde situar el límite para expertos MoE (Q3_K frente a Q4_K).
- Experimentación académica con llama.cpp b12969 o superior: estudiar el impacto de cuantizar selectivamente tensores densos y expertos con imatrix, usando este fichero como caso de estudio reproducible con KL medido.
- Pruebas de regresión en infraestructura de inferencia: validar el funcionamiento de un servidor `llama-server` con `--jinja`, contexto 8192 y un modelo MoE de 56B en CPU antes de pasar a variantes de calidad aprobada.
- Benchmarking de stacks (llama.cpp frente a ik_llama.cpp frente a aidevgen engine): medir throughput y latencia en CPU con los flags `AIDEV_*` documentados y comparar contra las variantes Cherry o Mango.
- Prototipado interno de agentes conversacionales con contexto medio (8K): aunque no se recomienda en producción, sirve para desarrollar los prompts y la envoltura de integración que después se migrarán a Cherry o Mango.
- Estudio del compromiso tamaño-calidad: los 27,8 GB de descarga frente a variantes más pequeñas (Kiwi 1-bit, Ternberry ternary) permiten trazar curvas de calidad por tamaño en un mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Umbral del autor | Resultado |
|---|---|---|---|
| KL divergence media frente al original (held-out) | 0.1516 ± 0.0064 | ≤ 0.024 (estricto) / ~0.10 (laxo) | Falla ambos |
| Same-top-token | 84.98 % ± 0.71 % | ≥ 93 % | Falla |
| PPL ratio | 1.0147 ± 0.0149 | No especificado | Dentro de rango |
| Exactitud 300 preguntas (mitad Q3_K) | 96.33 % | Comp. Mango 95.33 % | Sin significancia estadística según el autor |

El autor no midió velocidad para este fichero: la evaluación se orientó únicamente como sonda de quality gate. La model card matiza que la métrica de 300 preguntas no es lo bastante sensible para detectar el daño que sí detecta el KL, y no debe considerarse autoritativa cuando discrepa del resultado de KL.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27,8 GB de pesos en GGUF, se requieren al menos ~28 GB libres en VRAM para cargar todo en GPU o bien cargar parcialmente en CPU.
- GPU recomendadas: no especificadas; el comando de referencia es explícitamente `-dev none -ngl 0`, es decir, ejecución íntegra en CPU.
- En GPU consumer (RTX 4090 con 24 GB) no cabe entero: solo cabría con descarga parcial de capas o con cuantizaciones más agresivas como Kiwi o Ternberry.
- Despliegue: llama.cpp b12969 o superior, ik_llama.cpp, aidevgen engine (versión v1.2.4 o posterior recomendada, que añade `--dld-profile exact_fast`), y llama-server con `--jinja`, `-c 8192`, `-np 1`.
- Latencia y throughput: no se han publicado mediciones para este fichero.
- Nota operativa: a partir de la v1.2.6 del motor aidevgen la memoria de chat es de 4 bits por defecto (ajustable con `--chat-bits 16` o `-ctk f16 -ctv f16`), lo que puede alterar la redacción de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de calidad | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| Lime (este fichero) | 56.376.690.560 totales | ~8192 en ejemplo | Falla el quality gate (KL 0.15) | aidevgen-community-license-1.0 | Investigacion, no produccion |
| Mango-Qwen4-35B-A3B-GGUF | Mismo base | No disponible | Aprobada, receta densa a Q4_K | aidevgen-community-license-1.0 | Uso diario en CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | Mismo base | No disponible | Aprobada, expertos un nivel menos agresivos | aidevgen-community-license-1.0 | Uso diario en GPU |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | Mismo base | No disponible | Variante 1-bit; no consta quality gate en la info | aidevgen-community-license-1.0 | Equipos con poca memoria |
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF | Mismo base | No disponible | Variante ternary | aidevgen-community-license-1.0 | Compromiso ternario |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | Mismo base | No disponible | Variante sin censura | aidevgen-community-license-1.0 | Sin restricciones de contenido |

Las comparativas externas a la familia Qwen4-35B-A3B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Falla el quality gate: el KL de 0,1516 casi sextuplica el umbral estricto del autor y supera en ~50 % el presupuesto laxo de 0,10. Está marcada explícitamente como no recomendada para producción.
- Solo inglés: no se declaran otros idiomas, por lo que el uso en castellano no está garantizado.
- Contexto limitado en el ejemplo de ejecución (8192); no se documenta el contexto máximo soportado por el modelo base.
- Licencia `aidevgen-community-license-1.0` (campo `license: other`): conviene revisar el archivo LICENSE antes de cualquier uso comercial, porque no es una licencia estándar tipo Apache o MIT.
- El fichero se distribuye como un GGUF dividido en dos particiones: hay que descargar ambas en la misma carpeta, o el loader fallará.
- Dependencia estricta de llama.cpp b12969 o superior; versiones anteriores no cargarán la arquitectura `qwen4exp`.
- La cuantización Q3_K de los expertos introduce deriva en la redacción y en la precisión, aunque las métricas típicas de 300 preguntas no la detecten con significancia.
- Con motores aidevgen >= v1.2.5 la memoria de chat por defecto es de 4 bits, por lo que las respuestas pueden diferir de las obtenidas con `-ctk f16 -ctv f16`.
- No hay benchmarks públicos de velocidad, ni de MMLU, HumanEval, GSM8K u otros estándares para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango (CPU, receta densa): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
