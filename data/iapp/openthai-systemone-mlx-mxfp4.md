# iapp/OpenThai-SystemOne-MLX-mxfp4

## Resumen

OpenThai-SystemOne-MLX-mxfp4 es la version cuantizada a 4 bits (MXFP4) para Apple Silicon del modelo iapp/OpenThai-SystemOne, un "decision model" de tipo System One desarrollado por iApp (anteriormente OpenThaiGPT) y lanzado junto con AIEAT. No es un modelo generativo: en un unico forward pass responde preguntas tipadas sobre un estado de texto o JSON, devolviendo probabilidades calibradas para tres tipos de consulta: `choice` (hasta 255 opciones), `score` (ordinal) y `noul` (si/no).

El modelo parte de una torre de texto Qwen3.5-0.8B con preentrenamiento continuado en tailandes, a la que se anade una cabeza de decision de 256 slots. La cuantizacion afecta a la torre, incluida la tabla de embeddings; la cabeza y las temperaturas por tipo se mantienen en fp32 para no degradar la calibracion. El resultado ocupa 401 MB y esta pensado para ejecutarse con mlx-lm en chips de Apple.

Su relevancia practica esta en la latencia: una decision con tres preguntas en tailandes tarda aproximadamente 19 ms en un MacBook Pro M3 Max, frente a los ~150 ms del modelo original en PyTorch sobre MPS. Es una pieza util para clasificacion y enrutamiento de bajo coste en produccion, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (torre Qwen3.5-0.8B) + cabeza de decision de 256 slots |
| Parametros totales | 752.412.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits) para la torre y embeddings; cabeza y temperaturas en fp32 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), biblioteca mlx-lm; cabeza en `head.safetensors` |
| Tamano del repo | 0.4 GB (modelo cuantizado: 401 MB) |
| Version base | v0.3 (commit `f3709948`) de iapp/OpenThai-SystemOne |
| Pipeline declarado | text-classification |

## Arquitectura y entrenamiento

La arquitectura combina una torre transformer decoder-only derivada de Qwen3.5-0.8B, con preentrenamiento continuado en tailandes, y una cabeza de decision de 256 slots que se aplica sobre los estados ocultos finales. El cliente incluido en el repositorio ejecuta la torre con mlx-lm y aplica la cabeza sobre la salida, de modo que el modelo no genera tokens: produce directamente una distribucion de probabilidad sobre las opciones, niveles o respuesta binaria de cada pregunta tipada. Cada tipo de consulta dispone de su propia temperatura para calibrar las probabilidades.

La cuantizacion MXFP4 se aplica a la torre completa, incluyendo la tabla de embeddings, mientras que la cabeza de decision y las temperaturas por tipo permanecen en fp32. Esta decision de diseno limita la perturbacion de la cuantizacion al estado oculto que lee la cabeza, preservando mejor la calibracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; esos datos remiten a la model card del modelo base.

## Capacidades

- Decision tipada en un solo forward pass: preguntas `choice` con hasta 255 opciones, `score` ordinal y `noul` (si/no) sobre un estado de texto o JSON.
- Salida de probabilidades calibradas por pregunta, con temperaturas especificas por tipo de consulta.
- Clasificacion de sentimiento, categoria, relevancia, consistencia, implicacion textual y similares sobre entradas en tailandes e ingles.
- Soporte bilingue th/en, con especial enfasis en tailandes gracias al preentrenamiento continuado de la torre.
- Sin generacion de texto: no produce explicaciones ni razonamiento en lenguaje natural, solo la respuesta tipada.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- Inferencia optimizada para Apple Silicon mediante mlx-lm.

## Casos de uso

- Clasificacion de sentimiento en resenas y redes sociales en tailandes: el modelo responde a una pregunta `choice` con opciones como positivo, negativo o neutro, devolviendo probabilidades utiles para umbrales de moderacion.
- Enrutamiento de tickets de soporte: con una pregunta `choice` sobre categorias de intencion, se puede dirigir cada consulta al equipo adecuado con una latencia de decenas de milisegundos.
- Moderacion de comentarios: consultas `noul` sobre toxicidad o incumplimiento de politicas en textos de civil_comments o aegis2, con probabilidad calibrada para decidir si se escala a revision humana.
- Evaluacion de resumenes: preguntas `score` sobre consistencia y relevancia de un resumen respecto a su fuente, utiles en pipelines de control de calidad de contenido generado.
- Deteccion de implicacion textual y parafrasis: consultas `choice` o `noul` sobre pares de frases en tailandes e ingles para deduplicacion y busqueda semantica.
- Clasificacion de comandos y herramientas en asistentes conversacionales: el subset xlam_tools muestra un rendimiento alto en la seleccion de la herramienta adecuada a partir de una consulta.
- Analisis de resenas de restaurantes en tailandes: preguntas `score` sobre la valoracion global, como en el conjunto wongnai, para agregar opiniones a escala.

## Benchmarks y rendimiento

Datos de la model card: precision con un unico orden de opciones sobre los primeros 800 registros de cada conjunto, comparando el original bf16 con esta cuantizacion.

