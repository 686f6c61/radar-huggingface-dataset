# florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp

## Resumen

DeepSeek-V4.1-Flash-1214 STQ-Exp es una cuantizacion experimental en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario florian862-art. El paquete emplea una asignacion de bits por experto (STQ, "PAIR1" v8) que reduce el peso activo a 109,4 GiB (107,04 GiB con `--spec 0`), un tamano verificado para ejecutarse en una unica NVIDIA DGX Spark con 128 GB de memoria unificada (GB10) y en equipos de escritorio con 96-128 GB de RAM y una GPU de 16 GB o mas.

El modelo base es un Mixture-of-Experts multimodal (image-text-to-text) con backbone denso en MXFP8/BF16 y 40x384 expertos enrutados. La cuantizacion aplica una tasa media de 1,550 bpw a los expertos (rango de 1,125 a 2,625 bpw) con un enfoque deliberado: preserva alta precision en codigo, razonamiento, matematicas, tool calling agentico y salida estructurada, mientras comprime mas los expertos especializados en CJK (zh/ja/ko), espanol, frances y ruso.

Es relevante porque permite desplegar un modelo de la categoria de DeepSeek-V4.1 en hardware de gama compacta, con benchmarks de velocidad medidos por la comunidad (pp32768 = 1.226 t/s, tg struct = 61,2 t/s) y validaciones de calidad frente a la variante superior de 1,750 bpw (122,1 GiB). El paquete incluye ademas un borrador especulativo DSpark opcional, un proyector de vision BF16 dinamico y una tabla Engram de 150,21 GiB transmitida directamente desde SSD NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con backbone denso en MXFP8/BF16 y 40x384 expertos enrutados |
| Parametros totales | No disponible (el repositorio ocupa 286,5 GB en disco) |
| Parametros activos | No disponible (40x384 expertos enrutados, media 1,5500 bpw) |
| Longitud de contexto | Hasta 32768 tokens verificados en pruebas (pp32768) |
| Tipos de cuantizacion | STQ "PAIR1" v8 por experto, entre 1,125 y 2,625 bpw (media 1,5500 bpw); expertos densos nativos MXFP8/BF16; borrador especulativo Q8_0; tabla Engram Q6_K; proyector de vision BF16 |
| Idiomas soportados | Ingles y chino (tags); la model card menciona fluidez en 6 idiomas, incluidos aleman, espanol, frances y ruso, con mayor KLD en los cuatro ultimos |
| Licencia | MIT |
| Formato de pesos | Contenedor `.basalt` v2 (`basalt`); libreria Python `basalt`; pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer multimodal MoE con backbone denso servido en MXFP8/BF16 (atencion, expertos compartidos, embeddings y `lm_head` se conservan nativamente). Sobre este modelo, la cuantizacion STQ asigna una tasa de bits distinta por experto segun su relevancia de dominio: los expertos prioritarios para codigo, razonamiento y agentes se mantienen en cotas altas (hasta 2,625 bpw), mientras que los especializados en CJK, espanol, frances, ruso y trivia enciclopedica poco frecuente bajan hasta 1,125 bpw. Este esquema de bitrate mixto esta soportado en la rama `main` actual de Basalt.

El pack incluye componentes adicionales: un borrador especulativo DSpark en Q8_0 (32/128 expertos, 2,40 GiB activos, desactivable con `--spec 0`), un proyector de vision BF16 (0,91 GiB en disco, cargado dinamicamente con `--vision dynamic` solo durante la codificacion de imagen) y una tabla Engram Q6_K de 768M filas (150,21 GiB en disco) que se transmite directamente desde NVMe con `--ple-io direct` y no consume RAM. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto, razonamiento, matematicas y logica con foco prioritario en calidad para codigo y cadenas multi-turno agenticas.
- Soporte de tool calling y function calling para flujos agenticos, segun la model card.
- Salida estructurada y JSON preservada como area de alta precision.
- Capacidades multimodales (image-text-to-text) con proyector de vision BF16 cargado bajo demanda.
- Decodificacion especulativa mediante el borrador DSpark, que eleva el throughput en generacion estructurada (61,2 t/s, 97,4% de aceptacion DSpark).
- Multilingue: ingles y chino segun tags; aleman y otros idiomas europeos con fluidez declarada, aunque con mayor KLD en CJK, espanol, frances y ruso.

## Casos de uso

- Asistencia de programacion en local: la cuantizacion preserva alta precision en codigo, de modo que el modelo puede integrarse en un IDE o CLI con tool calling y salida estructurada sobre un equipo DGX Spark o un PC con 96-128 GB de RAM, sin depender de API externa.
- Agentes multi-paso con tool calling: el modelo mantiene calidad agentica en 84 conversaciones multi-dominio priorizadas (0,0742 KLD, 92,95% Top-1 frente a la variante superior), adecuado para automatizacion con llamadas a funciones y bucles de razonamiento largos.
- Generacion de JSON y salidas estructuradas: el dominio de salida estructurada se conserva deliberadamente, por lo que resulta apto para validacion de esquemas, extraccion de campos y pipelines de datos.
- Analisis de imagenes en entornos compactos: el proyector de vision se activa dinamicamente solo durante la codificacion de imagen, permitiendo despliegues image-text-to-text en equipos de 96-128 GB de RAM sin coste permanente de VRAM.
- Investigacion y experimentacion con cuantizacion extrema: los desarrolladores pueden reproducir las mediciones KLD y los gates de calidad (6/6 PASS) entre niveles bpw, comparando 1,550 con 1,750 v2 y superiores.
- Despliegue en DGX Spark GB10: el paquete se ajusto para 109,4 GiB activos en 128 GB de memoria unificada, con 100% de acierto de VRAM y 0% de spill, lo que permite servir el modelo continuamente en una sola unidad.
- Evaluaciones de razonamiento y matematicas en castellano: aunque el idioma tiene mayor KLD, la model card indica fluidez y ausencia de bucles en pruebas en vivo, suficiente para tareas internas o prototipos con validacion humana.

