# maternion/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4B parámetros desarrollado por NVIDIA Labs (Nemotron Labs) que emplea una arquitectura híbrida de Gated DeltaProduct (GDP) y mecanismo de atención, sobre la que se aplica recurrencia latente elástica. La innovación principal es que un mismo bloque de 24 capas se ejecuta entre k = 1 y k = 4 veces por token, de modo que el coste de cómputo puede ajustarse por petición sin cambiar de checkpoint ni sumar parámetros. Esa recurrencia latente traslada el aumento de cómputo al espacio latente en lugar de al prompt o a la salida, de forma que el modelo razona con menos tokens generados.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario `maternion` a partir del checkpoint oficial en BF16 de NVIDIA, pensada para su ejecución en llama.cpp. El repositorio incluye una escalera de cuantizaciones dinámicas (Q4_K_M hasta Q8_K_XL, además de BF16) con métricas de divergencia de KL medidas frente al base BF16, y ocupa 56,8 GB en total. El modelo soporta hasta 256K tokens de contexto, está entrenado solo en inglés y se publica bajo licencia OpenMDW 1.1.

Su relevancia actual radica en la combinación de tres factores: un tamaño de 4B ejecutable en GPU de consumo, unos resultados de razonamiento que según NVIDIA compiten con modelos bastante más grandes en tareas como AIME25 o SWE-bench Verified, y dos mecanismos de eficiencia poco habituales en este rango de tamaño: caché KV de solo la última iteración y decodificación autoespeculativa usando el mismo checkpoint como borrador con un loop y como verificador con más loops.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atención; bloque compartido de 24 capas ejecutado k veces (k = 1 a 4) con bloques de entrada y salida de 14 capas |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | No aplica (no es MoE; el reuso de capas no reduce parámetros activos, aumenta el cómputo por token) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (referencia), Q8_K_XL, Q6_K_XL, Q5_K_M, Q5_K_S, Q4_K_XL, Q4_K_M (cuantización dinámica por tensor) |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base también está disponible en BF16 y NVFP4 |

## Arquitectura y entrenamiento

Dory2.0-4B se organiza en cuatro bloques: embedding de tokens, bloque de entrada de 14 capas, bloque compartido recurrente de 24 capas que se ejecuta k veces (con k desde 1 hasta 4, elegido por petición) y bloque de salida de 14 capas seguido de la cabeza LM. En cada iteración del bloque compartido se suma de nuevo la salida del bloque de entrada (h^in) y se inyecta una condición de loop c_i que codifica la posición de la iteración y el presupuesto de loops. La arquitectura subyacente combina capas de atención con capas de gated delta product, un tipo de estado recurrente lineal. El entrenamiento usa recurrencia latente elástica, de forma que el modelo se entrena para funcionar correctamente con distintos números de loops y no solo con uno fijo.

