# maternion/Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance

## Resumen
Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance es una cuantización comunitaria del modelo multimodal Muse-Glimmer 1.5 30B (INT4 QAD) de meta-models, empaquetada en el formato `.rad` de la librería Radiance para inferencia sobre hardware AMD. No es una publicación oficial de Meta: la ha producido el usuario maternion del Hub y su función es ofrecer una versión de peso reducido que mantenga una divergencia mínima respecto al checkpoint INT4 de referencia. El contenedor recomendado, IQ4R, ocupa 18,93 GiB, con el transformer a 4,75 bpw, un tower de visión en int8 y un assistant especulativo DFlash2 integrado.

El modelo cubre el pipeline image-text-to-text, por lo que admite entradas de imagen y texto, y añade soporte verificado de llamadas a herramientas con formato OpenAI. Su relevancia práctica radica en que permite ejecutar un modelo de 30B en cuantización de 4 bits con pérdida medida: la media de KLD frente a la referencia IQ8R es de 0,006003, con un 97,187 % de acuerdo en top-1 sobre 38.639 posiciones evaluadas y un incremento de perplejidad del 0,23 %.

Hay además dos contenedores alternativos: IQ5R (21,97 GiB, 0,003413 de KLD media) para sistemas con más VRAM u host offload, e IQ8R (34,04 GiB), la referencia casi sin pérdida. Las especificaciones de contexto, número de parámetros y datos de entrenamiento del modelo base no figuran en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) segun las etiquetas del repo; detalle de capas no disponible |
| Parametros totales | 30B segun el nombre del modelo; desglose no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R (4,75 bpw LM), IQ5R (U5/U6), IQ8R (rtn i8 group=256, FWHT rotado); tower de vision int8 en IQ4R/IQ5R y BF16 en IQ8R |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores Radiance `.rad` (contenedor único por variante) |

## Arquitectura y entrenamiento
El contenedor deriva del checkpoint `meta-models/Muse-Glimmer-1.5-30B-INT4`, entrenado con cuantización consciente (QAD) en 4 bits, empaquetado y con tamaño de grupo 256. La cadena de conversión documentada pasa por un GGUF `UD-Q4_K_XL` dinámico de Unsloth, del que se importan pesos y metadatos con correcciones de layout de Radiance. A partir de ahí se generan, sobre el mismo GGUF, una referencia IQ8R y los objetivos IQ4R e IQ5R; la comparación de KLD entre ellos aísla el error añadido por la cuantización y no mide la distancia respecto al modelo BF16 original.

Cada contenedor IQ4R combina un tronco computed-trellis U4/U5 por bandas, todas las K/V en U5, salidas de atención en U6 en las capas 48-51, embedding de tokens asimétrico en U6, visión en int8 y cabeza GPTQ en int8. IQ5R emplea U5 en las capas 0-26 y U6 en las 27-51, con trellis computed-MAD, `tcq=16`, rotación FWHT de 128 y runs de 512 filas en `ffn_gate_up` y `ffn_down`. IQ8R usa proyecciones IQ8R con `rtn codes=i8 group=256` y FWHT rotado, cabeza de salida int8 sin rotar, proyecciones DFlash2 y una cabeza draft de 2 bits.

Los tres ficheros comparten tokenizador, plantilla de chat parcheada, conjunto completo de fin de turno (`<|eot|>`) y configuración de assistant especulativo DFlash2. No figura información sobre número de tokens de entrenamiento, composición del dataset ni ajuste con RLHF/DPO.

## Capacidades
- Generación multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y el tower de visión está cuantizado en int8 (IQ4R/IQ5R) o mantenido en BF16 (IQ8R).
- Codificación y generación de código: el conjunto de evaluación incluye 8.513 posiciones del dominio `code`, con un acuerdo top-1 del 98,44 % en IQ4R respecto a la referencia.
- Razonamiento matemático: dominio `math` evaluado sobre 5.236 posiciones (98,43 % de top-1 en IQ4R).
- Llamadas a herramientas: se verifican tool calls con estilo OpenAI y follow-ups de resultados de herramientas, una vez aplicado el contenedor corregido con `<|eot|>`.
- Multilingüe: dominio `multilingual` evaluado sobre 7.850 posiciones (96,23 % de top-1 en IQ4R), aunque la lista formal de idiomas no está disponible.
- Decodificación especulativa: el assistant DFlash2 integrado permite speculative decoding.
- Capacidad de agente multi-paso: documentada indirectamente por el soporte de tool calling y de encadenamiento de resultados, sin pruebas específicas en la model card.

## Casos de uso
- Atención a cliente multimodal: el modelo acepta imagen y texto en el mismo turno y mantiene tool calling para consultar estado de pedidos o abrir incidencias; el contenedor IQ4R de 18,93 GiB se puede alojar en una única GPU de 24-32 GB con paralelismo y decodificación especulativa.
- Generación de código integrada en pipelines: el soporte verificado de tool calling con formato OpenAI y de follow-ups permite insertar el modelo en flujos de CI/CD que devuelvan parches, prueben tests y rellenen resultados.
- Asistentes sobre documentación técnica con imágenes: con el tower de visión en int8, IQ4R cubre capturas de diagramas o pantallas de error, un dominio donde el acuerdo top-1 de 96,30 % en `prose` frente a la referencia indica pérdida contenida.
- Resolución matemática asistida: el error de cuantización en `math` es el más bajo de la evaluación (KLD media 0,00194 en IQ4R), lo que lo hace apto para pipelines de problemas educativos o comprobación de cálculos con datos.
- Atención multilingüe: el repositorio declara dominio multilingüe evaluado (96,23 % de top-1 en IQ4R), utilizable en sistemas donde la ventana de contexto y los idiomas exactos no sean críticos.
- Servicio de inferencia en hardware AMD: al usar la librería Radiance, el contenedor está orientado a despliegue sobre aceleradores AMD; IQ4R cabe en un nodo con host offload si la VRAM es insuficiente y dispone de la cabeza draft de 2 bits para evitar latencia de prefill.
- Evaluación comparativa de cuantizaciones: los tres ficheros comparten tokenizador y plantilla, lo que facilita A/B testing de IQ4R frente a IQ5R e IQ8R con las mismas entradas.

