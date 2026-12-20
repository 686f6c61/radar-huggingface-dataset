# Az45217654/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edición experimental en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Az45217654 y cuantizada por AtomicChat. El modelo base es un modelo de imagen-texto-a-texto (pipeline `image-text-to-text`) de aproximadamente 27.850 millones de parámetros, y esta variante incorpora una edición de dirección de rechazo ("refusal-direction edit") que elimina los rechazos del modelo original ante peticiones dañinas.

La edición se implementó mediante una dirección de rechazo extraída en la fila residual 32 a partir de prompts dañinos y benignos en inglés, aplicada de forma idéntica a todos los escritores con una intensidad de 1,1. Según la model card, en los prompts de test retenidos la edición no produce rechazos ni en esfuerzo de razonamiento `low` ni en `xhigh`, y mantiene el MMLU del modelo original. Se ofrece además un adaptador LoRA de rango 1 para aplicar el mismo efecto sobre los GGUF estándar.

El interés de esta ficha radica en que documenta una variante "abliterated" de un modelo de 30B con capacidades de visión, distribuida en un amplio abanico de cuantizaciones (desde Q8_0 hasta IQ2_XXS) con métricas de fidelidad frente al modelo original. Es relevante para quienes despliegan modelos locales con llama.cpp y necesitan evaluar el compromiso entre tamaño en disco, fidelidad y comportamiento sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto-a-texto; no se detalla la arquitectura interna) |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; más adaptador LoRA y proyector de visión BF16 |
| Idiomas soportados | no disponible (la edición se construyó con prompts en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión BF16 (mmproj) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o mecanismo de visión) en la información proporcionada. Se sabe que es un modelo multimodal con pipeline `image-text-to-text`, lo que implica que procesa imágenes y texto como entrada y genera texto; para el procesamiento de imágenes en CUDA se requiere un proyector de visión BF16 de 3,85 GB.

El entrenamiento original del modelo base no está documentado en la información disponible. Lo que sí se detalla es el procedimiento de edición aplicado por AtomicChat: se extrajo una dirección de rechazo en la fila residual 32 usando prompts dañinos y benignos en inglés, y se aplicó de forma uniforme a todos los escritores del modelo con una intensidad de 1,1. La primera versión de la edición usaba direcciones por capa con intensidad 1,0 y seguía rechazando peticiones con esfuerzo de razonamiento `xhigh`; la versión reconstruida (19 de diciembre de 2026) corrige ese comportamiento. La edición está horneada en todos los archivos cuantizados, y los archivos de baja precisión (IQ) y Q2_K emplean la misma matriz de importancia que los archivos estándar. Se proporciona además un adaptador LoRA de rango 1 para aplicar el efecto sobre los GGUF estándar.

## Capacidades

- Generación de texto conversacional y multimodal (imagen-texto-a-texto).
- Procesamiento de imágenes mediante proyector de visión BF16 (requerido en CUDA para tareas de visión).
- Modo de razonamiento con niveles de esfuerzo configurables (`low` y `xhigh` en Atomic Chat, según la model card).
- Comportamiento "uncensored": la edición de dirección de rechazo elimina los rechazos ante peticiones dañinas según las pruebas del autor.
- Compatible con `endpoints_compatible` (según los tags del Hub).
- Soporte de cuantizaciones con matriz de importancia (imatrix) para los archivos de baja precisión.
- No se documentan capacidades de tool calling, agentes, matemáticas o código en la información disponible.

## Casos de uso

