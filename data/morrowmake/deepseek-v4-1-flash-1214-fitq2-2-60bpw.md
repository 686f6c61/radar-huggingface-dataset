# Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw es una cuantización de precisión mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Morrowmake mediante su herramienta FITQ 2.0. El checkpoint cuantizado incluye el modelo de texto, un componente de visión (0,34 GiB en pesos GPU) y un drafter MTP (26,50 GiB), lo que indica una arquitectura multimodal imagen-texto-a-texto con decodificación especulativa integrada. El repositorio ocupa 358,9 GB en disco repartidos en 54 shards y declara 99.471.996.564 parámetros en los metadatos del Hub.

La propuesta es reducir el modelo base a una media de 2,60 bits por peso mediante códigos FITQ de distinta precisión (de 0,75 a 6,00 bpw según el tensor), usando además una tabla de búsqueda Engram comprimida a 6 bits que reside en RAM del host y no en VRAM. El objetivo es ejecutar un modelo de casi 100.000 millones de parámetros en un único nodo sin perder fidelidad distribucional: el autor reporta una KL forward agrupada de 0,01679 y un acuerdo top-1 del 96,26 % frente al BF16 exacto.

Es relevante ahora porque demuestra que la cuantización de baja precisión por tensor, combinada con cuantización dinámica de activaciones A8 en bloques de 128, permite servir modelos de esta escala con TP=1 y un incremento de perplexidad de solo el 0,25 %. Para desarrolladores e investigadores ofrece una alternativa documentada y verificable a las cuantizaciones uniformes de 2 o 3 bits, aunque exige una cantidad de memoria de host muy elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (identificador deepseek_v41; transformer multimodal con drafter MTP y tablas Engram) |
| Parametros totales | 99.471.996.564 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación incluye documentos de 16K bajo la categoría long_context) |
| Tipos de cuantizacion | FITQ 2.0 de precisión mixta, media de 2,60 bpw; códigos fq0p75, fq1, fq1p25, fq1p5, fq1p75, fq2, fq2p5, fq3, fq3p5, fq4, fq5, fq5p5, fq6 y plain8; activaciones A8 dinámica en bloques de 128; tablas Engram en packedrow (fq6) a 6 bits en RAM de host |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards) |
| Almacenamiento en disco | 334,22 GiB (358,9 GB) |
| Pesos en GPU | 195,41 GiB totales (168,56 GiB de texto + 0,34 GiB de visión + 26,50 GiB de drafter MTP) |
| Tablas en RAM de host | 138,76 GiB (packedrow fq6) |
| Compatibilidad de tensor parallelism | TP=1 nativa |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, no un entrenamiento nuevo, por lo que los datos de preentrenamiento, la composición del dataset y el uso de RLHF o DPO no aparecen en la información disponible. Lo que sí se documenta es la estructura de la exportación: 54 shards safetensors con 168,56 GiB de pesos de texto en GPU, 0,34 GiB de pesos de visión y 26,50 GiB de un drafter MTP que habilita decodificación especulativa en el propio paquete. También incorpora tablas de búsqueda Engram de 138,76 GiB que se cargan en la memoria del host en lugar de la VRAM.