## Benchmarks y rendimiento
La evaluación cubre 38.639 posiciones de siguiente token sobre 149 documentos fuera de entrenamiento, usando los top-512 tokens de la referencia más una cola combinada, con calibración y evaluación disjuntas, prefill i8 KV, sin decodificación especulativa y sin medios.

| Metrica | IQ8R (referencia) | IQ4R | IQ5R |
|---|---:|---:|---:|
| Mean KLD | 0 | 0.006003 | 0.003413 |
| Median KLD | 0 | 0.001137 | 0.000549 |
| p90 KLD | 0 | 0.012488 | 0.006617 |
| p95 KLD | 0 | 0.022168 | 0.012731 |
| p99 KLD | 0 | 0.070968 | 0.043545 |
| p99.9 KLD | 0 | 0.2969 | 0.1935 |
| p99.99 KLD | 0 | 1.4774 | 0.8785 |
| Max KLD | 0 | 2.3380 | 1.1498 |
| Top-1 agreement | 100 % | 97.187 % | 97.855 % |
| Perplexity | 6.1954 | 6.2094 (x1.0023) | 6.2017 (x1.0010) |

Desglose por dominio (IQ4R):

| Fuente | Posiciones | Mean KLD | Median | p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| code | 8,513 | 0.00466 | 0.000112 | 0.0711 | 98.44 % |
| hermes-fc-json | 11,881 | 0.00812 | 0.001210 | 0.1011 | 96.76 % |
| math | 5,236 | 0.00194 | 0.000586 | 0.0182 | 98.43 % |
| multilingual | 7,850 | 0.00624 | 0.002481 | 0.0617 | 96.23 % |
| prose | 5,159 | 0.00713 | 0.002538 | 0.0831 | 96.30 % |

Desglose por dominio (IQ5R): code 0,00233 / 98,85 % top-1; hermes-fc-json 0,00620 / 96,91 %; math 0,000983 / 98,85 %; multilingual 0,00237 / 97,83 %; prose 0,00284 / 97,40 %. El autor advierte que la cola agrupada puede subestimar la divergencia sobre el vocabulario completo y que estas cifras no miden precisión en tareas reales. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: IQ4R 18,93 GiB, IQ5R 21,97 GiB e IQ8R 34,04 GiB de pesos; hay que sumar KV cache y activaciones, no cuantificadas en la model card.
- GPU recomendadas: la librería Radiance está orientada a AMD; el repositorio no enumera modelos concretos, por lo que no se puede confirmar el soporte de tarjetas específicas.
- GPU consumer: IQ4R (18,93 GiB) no entra en tarjetas de 16 GB y queda justo en el límite de 24 GB; IQ5R requiere >22 GiB; IQ8R exige 48 GB o host offload.
- Opciones de despliegue: Radiance con contenedor `.rad` único y verificación con `rad-info --meta <file.rad>`; no se documentan conversiones a vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El contenedor incorpora DFlash2 con cabeza draft de 2 bits para decodificación especulativa; las evaluaciones citadas se hicieron sin ella.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance (este) | 30B | No disponible | KLD media 0.006003 frente a IQ8R; top-1 97.187 % | Apache-2.0 | Repositorio Hugging Face comunitario |
| Muse-Glimmer-1.5-30B-INT4 (base QAD) | 30B | No disponible | Referencia de cuantización; pesos 4 bits grupo 256 | No especificada en la información | Hugging Face, autor meta-models |
| Muse-Glimmer-1.5-30B-IQ5R-Conversion | 30B | No disponible | KLD media 0.003413; top-1 97.855 % | Apache-2.0 | Mismo repositorio comunitario |
| Muse-Glimmer-1.5-30B-IQ8R-Conversion | 30B | No disponible | Referencia casi sin pérdida; 34,04 GiB | Apache-2.0 | Mismo repositorio comunitario |

No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no hay información sobre sesgos conocidos.
- Alucinación: no hay evaluación de alucinación; los datos de KLD miden divergencia de distribución, no fidelidad factual.
- Contexto e idioma: no se documenta la ventana de contexto ni la lista de idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero el contenedor es una conversión comunitaria no oficial y el modelo base declara dos referencias con distinta procedencia (INT4 y assistant).
- Fin de turno: los contenedores publicados antes del 27/12/2026 carecen de metadatos `<|eot|>` y repiten llamadas a herramientas; hay que redescargar o aplicar `patch-rad-eot.py`.
- Contenedor mal etiquetado: el fichero actual IQ4R se llamó antes IQ5R; conviene verificar por tamaño y por los valores de KLD.
- Evaluación limitada: las cifras provienen de una única batería de 149 documentos y 38.639 posiciones; la cola agrupada puede subestimar el error real sobre el vocabulario completo y no se midió precisión en tareas.
- Hardware: la dependencia de Radiance y la orientación a AMD limitan las alternativas de despliegue habituales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/maternion/Muse-Glimmer-1.5-30B-IQ4R-QAT-Radiance
- Librería Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base INT4 QAD: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo BF16 original, referencia de arquitectura (no verificado como enlace directo): meta-models/Muse-Glimmer-1.5-30B