- Despliegue local en llama.cpp: el modelo se distribuye en GGUF y puede ejecutarse con llama.cpp, lo que permite inferencia local en hardware propio sin dependencias de API externas; la cuantización Q4_K_M (16,94 GB) ofrece un equilibrio razonable entre tamaño y fidelidad (94,752% de acuerdo top-1 con el original).
- Investigación sobre alineación y edición de direcciones de rechazo: la variante documenta un método concreto (dirección residual en la fila 32, intensidad 1,1) con métricas de fidelidad y KL, útil como caso de estudio reproducible para estudiar cómo se modifica el comportamiento de rechazo sin degradar benchmarks.
- Evaluación de compromisos de cuantización: la tabla de la model card ofrece acuerdo top-1, divergencia KL y velocidad para 13 cuantizaciones, lo que permite a investigadores medir el impacto de la compresión en un modelo de ~28B con capacidades multimodales.
- Aplicaciones de visión local: con el proyector BF16 (3,85 GB) el modelo procesa imágenes y texto, adecuado para tareas de descripción de imágenes o diálogo sobre imágenes en entornos con GPU CUDA.
- Prototipado de asistentes conversacionales sin restricciones: para casos donde se requiere un modelo que no rechace peticiones (por ejemplo, investigación en seguridad o generación de contenido sensible controlado), la edición elimina los rechazos en los niveles de esfuerzo probados.
- Aplicación del adaptador LoRA sobre GGUF estándar: el LoRA de rango 1 (0,01 GB) permite aplicar la edición sobre cualquier GGUF estándar (desde BF16 hasta baja precisión), útil para quien ya dispone de los archivos estándar y quiere probar la edición sin descargar de nuevo el modelo completo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad y velocidad por cuantización frente al modelo original, no benchmarks de tareas (MMLU, HumanEval, etc.). Se indica que la edición mantiene el MMLU del modelo original, pero no se publican los valores numéricos de MMLU.

| GGUF | GB en disco | Acuerdo top-1 | Divergencia KL media | Prompt tok/s | Generación tok/s |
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

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización; Q8_0 ocupa 29,61 GB en disco, Q4_K_M 16,94 GB e IQ2_XXS 7,96 GB. A estos tamaños hay que añadir el proyector de visión BF16 (3,85 GB) si se procesan imágenes en CUDA.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, las cuantizaciones Q8_0 y Q6_K requieren GPUs de 32 GB o más (A100/H100 de 40–80 GB o RTX 5090); Q4_K_M e IQ4_XS encajan en GPUs de 24 GB (RTX 4090, RTX 3090); las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 12–16 GB.
- Cabe en GPU consumer: sí, en cuantizaciones IQ3/IQ2 (8–13 GB) y Q4_K_M si se dispone de 24 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat (cliente recomendado por el autor) y AI/ML API (servicio en la nube mencionado en la model card). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: según la tabla de la model card, la generación oscila entre 53,1 tok/s (Q8_0) y 94,6 tok/s (Q2_K), y el procesamiento de prompt entre 1501,3 tok/s (Q2_K) y 2693,9 tok/s (IQ4_XS). No se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base pertenece a la familia Muse Glimmer de meta-models, pero no se documentan parámetros, contexto ni rendimiento de otros modelos de la familia ni de alternativas de ~28B. Comparativa: no disponible.

## Limitaciones y advertencias

- La edición "uncensored" elimina los rechazos ante peticiones dañinas; esto implica que el modelo puede generar contenido sensible o dañino sin filtros, lo que exige controles adicionales en producción.
- La edición se construyó con prompts en inglés; su comportamiento en otros idiomas no está verificado (los idiomas soportados figuran como no disponibles).
- La model card advierte de que la primera versión de la edición seguía rechazando peticiones con esfuerzo `xhigh`; solo la versión reconstruida del 19 de diciembre de 2026 corrige esto, por lo que hay que verificar la fecha de los archivos descargados.
- Las cuantizaciones de muy baja precisión (IQ2_XXS con 75,721% de acuerdo top-1 y KL 0,49812; IQ2_XS con 81,171%) degradan notablemente la fidelidad respecto al modelo original.
- La licencia es Apache 2.0, que permite uso comercial, pero la modificación de dirección de rechazo no está avalada por el autor del modelo base; el propio autor describe la edición como "experimental".
- El repositorio tiene un tamaño de 195,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La longitud de contexto no está disponible, lo que limita la planificación de aplicaciones con ventanas largas.
- El modelo se publica bajo un usuario (Az45217654) con 0 descargas y 0 likes, y la model card referencia enlaces de AtomicChat; conviene verificar la procedencia y reproducibilidad de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Az45217654/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estándar (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
- AI/ML API (servicio en la nube): https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=bullet_api
