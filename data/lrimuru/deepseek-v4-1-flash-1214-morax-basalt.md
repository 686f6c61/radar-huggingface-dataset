# LRimuru/DeepSeek-V4.1-Flash-1214-MORAX-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-MORAX-Basalt es una cuantización experimental del modelo multimodal DeepSeek-V4.1-Flash-1214 publicada por el usuario LRimuru. El paquete aplica MORAX, un códec de pesos determinista y «weight-only» sobre los expertos enrutados del modelo base: 40 capas MoE con 384 expertos enrutados cada una (15.360 expertos y 46.080 matrices gate/up/down). Se distribuye en el formato Basalt, con el backbone, el proyector de visión, el speculative drafter, el tokenizer y la plantilla de chat del modelo original retenidos.

El interés de la ficha es doble: por un lado, documenta una técnica de compresión de expertos MoE a ~2,25 bits por peso combinando trellises PAIR1 de tabla fija, tasas variables por tile, selección por MSE sobre los pesos originales y compresión sin pérdida de metadatos de escalas y mapas. Por otro, es un caso ejemplar de resultados negativos publicados: el autor retiró el binario MORAX-2.25 tras detectar que reutilizaba escalas globales calculadas para n=28/1,75 bpw en lugar de buscarlas para n=36/2,25 bpw. En la comparación de modelo completo, MORAX obtuvo menor MSE de pesos (−20,88%) pero peor KLD (0,1282 frente a 0,1038), menor acuerdo top-1 (89,88% frente a 90,88%) y menor velocidad de decodificación (16,90 frente a 20,35 tok/s en decodificación simple).

El modelo no debe tratarse como un artefacto listo para producción: la propia model card indica que los experimentos «no establecieron una mejora de propósito general sobre STQ» y que el binario completo está retirado por una configuración de escalas subóptima.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, base DeepSeek-V4.1-Flash-1214; 40 capas MoE × 384 expertos enrutados |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Códec MORAX weight-only: trellises PAIR1 de tabla fija (alfabeto de 32, 34, 36, 38 y 40 palabras PAIR1 por tile), escalas por tile variables, medido a 2,257147 bpw en la carga enrutada; componentes no enrutados en FP16 nativos; Engram en MXFP8 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) según los metadatos de la model card |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un trasformer multimodal con backbone MoE: 40 capas con 384 expertos enrutados cada una, lo que suma 15.360 expertos y 46.080 matrices gate/up/down. Sobre ese backbone, MORAX sustituye el empaquetado de los expertos enrutados por un códec determinista que asigna a cada tile de pesos una tasa variable elegida desde un alfabeto de 32, 34, 36, 38 o 40 palabras PAIR1, con escalas globales buscadas por configuración y metadatos (escalas y mapas) comprimidos sin pérdida. La regla de codificación es idéntica para todos los expertos y no utiliza trazas de activación, frecuencias de routing, corpus de tareas ni objetivos de codificación. Los componentes no enrutados (backbone, proyector de visión, speculative drafter, tokenizer y chat template) se conservan en su precisión nativa; el bloque Engram mantiene sus datos MXFP8 originales. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica más destacable es metodológica más que de calidad final. El autor muestra que reemplazar el objetivo de empaquetado de STQ por un objetivo de MSE sobre los pesos originales mejora el MSE un 12,23% sobre una muestra de cuatro expertos (12 matrices), y que corregir la búsqueda de escalas de MORAX a n=36/2,25 bpw mejora su MSE un 1,967% respecto al paquete retirado, superando a STQ-MSE en un 0,475% con un payload empaquetado ligeramente menor. Todos los flujos corregidos pasaron validaciones de decodificación, escala exacta y límite de bytes.

## Capacidades

- Generación de texto y razonamiento multi-paso (heredados del modelo base DeepSeek-V4.1-Flash-1214, apoyándose en su speculative drafter).
- Procesamiento de imagen y texto (pipeline declarado `image-text-to-text`): el proyector de visión se conserva nativo y sin cuantizar.
- Capacidades de razonamiento denso con decodificación especulativa, medida en la model card (22,45 tok/s).
- Soporte multilingüe en inglés y chino según los metadatos.
- Carga eficiente en memoria mediante almacenamiento directo de Engram MXFP8 (`--ple-io direct`), sin volcado a SSD de expertos enrutados.
- Capacidades adicionales como tool calling, function calling o modo de pensamiento extendido no están documentadas en la información disponible; no se asumen.

