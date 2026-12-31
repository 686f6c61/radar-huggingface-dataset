# IntrinsicBitsResearch/QuantFirefly

## Resumen

QuantFirefly (流萤) es una familia de cuantizaciones EXL3 para inferencia en una sola GPU publicada por IntrinsicBitsResearch. El repositorio cubre varias variantes derivadas de modelos Qwen: Q80 y Q80T sobre Qwen3-Next-80B-A3B (Instruct y Thinking), Q122 y Q122T sobre Qwen3.5-122B-A10B, y las variantes Q30S y Q30 sobre Muse-Glimmer-1.5-30B. El problema que resuelve es el de ejecutar modelos MoE de 80B a 122B parámetros totales con todos los expertos enrutados residentes en una única GPU, algo inviable a bfloat16: en una capa de 80B el conjunto completo de expertos ocupa 154,62 GB en BF16 y con EXL3 se reduce a 19,71 GB (Q80) y 20,51 GB (Q80T).

La propuesta técnica combina codificación EXL3 de las proyecciones gate, up y down de cada experto, ratios de compresión de 6,35x a 7,85x frente a BF16, cachés KV de 2, 3 o 4 bits según variante y extensión de contexto mediante YaRN sobre una ventana base de 262.144 tokens. El repositorio ocupa 121,3 GB y se distribuye en formato safetensors con licencia Apache 2.0. Es relevante ahora porque la mayor parte del ecosistema de cuantización se orienta a GGUF y CPU/híbrido, mientras esta familia apuesta por EXL3 y ExLlamaV3 para despliegues puramente GPU con contextos de centenares de miles de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelos base Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B; Muse-Glimmer-1.5-30B para las variantes Q30/Q30S) |
| Parametros totales | 80B (Q80/Q80T), 122B (Q122/Q122T), 30B (Q30/Q30S) |
| Parametros activos | A3B: 3B activos en Qwen3-Next-80B-A3B; A10B: 10B activos en Qwen3.5-122B-A10B |
| Longitud de contexto | 262.144 tokens base con extension YaRN; Q80 usa escala 3,25x y Q122 usa 6x |
| Tipos de cuantizacion | EXL3 trellis codes; rate variable por capa: 2 bits (Q80), 2,083 bits (Q80T, 2,5 en primeras y ultimas cuatro capas), 2,104 bits (Q122), 2,5 bits (Q122T); caché KV de 2 bits (Q80), 3 bits (Q122) y 4 bits (Q80T/Q122T) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

QuantFirefly no entrena modelos desde cero: es un repositorio de cuantización que transforma pesos ya entrenados de Qwen3-Next-80B-A3B (Instruct y Thinking) y Qwen3.5-122B-A10B. La arquitectura subyacente es de mezcla de expertos: en una capa de 80B cada token activa 10 de 512 expertos enrutados, y el siguiente token puede seleccionar otros 10, lo que obliga a mantener el conjunto completo residente en memoria. El repositorio tiene 48 capas en ese caso.

