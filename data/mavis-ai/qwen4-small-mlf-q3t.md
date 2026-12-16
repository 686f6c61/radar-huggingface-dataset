# mavis-ai/Qwen4-Small-MLF-Q3T

## Resumen

mavis-ai/Qwen4-Small-MLF-Q3T es una build cuantizada en formato Q3T (trellis-coded) del modelo multimodal Qwen4-35B-A3B del Qwen Team, con el LoRA "Multilingual Fix" de LPFchan fusionado en la cabeza de salida a fuerza 0,6. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, acompanado de una tabla de embeddings de n-gramas de 20.000 millones de parametros y un modulo MTP (multi-token prediction) de 2.000 millones. El contexto nativo es de 1.048.576 tokens.

La relevancia de esta ficha radica en su empaquetado altamente especializado: no es un checkpoint generico, sino un derivado cuantizado sin entrenamiento adicional (data-free) pensado para ejecutarse exclusivamente en Q.E.L.V.A.R.I., el motor de inferencia integrado en R.E.V.I.S., un "Cognitive OS" local para Mac con Apple Silicon. Requiere descargar por separado una tabla de n-gramas (repositorio Qwen4-Small-NGram-Q8 o Qwen4-Small-NGram) y no es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.

El pipeline declarado es image-text-to-text, por lo que el modelo mantiene capacidades de vision del checkpoint original. La licencia es Apache 2.0, heredada tanto del modelo base como del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal hibrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos |
| Parametros totales | 35B (modelo base) + 20B de tabla de n-gramas + 2B de modulo MTP |
| Parametros activos | 3B por token (256 expertos enrutados, 8 activos por token + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q3T (trellis-coded); tabla de n-gramas en Q8 (8-bit affine, group size 32) o BF16 |
| Idiomas soportados | No disponible (la model card menciona mejora en mas de 60 idiomas via el LoRA, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codificacion trellis; requiere tabla NGram externa en formato propio |

Datos adicionales del modelo base: hidden size 2048, expert intermediate size 512, vocabulario 248.320. Tamano del repositorio: 17,3 GB. Tamano de la tabla NGram-Q8: 23,04 GB (21,5 GiB); tabla NGram completa: 40,96 GB (38,1 GiB).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atencion en sus 40 capas: 30 capas de Gated DeltaNet (una variante de atencion lineal/SSM) y 10 capas de Qwen Sparse Attention, cada una seguida de una capa MoE con 256 expertos enrutados (8 activos por token mas un experto compartido). Ademas incorpora una tabla de embeddings de n-gramas (bigramas y trigramas) de 20.000 millones de parametros leida en la capa 2, con 160.003.584 filas de 128 valores, y un modulo MTP (multi-token prediction) de 2.000 millones de parametros que actua como drafter para decodificacion especulativa.

Esta build concreta no aplica ningun entrenamiento: es una cuantizacion data-free del checkpoint oficial BF16 (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) con el LoRA de LPFchan (Global v3.2, revision `b34eb577a3a488f593a992c8f7a2f82cbf940a67`) fusionado en la cabeza de salida a fuerza 0,6. El LoRA es de rango 37, solo sobre la capa de salida, y segun su autor fue resuelto en un paso mediante regresion ridge sobre las activaciones del propio modelo (sin entrenamiento por gradiente); su objetivo es reducir caracteres chinos simplificados espurios, empalmes entre sistemas de escritura y palabras en ingles sueltas en mas de 60 idiomas. Los expertos enrutados se almacenan como tensores con codificacion trellis que requieren los kernels de decodificacion de Q.E.L.V.A.R.I.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text): el modelo base acepta entradas de imagen y texto.
- Razonamiento y generacion de codigo y matematicas (capacidades propias del modelo base Qwen4, no detalladas en la informacion disponible).
- Decodificacion especulativa nativa mediante el modulo MTP incluido.
- Mejora multilingue: el LoRA fusionado reduce contaminacion de chino simplificado y empalmes de escritura en mas de 60 idiomas (segun el autor del adaptador).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision: inferidas del pipeline tag image-text-to-text, sin detalle adicional disponible.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo esta disenado para R.E.V.I.S., un "Cognitive OS" 100% local para Mac; se ejecutaria en Q.E.L.V.A.R.I. sobre macOS 27 o posterior, aprovechando el MTP para decodificacion especulativa y la tabla NGram-Q8 como configuracion estandar.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text con contexto de 1M de tokens, puede ingerir documentos extensos con figuras y responder preguntas sobre ellos en una sola pasada.
- Generacion multilingue en produccion: el LoRA "Multilingual Fix" esta pensado para reducir contaminacion entre idiomas (chino simplificado espurio, empalmes de escritura, palabras en ingles sueltas) en mas de 60 idiomas, util en aplicaciones de traduccion o atencion al cliente multilingue.
- Analisis de repositorios y codebases largos: la ventana de 1.048.576 tokens permite cargar proyectos completos para revision, resumen o generacion de codigo contextualizada.
- Agentes multi-paso en local: R.E.V.I.S. se presenta como plataforma para IA multi-agentica; el modelo puede actuar como cerebro de agentes con estado conversacional persistente (la model card menciona que el estado de conversacion se conserva entre cambios de forma de la tabla NGram).
- Inferencia privada sin nube: al ejecutarse integramente en local via Q.E.L.V.A.R.I., es adecuado para escenarios con requisitos de privacidad donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de KLD y velocidad medidas con la tabla NGram-Q8, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: el repositorio de pesos ocupa 17,3 GB, pero requiere ademas la tabla NGram externa: 23,04 GB (21,5 GiB) en la version Q8 estandar o 40,96 GB (38,1 GiB) en la version BF16. El total en disco supera los 40 GB en la configuracion estandar.
- Plataforma: exclusivamente Apple Silicon (tags apple-silicon); requiere macOS 27 o posterior.
- GPU: no aplica a GPUs NVIDIA/AMD; el motor Q.E.L.V.A.R.I. esta construido para Mac. No se dispone de datos sobre modelos concretos de chip Apple recomendados.
- Motor de inferencia: unicamente Q.E.L.V.A.R.I. (integrado en R.E.V.I.S.). No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada (la decodificacion especulativa via MTP esta soportada, pero sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MLF-Q3T | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Solo Q.E.L.V.A.R.I. / R.E.V.I.S. en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Checkpoint oficial BF16; formatos de despliegue estandar |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rango 37, capa de salida) sobre Qwen4-35B-A3B | Heredado del base | Apache 2.0 | Adaptador separado, aplicable al modelo base |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en Q.E.L.V.A.R.I. sobre macOS 27 o posterior con Apple Silicon.
- Dependencia obligatoria de una tabla NGram externa: sin `Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram` colocada junto al directorio del pack, la carga se rechaza con el codigo `unsupportedProfile`. Una tabla colocada dentro del directorio del pack tampoco se lee.
- El LoRA se aplica a fuerza 0,6 en lugar del 1,0 con el que su autor publico las cifras; mavis-ai no ha reproducido los resultados del adaptador.
- No se ha realizado ningun entrenamiento en esta build: es una cuantizacion data-free, por lo que la perdida de calidad respecto al BF16 original no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no hay listado explicito; la mejora multilingue se describe de forma cualitativa (mas de 60 idiomas) sin cifras verificadas por mavis-ai.
- Licencia Apache 2.0: permite uso comercial, pero los derechos del modelo base pertenecen al Qwen Team y los del adaptador a LPFchan; mavis-ai no reclama propiedad alguna.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tabla NGram Q8 (estandar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla NGram completa: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter): https://x.com/mavis_ai_jp
