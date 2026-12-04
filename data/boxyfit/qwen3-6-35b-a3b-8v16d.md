# BoxyFit/Qwen3.6-35B-A3B-8V16D

## Resumen

Qwen3.6-35B-A3B-8V16D es una cuantización GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por el usuario BoxyFit bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado del modelo Qwen de 35.505.251.456 parámetros totales con arquitectura Mixture-of-Experts (MoE, indicado por el sufijo A3B, que sugiere aproximadamente 3.000 millones de parámetros activos). El objetivo declarado es hacer que un modelo de 35B funcione en el hardware más común: una GPU de 8 GB de VRAM junto con 16 GB de RAM de sistema, de ahí el sufijo 8V16D.

La innovación principal es el formato de cuantización propietario FTQ (descrito como un "Trellis quant adaptativo"), que comprime el pool de expertos a 9,36 GiB frente a los 14,3 GiB de otras cuantizaciones del mismo modelo. Esto permite que el motor Strata mantenga el pool completo de expertos en RAM del sistema mientras la GPU aloja un "hot tier" con los expertos que cada prompt utiliza realmente. El repositorio ocupa 23,3 GB e incluye variantes FTQ y FIQ.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización orientada a hardware de consumo, y por otro ilustra las limitaciones de estas optimizaciones, que dependen de un motor específico (Strata) y no son directamente portables a otros runners. Para usuarios de llama.cpp, LM Studio u Ollama, el modelo funciona pero con prestaciones notablemente inferiores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el sufijo A3B del modelo base |
| Parámetros totales | 35.505.251.456 |
| Parámetros activos | aproximadamente 3.000 millones (inferido del sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | hasta 56.000 tokens en Strata; hasta 98.000 tokens en llama.cpp según las mediciones del autor |
| Tipos de cuantización | FTQ (Trellis adaptativo, ~Q2_0) y FIQ; el autor las compara con UD-IQ2_M, UD-IQ3_S e ISTA IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture-of-Experts, como indica el sufijo A3B (aproximadamente 3B de parámetros activos sobre 35,5B totales). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si incorpora innovaciones como decodificación especulativa nativa o atención lineal.

La contribución de esta publicación no es el entrenamiento sino la cuantización. El autor describe FTQ como una cuantización Trellis adaptativa que reduce el pool de expertos a 9,36 GiB. El diseño separa el modelo en dos niveles: un "hot tier" de expertos frecuentes que reside en VRAM (hasta 7,8 GiB en una RTX 3070 Ti) y el pool completo de expertos en RAM del sistema (12 GiB en la configuración medida). El motor Strata realiza decodificación especulativa con MTP-2 (multi-token prediction de 2 tokens), lo que explica parte de la ventaja de throughput frente a llama.cpp. La perplejidad en wikitext-2 reportada es de 7,547 para FTQ y 7,639 para FIQ, frente a 7,451 de UD-IQ3_S, 7,776 de UD-IQ2_M y 8,373 de ISTA IQ2_XS.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation, con soporte para prompts largos (hasta 56K-98K tokens según el motor).
- Razonamiento y conocimiento general: heredado del modelo base Qwen3.6-35B-A3B; no se detallan capacidades específicas en la información disponible.
- Generación de código y matemáticas: presumiblemente presente por el linaje Qwen, pero no confirmado en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas de Hugging Face está vacío.
- Modo thinking: no disponible.
- Visión o audio: no disponible; el pipeline es únicamente text-generation.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere despliegue en infraestructura de inferencia gestionada.

## Casos de uso

- Inferencia local en PC de gama media: el caso central de esta publicación. Un equipo con RTX 3070 Ti (8 GB) y 16 GB de RAM puede ejecutar un modelo de 35B MoE con el motor Strata a 26-31 t/s en contextos de 20K tokens, algo inviable con cuantizaciones estándar de mayor tamaño.
- Asistentes de chat de contexto largo en local: con 56K tokens de contexto en Strata o 98K en llama.cpp, permite mantener conversaciones multi-turno extensas o procesar documentos largos sin salir del equipo del usuario.
- Procesamiento de documentos en estaciones de trabajo sin GPU de datacenter: la combinación de RAM del sistema como almacén de expertos y VRAM como caché permite desplegar el modelo en portátiles o desktops con 16 GB de RAM, sin A100 ni H100.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones detalladas de throughput, prefill y perplejidad frente a UD-IQ2_M, UD-IQ3_S e ISTA IQ2_XS, lo que lo convierte en un banco de pruebas útil para estudiar el compromiso calidad/velocidad en cuantizaciones de 2 bits.
- Prototipado de aplicaciones con llama.cpp, LM Studio u Ollama: la variante FIQ funciona en estos runners con 14-15 t/s a 20K de contexto y 13,5 t/s a 98K, suficiente para desarrollar y validar flujos antes de migrar a hardware mayor.
- Despliegue en entornos con restricciones de memoria: en máquinas con solo 8 GB de RAM, el autor reporta que la variante para LM Studio/Ollama funciona a 14,7 t/s a 20K de contexto haciendo streaming desde disco, lo que permite usar el modelo en equipos de gama baja.
- Investigación sobre cuantización Trellis: el formato FTQ y las tablas de perplejidad asociadas sirven como referencia para estudiar técnicas de compresión adaptativa de expertos en modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3070 Ti (8 GB VRAM) con host de 16 GB de RAM, temperatura 0, prompts reales de clase 30K tokens. Formato: decode t/s / prefill t/s / tiempo de prefill.

| Modelo | 20K ctx | 56K ctx | 64K ctx | 98K ctx | VRAM (GiB) | RAM (GiB) | Descarga (GiB) | Perplejidad |
|---|---|---|---|---|---|---|---|---|
| 8V16D-FTQ (Strata) | 26,1/371/49s | 11,8/372/2,5m | — | — | 7,6 | 12 | 10,7 | 7,547 |
| 8V16D-FIQ (Strata) | 31,1/323/57s | 12,8/325/2,8m | — | — | 7,8 | 12 | 11,0 | 7,639 |
| 8V16D-FIQ (llama.cpp) | 14,8/331/1,0m | — | 14,0/318/3,3m | 13,5/312/5,0m | 2,5 | 14 | 11,0 | 7,639 |
| UD-IQ2_M (llama.cpp) | 14,7/328/1,0m | — | 13,7/315/3,3m | 13,3/310/5,0m | 2,6 | 14 | 10,7 | 7,776 |
| UD-IQ3_S (llama.cpp) | 14,4/258/1,3m | — | 11,3/249/4,2m | 10,9/245/6,3m | — | — | 14,3 | 7,451 |
| UD-IQ2_XXS (llama.cpp) | 35,1/936/24s | — | 3,0/522/2,0m | 2,7/481/3,2m | — | — | — | 8,696 |
| ISTA IQ2_XS (llama.cpp) | 2,6/507/1,0m | — | 1,8/400/2,6m | 1,4/347/4,5m | — | — | 7,8 | 8,373 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones de rendimiento y perplejidad realizadas por el autor, no evaluaciones de capacidad.

## Requisitos de hardware

- VRAM estimada: 7,6-7,8 GiB para las variantes FTQ/FIQ en Strata; 2,5 GiB para la variante FIQ en llama.cpp (con el resto del modelo en RAM).
- RAM del sistema: 12 GiB mínimo para velocidad plena con Strata bajo un límite estricto de memoria; 14 GiB para la variante llama.cpp a contextos largos. En máquinas de 16 GB, Windows retiene 3-4 GiB y Linux 1-2 GiB, por lo que el margen es ajustado.
- GPU recomendadas: el autor mide en RTX 3070 Ti (8 GB). Cualquier GPU con 8 GB o más de VRAM debería alojar el hot tier; no se aportan mediciones en A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Sí, en GPUs de 8 GB como la RTX 3070 Ti, siempre que se combine con suficiente RAM del sistema. En una máquina con solo 8 GB de RAM, la variante llama.cpp funciona a 14,7 t/s a 20K de contexto haciendo streaming desde disco.
- Opciones de despliegue: motor Strata (recomendado por el autor, con decodificación especulativa MTP-2), llama.cpp, LM Studio y Ollama. El comando de referencia es `strata --serve --native Qwen3.6-35B-A3B-8V16D-FTQ-Q2_0.gguf --max-context 56000 --mtp 2`.
- Latencia y throughput: 26-31 t/s de decodificación a 20K de contexto en Strata; 11,8-12,8 t/s a 56K. En llama.cpp, 14-15 t/s a 20K y 13,5 t/s a 98K. El prefill ronda 312-372 t/s, con tiempos de 49s a 2,5 minutos según contexto y motor.
- Nota sobre el motor: bajo un límite de 8 GiB de RAM ninguna variante de Strata arranca; el pool de expertos (9,36 GiB) debe caber en RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (wikitext-2) | Throughput 20K (llama.cpp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-8V16D (FIQ) | 35,5B totales / ~3B activos | 98K (llama.cpp) | 7,639 | 14,8 t/s | Apache 2.0 | GGUF en HF |
| Qwen3.6-35B-A3B UD-IQ2_M | mismo base | 98K | 7,776 | 14,7 t/s | Apache 2.0 | GGUF en HF |
| Qwen3.6-35B-A3B UD-IQ3_S | mismo base | 98K | 7,451 | 14,4 t/s | Apache 2.0 | GGUF en HF |
| Qwen3.6-35B-A3B ISTA IQ2_XS | mismo base | 98K | 8,373 | 2,6 t/s | Apache 2.0 | GGUF en HF |

La comparativa relevante es interna al mismo modelo base: distintas cuantizaciones del Qwen3.6-35B-A3B. Frente a UD-IQ2_M, la variante FIQ ofrece perplejidad ligeramente mejor (7,639 frente a 7,776) y throughput prácticamente idéntico en llama.cpp, con ventaja en Strata por el motor. Frente a UD-IQ3_S, la calidad es peor (7,639 frente a 7,451) pero el tamaño es menor (11,0 frente a 14,3 GiB) y el throughput a contextos largos es superior en llama.cpp (14,0 frente a 11,3 t/s a 64K). No se dispone de comparación con modelos de otros linajes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia del motor Strata: las mejores cifras (26-31 t/s) solo se obtienen con el motor propietario del autor. En llama.cpp, LM Studio u Ollama el rendimiento cae a 14-15 t/s, similar a otras cuantizaciones.
- Requisito estricto de RAM: el pool de expertos de 9,36 GiB debe caber en RAM del sistema. En máquinas de 16 GB con Windows, el margen es de apenas 1-2 GiB tras el overhead del sistema operativo; bajo un límite de 12 GiB algunas cuantizaciones de la competencia ni arrancan.
- Riesgo de degradación silenciosa en Ollama/LM Studio: estos runners mueven capas a CPU automáticamente cuando el contexto excede la VRAM y no avisan al usuario, lo que puede producir caídas de rendimiento no detectadas.
- Cuantización agresiva: con perplejidad de 7,5-7,6 en wikitext-2, es esperable cierta pérdida de calidad frente al modelo base en tareas de razonamiento complejo, código o matemáticas. No se aportan evaluaciones en benchmarks de capacidad para cuantificar esa pérdida.
- Idiomas no documentados: el campo de idiomas está vacío en Hugging Face; no hay confirmación del soporte multilingüe real de esta variante.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; deben asumirse los del modelo base Qwen3.6-35B-A3B, no evaluados aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base en el enlace proporcionado por el autor.
- Verificación de integridad: el autor publica hashes SHA256 para FTQ (03b48624…) y FIQ (307fce78…); es recomendable comprobarlos tras la descarga.
- Madurez del ecosistema: el formato FTQ y el motor Strata son específicos del autor; la portabilidad a otras herramientas no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoxyFit/Qwen3.6-35B-A3B-8V16D
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