El método codifica las proyecciones gate, up y down de cada experto con códigos trellis EXL3 antes de la inferencia, de modo que la GPU lee los expertos seleccionados desde su propia memoria cada vez que cambia la ruta. La asignación de bits es heterogénea por capa: Q80 usa dos bits por peso enrutado en todas las capas; Q122 usa cuatro bits en la primera, tres en las tres siguientes y dos en el resto; Q80T usa 2,5 bits en las cuatro primeras y las cuatro últimas capas y dos bits en las 40 centrales; Q122T usa 2,5 bits uniformemente. Las variantes Q80 y Q122 priorizan entradas largas combinando cachés KV de dos y tres bits con escalado YaRN, mientras que Q80T y Q122T son vistas previas de razonamiento con caché KV de cuatro bits, ventana de 262.144 tokens y adaptador de salida rank-16 en el directorio `head/` (en Q122T el adaptador ya está fusionado). No se dispone de datos sobre el corpus de entrenamiento original de los modelos base ni sobre su proceso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: las variantes con sufijo T (Q80T, Q122T) son vistas previas orientadas a razonamiento y admiten modo de pensamiento con etiquetas think.
- Contexto largo: Q80 y Q122 están optimizadas para entradas extensas; el autor reporta recuperación de objetivos a 851.944 y 1.572.352 tokens de entrada respectivamente.
- Instrucciones: las variantes sin sufijo T derivan de un modelo Instruct y mantienen el seguimiento de instrucciones del base.
- Razonamiento con límite de salida: Q80T y Q122T alcanzan el 75,92% y el 84,11% respectivamente con un límite de salida de 32K tokens.
- Capacidades del modelo base de Qwen (generación de código, matemáticas y soporte multilingüe) no están detalladas en la información disponible.
- Soporte de tool calling, function calling y uso como agente: no disponible en la documentación proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Análisis de repositorios completos en una sola GPU: con contexto declarado de hasta 1,57M de tokens de entrada en Q122, es utilizable para revisar bases de código enteras o agregaciones documentales muy extensas sin trocear el contexto ni perder referencias cruzadas.
- Recuperación sobre corpus legales o técnicos extensos: Q80 y Q122 están calibrados explícitamente para long-context, lo que permite pasar documentos completos en una consulta en lugar de construir un pipeline RAG complejo.
- Asistente local de razonamiento en una estación de trabajo: Q80T y Q122T con caché KV de cuatro bits y ventana de 262.144 tokens permiten mantener sesiones de razonamiento paso a paso con contexto persistente en una única GPU de datacenter.
- Despliegue de API de chat local en RTX 4090 de 24 GB: el autor recomienda QuantAll Runtime con Q30S (EXL3 4,00-eb6 sobre Muse-Glimmer-1.5-30B) como perfil compacto para una API de chat local; Q30 (4,50-eb6) ofrece el perfil de mayor fidelidad.
- Reutilización de sesiones largas con caché en RAM: en las pruebas del autor con Q30S sobre una RTX 5090, al revisitar 16 sesiones guardadas de 128K, el tiempo medio hasta el primer token fue de 46,25 ms con acierto en caché de memoria frente a 32,851 s al reprocesar la entrada; útil para agentes conversacionales que retoman hilos de trabajo largos.
- Evaluación comparativa de cuantización en pipelines de investigación: al publicar ratios de compresión por capa (6,35x a 7,85x) y tasas de bits explícitas, el repositorio sirve directamente como material de referencia para medir pérdida de calidad EXL3 frente a BF16.

## Benchmarks y rendimiento

