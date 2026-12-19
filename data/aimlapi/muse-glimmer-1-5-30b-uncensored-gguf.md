# aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse Glimmer 1.5 30B Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario aimlapi. Se trata de una variante "abliterated" en la que se ha eliminado la dirección de rechazo (refusal direction) directamente de los pesos, de modo que el modelo no requiere parches en tiempo de ejecución para dejar de rechazar peticiones. El pipeline declarado es image-text-to-text, por lo que el modelo procesa tanto texto como imágenes.

La relevancia de esta ficha radica en su naturaleza experimental: el autor la describe como "first experimental build", los archivos GGUF se estaban subiendo en el momento de la publicación y el propio autor advierte de que las métricas de rendimiento provienen del build sin haberse re-ejecutado. El modelo base pertenece a Meta y la licencia declarada es Apache 2.0, con una política de uso adicional enlazada desde el repositorio.

La ficha cubre la versión cuantizada en GGUF, orientada a ejecución local con llama.cpp, con opciones desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), además de un proyector de visión (mmproj) y un adaptador LoRA de rango 1 que reproduce la edición sobre un GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta; el repo no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el repo; el ejemplo de ejecución usa `-c 8192` y `--image-max-tokens 4096` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, mas LoRA (rango 1) y mmproj en BF16/F16 |
| Idiomas soportados | no disponible (la dirección de rechazo se calcula con prompts en ingles y ruso) |
| Licencia | Apache 2.0 (con politica de uso adicional del modelo base de Meta) |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para vision; LoRA GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Muse Glimmer 1.5 30B de Meta más allá de su naturaleza multimodal (image-text-to-text) y su tamaño de 30B parámetros. Lo que sí se detalla es el procedimiento de edición de pesos que da lugar a esta variante "uncensored". El método identifica la dirección de rechazo como la diferencia entre las activaciones medias del último token en prompts dañinos y prompts inocuos, en inglés y ruso, tomada aproximadamente al 0,6 de la profundidad de la red. Esa dirección se elimina en los 105 puntos que escriben en el residual stream: las salidas de atención y FFN de los 52 bloques, más el embedding de tokens. La edición es de rango 1 con fuerza 1,0, y tras aplicarla queda como máximo alrededor de 1e-4 de la dirección en el residual stream. El archivo LoRA transporta la misma edición para aplicarla sobre un GGUF estándar mediante `--lora`.

No se proporcionan datos sobre el entrenamiento original del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. El proyector de visión (mmproj) se distribuye "unchanged", es decir, sin modificar respecto al modelo original, en versiones BF16 y F16 de 3,85 GB.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Procesamiento multimodal con proyector de visión separado (mmproj) y límite configurable de tokens de imagen (`--image-max-tokens 4096` en el ejemplo).
- Comportamiento "uncensored": el autor reporta que una sonda de 12 prompts dañinos en inglés, 12 en ruso y 8 inocuos no produjo rechazos ni respuestas rotas.
- Ejecución local mediante llama.cpp con soporte de Jinja (`--jinja`), offload completo a GPU (`-ngl 99`) y flash attention (`-fa on`).
- Soporte de adaptador LoRA de rango 1 para aplicar la edición sobre un GGUF estándar.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de eliminar la dirección de rechazo de los pesos y comparar el comportamiento con el modelo base en condiciones controladas, usando el LoRA para reproducir la edición sobre un GGUF estándar.
- Evaluación de robustez de filtros de contenido: al no producir rechazos según la sonda del autor, sirve para probar sistemas de moderación externos que deban operar por encima del modelo.
- Despliegue local multimodal en estación de trabajo: con Q4_K_M (16,94 GB) más el mmproj BF16 (3,85 GB) se puede ejecutar en una GPU de 24 GB con llama-server y procesar texto e imágenes sin depender de la nube.
- Experimentación con cuantizaciones extremas: la tabla del repositorio ofrece desde Q8_0 hasta IQ2_XXS (7,96 GB), útil para medir la degradación de calidad (top-1 agreement frente al BF16 original) en hardware con poca VRAM.
- Integración vía API compatible con OpenAI: el autor ofrece un endpoint gestionado en AI/ML API para usar el modelo sin GPU, útil para prototipado rápido.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el límite de 4096 tokens de imagen permiten tareas de descripción, extracción o preguntas sobre capturas y figuras.
- Comparación de rendimiento en llama.cpp: los datos de `llama-bench` en una H100 80 GB permiten calibrar expectativas de throughput antes de desplegar en hardware propio.

## Benchmarks y rendimiento