Los datasets declarados en el Hub son `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, pero el número de tokens de preentrenamiento, la composición del dataset, el cutoff de datos y si hubo RLHF o DPO no están disponibles en la información proporcionada (la propia model card deja el cutoff como TODO). Tampoco se detalla la metodología de post-entrenamiento ni la composición del proceso que da lugar a los resultados en AIME25 y SWE-bench Verified. Las innovaciones técnicas documentadas son la recurrencia latente elástica, la caché KV solo en la última iteración (que mantiene la memoria de atención en el tamaño de un solo loop independientemente de k) y la decodificación autoespeculativa con un único checkpoint.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento complejo en modo latente: el número de loops k se ajusta por petición y, según NVIDIA, más loops mejoran la exactitud y reducen los tokens generados.
- Razonamiento matemático y de competición: AIME25 y AIME26, IMO-AnswerBench.
- Ingeniería de software: SWE-bench Verified.
- Agentes de dominio bancario y uso de herramientas en entorno simulado: τ³-Banking.
- Recuperación y razonamiento sobre contexto largo: AA-LCR, con ventana de hasta 256K tokens.
- Ajuste de coste por tarea: el presupuesto de cómputo (k) puede fijarse por petición con un mismo checkpoint, sin recargar pesos.
- Decodificación autoespeculativa: el mismo checkpoint actúa como modelo borrador con k = 1 y como verificador con k mayor.
- Capacidades de visión, audio o generación de imagen: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo para asistentes conversacionales: con cuantizaciones Q4_K_M (2,76 GB) o Q5_K_M (3,24 GB) el modelo cabe en GPU de gama media junto con la caché KV; la caché de última iteración mantiene el consumo de memoria de atención constante aunque se suba k de 1 a 4.
- Razonamiento matemático con presupuesto variable: asignar k = 1 a consultas triviales y k = 4 a problemas de competición permite usar el mismo servidor para ambos tipos de carga sin cambiar de modelo.
- Resolución de issues y parches en pipelines de software: los 47,1 a 65,5 puntos en SWE-bench Verified según el número de loops lo hacen apto para agentes de código; mayor k mejora la tasa de resolución aunque encarezca el token.
- Agente conversacional de banca o servicios financieros: el modelo alcanza según NVIDIA la mejor puntuación comparada en τ³-Banking con 4 loops, lo que resulta relevante para diálogos multi-turno con llamadas a herramientas.
- Análisis de documentos y contexto largo: con 256K tokens de ventana y 4,40 GB en Q8_K_XL, puede procesar expedientes, contratos o informes completos en una sola pasada para tareas de extracción y síntesis.
- Serving de bajo coste por tarea resuelta: con k = 2, NVIDIA reporta menor coste por tarea resuelta que con k = 1 en la mayoría de benchmarks, gracias a las salidas más cortas; encaja en entornos donde se optimiza coste por resultado y no coste por token.
- Evaluación y prototipado rápido en llama.cpp: la escalera dinámica de cuantizaciones con KLD medida (de 0,017186 en Q4_K_M a 0,001032 en Q8_K_XL) permite elegir el compromiso calidad/tamaño de forma informada.

## Benchmarks y rendimiento

| Metrica | k = 1 loop | k = 4 loops | Nota |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Dato de NVIDIA en la model card |
| SWE-bench Verified | 47,1 | 65,5 | Dato de NVIDIA en la model card |

| Cuantizacion | Tamano | KLD frente a BF16 |
|---|---:|---:|
| Q4_K_M | 2,76 GB | 0,017186 |
| Q4_K_XL | 2,92 GB | 0,011383 |
| Q5_K_S | 3,08 GB | 0,008344 |
| Q5_K_M | 3,24 GB | 0,006409 |
| Q6_K_XL | 3,62 GB | 0,003232 |
| Q8_K_XL | 4,40 GB | 0,001032 |
| BF16 | 8,24 GB | 0 (referencia) |

La KLD se midió contra el base BF16 con 4 loops sobre wikitext-2 (100 fragmentos de 512 tokens). Según NVIDIA, con 4 loops el modelo obtiene la mejor puntuación entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con más parámetros, aunque la tabla comparativa completa no está disponible en la información proporcionada. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 2,76 GB (Q4_K_M), 3,24 GB (Q5_K_M), 4,40 GB (Q8_K_XL), 8,24 GB (BF16); con cuantizaciones Q4 y Q5 cabe en GPU de consumo de 6-8 GB.
- El consumo de atención no escala con k: la caché de última iteración mantiene la memoria KV en el tamaño de un único loop, aunque el bloque compartido se ejecute cuatro veces.
- GPU recomendadas por modelo: para Q4_K_M y Q5_K_M, GPU de consumo como RTX 3060, RTX 4060 o RTX 4090; para BF16, GPU con 12 GB o más, como RTX 4080, RTX 4090, L40S o A100. H100 y A100 permiten batchear y encadenar peticiones con distinto k.
- Despliegue: llama.cpp y Ollama para GGUF (tags `gguf`, `llama.cpp`, `text-generation`, `endpoints_compatible`); NVFP4 para GPUs NVIDIA con soporte de ese formato; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El coste por token crece linealmente con k, y el uso de decodificación autoespeculativa con borrador a 1 loop compensa parcialmente ese coste según NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B (este modelo) | 4B | 256K | AIME25 74,8 (1 loop) / 94,6 (4 loops); SWE-bench Verified 47,1 / 65,5 | OpenMDW 1.1 | BF16, NVFP4, GGUF; inglés |
| Modelos comparados por NVIDIA (sin identificar) | Mayores que 4B | No disponible | Inferiores según la model card en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR con 4 loops | No disponible | No disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni benchmarks de alternativas concretas del mismo rango, por lo que la comparativa no puede completarse más allá de la referencia cualitativa de NVIDIA a modelos de mayor tamaño.

## Limitaciones y advertencias

- Solo entrenado en inglés; el rendimiento en castellano u otros idiomas no está avalado ni evaluado.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el cutoff de los datos de preentrenamiento y postentrenamiento figura como TODO en la model card.
- El beneficio de calidad con más loops es empírico y aumenta el coste por token; en cargas sensibles a latencia, k = 1 puede ser la única opción viable.
- La licencia no es estándar (OpenMDW 1.1 con `license: other` en los metadatos del Hub): las condiciones completas de la licencia no están detalladas en la información disponible y deben revisarse antes de uso comercial, aunque NVIDIA declara que el modelo está apto para uso comercial y no comercial.
- El repositorio GGUF de 56,8 GB requiere elegir una sola cuantización en producción; descargar el conjunto completo no es necesario.
- Las cifras de la escalera KLD están medidas sobre wikitext-2 con 4 loops y no garantizan el comportamiento en tareas de razonamiento o código.
- El checkpoint GGUF es de terceros (`maternion`) a partir del BF16 oficial; conviene validar la calidad respecto al checkpoint de NVIDIA antes de desplegarlo.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/maternion/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Labs: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina para desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Enlace de licencia citado en el repositorio: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