| Prueba | Q80 | Q80T | Q122 | Q122T |
|---|---|---|---|---|
| Recuperación de objetivo en contexto largo | 851.944 tokens de entrada | no disponible | 1.572.352 tokens de entrada | no disponible |
| Tarea de razonamiento con límite de salida de 32K | no disponible | 75,92% | no disponible | 84,11% |
| Tamaño de expertos enrutados tras cuantizar | 19,71 GB (frente a 154,62 GB en BF16) | 20,51 GB | no disponible | no disponible |
| Ratio de compresión de expertos (incluye tensores auxiliares) | 6,35x a 7,85x frente a BF16 | 6,35x a 7,85x (rango declarado por el autor) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Cabe en una sola GPU por diseño: el autor indica que todos los expertos enrutados residen en la memoria de una única GPU.
- Variantes ligeras para consumidor: Q30S y Q30 están orientadas a una RTX 4090 de 24 GB mediante QuantAll Runtime.
- Variantes de 80B y 122B: requieren ExLlamaV3 y memoria suficiente para 19,71 GB (Q80) o 20,51 GB (Q80T) de expertos más pesos no enrutados, caché KV y overhead; no se detalla el presupuesto total de VRAM.
- Caché KV: 2 bits en Q80, 3 bits en Q122 y 4 bits en Q80T/Q122T, valores que reducen la huella frente a una caché de mayor precisión en contextos de 262.144 tokens.
- Latencia observada: 46,25 ms de mediana hasta el primer token con acierto en caché RAM y 32,851 s al reprocesar 128K tokens de entrada, medidas en Q30S sobre RTX 5090.
- Motores de despliegue: ExLlamaV3 para Q80, Q80T, Q122 y Q122T; QuantAll Runtime para Q30S y Q30.
- GPU de datacenter (A100, H100), throughput en tokens por segundo y opciones GGUF/llama.cpp/Ollama/TGI: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Caché KV / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80 / Q80T (base: Qwen3-Next-80B-A3B) | 80B totales, 3B activos | 262.144 + YaRN (3,25x) | 2 bits (Q80), 4 bits + 2,083 bits/experto (Q80T) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| QuantFirefly Q122 / Q122T (base: Qwen3.5-122B-A10B) | 122B totales, 10B activos | 262.144 + YaRN (6x) | 3 bits (Q122), 4 bits + 2,5 bits/experto (Q122T) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| QuantFirefly Q30S / Q30 (base: Muse-Glimmer-1.5-30B) | 30B | no disponible | EXL3 4,00-eb6 (Q30S), 4,50-eb6 (Q30) | Apache 2.0 | Hugging Face, QuantAll Runtime, RTX 4090 24 GB |
| Qwen3-Next-80B-A3B-Instruct sin cuantizar | 80B totales, 3B activos | no disponible | BF16 (154,62 GB solo en expertos) | Apache 2.0 | Hugging Face |

Comparativa con alternativas equivalentes en cuantización EXL3 para MoE de este tamaño y con datos de rendimiento frente a BF16: no disponible.

## Limitaciones y advertencias

- Los modelos base declaran 262.144 tokens de ventana; las cifras de 851.944 y 1.572.352 tokens de entrada corresponden a la evaluación de recuperación del autor bajo extensión YaRN, no a una garantía de calidad equivalente en toda la ventana extendida.
- Q80T necesita el adaptador de salida rank-16 del directorio `head/`; omitirlo degrada la salida. En Q122T el adaptador ya viene fusionado.
- Q80, Q122, Q80T y Q122T se distribuyen únicamente en EXL3 y dependen de ExLlamaV3: no hay GGUF ni formatos alternativos, lo que excluye su uso con llama.cpp, Ollama o TGI.
- Las pruebas de caché de 128K citadas corresponden solo a Q30S sobre RTX 5090; el propio autor indica que no se probaron Q30, Q80 ni Q122 en ese experimento.
- Los porcentajes de 75,92% y 84,11% se obtuvieron con un límite de salida de 32K tokens y una tarea de razonamiento no especificada; no son comparables con benchmarks estándar sin más detalle.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, y la información sobre idiomas no está disponible: conviene validar calidad y cobertura lingüística antes de un uso en producción.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación en contexto corto; el comportamiento con entradas prácticas de unos pocos miles de tokens no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se aplica igualmente la documentación y la licencia del modelo base corresponde a Qwen y Muse-Glimmer-1.5-30B, no especificada en la información disponible.
- Riesgo de deriva numérica en cuantizaciones de 2 bits o inferiores: los ratios de compresión de 6,35x a 7,85x implican una pérdida de precisión no cuantificada en benchmarks; no se han publicado métricas de degradación frente a BF16 en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Organización: https://huggingface.co/IntrinsicBitsResearch
- Colección QuantFirefly: https://huggingface.co/collections/IntrinsicBitsResearch/quantfirefly-single-gpu-releases
- QuantSparrow (4B GGUF): https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Sitio web del proyecto: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe técnico (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Informe técnico con la prueba de caché (PDF, página 7): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=20261229#page=7
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- Short de 60 segundos: https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall
- Documentación EXL3 de ExLlamaV3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Q30S: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Q30: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Q80: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000
- Q80T: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083
- Q122: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104
- Q122T: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500
- Configuración de contexto largo: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Configuración de contexto largo (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
