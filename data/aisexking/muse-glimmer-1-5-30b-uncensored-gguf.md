# AisexKing/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una reedición cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario AisexKing con cuantización atribuida a AtomicChat. Se trata de una variante "uncensored" obtenida mediante edición de la dirección de rechazo (abliteration) sobre los pesos del modelo base, orientada a ejecución local con llama.cpp y con la aplicación Atomic Chat.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text) y añade una edición rank-1 de la dirección de rechazo, aplicada en la fila residual 32 con fuerza 1,1, que según la model card elimina los rechazos tanto en esfuerzo de razonamiento `low` como `xhigh` manteniendo el MMLU del modelo original. El repositorio ofrece un abanico amplio de cuantizaciones, desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), además de un adaptador LoRA rank-1 aplicable a los GGUF estándar y un proyector de visión BF16 de 3,85 GB.

Por su tamaño (~27,85 mil millones de parámetros según metadatos del Hub) y su licencia Apache-2.0, es un modelo relevante para quienes necesitan un asistente multimodal conversacional sin filtros de rechazo ejecutable en hardware de consumo de gama alta o en servidores con una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; detalles de arquitectura interna no publicados en la información disponible) |
| Parametros totales | 27.854.794.240 (~27,85B) según metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; más LoRA rank-1 y proyector de visión BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + LoRA GGUF + mmproj BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa). Por el pipeline declarado (image-text-to-text) y la presencia de un proyector de visión separado (mmproj BF16 de 3,85 GB), se trata de un modelo multimodal con torre de visión y modelo de lenguaje, aunque no se especifican detalles de atención, capas ni tipo de transformer.

El proceso de edición aplicado es una abliteration: se extrae una dirección de rechazo en la fila residual 32 a partir de prompts dañinos y benignos en inglés, y se aplica de forma idéntica a todos los módulos escritores con fuerza 1,1. La primera versión usaba direcciones por capa con fuerza 1,0 y seguía rechazando en esfuerzo `xhigh`; la reconstrucción de diciembre de 2026 elimina los rechazos en `low` y `xhigh` sobre prompts de test retenidos y mantiene el MMLU del original. Las cuantizaciones de bajo bit (IQ) y Q2_K usan la misma matriz de importancia (imatrix) que la versión estándar. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión BF16.
- Razonamiento con niveles de esfuerzo configurables (`low` y `xhigh`, este último llamado "Extra High" en Atomic Chat).
- Modo "uncensored": la edición de dirección de rechazo elimina los rechazos en los prompts de prueba, tanto en `low` como en `xhigh`.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener diálogos multi-turno sobre temas que el modelo base rechazaría, ejecutándose en local con llama.cpp o Atomic Chat gracias al formato GGUF y a las cuantizaciones desde 7,96 GB.
- Análisis de imágenes en local: con el proyector mmproj BF16 (3,85 GB) se pueden hacer preguntas sobre imágenes en CUDA, útil para prototipos de visión por computador sin depender de API externas.
- Investigación sobre alineación y seguridad: la variante permite estudiar el efecto de la abliteration comparando el comportamiento con el modelo base estándar, dado que la model card reporta MMLU equivalente y cero rechazos en los prompts de prueba.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB) permite ejecutar el modelo en GPUs de consumo de gama alta con buena fidelidad (94,75% y 94,91% de acuerdo top-1 respectivamente).
- Evaluación de cuantizaciones: el repositorio publica métricas de acuerdo top-1, divergencia KL y throughput por cuantización, lo que permite elegir el compromiso tamaño/calidad adecuado para cada entorno.
- Integración en aplicaciones de chat propias: el adaptador LoRA rank-1 (0,01 GB) permite aplicar la edición uncensored sobre cualquier GGUF estándar del modelo base, facilitando pipelines personalizados.
- Servicio de inferencia con API: el tag `endpoints_compatible` y la disponibilidad vía AI/ML API permiten desplegar el modelo como endpoint gestionado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) más allá de afirmar que la edición mantiene el MMLU del modelo original. Sí publica métricas de fidelidad de cuantización y throughput:

| GGUF | GB en disco | Acuerdo top-1 | KL media | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848% | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084% | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752% | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911% | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147% | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064% | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974% | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516% | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064% | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979% | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171% | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721% | 0,49812 | 2394,3 | 81,1 |

No se especifica el hardware utilizado para medir el throughput.

## Requisitos de hardware

- VRAM estimada: entre ~8 GB (IQ2_XXS, 7,96 GB en disco) y ~30 GB (Q8_0, 29,61 GB), más ~3,85 GB adicionales del proyector de visión si se usa con imágenes en CUDA.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, una GPU de 24 GB (RTX 4090, A10) puede ejecutar Q4_K_M o IQ4_XS con holgura; Q8_0 requiere ~32 GB (A100 40GB, H100, RTX 5090 o similar).
- Caben en GPU de consumo: sí, desde IQ2_XXS (~8 GB) hasta Q4_K_M (~17 GB) en GPUs de 16-24 GB; Q5_K_M y superiores requieren 24 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo), Atomic Chat (aplicación recomendada por el autor), endpoints compatibles, AI/ML API.
- Latencia y throughput: según la tabla de la model card, la generación oscila entre ~53 tok/s (Q8_0) y ~94,6 tok/s (Q2_K), y el prompt entre ~1501 tok/s (Q2_K) y ~2694 tok/s (IQ4_XS); hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,85B | No disponible | Sí (image-text-to-text) | Apache-2.0 | GGUF en Hugging Face, llama.cpp, Atomic Chat, AI/ML API |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~27,85B | No disponible | Sí | Apache-2.0 | Hugging Face (modelo base) |
| AtomicChat/Muse-Glimmer-1.5-30B-GGUF (estándar) | ~27,85B | No disponible | Sí | Apache-2.0 | GGUF estándar en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sensible sin filtros, lo que exige controles adicionales en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede inventar datos.
- Las cuantizaciones de muy bajo bit (IQ2_XXS, IQ2_XS) degradan notablemente la fidelidad (75,7% y 81,2% de acuerdo top-1; KL de 0,498 y 0,310), por lo que no son recomendables para tareas sensibles a la precisión.
- La edición se calibró con prompts en inglés; el comportamiento en otros idiomas no está documentado y los idiomas soportados figuran como no disponibles.
- La longitud de contexto no está publicada, lo que impide planificar tareas de contexto largo con garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la publicación es de un usuario individual (AisexKing) sobre cuantización de AtomicChat: conviene verificar la integridad de los archivos antes de usarlos en producción.
- Aunque la licencia declarada es Apache-2.0, la responsabilidad legal del uso de una variante sin filtros recae en el desplegador.
- El tamaño del repositorio (195,8 GB) implica descargas muy pesadas si se quieren varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AisexKing/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estándar (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Repositorio GGUF uncensored de AtomicChat (enlaces de descarga de la model card): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- AI/ML API: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored
