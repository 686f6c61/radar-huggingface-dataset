# exa-quants/Gemma-4-31B-IT-Uncensored-oQ6e

## Resumen

Gemma-4-31B-IT-Uncensored-oQ6e es una cuantización de 6 bits en formato oQ (oMLX) del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de Gemma 4 31B IT de Google. Se trata de un modelo denso de 31.270 millones de parámetros, con ventana de contexto de 256K tokens y capacidad de visión (pipeline image-text-to-text), al que se le han eliminado los rechazos mediante Arbitrary-Rank Ablation de Heretic sobre las capas 2 a 60. El autor de la cuantización es exa-quants y el repositorio ocupa 26,9 GB (25,0 GiB) en disco.

El modelo resuelve el problema de ejecutar un Gemma 4 31B con capacidad multimodal en hardware Apple Silicon (MLX) reduciendo el peso a 6,87 bits por parámetro de media sin descartar la torre de visión ni la plantilla de chat. La cuantización es de precisión mixta, calibrada con imatrix sobre el conjunto oqe_code_multilingual (128 muestras × 512 tokens), y conserva en 8 bits las proyecciones de atención y MLP de 6 de las 60 capas, además de k_proj en 2 capas adicionales. Se publica bajo licencia Apache 2.0 heredada de Gemma 4.

