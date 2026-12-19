# Me-Daniel/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B GGUF es una cuantización en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario Me-Daniel en Hugging Face. El modelo original es un modelo abierto de 30B parámetros orientado a programación y trabajo con agentes, capaz de leer texto, imágenes y vídeo y generar texto. Esta versión cuantizada está pensada para ejecutarse en Macs con 24 GB de memoria y GPUs con 16 GB mediante llama.cpp.

La ficha principal del repositorio es un archivo de 12,4 GB (IQ3_M) que mezcla precisiones por capa (IQ2_S, IQ3_XXS, IQ3_S, Q4_K y Q5_K) determinadas mediante mediciones de divergencia KL frente a la versión Q8_0. Se ofrece también un archivo de 9,8 GB (IQ2_M) para equipos con menos memoria y un proyector multimodal INT4 de 1,7 GB para imágenes y vídeo.

El modelo base tiene 27.854.794.240 parámetros según los metadatos del Hub, una arquitectura de 52 capas (de las cuales solo 13 conservan el contexto completo, lo que abarata los contextos largos), y licencia Apache 2.0. Es relevante ahora porque permite ejecutar localmente un modelo multimodal de ~28B en hardware de consumo con pérdida de calidad medida y acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas; solo 13 capas conservan el contexto completo |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo; el coste por cada 1.000 tokens adicionales es de ~13 MB) |
| Tipos de cuantización | GGUF: IQ3_M (12,4 GB, mezcla DMix), IQ2_M (9,8 GB, mezcla DMix); projector INT4 (1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 52 capas que procesa texto, imágenes y vídeo y produce texto. Un detalle arquitectónico destacable es que solo 13 de las 52 capas mantienen el contexto completo, lo que reduce el coste de memoria de los contextos largos: según la model card, cada 1.000 tokens adicionales consumen aproximadamente 13 MB. El proyector multimodal es el de Meta, sin modificar, cuantizado a INT4 en un archivo separado de 1,7 GB.

La cuantización de esta ficha se construye a partir de tensores ya cuantizados de los archivos GGUF de Unsloth, sin modificar los pesos, seleccionando la precisión de cada capa mediante mediciones. La asignación por capas es: capas tempranas en IQ2_S e IQ3_XXS, la mayoría en IQ3_S, capas 32 a 35 en Q4_K, y la proyección descendente de las capas 28 a 31 en Q5_K. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con niveles de esfuerzo de razonamiento configurables: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Programación y trabajo con agentes, según la descripción del modelo base.
- Entrada multimodal: texto, imágenes y vídeo (vídeo requiere `ffmpeg` y `ffprobe` en el PATH).
- Conversación multi-turno (etiqueta `conversational`).
- Uso de herramientas (tool use) evaluado en los benchmarks de la model card.
- Contexto largo de hasta 32.768 tokens con coste de memoria reducido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de programación local: el modelo está orientado a código y agentes, y con el nivel de razonamiento `high` o `xhigh` recomendado por Meta para programación y problemas difíciles, puede integrarse en editores o pipelines de desarrollo sin depender de la nube.
- Análisis de imágenes en local: con el proyector INT4 (1,7 GB) y el archivo de 12,4 GB cabe en una GPU de 16 GB (unos 13,4 GiB con proyector), permitiendo describir, resumir o extraer información de imágenes en entornos sin conexión.
- Procesamiento de vídeo: el modelo acepta vídeo como entrada (con `ffmpeg`/`ffprobe`), útil para resumir o analizar clips en flujos locales.
- Agentes multi-paso: el soporte de tool calling y el modo de razonamiento configurable lo hacen adecuado para agentes que encadenan llamadas a herramientas en máquinas con 16-24 GB de memoria.
- Despliegue en Macs de 24 GB: el archivo de 12,4 GB está dimensionado para Macs de 24 GB (11,6 GiB en texto a 32K de contexto), lo que permite servir el modelo con `llama-server` en portátiles o equipos de escritorio Apple.
- Atención al cliente o chat multi-turno: con 32K de contexto y coste bajo por token adicional, puede gestionar conversaciones largas en local, aunque no hay datos de idiomas soportados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones de divergencia KL frente a Q8_0, útil para equipos que necesitan decidir qué cuantización usar según su presupuesto de memoria.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), sino mediciones de divergencia KL frente a la versión Q8_0 del modelo sobre 72 prompts reservados, desglosadas por tipo de tarea:

