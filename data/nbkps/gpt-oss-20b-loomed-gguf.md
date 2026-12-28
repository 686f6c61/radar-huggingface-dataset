# nbKPS/gpt-oss-20b-Loomed-GGUF

## Resumen

gpt-oss-20b Loomed es un refinamiento en formato GGUF del modelo abierto openai/gpt-oss-20b, publicado por nbKPS bajo el paraguas de Kith Precision Services. Se distribuye en dos variantes: una fiel al original en MXFP4 (11,536 GiB) con dos adaptadores de salida de atención horneados en precisión F32, y una versión compacta IQ2_XS/IQ3_XXS (8,724 GiB, un 24,4 % menor) pensada para despliegues con menos memoria. Ambas comparten un sidecar de bucle con compuerta (`loop-gated-10-14.gguf`, 45,18 MiB) que reejecuta las capas 10 a 13 dos o tres veces por token, y una plantilla de chat Harmony corregida.

El modelo está orientado a generación de texto en inglés para programación, ingeniería de software, matemáticas/razonamiento y uso con herramientas y agentes. Hereda del original 21.976.440.384 parámetros totales en una arquitectura Mixture-of-Experts con expertos enrutados, y mantiene la identidad y el comportamiento de seguridad del modelo base de OpenAI. Su relevancia inmediata radica en que permite ejecutar gpt-oss-20b con la técnica de loop-transformers sobre `llama.cpp` (con parche propio) y sobre el servidor Annul, con pesos compartidos byte a byte con el original en la mayoría de tensores.