La innovación técnica está en el esquema FITQ 2.0. En lugar de aplicar una precisión uniforme, asigna un código de bits a cada tensor o grupo de tensores: el grueso del modelo usa fq2p5 (36,1 % del peso) y fq3 (34,8 %), con un 10,0 % en fq2 y solo un 1,3 % por encima de 4 bpw. Esta asignación se valida con un benchmark propio de 84 documentos disjuntos en 8 dominios (72 de 4K y 12 de 16K, 90.115 tokens evaluados, batch_size=1, sin solapamiento de calibración), frente al BF16 exacto. La técnica de activaciones A8 dinámica en bloques de 128 y la máscara KL automática completan el pipeline de cuantización.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text y el paquete incluye pesos de visión, por lo que acepta imágenes junto a texto como entrada.
- Conversación y chat: etiquetado como conversational; la evaluación de cuantización cubre un dominio de chat específico.
- Razonamiento y conocimiento STEM: el benchmark de fidelidad incluye un dominio stem con 17.092 tokens puntuados, el segundo más grande.
- Generación de código: dominio code evaluado con el mejor resultado relativo (KL forward 0,00426 y acuerdo top-1 del 98,69 %).
- Salidas estructuradas: dominio structured con KL forward 0,00510 y acuerdo top-1 del 98,70 %.
- Flujos agénticos: dominio agentic evaluado con 10.969 tokens, con acuerdo top-1 del 96,89 %.
- Contexto largo: validado en documentos de 16K con acuerdo top-1 del 96,37 %.
- Multilingüismo: existe un dominio multilingual en la evaluación, aunque la lista de idiomas no está publicada.
- Decodificación especulativa: incluye un drafter MTP de 26,50 GiB que puede acelerar la generación.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Despliegue en un único nodo con tensor parallelism igual a 1: el checkpoint está construido para TP=1, de modo que puede servirse en una configuración de una sola GPU o nodo sin sharding de tensor, simplificando la operación frente a los despliegues TP=8 habituales en modelos de casi 100.000 millones de parámetros.
- Atención al cliente multimodal: con entrada de imagen y texto y ancho de contexto suficiente para documentos de 16K, el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o documentación y el modelo responde con contexto acumulado.
- Asistencia a programación en repositorios: el dominio code es el de mejor fidelidad tras la cuantización (98,69 % de acuerdo top-1, incremento de perplexidad del 0,18 %), lo que lo hace adecuado para autocompletado y revisión de código en pipelines de CI/CD.
- Extracción y transformación de datos estructurados: el dominio structured mantiene un acuerdo top-1 del 98,70 % y un ΔPPL del −0,24 %, útil para generación de JSON, informes y reconciliación de registros.
- Análisis de documentos largos: la evaluación valida casos de 16K con acuerdo top-1 del 96,37 %, apto para resumen y extracción sobre contratos o informes de varias decenas de miles de tokens.
- Investigación en cuantización: el paquete publica el desglose por dominio, los códigos por tensor y el script de verificación, por lo que sirve como punto de partida reproducible para estudiar el impacto de la precisión mixta en modelos de gran escala.
- Servicio de chat multilingüe: el dominio multilingual presenta el segundo mayor incremento de perplexidad (+0,81 %) pero mantiene un 96,21 % de acuerdo top-1, suficiente para atención en varios idiomas con un único checkpoint.
- Reducción de huella en VRAM frente al BF16: pasar a 195,41 GiB de pesos en GPU permite liberar alrededor de dos tercios del espacio que ocuparía el modelo en BF16, siempre que se disponga de la memoria de host necesaria para las tablas Engram.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación de fidelidad de la cuantización frente al modelo BF16 exacto con `fitq eval`, no a benchmarks clásicos como MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks de tareas en la información disponible.

| Metrica | Valor |
|---|---|
| KL geometrica por dominio | 0,01146 (núcleo de 7 dominios: 0,01048) |
| KL forward agrupada | 0,01679 (macro por documento: 0,01637; macro por dominio: 0,01515) |
| KL reverse agrupada | 0,01702 |
| Acuerdo top-1 | 96,26 % |
| Acuerdo top-5 | 99,93 % |
| Volteos de alta confianza (p ≥ 0,90) | 14 / 58.771 (0,024 %) |
| Perplejidad (BF16 → FITQ 2.0) | 1,974 → 1,979 (+0,25 %) |

