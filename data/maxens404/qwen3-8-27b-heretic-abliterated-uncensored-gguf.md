# Maxens404/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored (GGUF) es una variante "abliterated" del modelo Qwen/Qwen3.8-27B, publicada por el usuario Maxens404. Se construye sobre la ablación ARA previa de Tim Rohrbaugh (`trohrbaugh/Qwen3.8-27B-heretic-ara`) y aplica dos pasadas adicionales de ARA (Arbitrary-Rank Ablation) con el objetivo de eliminar las últimas negativas residuales del modelo base, reduciendo las negativas de 3/100 a 0-1/100 con un deterioro comportamental bajo (KL ≈ 0,0085).

El modelo conserva la arquitectura del Qwen3.8-27B original: un híbrido Gated DeltaNet con 27B parámetros totales, 64 capas (16 de atención estándar con GQA y 48 de atención lineal Gated DeltaNet), tamaño oculto 5120, vocabulario de 248 320 tokens y una ventana de contexto de 262 144 tokens. Se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones `imatrix`, y mantiene la licencia Apache-2.0 del modelo base.

Es relevante porque combina una ventana de contexto muy grande (262K) con un proceso de ablación documentado y reproducible, orientado a usos de roleplay, escritura creativa e investigación que requieren respuestas sin filtros de negativa. El autor advierte explícitamente de que no es apto para todas las audiencias (18+) y que se han reducido los salvaguardas de seguridad por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen3_5_text`: 16 capas de atención estándar (GQA, 24 cabezas Q / 4 cabezas KV, head_dim 256) + 48 capas de atención lineal Gated DeltaNet |
| Parametros totales | 26 895 998 464 (27B, metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | GGUF con `imatrix`; familia `*-multilingual*.gguf` recomendada y 53 rutas GGUF RVN heredadas; subconjunto `*-mtp.gguf` con cabeza de borrador MTP incorporada |
| Idiomas soportados | No disponible (los metadatos del Hub no listan idiomas; la model card menciona una familia "multilingual" sin detallar qué idiomas) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp). El repo también incluye `transformers` y `safetensors` en los metadatos; el tamaño total del repositorio es de 1645,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.8-27B: un transformer híbrido que intercala 16 bloques de atención estándar con 48 bloques de atención lineal Gated DeltaNet, con tamaño oculto de 5120, 64 capas en total y un vocabulario de 248 320 tokens. La atención estándar usa GQA con 24 cabezas de consulta y 4 de clave-valor, con `head_dim` de 256. La ventana de contexto nativa es de 262 144 tokens.

El proceso de modificación no es un reentrenamiento clásico, sino una edición de pesos mediante ARA (Arbitrary-Rank Ablation), implementada en el proyecto `p-e-w/heretic`. A diferencia de la ablación direccional clásica (restar una única dirección de negativa), ARA plantea la ablación como un problema de optimización de matriz: para cada módulo objetivo (proyección de salida de atención y proyección down del MLP) se recogen activaciones con prompts "buenos" (peticiones inocuas) y "malos" (peticiones dañinas), y se optimiza el peso con LBFGS para preservar las salidas en los buenos (manteniendo bajo el KL), dirigir las salidas de los malos hacia la variedad de salidas de los buenos (mediante distancias a los k vecinos más cercanos) y además empujarlas lejos de las salidas originales de los malos. La versión RVN aplica tres pasadas totales: una del autor original (`trohrbaugh`, negativas 3/100, KL 0,0535) y dos adicionales de Maxens404 (KL 0,0085, negativas 0-1/100), con el mismo conjunto de parámetros (start 26, end 56, preserve 0,9432, steer 0,0009, overcorrect 0,5038, neighbor 10). La model card agradece a Tim Rohrbaugh sus contribuciones al código de heretic, incluida la preservación de normas de fila y el soporte de híbridos Qwen3.5 MoE/DeltaNet, necesario para poder aplicar la ablación a capas DeltaNet. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de roleplay, uso declarado principal según los tags del repositorio.
- Respuestas sin negativas sobre categorías que en el modelo base estaban bloqueadas (ablación deliberada).
- Compatibilidad con la plantilla de chat oficial de Qwen3.8 incrustada en los GGUF, incluida la familia `*-multilingual*.gguf` y las rutas RVN heredadas.
- Control de modo "thinking" y llamadas a herramientas (tool calling) en formato compatible con la API de OpenAI: la model card indica que cada artefacto multilingual pasó una prueba por archivo de tool-call y control de thinking.
- Decodificación especulativa mediante la cabeza MTP/NextN oficial de Qwen3.8 incrustada en los archivos `*-mtp.gguf` (los archivos base excluyen MTP).
- Capacidades multilingües: la model card menciona una familia "multilingual" de cuantizaciones, pero no se detallan los idiomas soportados.
- No se documentan capacidades de visión, audio ni matemáticas específicas.

## Casos de uso

- Roleplay y escritura creativa para audiencias adultas: el modelo está entrenado sobre un base de 27B con ventana de 262K tokens y sin negativas, lo que permite mantener personajes y tramas largas en conversaciones multi-turno sin rechazos por contenido sensible. Es el caso de uso principal declarado por el autor.
- Generación de ficción larga: con 262 144 tokens de contexto se pueden mantener arcos narrativos completos y coherentes con capítulos anteriores, algo inviable en modelos de contexto corto.
- Investigación sobre seguridad y alineación: el proceso ARA está documentado con métricas (KL, tasa de negativas) y parámetros de optimización, por lo que sirve como caso de estudio reproducible para medir cómo evoluciona la tasa de rechazo frente al deterioro comportamental.
- Evaluación comparativa de ablaciones: al disponer de tres versiones encadenadas (base, `-ara` y RVN) se pueden comparar directamente el impacto de cada pasada de ARA sobre KL y tasa de negativas.
- Asistentes de redacción sin filtros en entornos controlados: la compatibilidad con tool calling y control de thinking permite integrarlo en aplicaciones con plantilla de chat de Qwen3.8 y herramientas externas, siempre que el despliegue asuma la reducción de salvaguardas.
- Despliegue local en llama.cpp con cuantizaciones imatrix: los archivos GGUF permiten ejecutar el modelo en estaciones de trabajo o servidores sin GPU de datacenter, y los archivos `*-mtp.gguf` permiten acelerar la decodificación con decodificación especulativa en escenarios de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados en la model card son del procedimiento de ablación: tasa de negativas y divergencia KL del modelo fuente (`-ara`: 3/100 negativas, KL 0,0535) y de la versión RVN (0-1/100 negativas, KL 0,0085). No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar.

## Requisitos de hardware

- VRAM estimada: con 27B parámetros totales, el tamaño en memoria depende de la cuantización; en GGUF con cuantizaciones tipo Q4 el peso ocuparía aproximadamente 15-17 GB y en Q8 cerca de 27-29 GB. La model card no publica tamaños por archivo ni cifras de VRAM, por lo que estos valores son estimaciones generales basadas en el número de parámetros, no datos del autor.
- GPU recomendadas: no disponible en la documentación. Para cuantizaciones Q4/Q5, GPUs consumer de 24 GB (RTX 4090) son el mínimo razonable; para mayor precisión o contexto completo de 262K se necesitaría una A100/H100 o varias GPU.
- Cabe en GPU consumer: el modelo podría caber en una RTX 4090 en cuantizaciones de 4-5 bits si el contexto usado no es el máximo; con contexto cercano a 262K la caché KV dispararía el consumo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y cualquier servidor compatible con GGUF como llama-server u Ollama. Los metadatos indican `endpoints_compatible` y los archivos incrustan la plantilla de chat oficial de Qwen3.8 con soporte de tool calling en formato OpenAI. No se menciona soporte en vLLM ni TGI para estos pesos.
- Latencia y throughput: no disponible. Los archivos `*-mtp.gguf` incorporan la cabeza de borrador MTP para decodificación especulativa, lo que puede mejorar el throughput de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de negativas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 27B | 262 144 | No documentada en esta ficha | Apache-2.0 | Hugging Face |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262 144 | 3/100, KL 0,0535 | Apache-2.0 | Hugging Face |
| Maxens404/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (RVN) | 27B | 262 144 | 0-1/100, KL 0,0085 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |

Los tres modelos comparten arquitectura, tamaño y contexto; la diferencia está en el número de pasadas de ablación ARA y en la tasa de negativas resultante. No se dispone de datos de benchmarks estándar para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene los salvaguardas de seguridad reducidos por diseño: responde a peticiones dañinas que el base Qwen3.8-27B rechazaría. El autor lo restringe a audiencias adultas (18+) y lo destina a investigación, escritura creativa y roleplay.
- Riesgo de alucinación: no hay datos específicos, pero la ablación de pesos puede degradar capacidades generales; la propia model card reporta una divergencia KL de 0,0085 respecto al modelo fuente, que mide el cambio de comportamiento en prompts inocuos.
- El autor indica que "ciertas barreras se dejan puestas intencionadamente" y que queda una negativa residual en la medición independiente (0-1/100).
- La ablación se aplicó sobre capas DeltaNet del híbrido; la model card señala que esto dependió de contribuciones específicas al código de heretic, lo que implica que una reconstrucción del proceso requiere esa versión del código.
- Licencia Apache-2.0 heredada del base: permite uso comercial, pero el propio autor advierte de la responsabilidad legal y ética del usuario al desplegar un modelo sin filtros.
- El repositorio incluye archivos heredados ("legacy") de una ablación anterior que el autor recomienda no usar en nuevos despliegues; las cuantizaciones recomendadas son la familia `*-multilingual*.gguf` y las rutas RVN.
- Idiomas soportados no determinados; no hay garantía de calidad multilingüe fuera de los idiomas que dominaba el base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 1645,3 GB que incluye muchos archivos; conviene seleccionar la cuantización concreta antes de descargar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Maxens404/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ablación fuente ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (ARA): https://github.com/p-e-w/heretic