## Benchmarks y rendimiento

La model card no publica resultados tipo MMLU, HumanEval o GSM8K. Si se informa de mediciones de calidad KLD y de rendimiento de inferencia verificadas por la comunidad:

| Medicion | STQ-1.750bpw-v2 (122,1 GiB) | STQ-1.550bpw-Core (109,4 GiB) | Delta |
|---|---:|---:|---:|
| Panel multi-dominio (96 convs, 6 dominios) | 0,0735 KLD, 93,11% Top-1 | 0,0923 KLD, 92,35% Top-1 | 1,25x KLD |
| Panel priorizado (84 convs, excl. multi) | 0,0647 KLD, 93,41% Top-1 | 0,0742 KLD, 92,95% Top-1 | 1,15x KLD (-0,47 pp) |

Datos de rendimiento en una DGX Spark GB10 de 128 GB UMA: pp32768 = 1.226 t/s, tg struct = 61,2 t/s (97,4% DSpark), tg conv = 29,4 t/s, 100% de acierto de VRAM, 0% de spill y 6/6 gates de calidad y estabilidad aprobados.

| Componente | RAM/UMA activa | Tamano en disco |
|---|---:|---:|
| Backbone denso nativo MXFP8/BF16 | 8,32 GiB | 9,55 GiB |
| Expertos enrutados STQ 1,550 bpw (40x384) | 98,72 GiB | 98,72 GiB |
| Borrador especulativo DSpark Q8_0 (32/128 exp) | 2,40 GiB | 7,41 GiB |
| Proyector de vision BF16 | 0 GiB en reposo | 0,91 GiB |
| Tabla Engram Q6_K (768M filas) | 0 GiB (streaming NVMe) | 150,21 GiB |
| Total | 109,44 GiB (107,04 GiB con `--spec 0`) | 266,828 GiB |

## Requisitos de hardware

- VRAM/RAM activa: 109,44 GiB con DSpark activo; 107,04 GiB con `--spec 0`. El repositorio en disco ocupa 286,5 GB.
- Target principal: una NVIDIA DGX Spark (GB10, 128 GB UMA), validada con 100% de acierto de VRAM y 0% de spill.
- PCs compactos: equipos con 96-128 GB de RAM y GPU discreta de 16 GB o mas, donde la variante superior de 122,1 GiB queda justa.
- No cabe en GPUs de consumo por si solo: el tamano activo supera ampliamente los 16-24 GB de una RTX 4090; el despliegue viable es con memoria del sistema como almacen de expertos.
- Opciones de despliegue: motor Basalt (requiere compilacion de la rama `main` actual o una release futura); flags relevantes `--spec 0`, `--vision dynamic` y `--ple-io direct`.
- Latencia y throughput: pp32768 = 1.226 t/s, tg struct = 61,2 t/s, tg conv = 29,4 t/s en GB10.
- Almacenamiento: el contenedor `.basalt` v2 de 266,828 GiB debe residir en SSD NVMe, ya que la tabla Engram se transmite en streaming.

## Comparativa con modelos similares

| Modelo | Tamano activo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp (este) | 109,4 GiB | 32768 tokens verificados | 0,0923 KLD (panel completo); tg struct 61,2 t/s en GB10 | MIT | Hugging Face, 383 descargas |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt 1.750bpw-v2 | 122,1 GiB | No disponible | 0,0735 KLD (panel completo) | MIT (segun repo del autor) | Hugging Face |
| Tiers superiores STQ (2.250 / 2.750 / 3.250 bpw) | No disponible | No disponible | No disponible | MIT (segun repo del autor) | Hugging Face |
| DeepSeek-V4.1-Flash-1214 original | No disponible | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- Compresion deliberada en CJK (zh/ja/ko), espanol, frances, ruso y trivia enciclopedica: el KLD es mayor que en la variante de 1,750 bpw; la model card declara fluidez y ausencia de bucles, pero la fidelidad en esos idiomas esta comprometida.
- El panel completo empeora un 25% en KLD respecto a 1.750bpw-v2 (0,0923 frente a 0,0735); el panel priorizado empeora un 15%.
- Requiere una build reciente de Basalt `main` con soporte para tasas inferiores a 24 bpw en PAIR1; versiones anteriores pueden no cargar el contenedor.
- Espacio en disco elevado: 266,828 GiB de contenedor, con 150,21 GiB correspondientes a la tabla Engram que requiere streaming NVMe y ancho de banda de almacenamiento sostenido.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones de seguridad ni de sesgo; como cualquier modelo cuantizado agresivamente, la precision en tareas de larga cola puede degradarse.
- Licencia MIT permite uso comercial, pero el modelo base proviene de deepseek-ai y no se detallan obligaciones adicionales del upstream en la informacion disponible.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de entrenamiento del modelo base; las cifras disponibles son KLD y throughput medidos por el autor y la comunidad.
- El paquete es experimental (sufijo "Exp" y tag `pair1`), por lo que conviene validar en el dominio de produccion antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp
- Repositorio del autor en Hugging Face: https://huggingface.co/florian862-art
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante superior STQ-Basalt: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Licencia: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/florian862art