Es un derivado independiente, sin relación ni respaldo de OpenAI. Licencia Apache 2.0 heredada del base, solo idioma inglés declarado y contexto probado hasta 32K (aunque la arquitectura base admite 131K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con loop sidecar con compuerta (capas 10-13 reejecutadas 2-3 veces por token) |
| Parametros totales | 21.976.440.384 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 (arquitectura base); probado hasta 32K |
| Tipos de cuantizacion | MXFP4 (variante completa); IQ2_XS + IQ3_XXS (variante compacta, con expertos de capas 10-13 en MXFP4 y atención/embeddings en Q8_0) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más sidecar GGUF y plantilla `chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer Mixture-of-Experts con 24 capas y expertos enrutados (144 tensores de expertos en total). Sobre ese base se han introducido dos cambios: (1) dos adaptadores de salida de atención horneados en F32 a escala 1,0, uno de programación/razonamiento general sobre `blk.20-23.attn_output` y otro de alineación de registros sobre `blk.16-19.attn_output`; y (2) un sidecar de bucle con compuerta para las capas 10 a 13 que se ejecuta dos o tres veces, permitiendo "pensar" más por token sin aumentar el número de parámetros del tronco. Los 144 tensores de expertos enrutados, la cabeza de salida, los embeddings, routers, normalizaciones y vocabulario son byte-idénticos al modelo original.

La variante compacta se generó aplicando una matriz de importancia bidireccional (turnos Harmony generados por el modelo mezclados con texto general), comprimiendo los expertos de 20 capas a IQ2_XS (gate/up) e IQ3_XXS (down) con relleno de ceros en filas de entrada de 2880 a 3072, y manteniendo en MXFP4 los expertos de las capas de bucle para que el sidecar encaje sin reentrenamiento. No se realizó ablación de rechazos ni "uncensoring": el comportamiento de seguridad del base se mantiene (5/5 rechazos en prompts severamente dañinos, 3/3 respuestas limpias en benignos). La plantilla de chat Harmony se ha limpiado para separar `system` y `developer`, preservar instrucciones intermedias y renderizar salidas de herramientas como JSON crudo.

## Capacidades

- Generación de texto en inglés para programación y ingeniería de software.
- Razonamiento matemático y resolución de problemas multi-paso.
- Soporte de tool calling / function calling con esquemas JSON estándar en la plantilla de chat.
- Flujos agénticos con mantenimiento de mensajes `system` y `developer` intercalados.
- Modo de "pensamiento extendido" mediante el sidecar de bucle (2 o 3 pasadas sobre capas 10-13).
- Capacidad multilingüe: limitada al inglés según la model card.
- Sin capacidades de visión ni audio (modelo solo de texto).

## Casos de uso

- Generación de código en pipelines de CI/CD: usar la variante MXFP4 o la compacta como generador de parches o de pruebas, aprovechando el soporte de schema JSON en la plantilla de chat para que las herramientas invocadas devuelvan datos estructurados.
- Asistentes de código en IDE: integrar el GGUF con `llama.cpp` o el servidor Annul para autocompletado y refactorización en inglés, con KV en Q8_0 o FP16 para preservar calidad.
- Atención técnica automatizada: conversaciones multi-turno en inglés con hasta 32K de contexto probados, manteniendo el historial de instrucciones `system` y `developer` que la plantilla Harmony preserva.
- Razonamiento matemático asistido: activar `--passes 3` con el sidecar para tareas de álgebra o álgebra encadenada donde el modelo necesita "pensar" más por token.
- Evaluación de modelos abiertos en investigación: reproducir experimentos de loop-transformers comparando el sidecar en 2 y 3 pasadas frente al modelo base sin sidecar.
- Despliegue en hardware de consumo con la variante IQ2_XS/IQ3_XXS: 8,724 GiB de pesos permiten cargar el modelo en GPU de 12 GB o incluso CPU con llama.cpp parcheado, a cambio de recompilar `llama.cpp` tag b13042 con el parche incluido.
- Generación de documentación técnica en inglés: aprovechar el contexto largo (hasta 32K) para resumir repositorios y ficheros de configuración completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,5 GiB para la variante MXFP4 y ~8,7 GiB para la variante IQ2_XS/IQ3_XXS, más overhead de contexto (se recomienda KV en Q8_0 o FP16; la cuantización de KV a 4 bits degrada la calidad de programación en este modelo de 20B).
- GPU recomendadas: no especificadas por el autor; la documentación menciona soporte nativo en Annul con GPU AMD Strix Halo y ejecución en Metal, CUDA, Vulkan, ROCm o CPU a través de `llama.cpp` parcheado.
- En GPU de consumo: la variante compacta (8,724 GiB) cabe en GPU de 12 GB y en 16 GB con margen para contexto; la MXFP4 cabe en 16 GB.
- Opciones de despliegue: `llama.cpp` tag `b13042` con el parche `patches/gpt-oss-pad-loop-b13042.patch` (multi-paso); Annul v6 (`692ca88` o posterior) para GPU; `llama.cpp` upstream estándar solo ejecuta la variante MXFP4 en una pasada (no carga la compacta por el relleno a 3072).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Variante loop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b Loomed (este) | 21,98 B totales | 131.072 (probado 32K) | Sí, sidecar gated | Apache 2.0 | GGUF en HF |
| openai/gpt-oss-20b (base) | 21,98 B totales | 131.072 | No | Apache 2.0 | HF oficial de OpenAI |
| gpt-oss-20b cuantizado estándar (sin sidecar) | 21,98 B totales | 131.072 | No | Apache 2.0 | Múltiples autores en HF |
| Alternativas 20B genéricas en GGUF | Diversas | Variable | No | Variable | HF |

La comparación con otros modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base openai/gpt-oss-20b; no se ha realizado evaluación específica en esta ficha.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo es de propósito general y puede fabricar información.
- Contexto e idioma: probado hasta 32K (aunque la base soporta 131K) y limitado a inglés; no se garantiza calidad multilingüe.
- Licencia: Apache 2.0, uso comercial permitido con atribución; el parche de `llama.cpp` se ofrece bajo MIT para alinearse con el proyecto upstream.
- Cuantización de KV cache a 4 bits degrada la calidad de programación en el modelo de 20B; usar Q8_0 o FP16 en KV.
- La variante compacta IQ2_XS/IQ3_XXS no carga en `llama.cpp` upstream sin el parche incluido; requiere compilar el tag `b13042` con `patches/gpt-oss-pad-loop-b13042.patch`.
- Advertencia de seguridad de Annul: versiones anteriores a `692ca88` pueden filtrar prompts entre usuarios; actualizar el servidor.
- El modelo se identifica como ChatGPT si no se sobreescribe `chat_template_kwargs.model_identity`; un despliegue serio debe fijar la identidad.
- No ha habido ablación de rechazos, pero tampoco garantía de robustez frente a todos los prompts; revisar salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-20b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio Annul: https://github.com/Kith-Precision-Services/annul
- Nota de kept prompts de Annul: https://github.com/Kith-Precision-Services/annul/blob/main/docs/KEPT-PROMPTS-NOTE-2026-12-27.md
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros internos del repo: `loop-gated-10-14.gguf`, `chat_template.jinja`, `patches/gpt-oss-pad-loop-b13042.patch`, `SHA256SUMS`