| Archivo | Tamaño | Tool use | Código | Chat y matemáticas | Todos (72) | Contexto largo |
|---|---:|---:|---:|---:|---:|---:|
| Este archivo (IQ3_M DMix) | 12,44 GB | 0,012 | 0,036 | 0,027 | 0,025 | 0,066 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,015 | 0,045 | 0,032 | 0,030 | 0,084 |
| IQ3_XS (bartowski) | 12,32 GB | 0,035 | 0,092 | 0,067 | 0,065 | 0,157 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,014 | 0,042 | 0,030 | 0,029 | 0,081 |
| IQ3_S (AtomicChat) | 12,52 GB | 0,032 | 0,071 | 0,052 | 0,051 | 0,134 |
| KLDQ-v4 IQ3_S (Akahsizrr) | 12,52 GB | 0,023 | 0,060 | 0,043 | 0,042 | 0,080 |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | 0,012 | no disponible | no disponible | no disponible | 0,071 |
| Q4_K (Meta INT4) | 15,69 GB | no disponible | no disponible | no disponible | 0,027 | 0,082 |

Según la model card, el archivo de 12,4 GB tiene una divergencia KL media un 14% menor que UD-Q2_K_XL (el archivo más cercano en tamaño medido) y un 19% menor en contextos largos, sin pérdida en tres conjuntos de tareas públicos. No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada (32K de contexto, solo texto): 9,3 GiB con el archivo de 9,8 GB; 11,6 GiB con el de 12,4 GB. Con proyector de imágenes: 11,1 GiB y 13,4 GiB respectivamente.
- GPU recomendadas: GPU de 16 GB para el archivo de 12,4 GB (unos 11,6 de 16 GiB en texto, 13,4 GiB con proyector); Macs de 24 GB; Macs y GPUs mayores con margen para contextos más largos y el drafter.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB como mínimo para el archivo de 12,4 GB; el de 9,8 GB está pensado para equipos con menos memoria (Mac de 16 GB o GPU con poca memoria libre).
- Memoria adicional: los embeddings de tokens ocupan 0,7 GiB de memoria normal (0,5 GiB para el archivo de 9,8 GB); en Macs de 16 GB puede ser necesario subir el límite con `sudo sysctl iogpu.wired_limit_mb=12800`. En NVIDIA, el driver y la pantalla consumen memoria adicional.
- Opciones de despliegue: llama.cpp (`llama-server`) con build del 18 de diciembre de 2026 o posterior (PR 35153). Para GPU de 16 GB con pantalla, `--no-mmproj-offload` mantiene el proyector en memoria normal. Para solo texto, `--no-mmproj`.
- Parámetros de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 64, min-p 0 (llama.cpp añade min-p 0.05 por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con otras cuantizaciones GGUF del mismo modelo base (mismo tamaño aproximado):

| Cuantización | Tamaño | KL (72 prompts) | KL contexto largo | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este archivo (IQ3_M DMix, Me-Daniel) | 12,44 GB | 0,025 | 0,066 | Apache 2.0 | Hugging Face |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,029 | 0,081 | Apache 2.0 (heredada) | Hugging Face |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,030 | 0,084 | Apache 2.0 (heredada) | Hugging Face |
| IQ3_S (AtomicChat) | 12,52 GB | 0,051 | 0,134 | Apache 2.0 (heredada) | Hugging Face |
| Q4_K (Meta INT4) | 15,69 GB | 0,027 | 0,082 | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros fabricantes en la misma categoría (multimodal de ~28B para local).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo de propósito general, debe asumirse riesgo de alucinación inherente.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (meta-models/Muse-Glimmer-1.5-30B) y del proyector de Meta.
- Requiere una build de llama.cpp del 18 de diciembre de 2026 o posterior con el PR 35153; builds anteriores no cargarán el modelo.
- La cuantización introduce pérdida de calidad medible (KL de 0,025 en 72 prompts frente a Q8_0), mayor en contextos largos (0,066).
- En Macs, el límite de memoria asignada a la GPU puede impedir la carga; es necesario ajustar `iogpu.wired_limit_mb`.
- En GPUs de 16 GB con pantalla, el proyector puede no caber en VRAM y la lectura de imágenes se ralentiza.
- El vídeo requiere `ffmpeg` y `ffprobe` instalados en el PATH.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/35153
