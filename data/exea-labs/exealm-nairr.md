# exea-labs/exealm-nairr

## Resumen

ExeaLM es una familia de modelos de lenguaje base de investigación desarrollada por Exea Labs dentro del estudio de escalado del programa NAIRR Pilot, entrenada con horas de GPU H100 en el San Diego Supercomputer Center (Expanse). El repositorio `exea-labs/exealm-nairr` recoge los modelos finalizados del estudio y los baselines con los que se comparan, todos entrenados con los mismos datos, el mismo número de tokens y la misma receta, de modo que la comparación es entre diseños arquitectónicos y no entre presupuestos de entrenamiento.

Los modelos son pequeños (de 0,1B a 3B parámetros y de 0,4B a 11,2B tokens de entrenamiento) y son modelos base que continúan texto: no son asistentes conversacionales ni están ajustados para seguridad. Su relevancia radica en que evalúan variantes arquitectónicas concretas (capas de atención con compuerta, QK-norm, value residual, XSA y una capa TONN de circuitos de procesamiento de señales en la capa central, además de una fase de lectura en flujo de cuatro ventanas durante el último 20 % del entrenamiento) frente a baselines de estilo Qwen3.5 y Llama simple, con resultados medidos en bits por byte sobre 18 conjuntos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion con compuerta, QK-norm, value residual y XSA, mas una capa TONN (circuitos de procesamiento de senales) en la capa central |
| Parametros totales | Familia de 0,1B a 3B (variantes 100m, 250m, 500m, 3b) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible de forma explicita; los experimentos de flujo usan documentos de 4.096 tokens leidos como stream |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ExeaLM emplea un transformer con varias modificaciones en las capas de atención: compuerta en la atención, QK-norm, value residual y XSA, más una capa TONN (circuitos de procesamiento de señales buscados automáticamente) situada en la capa central. Durante el último 20 % del entrenamiento, el modelo lee flujos de cuatro ventanas, lo que le permite recordar texto visto más allá de una ventana. El repositorio incluye variantes de control: `exealm_nostream_` (sin fase de flujo), `exealm_mix20_` y `exealm_mix40_` (mezcla de flujos solo con ventanas), `strongllama_` (misma atención en todas las capas y sin capa TONN), `qwen_` (construcción propia del diseño Qwen3.5 con Gated DeltaNet en 3 de cada 4 capas y atención con compuerta y QK-norm en la cuarta) y `llama_` (Llama simple).

Los tamaños entrenados van de 0,1B a 3B parámetros con entre 0,4B y 11,2B tokens (ratios de 4,1x, 20x y 111x tokens por parámetro, con semillas s0 a s2). El par de 3B final se entrenó durante 45.688 pasos y 11,2B tokens por modelo con una semilla, y su entrenamiento tardó 91,7 horas en cuatro H100 frente a 84,8 horas del modelo de estilo Qwen3.5. También se probó destilación (30 % de los tokens de preentrenamiento escritos por Qwen3.5-9B-Base, sin ganancia a 0,1B) y post-entrenamiento con una biblioteca destilada y recuperación por búsqueda de palabras clave (BM25), además de pruebas de agentes que comparten un tablero.

## Capacidades

