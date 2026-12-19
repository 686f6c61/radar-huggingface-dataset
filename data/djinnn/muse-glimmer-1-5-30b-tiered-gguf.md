# djinnn/Muse-Glimmer-1.5-30B-Tiered-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Tiered-GGUF es una reedición cuantizada en GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario djinnn. Se trata de un modelo denso de tipo causal para texto e imagen/vídeo (pipeline image-text-to-text) de aproximadamente 29,6 mil millones de parámetros, con 52 capas, dimensión oculta de 6656, atención GQA 32/2, ventana deslizante de 2048 tokens con atención global cada cuarta capa y un contexto declarado de más de 1 millón de tokens. Incorpora un codificador de percepción ViT-G/14 de unos 1,8 mil millones de parámetros para entrada de imagen y vídeo.

El aporte principal de este repositorio no es el modelo base, sino la distribución en cuatro niveles de cuantización estándar (Full, Premium, Balanced y Compact) más un fichero mmproj F16 compartido para la ruta multimodal. La cuantización se realizó con llama.cpp (arquitectura `muse-glimmer`) e imatrix, sin runtimes propietarios ni kernels personalizados, lo que permite ejecutar el modelo en GPUs de consumo, Apple Silicon o CPU.

Es relevante ahora porque ofrece una vía práctica de desplegar un modelo de ~30B con contexto de un millón de tokens y capacidad de visión en hardware modesto, con métricas internas publicadas (perplejidad y una sonda de opción múltiple de 200 preguntas) que permiten elegir el nivel de cuantización según el compromiso calidad/memoria. Licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA 32/2, ventana deslizante 2048 y atención global cada 4 capas; codificador de visión ViT-G/14 (~1,8B) |
| Parametros totales | 27.854.794.240 (metadatos Hub); ~29,6B según model card |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M+ tokens (declarado) |
| Tipos de cuantizacion | GGUF en 4 niveles: Full (Q8_0, 8,52 bpw), Premium (6,59 bpw), Balanced (5,01 bpw), Compact (3,58 bpw); mmproj en F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF F16 separado para visión/vídeo |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas y dimensión oculta 6656, con atención de consultas agrupadas (32 cabezas de consulta y 2 de clave/valor). Combina atención de ventana deslizante de 2048 tokens con atención global cada cuarta capa, lo que permite un contexto declarado de más de 1 millón de tokens manteniendo un coste de atención controlado. La percepción visual y de vídeo se resuelve mediante un codificador ViT-G/14 de aproximadamente 1,8B de parámetros, empaquetado en este repositorio como un fichero `mmproj` F16 compartido por los cuatro niveles.

La cuantización se realizó con llama.cpp sobre los pesos BF16 de referencia, usando imatrix y planes de cuantización distintos por nivel. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el modelo upstream está alineado en seguridad y que este repositorio conserva los pesos alineados; existe un repositorio hermano con una variante "uncensored" que aplica abliteración de la dirección de rechazo antes de cuantizar.

## Capacidades

- Generación de texto conversacional y razonamiento en inglés.
- Comprensión de imagen y vídeo mediante el codificador ViT-G/14 y el fichero `mmproj` (pipeline image-text-to-text).
- Contexto largo de más de 1 millón de tokens, adecuado para documentos extensos y flujos agénticos.
- Soporte de cuantización en cuatro niveles con calidad escalonada para ajustar a memoria disponible.
- Compatible con endpoints (`endpoints_compatible`) según los tags del Hub.
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, modo de razonamiento extendido ni audio; deben considerarse no disponibles.

## Casos de uso

- Análisis de documentos largos: con contexto de más de 1M de tokens, el modelo puede ingerir informes, contratos o libros completos en una sola pasada y responder preguntas sobre ellos sin troceado previo, usando el nivel Balanced o Premium según memoria.
- Preguntas y respuestas sobre imágenes en producción: el fichero `mmproj` F16 añade entrada de imagen a cualquier nivel; el nivel Compact permite desplegar en GPUs de 12–16 GB para clasificación y descripción de imágenes en pipelines internos.
- Asistente de código en estación de trabajo: con el nivel Balanced (17,46 GB) cabe en GPUs de 24 GB junto con contexto y caché KV, y mantiene una recuperación del 100% en la sonda MC 200q respecto a BF16.
- Evaluación y referencia de calidad: el nivel Full (Q8_0, 29,69 GB) con perplejidad a +0,38% de BF16 sirve como referencia para comparar salidas de otros niveles o de modelos alternativos en tareas de evaluación.
- Inferencia en CPU o portátiles con 16 GB de RAM: el nivel Compact (12,46 GB) permite ejecutar el modelo sin GPU, con la advertencia de una degradación de perplejidad del +15,96% frente a BF16.
- Procesamiento de vídeo para extracción de información: la ruta multimodal con `mmproj` permite pasar fotogramas o clips al modelo para resumir o etiquetar contenido, aunque la calidad multimodal no se ha vuelto a medir en este repositorio.
- Despliegue con llama.cpp en entornos sin runtimes propietarios: al ser GGUF estándar, se integra en servidores `llama-server` y herramientas compatibles sin kernels personalizados.