El repositorio incluye una tabla de fidelidad frente al modelo BF16 original (top-1 agreement sobre 16 fragmentos de 2.048 tokens) y velocidad de generación medida con `llama-bench` en una H100 80 GB. El autor advierte de que estas cifras acompañaron al build y no se han re-ejecutado.

| Cuantizacion | Tamano | Top-1 agreement | Tok/s (H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7% | 73,6 |
| Q6_K | 22,87 GB | 95,7% | 78,2 |
| Q5_K_M | 19,81 GB | 95,2% | 80,6 |
| Q4_K_M | 16,94 GB | 94,0% | 91,9 |
| IQ4_XS | 15,22 GB | 93,9% | 110,1 |
| Q3_K_M | 13,68 GB | 90,3% | 98,9 |
| IQ3_S | 12,52 GB | 91,6% | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1% | 88,8 |
| Q2_K | 10,69 GB | 86,0% | 119,8 |
| IQ2_M | 9,85 GB | 85,6% | 89,6 |
| IQ2_S | 9,13 GB | 82,6% | 91,3 |
| IQ2_XS | 8,71 GB | 80,6% | 94,4 |
| IQ2_XXS | 7,96 GB | 75,6% | 102,4 |

MMLU y XSTest no están medidos para este build según el propio autor. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: según la cuantización, desde unos 8 GB (IQ2_XXS, 7,96 GB de pesos) hasta unos 30 GB (Q8_0, 29,61 GB). Para uso multimodal hay que sumar el mmproj (3,85 GB en BF16 o F16) y la caché KV según el contexto configurado.
- GPU recomendadas: el autor midió velocidad en una H100 80 GB con `llama-bench`. Para Q8_0 y Q6_K se necesita una GPU de 40-80 GB (A100 40/80 GB, H100). Q4_K_M (16,94 GB) más mmproj cabe en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones Q4_K_M o inferiores; en tarjetas de 16 GB con IQ4_XS o Q3_K_M (sin contar el mmproj, que habría que evaluar); en 12 GB con IQ3_S o inferiores.
- Opciones de despliegue: llama.cpp (probado con el commit af0cdb0), mediante `llama-server` con `--jinja -ngl 99 -c 8192 -np 1 -fa on`; para imágenes, añadir `--mmproj mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf --image-max-tokens 4096`. También disponible como endpoint gestionado en AI/ML API.
- Latencia y throughput: los valores de la tabla anterior (73,6 a 119,8 tok/s en H100 80 GB) son la única referencia publicada; no hay datos para otras GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored GGUF (este) | 30B | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF + mmproj + LoRA |
| Muse Glimmer 1.5 30B (base, meta-models) | 30B | no disponible | Si | Apache 2.0 | no disponible |
| Alternativas de 30B abliterated en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Build experimental: el autor lo califica como "first experimental build" y los archivos GGUF se estaban subiendo en el momento de la publicación; los enlaces solo funcionan cuando termine la subida.
- Métricas no verificadas: el autor indica que las cifras de top-1 agreement y velocidad acompañaron al build y no se han re-ejecutado.
- Sin benchmarks de calidad: MMLU y XSTest no están medidos para este build, por lo que no hay evidencia publicada de que la edición de pesos no degrade tareas de razonamiento o conocimiento.
- Sonda de seguridad limitada: la comprobación de ausencia de rechazos se basa en 32 prompts (12 dañinos en inglés, 12 en ruso, 8 inocuos) y el propio autor señala que el modelo original también la superó, por lo que es una comprobación de sanidad y no una comparación.
- Riesgo de contenido dañino: al eliminar la dirección de rechazo, el modelo puede producir respuestas que el modelo base rechazaría; no es apto para despliegues orientados al público sin moderación externa.
- Sesgos y alucinaciones: no hay información sobre sesgos conocidos ni tasas de alucinación; la edición de pesos puede alterar el comportamiento en dominios sensibles de forma no medida.
- Idiomas: no se declaran idiomas soportados; la dirección de rechazo se calculó solo con prompts en inglés y ruso, por lo que el efecto de la edición en otros idiomas es desconocido.
- Licencia: Apache 2.0 según el repositorio, pero los pesos pertenecen a Meta y hay una política de uso adicional (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial.
- El LoRA de rango 1 (0,01 GB) está pensado para aplicarse sobre un GGUF estándar, no sobre los GGUF ya editados de este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Endpoint gestionado en AI/ML API: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored
- Catálogo de modelos uncensored de AI/ML API: https://aimlapi.com/uncensored-ai
- Discord del autor: https://discord.gg/pnv9K7D3Dg
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/af0cdb0a1e502a5610e4d44cb2047d27208f8c60
