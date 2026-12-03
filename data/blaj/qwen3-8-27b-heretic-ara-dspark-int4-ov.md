# blaj/Qwen3.8-27B-heretic-ara-DSpark-int4-ov

## Resumen

Qwen3.8-27B-heretic-ara-DSpark-int4-ov es una conversión a OpenVINO en cuantización INT4 de un modelo draft (borrador) de decodificación especulativa, derivado a su vez del modelo base catplusplus/Qwen3.8-27B-heretic-ara-DSpark, que procede del draft original de RadixArk (Qwen3.8-27B-DSpark). El autor de esta conversión es el usuario blaj, mientras que los pesos y el ajuste corresponden a los autores upstream. No se trata de un modelo generativo autónomo, sino de un componente auxiliar diseñado para acelerar la inferencia de los modelos objetivo Qwen3.8-27B Heretic ARA en OpenVINO.

La relevancia de esta publicación es práctica: la decodificación especulativa permite que un modelo pequeño proponga varios tokens por paso y que el modelo objetivo los valide en paralelo, reduciendo la latencia en hardware Intel. En la prueba de humo del autor, con un objetivo INT4 Heretic ARA, el draft INT4 aceptó 184 de 337 propuestas y elevó el rendimiento de 6,0 a 17,0 tok/s manteniendo texto greedy idéntico en un prompt de números primos.

El repositorio ocupa 0,9 GB y contiene pesos en formato OpenVINO IR con backbone INT4 y cabeza Markov en FP16. La licencia se mantiene como "other" heredada del modelo upstream, sin texto de licencia separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone INT4 y cabeza Markov FP16; cinco capas de atención convertidas a paged attention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (backbone), FP16 (cabeza Markov); existen variantes INT8 y FP16 del draft upstream |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo upstream, sin texto de licencia separado) |
| Formato de pesos | OpenVINO IR (librería openvino) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa construido sobre Qwen3.8-27B. El backbone se cuantiza a INT4, mientras que la cabeza Markov se mantiene en FP16 para preservar la calidad de las propuestas. Optimum no exporta la cabeza de confianza del modelo fuente, por lo que esa parte no está incluida en la conversión. Las cinco capas de atención se convierten a paged attention, lo que facilita la integración con el runtime de OpenVINO GenAI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El ajuste del draft corresponde a catplusplus sobre el draft original de RadixArk; blaj realizó únicamente la conversión a OpenVINO. La innovación técnica principal es la propia decodificación especulativa: el draft propone cinco tokens por paso, que el modelo objetivo valida en paralelo.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa sobre modelos objetivo Qwen3.8-27B Heretic ARA en OpenVINO.
- Aceleración de inferencia: en la prueba del autor, pasa de 6,0 a 17,0 tok/s con el objetivo INT4.
- Compatibilidad con OpenVINO GenAI nightly, KV cache paginada en FP16 y cinco propuestas por paso.
- Soporte de decodificación greedy con salida idéntica al modelo objetivo en la prueba realizada.
- No es un modelo autónomo: no está pensado para generación directa, tool calling, agentes ni razonamiento multi-paso por sí mismo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de inferencia en producción sobre CPU Intel: desplegar el draft junto al objetivo Qwen3.8-27B Heretic ARA INT4 en OpenVINO GenAI para reducir la latencia por token en servidores sin GPU dedicada.
- Servicios de generación de texto de baja latencia: usar la decodificación especulativa para mejorar el tiempo hasta el primer token y el throughput en asistentes conversacionales.
- Despliegue en estaciones de trabajo con OpenVINO: aprovechar la cuantización INT4 del draft para mantener el consumo de memoria bajo mientras el objetivo corre en la precisión elegida.
- Evaluación comparativa de drafts: el autor proporciona variantes INT4, INT8 y FP16, lo que permite medir la tasa de aceptación y el throughput de cada una en el mismo hardware.
- Pipelines de inferencia por lotes: integrar el draft en flujos de generación larga donde la velocidad sostenida importa más que la latencia del primer token.
- Investigación en decodificación especulativa: usar el modelo como referencia para estudiar tasas de aceptación y el efecto de la cuantización del draft en la calidad final.

## Benchmarks y rendimiento

| Configuracion | Prompt | Propuestas aceptadas | Throughput | Notas |
|---|---|---|---|---|
| Draft INT4 + objetivo INT4 | Números primos | 184/337 | 17,0 tok/s (frente a 6,0 tok/s sin draft) | Texto greedy idéntico |
| Draft INT8 + objetivo INT4 | Arcoíris | 27/86 | 10,00 tok/s | Prompt distinto, no comparable directamente |
| Draft FP16 + objetivo INT4 | Arcoíris | 27/86 | 9,94 tok/s | Prompt distinto, no comparable directamente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,9 GB; el draft INT4 requiere aproximadamente ese espacio en memoria, más la caché KV paginada en FP16.
- GPU recomendadas: no se especifican; el modelo está orientado a OpenVINO, por lo que el hardware objetivo principal son CPU Intel y GPU integradas o dedicadas compatibles con OpenVINO.
- Cabe en GPU consumer: sí, por tamaño, siempre que el runtime OpenVINO soporte el dispositivo; no hay lista oficial de GPUs validadas.
- Opciones de despliegue: OpenVINO GenAI nightly con KV cache paginada FP16 y cinco propuestas por paso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,0 tok/s con objetivo INT4 en la prueba del autor; 10,00 tok/s con draft INT8 y 9,94 tok/s con draft FP16 en prompts distintos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/Qwen3.8-27B-heretic-ara-DSpark-int4-ov | no disponible | no disponible | INT4 + FP16 | other | Hugging Face, OpenVINO |
| catplusplus/Qwen3.8-27B-heretic-ara-DSpark | no disponible | no disponible | no disponible | other | Hugging Face |
| RadixArk/Qwen3.8-27B-DSpark | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes más allá de las pruebas de humo del autor.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: su función es proponer tokens para otro modelo; usarlo solo produciría salidas de baja calidad.
- La cabeza de confianza del modelo fuente no se exporta con Optimum, lo que puede afectar a la selección de propuestas en algunos runtimes.
- Las pruebas de rendimiento son de humo, con prompts únicos y no comparables entre sí; no constituyen una evaluación sistemática.
- La licencia "other" no incluye texto legal en el repositorio upstream, lo que genera incertidumbre sobre el uso comercial.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto.
- Requiere OpenVINO GenAI nightly, una versión no estable que puede cambiar y romper la compatibilidad.
- El modelo tiene 47 descargas y 0 likes, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-DSpark-int4-ov
- Modelo base: https://huggingface.co/catplusplus/Qwen3.8-27B-heretic-ara-DSpark
- Draft original: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Revisión concreta del modelo base: https://huggingface.co/catplusplus/Qwen3.8-27B-heretic-ara-DSpark/tree/8cbcb6f5e4913a4d53581fc0abfeecd598df89b2