## Casos de uso

- Investigación en cuantización de modelos MoE: permite reproducir el códec MORAX, su auditoría de configuración de escalas y la comparación controlada frente a STQ sobre un modelo de referencia de gran tamaño, con código y resultados brutos publicados en el repositorio.
- Evaluación de compromisos MSE frente a KLD en compresión: escenario donde el investigador necesita distinguir objetivos de compresión de pesos (MSE) de métricas de calidad reales (KLD, acuerdo top-1) y validar qué métrica predice mejor la degradación, usando este paquete como caso de estudio documentado.
- Despliegue en servidores con memoria heterogénea: las mediciones a 143,7 GiB de RAM + 29,6 GiB de VRAM (172,6 GiB combinados) con 0 bytes de spill a SSD sirven como referencia de ingeniería para presupuestar un nodo con 192 GiB de RAM y una GPU Blackwell de 32 GiB.
- Banco de pruebas para pipelines de decodificación especulativa: la comparativa entre decodificación simple (16,90 tok/s) y razonamiento denso con drafter (22,45 tok/s) sobre el mismo motor y reparto de expertos es útil para calibrar configuraciones de speculative decoding.
- Estudio de compresión de metadatos sin pérdida: el trabajo sobre escalas y mapas comprimidos (con mejora de 0,1296% en bytes y 0,002929 bpw en la carga enrutada frente a STQ) sirve como referencia para quien deba reducir el tamaño de cabeceras de empaquetados binarios propios.
- Experimento de multimodalidad con cuantización selectiva: al conservar el proyector de visión y el backbone nativos, el paquete sirve para estudiar cómo la cuantización de los expertos afecta a tareas de imagen-texto mientras el resto de la ruta permanece intacto.

## Benchmarks y rendimiento

Los datos publicados corresponden a la comparativa de modelo completo con el paquete retirado MORAX-2.25 frente a STQ-2.250bpw, usando la misma referencia nativa de DeepSeek y la misma ruta de decodificación del motor.

| Metrica | MORAX-2.25 (retirado) | STQ-2.250bpw |
|---|---:|---:|
| KLD en WikiText (menor es mejor) | 0,128237 | 0,103816 |
| Acuerdo top-1 (mayor es mejor) | 89,883% | 90,879% |
| Perplejidad | 2,71738 | 2,76281 |
| bpw de la carga enrutada (con todos los metadatos) | 2,257147 | 2,260076 |
| Tamano de la carga enrutada (GB) | 153,368 | 153,567 |
| Tamano del fichero del pack (GB) | 375,348 | 334,068 |
| MSE relativo de pesos | 0,050113984 | 0,063336486 |
| Coseno de pesos | 0,974656914 | 0,968196148 |
| Velocidad de decodificación simple (tok/s combinados) | 16,90 | 20,35 |
| Velocidad con razonamiento denso y drafter (tok/s) | 22,45 | 26,97 |
| RAM (GiB) | 143,677 | 143,984 |
| VRAM (MiB) | 29.574 | 29.416 |
| RAM + VRAM combinados (GiB) | 172,557 | 172,711 |
| Spill de expertos enrutados a SSD | 0 | 0 |

Experimento controlado de cuatro expertos (12 matrices):

| Comparativa de pesos, 12 matrices | MSE relativo (menor es mejor) | Coseno (mayor es mejor) | Bitrate |
|---|---:|---:|---:|
| STQ original ajustado por activaciones | 0,0561411 | 0,971961 | 2,26008 bpw |
| MORAX retirado, escalas n=28 en caché | 0,0500268 | 0,974700 | 2,25000 bpw empaquetados |
| STQ con objetivo de MSE sobre pesos | 0,0492769 | 0,975051 | 2,26007 bpw |
| MORAX con escalas n=36-MSE | 0,0490427 | 0,975172 | 2,25000 bpw empaquetados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. Las métricas de razonamiento del modelo completo se describen como «mixtas» sin cuantificar.