| Subconjunto | bf16 original | MXFP4 | Delta |
|---|---|---|---|
| aegis2 (noul) | 83.2 | 82.8 | -0.4 |
| boolq (noul) | 79.7 | 78.3 | -1.3 |
| civil_comments (noul) | 79.0 | 78.7 | -0.3 |
| helpsteer2 (score) | 41.6 | 42.0 | +0.4 |
| massive-de-DE (choice) | 88.3 | 80.9 | -7.4 |
| massive-en-US (choice) | 88.3 | 82.9 | -5.4 |
| multinli (choice) | 89.0 | 87.3 | -1.7 |
| paws (noul) | 94.0 | 92.4 | -1.6 |
| pubmedqa (choice) | 64.0 | 62.0 | -2.0 |
| squad2 (noul) | 89.3 | 84.9 | -4.3 |
| summeval-consistency (score) | 75.0 | 80.6 | +5.6 |
| summeval-relevance (score) | 21.7 | 21.7 | 0.0 |
| vitaminc-dev (choice) | 72.5 | 68.4 | -4.0 |
| Macro bench publico (13 subconjuntos) | 74.3 | 72.5 | -1.7 |
| banking77 (choice) | 59.1 | 50.6 | -8.5 |
| contrastive_th (choice) | 80.7 | 79.1 | -1.7 |
| contrastive_th (noul) | 83.5 | 82.3 | -1.2 |
| contrastive_th (score) | 78.6 | 76.8 | -1.8 |
| massive_th (choice) | 90.6 | 87.4 | -3.2 |
| prachathai (choice) | 98.3 | 98.5 | +0.2 |
| prachathai (noul) | 93.4 | 93.4 | 0.0 |
| sib200_th (choice) | 77.9 | 71.6 | -6.4 |
| wisesight (choice) | 48.9 | 45.5 | -3.4 |
| wongnai (score) | 64.5 | 63.7 | -0.8 |
| xlam_tools (choice) | 99.4 | 99.2 | -0.1 |
| xnli_th (choice) | 79.8 | 77.1 | -2.6 |
| xnli_th (noul) | 86.8 | 85.8 | -1.0 |
| Macro conjuntos tailandeses | 80.1 | 77.8 | -2.3 |

Rendimiento medido en un MacBook Pro M3 Max: aproximadamente 19 ms por decision de tres preguntas en tailandes con la version de 4 bits, frente a unos 150 ms del modelo PyTorch sobre MPS.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 0.4 GB para los pesos en MXFP4, mas el estado de ejecucion de mlx-lm y la cabeza en fp32.
- Plataforma objetivo: Apple Silicon. La model card reporta mediciones en MacBook Pro con M3 Max.
- Cabe en cualquier Mac con chip de la serie M; no se documenta soporte para GPU NVIDIA ni ROCm en este repositorio.
- Despliegue mediante mlx-lm y el cliente `openthai_systemone.mlx_client.MLXSystemOneClient` incluido en el repositorio.
- Dependencias declaradas: mlx-lm, torch, transformers, safetensors y pydantic.
- Latencia de referencia: ~19 ms por decision de tres preguntas en tailandes en M3 Max. No se publica throughput agregado ni latencia para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai-SystemOne-MLX-mxfp4 | 752 M | no disponible | Decision tipada, 4 bits MLX | Apache-2.0 | Hugging Face, Apple Silicon |
| OpenThai-SystemOne (bf16) | 752 M | no disponible | Decision tipada, precision completa | Apache-2.0 | Hugging Face, PyTorch |
| Modelos de clasificacion tipo encoder (p. ej. XLM-R base) | ~278 M | 512 tokens | Clasificacion por etiquetas fijas | MIT o similar | Amplia |

La comparacion con clasificadores encoder clasicos es cualitativa: OpenThai-SystemOne permite definir opciones e instrucciones en tiempo de inferencia sin reentrenar, algo que un clasificador de etiquetas fijas no ofrece. No se dispone de datos de benchmarks cruzados con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion degrada la precision respecto al original: -1.7 puntos de macro en el bench publico y -2.3 en los conjuntos tailandeses, con caidas notables en banking77 (-8.5), massive-de-DE (-7.4) y sib200_th (-6.4).
- Los resultados se midieron con un unico orden de opciones; el rendimiento puede variar con ordenes distintos.
- El modelo no genera texto ni explicaciones: solo devuelve la opcion, nivel o respuesta binaria con sus probabilidades.
- Cobertura limitada a tailandes e ingles; el rendimiento en otras lenguas no esta documentado.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar entradas largas.
- Riesgo de alucinacion acotado por el formato de decision, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- No se documentan sesgos especificos; conviene auditar el comportamiento en subgrupos antes de usarlo en moderacion automatizada.
- Licencia Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso.
- Dependencia del ecosistema MLX: no es directamente desplegable en vLLM, TGI ni llama.cpp sin conversion adicional.

## Enlaces

- Modelo cuantizado: https://huggingface.co/iapp/OpenThai-SystemOne-MLX-mxfp4
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne
- mlx-lm: https://github.com/ml-explore/mlx-lm