## Benchmarks y rendimiento

Los datos disponibles son sondas internas del autor del repositorio, no benchmarks oficiales de Meta. La sonda MC 200q consta de 200 preguntas de opción múltiple (50 de MMLU, ARC-Easy, HellaSwag y WinoGrande) con precisión por logits de letra en 0-shot y ±2,5% de ruido de muestreo. La perplejidad se midió con `llama-perplexity -c 512 -b 2048 --chunks 4` sobre un fragmento de prosa retenido y un fichero de calibración; la referencia BF16 da 8,4820 en heldout y 4,5770 en calibración. Las cifras de `llama-bench` son de un host solo CPU (12 núcleos, `-ngl 0`, mmap y lazy mode activados), sin GPU.

| Nivel | bpw | MC 200q | MMLU / ARC-Easy / HellaSwag / WinoGrande | Recuperación MC vs BF16 | PPL heldout | Δ vs BF16 | PPL calib | pp512 tok/s | tg64 tok/s |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 16,0 | 0,845 | .86/1.00/.86/.66 | 100% | 8,4820 | — | 4,5770 | 6,50 | 0,85 |
| Full (Q8_0) | 8,52 | 0,840 | .86/1.00/.84/.66 | 99,4% | 8,5145 | +0,38% | 4,5840 | 7,82 | 1,60 |
| Premium | 6,59 | 0,840 | .86/1.00/.84/.66 | 99,4% | 8,4635 | -0,22% | 4,6302 | 12,79 | 2,08 |
| Balanced | 5,01 | 0,845 | .88/1.00/.84/.66 | 100,0% | 8,6825 | +2,36% | 4,5396 | 11,68 | 2,77 |
| Compact | 3,58 | 0,835 | .82/1.00/.82/.70 | 98,8% | 9,8361 | +15,96% | 4,8794 | 13,16 | 1,79 |

La calidad multimodal del codificador de visión no se volvió a medir en este repositorio y el rendimiento en GPU no está publicado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Full 29,69 GB; Premium 22,96 GB; Balanced 17,46 GB; Compact 12,46 GB. Añadir el `mmproj` F16 (3,85 GB) si se usa imagen o vídeo, más caché KV y contexto.
- GPU recomendadas: Full requiere 32 GB+ de VRAM (A100 40 GB, H100, RTX 5090) o unos 40 GB de RAM en CPU; Premium encaja en GPUs de 24–32 GB (RTX 4090, A6000) y Apple Silicon con 24 GB o más; Balanced encaja en 24 GB con margen para contexto y en equipos con 16 GB+ de RAM; Compact está pensado para 12–16 GB de VRAM y portátiles con 16 GB de RAM.
- Cabe en GPU de consumo: sí, Balanced en RTX 4090 (24 GB) y Compact en GPUs de 12–16 GB; Full y Premium quedan fuera de GPUs de consumo de gama alta salvo que se use memoria unificada de Apple Silicon o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF estándar; el repositorio declara compatibilidad con endpoints. No se documentan despliegues con vLLM o TGI para estos ficheros GGUF.
- Latencia y throughput: en CPU de 12 núcleos, `pp512` entre 6,50 y 13,16 tok/s y `tg64` entre 0,85 y 2,77 tok/s según nivel; el rendimiento en GPU no está publicado.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada; la model card solo compara los cuatro niveles de cuantización entre sí y frente a los pesos BF16 del mismo modelo base. Los benchmarks oficiales de Meta para Muse-Glimmer-1.5-30B no se incluyen en este repositorio.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, base) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face (meta-models) |
| Este repositorio (GGUF, 4 niveles) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face (djinnn) |
| Variante uncensored (repositorio hermano) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face (djinnn) |
| Otras alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está documentado.
- El nivel Compact degrada la perplejidad un +15,96% frente a BF16 y pierde precisión en tareas difíciles pese a mantener la sonda MC 200q cerca de la referencia; no es recomendable para cargas sensibles a la exactitud.
- Las métricas publicadas son sondas internas de pequeño tamaño (200 preguntas, ±2,5% de ruido) y no sustituyen a los benchmarks oficiales del modelo base; no hay datos de benchmarks de razonamiento o tooling a gran escala.
- La calidad multimodal del codificador ViT-G/14 no se ha vuelto a medir tras la cuantización; el `mmproj` es F16, pero el modelo de lenguaje asociado puede estar cuantizado, lo que puede afectar a la calidad de respuestas sobre imagen.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos de tasas de alucinación en la información disponible.
- El modelo base está alineado en seguridad, pero existe una variante "uncensored" en el repositorio hermano; conviene verificar qué versión se despliega en producción y revisar sus advertencias.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base en meta-models/Muse-Glimmer-1.5-30B y las condiciones de uso de los datasets de entrenamiento, no disponibles aquí.
- El rendimiento en GPU y la latencia real no están publicados; las cifras de `llama-bench` corresponden a un host solo CPU y no son representativas de despliegues con aceleración.
- El tamaño del repositorio es de 86,4 GB, por lo que la descarga completa de todos los niveles requiere espacio en disco considerable; conviene descargar solo el nivel y el `mmproj` necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Tiered-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante uncensored: https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
