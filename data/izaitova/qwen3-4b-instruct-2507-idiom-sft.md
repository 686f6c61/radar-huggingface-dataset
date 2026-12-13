# izaitova/Qwen3-4B-Instruct-2507-idiom-sft

## Resumen

Qwen3-4B-Instruct-2507-idiom-sft es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507 de Alibaba, especializado en la traducción de frases alemanas que contienen modismos (idioms) al inglés. Lo desarrolla Iuliia Zaitova y aborda un problema concreto: los modelos de traducción pequeños tienden a traducir los modismos alemanes de forma literal (por ejemplo, "Tomaten auf den Augen haben" como "to have tomatoes on one's eyes"), mientras que este modelo ha sido entrenado para traducirlos por su significado, empleando un modismo inglés equivalente cuando existe.

El modelo parte de la arquitectura transformer de Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros) y se ha afinado mediante LoRA con rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP, fusionada posteriormente en los pesos, de modo que el repositorio contiene un modelo bf16 completo convencional. El entrenamiento se realizó con el framework Halo sobre 1.302 ejemplos y 412 modismos, en 2 épocas y 36 pasos sobre una única GPU H100.

Es relevante ahora porque demuestra que un modelo de 4B parámetros puede superar en precisión de significado idiomático a modelos mucho mayores (como gpt-oss-120b) cuando se le somete a un ajuste fino dirigido con datos de calidad, y porque publica una evaluación rigurosa con conjuntos de test disjuntos de modismos y múltiples jueces. Este repositorio es la línea base SFT; el autor indica que la variante GRPO es superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste LoRA fusionado en pesos bf16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | Alemán (entrada) e inglés (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 4B parámetros derivado de Qwen/Qwen3-4B-Instruct-2507. El ajuste se realizó exclusivamente mediante SFT con LoRA (r = 32, α = 64, aplicado a todas las proyecciones de atención y MLP), con los adaptadores fusionados en los pesos finales. La configuración de entrenamiento fue: 1.302 ejemplos, 2 épocas (36 pasos), tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 16, semilla 13, empaquetado (packing) y longitud máxima de 512 tokens. El entrenamiento completo se ejecutó en una única H100 en menos de un minuto, usando el framework Halo.

Los datos de entrenamiento combinan tres fuentes: el Wikcionario inglés vía kaikki.org (CC BY-SA 4.0 / GFDL) para el inventario de modismos alemanes con significados y pares de ejemplo; Tatoeba (CC BY 2.0 FR) para oraciones alemanas contextuales emparejadas con sus traducciones al inglés; y oraciones y traducciones de referencia generadas con el modelo de pesos abiertos deepseek-v4.1-flash y filtradas por un segundo LLM, que constituyen la mayor parte de los datos (aproximadamente el 80% de los conjuntos de validación y la mayoría de las filas de entrenamiento). Se emplearon 412 modismos para SFT y los conjuntos de evaluación son disjuntos en modismos (solapamiento verificado igual a 0). Los datos de entrenamiento no se publican con el modelo.

## Capacidades

- Traducción alemán → inglés de oraciones que contienen modismos, priorizando la traducción por significado sobre la literal.
- Generación de una única línea de salida con la traducción, sin texto adicional, cuando se usa el system prompt de entrenamiento.
- Manejo de modismos con equivalente inglés (uso de un modismo inglés cuando encaja) y sin equivalente (traducción por significado).
- Capacidad de conversación multi-turno heredada del modelo base Qwen3-4B-Instruct-2507 (no evaluada específicamente en este ajuste).
- Soporte de tool calling y function calling heredado del modelo base (no validado en este ajuste).
- Capacidades multilingües limitadas al par alemán-inglés para la tarea objetivo; el modelo base soporta más idiomas, pero el ajuste está especializado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este ajuste.

## Casos de uso

- Traducción automática de documentación y correspondencia empresarial entre Alemania y mercados angloparlantes: el modelo traduce frases con modismos de forma natural, evitando calcos literales que degradan la calidad del texto final.
- Localización de contenido editorial y literario: para la traducción de diálogos, artículos y textos con lenguaje figurado donde los modismos son frecuentes y una traducción palabra por palabra resulta inaceptable.
- Subtitulado y doblaje: generación de traducciones de una línea, concisas y naturales, adecuadas para subtítulos donde el espacio es limitado y se requiere fidelidad de significado.
- Atención al cliente bilingüe: procesamiento de mensajes de usuarios germanoparlantes que emplean expresiones coloquiales e idiomáticas, traduciéndolos al inglés para su enrutamiento o respuesta por equipos angloparlantes.
- Preprocesamiento en pipelines de NLP: normalización de corpus alemanes con modismos antes de tareas posteriores como análisis de sentimiento o extracción de información, reduciendo errores de interpretación literal.
- Evaluación y comparación de sistemas de traducción: como referencia especializada en modismos para medir la calidad de traductores automáticos generalistas en este fenómeno lingüístico concreto.
- Investigación en ajuste fino eficiente: como ejemplo reproducible de SFT con LoRA y framework Halo sobre un modelo de 4B, útil para estudiar técnicas de post-entrenamiento con presupuesto reducido (menos de un minuto en una H100).

## Benchmarks y rendimiento

Evaluación sobre el conjunto `test_unseen` (651 oraciones, 142 modismos nunca vistos en entrenamiento). Métricas: IMA (precisión de significado idiomático, mayor es mejor) y tasa literal (menor es mejor), puntuadas por tres jueces. Media ± desviación estándar.

| Juez | Modelo | IMA (todas) | Literal (todas) | IMA (filas humanas) | Literal (filas humanas) |
|---|---|---|---|---|---|
| deepseek-v4.1-flash | base Qwen3-4B-Instruct-2507 | 0,602 ± 0,011 | 0,219 | 0,581 ± 0,017 | 0,211 |
| | SFT (este modelo) | 0,565 ± 0,026 | 0,111 | 0,621 ± 0,055 | 0,057 |
| | SFT + GRPO (juez + regla), 3 semillas | 0,686 ± 0,008 | 0,073 | 0,732 ± 0,011 | 0,030 |
| gemma-4-31b-it | base | 0,651 ± 0,002 | 0,226 | 0,661 ± 0,010 | 0,179 |
| | SFT (este modelo) | 0,620 ± 0,022 | 0,102 | 0,661 ± 0,032 | 0,040 |
| | SFT + GRPO (juez + regla), 3 semillas | 0,731 ± 0,006 | 0,067 | 0,749 ± 0,005 | 0,028 |
| gpt-oss-120b | base | 0,623 ± 0,003 | 0,227 | 0,630 ± 0,013 | 0,179 |
| | SFT (este modelo) | 0,607 ± 0,014 | 0,119 | 0,632 ± 0,044 | 0,051 |
| | SFT + GRPO (juez + regla), 3 semillas | 0,722 ± 0,005 | 0,080 | 0,753 ± 0,004 | 0,033 |

El SFT reduce la tasa literal de forma notable respecto al base (de 0,219 a 0,111 según deepseek; de 0,226 a 0,102 según gemma) pero no mejora el IMA global frente al base (−0,037 [−0,067, −0,006] según deepseek). La mejora de IMA llega con la etapa GRPO del modelo hermano: +0,121 [+0,102, +0,142] sobre SFT (deepseek, todas las filas) y +0,084 [+0,057, +0,112] sobre el base. Cada una de las tres semillas GRPO supera individualmente al SFT en +0,10 a +0,13.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB para los pesos (4.022 millones de parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB.
- VRAM estimada con cuantización de 8 bits: aproximadamente 4-5 GB; con 4 bits: aproximadamente 2,5-3,5 GB.
- GPU recomendadas: H100 o A100 para entrenamiento (el autor usó una H100 para el SFT); para inferencia, cualquier GPU con al menos 8-10 GB de VRAM en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers (probado por el autor), vLLM, TGI (el repo incluye tag text-generation-inference y endpoints_compatible), llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento SFT completo requirió menos de un minuto en una H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IMA (test_unseen, juez gemma) | Tasa literal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-idiom-sft | 4,02 B | No disponible | 0,620 (SFT) | 0,102 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 base | 4,02 B | No disponible | 0,651 | 0,226 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-idiom-grpo | 4,02 B | No disponible | 0,731 | 0,067 | Apache 2.0 | Hugging Face (modelo hermano) |
| gpt-oss-120b (base) | 120 B (MoE) | No disponible | 0,623 | 0,227 | No disponible en la información | No disponible en la información |

La comparación relevante es con el modelo base (el SFT mejora la tasa literal pero no el IMA global) y con el hermano GRPO (que supera al SFT en IMA en +0,111 según gemma). Frente a gpt-oss-120b base, el SFT de 4B obtiene un IMA ligeramente inferior (0,620 frente a 0,623 según gemma) pero una tasa literal mucho menor (0,102 frente a 0,227).

## Limitaciones y advertencias

- Este repositorio es la línea base SFT; el propio autor indica que el modelo GRPO hermano es mejor y recomienda usarlo para el comportamiento objetivo.
- El IMA global del SFT es inferior al del modelo base (−0,037 según deepseek, −0,031 según gemma): el ajuste reduce la literalidad pero no mejora la precisión de significado en el conjunto completo, solo en las filas de origen humano.
- El modelo solo se entrenó y evaluó con el system prompt específico documentado; otros estilos de prompt no fueron probados y pueden degradar el comportamiento.
- Especializado exclusivamente en alemán → inglés; no se ha validado para otras direcciones ni pares de idiomas.
- Riesgo de alucinación en modismos poco frecuentes o ausentes del inventario de entrenamiento (412 modismos para SFT), aunque los conjuntos de test son disjuntos.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad y la auditoría del sesgo de los datos generados por LLM (aproximadamente el 80% de los datos de validación y la mayoría de las filas de entrenamiento provienen de deepseek-v4.1-flash filtrado por otro LLM).
- La evaluación se apoya en jueces LLM (deepseek-v4.1-flash, gemma-4-31b-it, gpt-oss-120b), lo que introduce dependencia del juez y posibles sesgos de evaluación.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución de las fuentes de datos subyacentes (Wikcionario CC BY-SA 4.0 / GFDL y Tatoeba CC BY 2.0 FR) si se redistribuyen derivados.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este ajuste; las capacidades generales del modelo base no se han reevaluado tras el SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/izaitova/Qwen3-4B-Instruct-2507-idiom-sft
- Modelo hermano GRPO: https://huggingface.co/izaitova/Qwen3-4B-Instruct-2507-idiom-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework Halo: https://github.com/whitecircle/halo
- Wikcionario inglés vía kaikki.org: https://kaikki.org
- Tatoeba: https://tatoeba.org