## Requisitos de hardware

- VRAM medida en el entorno de referencia: 29.574 MiB (MORAX retirado) frente a 29.416 MiB (STQ), sobre una GPU Blackwell de 32 GiB.
- RAM medida: 143,677 GiB, en un sistema de 192 GiB de RAM.
- Consumo combinado medido: 172,557 GiB de RAM + VRAM, con 0 bytes de spill de expertos enrutados a SSD gracias al almacenamiento directo de Engram MXFP8.
- No cabe en GPU de consumo individual: el paquete ocupa 375,4 GB en disco y requiere un nodo con al menos 192 GiB de RAM más una GPU de 32 GiB. No se proporcionan resultados para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: el repositorio se distribuye como biblioteca Basalt con el código fuente modificado y el paquete `.basalt`. No hay información sobre soporte en vLLM, llama.cpp, Ollama ni TGI; la decodificación especulativa está soportada por el speculative drafter nativo retenido en el paquete.
- Rendimiento medido: 16,90 tok/s en decodificación simple y 22,45 tok/s con razonamiento denso y drafter, en el motor y colocación de expertos del entorno de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (KLD WikiText) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MORAX-2.25 (este paquete, retirado) | Cuantización MoE de 2,25 bpw sobre DeepSeek-V4.1-Flash-1214 | No disponible | 0,128237 | MIT | Retirado por auditoría de escalas |
| STQ-2.250bpw (florian862-art) | Cuantización MoE de 2,250 bpw sobre DeepSeek-V4.1-Flash-1214 | No disponible | 0,103816 | No disponible | Publicado en Hugging Face |
| DeepSeek-V4.1-Flash-1214 (modelo base) | Backbone multimodal MoE nativo | No disponible | Referencia nativa | No disponible | No disponible |

La comparación relevante es, por tanto, frente a los otros empaquetados del mismo modelo base: MORAX gana en MSE de pesos (−20,88%), coseno y tamaño de la carga enrutada (−0,1296% en bytes), pero pierde en KLD, acuerdo top-1 y velocidad de decodificación, y su fichero completo es un 12,36% mayor (375,348 GB frente a 334,068 GB) por conservar Engram en MXFP8 nativo mientras STQ usa Q6_K. No se han identificado otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El binario MORAX-2.25 está retirado oficialmente: se empaquetó reutilizando escalas globales seleccionadas para n=28/1,75 bpw en lugar de buscarlas para n=36/2,25 bpw. Aunque el fichero era internamente consistente y pasó las comprobaciones de decodificación y hash, la configuración es subóptima para la tasa prevista.
- Los propios experimentos no establecen una mejora de propósito general sobre STQ: el resultado publicado es principalmente un conjunto de resultados negativos y de espacio de mejora en cuantización con pérdida y compresión sin pérdida de metadatos.
- Las métricas de calidad reales empeoran frente a STQ (KLD 0,128237 frente a 0,103816; top-1 89,883% frente a 90,879%), pese a la mejora en MSE de pesos, lo que advierte contra usar el MSE de pesos como único criterio de validación.
- El rendimiento medido es menor que el de STQ (16,90 frente a 20,35 tok/s en decodificación simple; 22,45 frente a 26,97 tok/s con drafter).
- Licencia MIT, sin restricciones conocidas de uso comercial, pero el estado experimental y el binario retirado desaconsejan uso en producción.
- Idiomas soportados limitados a inglés y chino según los metadatos; no hay evaluación de calidad en castellano.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas de razonamiento se describen como mixtas sin detalle.
- No se proporcionan datos sobre sesgos, longitud de contexto, número de parámetros ni composición del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LRimuru/DeepSeek-V4.1-Flash-1214-MORAX-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Baseline STQ-2.250bpw: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Resultados de MSE: `results/mse-objective-random.json` (en el repositorio del modelo)
- Registro del pack retirado: `results/pack.json` (en el repositorio del modelo)
- Contabilidad de compresión: `results/compression.json` (en el repositorio del modelo)
