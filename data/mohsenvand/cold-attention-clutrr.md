# mohsenvand/cold-attention-clutrr

## Resumen

Cold attention es un sistema de razonamiento multi-salto para CLUTRR, el benchmark de razonamiento de parentesco a partir de texto. Lo desarrolla el autor de Hugging Face mohsenvand y combina un modelo de lenguaje congelado (Qwen2.5-7B-Instruct) con un bloque de atención "fría" que encadena las relaciones leídas mediante una tabla de reglas aprendida de las respuestas de los propios relatos. El modelo de lenguaje no se entrena ni se modifica en ningún momento, y ninguna regla se escribe a mano.

El sistema resuelve el problema de componer cadenas de relaciones familiares (de 2 a 10 saltos) sin ajustar el modelo base. Para ello lee pares de personas cercanas en el texto, obtiene una distribución sobre 20 relaciones y propaga esa información con un bloque de atención que activa bits por relación. La innovación principal es que la tabla de reglas se aprende únicamente de las respuestas, sin etiquetas de hechos intermedios.

Es relevante ahora porque demuestra que un modelo abierto de 7B congelado, combinado con un módulo de composición ligero (75.285 pesos en el read-in entrenado), alcanza el 64,6% en el primer split de test y el 66,6% en el segundo, superando al mismo modelo razonando paso a paso (33,3% y 38,0%) y acercándose a GPT-4o con reglas escritas a mano (67,7%). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje congelado (Qwen2.5-7B-Instruct) más bloque de atención fría con tabla de reglas aprendida y lectura de coste (most probable proof) |
| Parametros totales | Qwen2.5-7B-Instruct (7B) congelado más 75.285 pesos del read-in entrenado y 40 números de lectura de respuesta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de Qwen2.5-7B-Instruct y de la longitud de los relatos CLUTRR) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los relatos CLUTRR están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, numpy |

## Arquitectura y entrenamiento

El sistema tiene tres piezas. Primero, un lector congelado: Qwen2.5-7B-Instruct recibe en su plantilla de chat el contexto de cada par ordenado de personas cuyos nombres están como máximo a dos posiciones de distancia, junto con una instrucción y un ejemplo inventado, y completa la frase "[B] is [A]'s ___" con una palabra de parentesco o "unknown". Se conserva la palabra y su probabilidad. Segundo, un read-in entrenado: un mapa lineal de 75.285 pesos desde el estado de la última capa del modelo en esa posición hasta 21 puntuaciones (las 20 relaciones más "nada declarado"). Parte de un ajuste a la propia lectura del modelo sobre los relatos de entrenamiento y después se entrena solo con las respuestas de los relatos a través de la lectura de coste, sin etiquetar ningún hecho. Tercero, el bloque: para cada par ordenado de personas, 20 bits, uno por relación; una regla aprendida (a, b da c) enciende el bit c en (A, C) cuando el bit a está encendido en (A, B) y el bit b en (B, C) para alguna persona B, y los bits nunca se apagan.

La tabla de reglas se aprende de las respuestas a relatos de entrenamiento de 2 relaciones con un solo bucle y luego se congela; 40 números (una escala y un desplazamiento por relación) leen la respuesta en el par de la pregunta. Hay dos tablas distintas: el bloque sobre grafos aprende exactamente las 62 reglas de CLUTRR en las seis ejecuciones, mientras que los órganos de texto usan la tabla del profesor, aprendida en la etapa zero-shot a partir de las lecturas del modelo congelado sobre los relatos de entrenamiento, que contiene entre 74 y 81 reglas (60 a 62 de las 62 de CLUTRR más 12 a 19 extra). La lectura de coste sustituye cada bit por un número: una relación leída cuesta el logaritmo negativo de su probabilidad, una relación derivada cuesta su derivación más barata y la respuesta es la relación más barata en el par de la pregunta; en caso de empate o de que no se derive nada, se toma la respuesta del bloque de bits. El entrenamiento no incluye RLHF ni DPO; el modelo base permanece intacto.

## Capacidades

- Razonamiento multi-salto sobre cadenas de parentesco de 2 a 10 relaciones a partir de texto.
- Lectura zero-shot de relaciones familiares con Qwen2.5-7B-Instruct congelado, sin ningún entrenamiento en el lector.
- Composición de relaciones mediante una tabla de reglas aprendida de las respuestas, sin reglas escritas a mano.
- Derivación por coste (most probable proof) con respaldo del bloque de bits en caso de empate.
- Funcionamiento sobre los grafos del propio benchmark sin modelo de lenguaje, con acierto en 1.039 de 1.048 relatos de test (primer split) y 1.139 de 1.146 (segundo).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de pensamiento; es un sistema especializado en una única tarea.

## Casos de uso

- Evaluación de razonamiento composicional: sirve como banco de pruebas para medir cuánto razona un modelo congelado cuando se le añade un módulo de composición ligero, comparando lectura zero-shot frente a read-in entrenado.
- Investigación en neuro-simbólico: el bloque de atención fría con tabla de reglas aprendida es un ejemplo reproducible de integración entre un modelo de lenguaje y un motor lógico diferenciable, útil para estudiar atajos de razonamiento.
- Análisis de atajos de razonamiento: el sistema permite reproducir el hallazgo de que el read-in entrenado solo con respuestas lee peor las relaciones declaradas (77-81% frente a 89-90%) y usa nombres de relación sobrantes como códigos propios, un caso de estudio sobre el problema de Marconato et al. (NeurIPS 2023).
- Extracción de relaciones familiares en textos narrativos: con adaptación, la tubería de pares candidatos y lectura de relaciones puede aplicarse a genealogías descritas en lenguaje natural.
- Docencia y divulgación: el código en `clutrr/` y las tablas de resultados por número de relaciones permiten explicar de forma tangible la diferencia entre lectura, derivación y composición.
- Reproducción de experimentos: los tres seeds y los dos splits documentados permiten replicar los resultados en un entorno controlado con Qwen2.5-7B-Instruct congelado.