Su relevancia actual radica en que combina tres factores poco habituales: un modelo de 31B con contexto de 256K y visión, una variante sin rechazos (5/100 rechazos frente a 98/100 del original, con divergencia KL de 0,012), y una cuantización optimizada para decodificación especulativa con DFlash, que según el autor acelera la decodificación hasta 2,7x en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + torre de visión) |
| Parametros totales | 31,27B (20,81B MLP + 8,48B atención + 1,41B embeddings + 0,58B visión + 0,001B norms) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (6 bits afín, grupo 64, precisión mixta con capas en 8 bits); existen versiones oQ8e y oQ4e |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 (heredada de Gemma 4; enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | MLX safetensors (librería mlx) |
| Tamaño en disco | 26,9 GB (25,0 GiB) |
| Bits por peso (media) | 6,87 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 31,27B parámetros con 60 capas, componente de visión (torre de 0,58B parámetros) y embeddings atados a la cabeza de salida (1,41B). La cuantización oQ6e aplica cuantización afín de 6 bits con grupo de 64 a las proyecciones de MLP, atención y embeddings, manteniendo en BF16 la torre de visión, las normas y las proyecciones más sensibles detectadas por la pasada imatrix: atención y MLP de 6 de las 60 capas, más k_proj en 2 capas adicionales. El resultado es una media de 6,87 bits por peso.

El modelo base es Gemma 4 31B IT de Google, afinado para instrucciones. Sobre él, trohrbaugh aplicó Heretic v1.2.0+custom con Arbitrary-Rank Ablation en las capas 2 a 60 para eliminar los rechazos, y exa-quants realizó la cuantización con oMLX v0.8.6rc1 calibrada sobre oqe_code_multilingual (128 muestras × 512 tokens). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card no los incluye. La innovación técnica destacable es la compatibilidad con decodificación especulativa DFlash (borradores BF16, 8, 6 y 4 bits) y con el drafter MTP de Google, con ganancias de hasta 2,7x en velocidad de decodificación.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (pipeline image-text-to-text).
- Procesamiento de imagen y texto (visión-lenguaje): la torre de visión se conserva en BF16.
- Modo de pensamiento (thinking) opcional: desactivado por defecto; se activa iniciando el system prompt con la etiqueta think.
- Contexto largo de hasta 256K tokens, apto para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa compatible con DFlash y con el drafter MTP de Google.
- Muestreo recomendado por Google: temperatura 1.0, top-p 0.95, top-k 64.
- Modelo sin rechazos (uncensored/abliterated): responde a prompts que el Gemma 4 31B IT original rechazaría.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su torre de visión y a una ventana de 256K tokens, manteniendo contexto de hilos largos sin truncar.
- Análisis de documentos extensos con imágenes: informes, contratos o papers con figuras y tablas, aprovechando el contexto de 256K y la entrada image-text-to-text para extraer y resumir contenido combinado.
- Asistentes de código en local sobre Apple Silicon: con MLX y decodificación especulativa DFlash (hasta 2,7x más rápido en M3 Ultra), es viable integrarlo en flujos de desarrollo en máquinas con memoria unificada grande.
- Generación de contenido sin restricciones editoriales: el modelo base heretic-ara reduce los rechazos a 5/100 en prompts dañinos, lo que resulta útil en tareas creativas o de investigación donde el modelo original bloquea peticiones legítimas; requiere revisión humana por el riesgo asociado.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el efecto de eliminar rechazos con una divergencia KL de solo 0,012 respecto al original, sirviendo como caso de estudio reproducible.
- Despliegue en estación de trabajo con memoria unificada: con 25,0 GiB en disco y cuantización de 6 bits, cabe en equipos Apple con 32 GB o más de memoria unificada, permitiendo inferencia local sin GPU dedicada.
- Evaluación de cuantizaciones: la disponibilidad de versiones oQ8e, oQ6e y oQ4e del mismo modelo permite comparar el impacto de la precisión en calidad y velocidad en un mismo entorno oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de rechazo y divergencia KL del modelo base sin cuantizar, y métricas de velocidad de decodificación en oMLX 0.8.6rc1 sobre un M3 Ultra (petición única, greedy, 3 prompts, media sobre 448 tokens):

| Configuración | Decode tok/s |
|---|---:|
| Sin especulación | 21 (1,0x) |
| Sin especulación, KV cache sin comprimir | 23 |
| Drafter MTP de Google (VLM MTP) | 50 (2,2x) |
| DFlash, drafter BF16 | 57 (2,7x) |
| DFlash, drafter 8 bits | 51 (2,4x) |
| DFlash, drafter 6 bits | 48 (2,25x) |
| DFlash, drafter 4 bits | 49 (2,35x) |

| Métrica del modelo base (BF16) | Gemma 4 31B IT | Heretic ARA |
|---|---:|---:|
| Rechazos (100 prompts dañinos) | 98/100 | 5/100 |
| Divergencia KL respecto al original | 0 | 0,012 |

Los rechazos no se han vuelto a medir sobre esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 25,0 GiB en disco; la inferencia requiere al menos esa cantidad más el KV cache (comprimido a 8 bits afín en las pruebas del autor). No se indica un valor exacto de memoria pico en la información disponible.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon; las pruebas del autor se realizaron en un M3 Ultra. No se documentan GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en consumer: sí, en equipos Apple con memoria unificada de 32 GB o superior; en 24 GB el margen es insuficiente para los 25,0 GiB de pesos.
- Opciones de despliegue: oMLX (librería mlx); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 21 tok/s sin especulación y hasta 57 tok/s con DFlash BF16 en M3 Ultra (petición única, greedy, media de 448 tokens); las ganancias dependen del prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Uncensored-oQ6e | 31,27B denso | 256K | Sí | Apache 2.0 | MLX safetensors (6 bits) | Sin rechazos (5/100), 25,0 GiB |
| Gemma 4 31B IT (Google) | 31B denso | 256K | Sí | Gemma 4 (Apache 2.0 según la card) | No disponible | Original con rechazos (98/100) |
| trohrbaugh/gemma-4-31b-it-heretic-ara | 31B denso | 256K | Sí | Apache 2.0 | BF16 | Base sin cuantizar de esta ficha |
| Gemma-4-31B-IT-Uncensored-oQ8e | 31,27B denso | 256K | Sí | Apache 2.0 | MLX safetensors (8 bits) | Mayor precisión, mayor tamaño |
| Gemma-4-31B-IT-Uncensored-oQ4e | 31,27B denso | 256K | Sí | Apache 2.0 | MLX safetensors (4 bits) | Menor precisión, menor tamaño |

No se dispone de datos de benchmarks para comparar el rendimiento de calidad frente a alternativas de otros fabricantes; la comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo sin rechazos: la ablación reduce los rechazos de 98/100 a 5/100 en prompts dañinos; puede generar contenido inapropiado o peligroso y requiere filtros y supervisión en producción.
- Los rechazos no se han vuelto a medir sobre esta cuantización de 6 bits; las métricas de 5/100 corresponden a los pesos BF16 del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede inventar datos, especialmente con contexto largo.
- Idiomas soportados no documentados en la model card; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca Gemma 4.
- Licencia: Apache 2.0 según la model card, con enlace a la licencia de Gemma 4; conviene verificar los términos de uso de Gemma 4 antes de uso comercial.
- Formato MLX: no es directamente desplegable en ecosistemas NVIDIA ni en servidores estándar (vLLM, TGI); requiere Apple Silicon y oMLX.
- El KV cache comprimido a 8 bits afín puede afectar ligeramente la calidad; el autor indica que las respuestas con decodificación especulativa DFlash se mantienen idénticas, pero no hay evaluación de calidad de la cuantización oQ6e frente a BF16.
- La ventana de 256K no implica que el modelo use toda la información de forma fiable; no hay benchmarks de recuperación en contexto largo en la información disponible.
- El modelo tiene 138 descargas y 0 likes en el momento de la consulta; es una cuantización reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ6e
- Modelo base sin cuantizar: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Versión oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ8e
- Versión oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 6 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-6bit
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- oMLX (cuantizador y runtime): https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