| Dominio | Documentos | Tokens puntuados | KL forward | Acuerdo top-1 | ΔPPL |
|---|---:|---:|---:|---:|---:|
| code | 10 | 7.322 | 0,00426 | 98,69 % | +0,18 % |
| structured | 10 | 5.068 | 0,00510 | 98,70 % | −0,24 % |
| stem | 10 | 17.092 | 0,00647 | 97,92 % | +0,08 % |
| agentic | 11 | 10.969 | 0,01012 | 96,89 % | +0,14 % |
| long_context (16K) | 12 | 11.420 | 0,01300 | 96,37 % | +0,56 % |
| multilingual | 10 | 15.724 | 0,01728 | 96,21 % | +0,81 % |
| chat | 11 | 7.591 | 0,02133 | 94,20 % | −0,04 % |
| raw_anchor | 10 | 14.929 | 0,04367 | 92,90 % | +0,02 % |

## Requisitos de hardware

- VRAM para pesos: 195,41 GiB repartidos en 168,56 GiB de texto, 0,34 GiB de visión y 26,50 GiB de drafter MTP. A esto hay que añadir la caché KV y las activaciones, no cuantificadas en la información disponible.
- Memoria de host: 138,76 GiB adicionales en RAM para las tablas Engram comprimidas a 6 bits, que no ocupan VRAM.
- GPU recomendadas: no disponibles. Con 195,41 GiB de pesos en GPU no cabe en ninguna tarjeta de consumo; requiere memoria agregada de varios aceleradores o nodos con esa capacidad, y el checkpoint solo declara compatibilidad nativa con TP=1.
- Cabeza en GPU de consumo: no. En una RTX 4090 (24 GB) no entra ni la décima parte de los pesos de texto.
- Opciones de despliegue: la información proporcionada solo referencia la herramienta FITQ (`fitq verify`, `fitq eval`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: no disponibles. Existe un drafter MTP integrado orientado a decodificación especulativa, pero no se publican cifras de tokens por segundo ni latencia.
- Mejora opcional de calidad: sustituir las tablas Engram de 6 bits por las versiones sin comprimir del modelo base o reconvertir con `--table exact`, siempre que la RAM del host lo permita.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw (este) | 99,47 B | FITQ 2.0, media 2,60 bpw | MIT | Repo público, 241 descargas, 8 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 99,47 B (metadatos) | BF16 exacto | no disponible en la información | Modelo base oficial en Hugging Face |
| Cuantizaciones uniformes del mismo base (a 2 o 3 bpw) | no disponible | no disponible | no disponible | no disponible en la información |

La comparativa se limita al propio modelo base y a la hipótesis de cuantizaciones uniformes, para las que no se han encontrado datos publicados en la información disponible. No se dispone de alternativas de terceros de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización, no un modelo entrenado: hereda las limitaciones, sesgos y capacidad de alucinación del modelo base, que no se documentan en la información proporcionada.
- La mayor degradación se concentra en el dominio raw_anchor (KL forward 0,04367, acuerdo top-1 del 92,90 % y 13 de los 14 volteos de alta confianza), es decir, texto sin formato estructural. El chat es el dominio con menor acuerdo top-1 (94,20 %).
- Las tablas Engram se han comprimido a 6 bits únicamente para caber en los límites de RAM del autor; el propio autor recomienda sustituirlas por las versiones sin comprimir si el host tiene memoria suficiente.
- El requisito conjunto de 195,41 GiB en GPU y 138,76 GiB en RAM de host limita el despliegue a infraestructura de gama alta; no es viable en estaciones de trabajo de consumo.
- No se documenta la longitud de contexto real del modelo ni la lista de idiomas soportados, solo que se han evaluado muestras de 16K y de varios idiomas.
- Aunque la licencia del repositorio es MIT, la licencia y las restricciones de uso comercial del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no aparecen en la información disponible y deben verificarse antes de un uso en producción.
- Los números de calidad publicados proceden de un benchmark propio del autor (`default_eval`, 84 documentos y 90.115 tokens) sin solapamiento de calibración; no equivalen a una evaluación externa de tareas.
- El drafter MTP añade 26,50 GiB de pesos: si no se desea decodificación especulativa, conviene comprobar si puede omitirse para reducir el consumo de memoria.
- La compatibilidad con motores de inferencia habituales no está declarada, por lo que la integración en producción requiere validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta FITQ: https://github.com/Morrowmake/fitq