## Benchmarks y rendimiento

Precisión en test, todos los relatos (k = 2 a 10), media de tres seeds:

| Sistema | Primer split (1.048 relatos) | Segundo split (1.146 relatos) |
|---|---:|---:|
| Read-in entrenado desde las respuestas, lectura de coste | 64,6% (64,6 / 64,1 / 65,2) | 66,6% (66,2 / 66,8 / 66,8) |
| Lectura zero-shot, lectura de coste | 56,5% (56,9 / 56,9 / 55,8) | 60,6% (59,6 / 61,1 / 61,0) |
| Lectura zero-shot, bloque de bits | 34,6% | 36,9% |
| El mismo modelo congelado solo, paso a paso | 33,3% | 38,0% |
| El mismo modelo congelado solo, una palabra | 31,3% | 34,3% |

Referencias externas sobre los mismos ficheros de test: en el primer split, Path-of-Thoughts (arXiv 2412.17963) reporta GPT-5 (razonamiento medio) zero-shot al 73,2%, GPT-4o con módulo de reglas (solucionador de answer-set con reglas escritas a mano) al 67,7% y GPT-4o paso a paso al 57,6%. En el segundo split, DSR-LM (Zhang et al., 2023; lector ajustado y motor lógico diferenciable) reporta 60,98%.

Resultados por número de relaciones (media de tres seeds, %), primer split entrenado con relatos de 2, 3 y 4 relaciones:

| Sistema | k=2 | k=3 | k=4 | k=5 | k=6 | k=7 | k=8 | k=9 | k=10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Read-in entrenado, lectura de coste | 95 | 75 | 54 | 68 | 63 | 62 | 62 | 63 | 56 |
| Lectura zero-shot, lectura de coste | 87 | 61 | 58 | 61 | 55 | 53 | 51 | 53 | 51 |
| Lectura zero-shot, bloque de bits | 87 | 49 | 44 | 45 | 40 | 26 | 25 | 18 | 19 |
| Entrada de grafo (sin modelo de lenguaje) | 100 | 95 | 95 | 100 | 100 | 100 | 100 | 100 | 100 |
| Modelo congelado solo, paso a paso | 63 | 33 | 34 | 37 | 33 | 30 | 33 | 27 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El componente principal es Qwen2.5-7B-Instruct congelado, cuyo peso en precisión completa ronda los 14-15 GB en FP16, pero la model card no detalla requisitos.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar una GPU de 24 GB o más para FP16, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado. El modelo base de 7B sugiere que sí con cuantización, pero no hay datos en la información disponible.
- Opciones de despliegue: la librería declarada es numpy y el formato de pesos es safetensors más numpy; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El código está en github.com/NeoVand/cold-attention, carpeta `clutrr/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Parámetros | Contexto | Resultado CLUTRR (primer split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cold attention (este modelo) | Qwen2.5-7B congelado + 75.285 pesos | No disponible | 64,6% (read-in entrenado) | Apache 2.0 | Hugging Face y GitHub |
| GPT-5 (razonamiento medio), zero-shot | No disponible | No disponible | 73,2% | Propietaria | API |
| GPT-4o con módulo de reglas escritas a mano | No disponible | No disponible | 67,7% | Propietaria | API |
| DSR-LM | No disponible | No disponible | 60,98% (segundo split) | No disponible | Paper |

## Limitaciones y advertencias

- El read-in entrenado solo con respuestas no aprende a leer mejor: acierta entre el 77% y el 81% de las relaciones declaradas, frente al 89-90% del modelo, y usa nombres de relación sobrantes como códigos propios (una madre declarada se lee como "mother-in-law", un padre como "father-in-law", aunque ningún relato de CLUTRR declara un in-law). Las respuestas mejoran, la lectura no.
- El sistema queda por debajo de GPT-5 y de GPT-4o con reglas escritas a mano; el propio autor indica que no es un estado del arte en CLUTRR.
- La tabla del profesor contiene entre 74 y 81 reglas, de las cuales 12 a 19 son extra respecto a las 62 de CLUTRR, lo que puede introducir derivaciones no válidas.
- El sistema está especializado en una única tarea (parentesco en inglés) y no dispone de soporte multilingüe documentado.
- No hay datos publicados sobre sesgos, alucinación en producción, latencia ni requisitos de hardware.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/cold-attention-clutrr
- Paper: https://arxiv.org/abs/2611.11937
- Código: https://github.com/NeoVand/cold-attention
- Código de CLUTRR: https://github.com/NeoVand/cold-attention/tree/main/clutrr
- Referencia CLUTRR (Sinha et al., 2019): no disponible en la información proporcionada
- Referencia Path-of-Thoughts (arXiv 2412.17963): https://arxiv.org/abs/2412.17963
- Referencia DSR-LM (Zhang et al., 2023): no disponible en la información proporcionada
- Referencia sobre atajos de razonamiento (Marconato et al., NeurIPS 2023): no disponible en la información proporcionada