- Generación de texto y continuación de documentos en inglés y japonés.
- Modelo base sin ajuste conversacional: no está entrenado como asistente ni para seguir instrucciones complejas.
- Lectura de documentos largos como flujo de ventanas, con recuperación de texto visto más de una ventana atrás (hasta un 14 %, 12 % y 12 % más de recuerdo que el modelo de estilo Qwen3.5 a 0,1B, 0,25B y 0,5B respectivamente).
- Capacidad de responder preguntas tras leer una entrada de biblioteca recuperada por BM25 (variantes `ragpost_*`).
- Rendimiento destacado en código escrito por personas (bits por byte un 5,4 % menores en BigCodeBench y un 4,6 % menores en DS-1000 en el par de 3B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: existen pruebas experimentales de agentes que comparten un tablero (`boardpost_`), pero no se documenta soporte general de agentes.
- Modo de razonamiento (thinking), visión o audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas de atención: comparar el efecto de la capa TONN, la fase de flujo y la mezcla de ventanas frente a baselines de estilo Qwen3.5 y Llama con los mismos datos y tokens, usando los modelos de 0,1B a 0,5B como banco de pruebas económico.
- Recuperación aumentada con biblioteca (RAG) en dominios de investigación: las variantes `ragpost_*` leen una entrada recuperada por BM25 antes de responder; el ExeaLM de 0,1B baja de 1,645 a 0,590 bits por byte en preguntas de investigación retenidas, y el de 0,5B alcanza 0,282 con la biblioteca v2.
- Evaluación de modelos base en código: medir bits por byte sobre BigCodeBench y DS-1000 para estudiar cómo el diseño de atención afecta la modelización de código humano, con mejoras del 4,4 % al 8,5 % frente al baseline de estilo Qwen3.5 según tamaño.
- Estudio de memoria de largo alcance: usar los modelos entrenados con fase de flujo para medir recuperación de texto más allá de una ventana (pass key, recuerdo de texto) en documentos de 4.096 tokens.
- Docencia y experimentación académica: modelos pequeños (0,1B a 0,5B) que caben en GPU de consumo y permiten reproducir el estudio de escalado con la receta de datos publicada en `exea-labs/exealm-pretrain`.
- Análisis de destilación y post-entrenamiento: comparar el efecto de sustituir un 30 % de tokens por salidas de Qwen3.5-9B-Base o de aplicar 3.000 pasos de post-entrenamiento con biblioteca (197M tokens) sobre el mismo par de modelos congelados en el mismo punto.
- Línea base para investigación en agentes multi-agente: las variantes `boardpost_` permiten estudiar agentes que comparten un tablero común sobre modelos pequeños controlados.

## Benchmarks y rendimiento

Bits por byte en 18 conjuntos retenidos (menor es mejor, media de 3 semillas):

| Modelo | ExeaLM | Estilo Qwen3.5 | Llama simple |
|---|---|---|---|
| 0,1B, ventanas leidas solas | 1,157 | 1,190 | 1,200 |
| 0,25B, ventanas leidas solas | 1,014 | 1,026 | 1,041 |
| 0,1B, documentos de 4.096 tokens como flujo | 1,096 | 1,157 | 1,584 |
| 0,25B, documentos de 4.096 tokens como flujo | 0,955 | 0,997 | 1,185 |

Otros resultados publicados en la model card:

| Prueba | ExeaLM | Baseline |
|---|---|---|
| Par 3B final, 17 de 18 conjuntos leidos solos | 0,773 | 0,778 (Qwen3.5-style) |
| Par 3B final, 18 conjuntos como documentos largos | 0,711 | 0,738 (Qwen3.5-style) |
| Pass key con documento dado (3B) | 0,232 | 0,065 (Qwen3.5-style) |
| BigCodeBench bits por byte (3B) | 5,4 % menor | Qwen3.5-style |
| DS-1000 bits por byte (3B) | 4,6 % menor | Qwen3.5-style |
| 0,5B con 10B tokens, 18 conjuntos leidos solos | 0,850 | 0,853 (Qwen3.5-style) |
| 0,5B con 10B tokens, como flujo | 0,791 | 0,817 (Qwen3.5-style) |
| 0,5B con biblioteca v2, preguntas de investigacion | 0,282 | 0,700 sin biblioteca / 0,171 con biblioteca (Qwen3.5-9B-Base) |
| 3B con post-entrenamiento de biblioteca | 0,239 | 0,258 (Qwen3.5-style) |
| SciQ closed-book tras post-entrenamiento (0,5B) | 0,818 (desde 0,685) | no disponible |
| ARC-Easy tras post-entrenamiento (0,5B) | 0,455 (desde 0,396) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamaño, 0,1B a 0,5B caben en cualquier GPU de consumo en fp16/bf16, y 3B requiere aproximadamente 6-7 GB en bf16 (estimación orientativa, no publicada).
- GPU recomendadas: el entrenamiento se realizó en cuatro H100; para inferencia de los modelos pequeños basta una RTX 4090 o inferior.
- Cabe en GPU de consumo: sí, las variantes de 0,1B a 0,5B; la de 3B también en bf16 con una GPU de 8 GB o más.
- Opciones de despliegue: no disponible; el repositorio distribuye pesos en safetensors, y la model card solo documenta el uso con el código de GitHub (incluida la búsqueda BM25 para las variantes con biblioteca).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits por byte, 18 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExeaLM (3B final) | 3B | No disponible (documentos de 4.096 tokens en flujo) | 0,773 leido solo; 0,711 como documento largo | Apache 2.0 | Hugging Face (exea-labs/exealm-nairr) |
| Qwen3.5-style (construccion propia) | 3B | No disponible | 0,778 leido solo; 0,738 como documento largo | Apache 2.0 (mismo repo) | Hugging Face (exea-labs/exealm-nairr) |
| Llama simple (baseline propio) | 0,1B-0,25B | No disponible | 1,200 / 1,041 (ventanas solas) | Apache 2.0 (mismo repo) | Hugging Face (exea-labs/exealm-nairr) |
| Qwen3.5-9B-Base | 9B | No disponible | 0,700 sin biblioteca / 0,171 con biblioteca v2 en preguntas de investigacion | No disponible en la informacion | No disponible en la informacion |

Nota: los baselines de estilo Qwen3.5 y Llama del repositorio son construcciones propias entrenadas con la misma receta, no los modelos oficiales de esos nombres. Qwen3.5-9B-Base supera claramente a los modelos de 0,5B y 3B de ExeaLM en preguntas de investigación y código escritas por personas (QASPER, PubMedQA, BigCodeBench, DS-1000).

## Limitaciones y advertencias

- Son modelos base que continúan texto: no son asistentes conversacionales y no están ajustados para seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; al ser modelos base pequeños, la generación libre puede ser incoherente.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: solo inglés y japonés; la longitud de contexto no está documentada de forma explícita y los experimentos de flujo se limitan a documentos de 4.096 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos no están diseñados ni validados para producción.
- El baseline de atención fuerte (`strongllama_`) iguala de cerca a ExeaLM en ventanas leídas solas, por lo que parte de la ventaja se debe a la fase de flujo y no solo a la arquitectura.
- La destilación con Qwen3.5-9B-Base no mostró ganancia a 0,1B.
- Los resultados de 3B y de 0,5B con 10B tokens son de una sola semilla; las cifras de 0,1B a 0,5B usan 2 o 3 semillas.
- En el post-entrenamiento de biblioteca, 9 de las 4.548 preguntas de SciQ y ARC comparten alguna ventana de 13 tokens con los datos de post-entrenamiento, lo que puede inflar ligeramente esos resultados.
- El modelo de 0,5B con biblioteca v2 queda por detrás de Qwen3.5-9B-Base en preguntas escritas por personas, aunque la comparación no es de igual cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/exea-labs/exealm-nairr
- Repositorio GitHub (rama nairr): https://github.com/exea-labs/ExeaLM/tree/nairr
- Resultados del estudio (results/expanse/README.md): https://github.com/exea-labs/ExeaLM/tree/nairr/results/expanse/README.md
- Dataset de preentrenamiento: https://huggingface.co/datasets/exea-labs/exealm-pretrain
- Notas de investigación: https://blog.exealabs.org
