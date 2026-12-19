# ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4

## Resumen
SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 es un checkpoint de un modelo de lenguaje de 20.612.407.168 parametros (segun metadatos del Hub) especializado en escribir demostraciones formales en Lean 4. Lo desarrolla el usuario ahrazzle y deriva de PrincetonPLI/Goedel-Prover-V3 a traves de la version intermedia ahrazzle/SiliGoedel-V3.2. Su proposito es generar pruebas verificables por el comprobador de Lean en un entorno de GPU CUDA, no actuar como un asistente conversacional general.

La innovacion principal es una cuantizacion selectiva: solo las 192 matrices MLP (17,11B parametros) se comprimen a NVFP4 con empaquetado Joint1b x 4/6 (5,5625 bits por peso, 22,2619 dB de SQNR), mientras que las 208 matrices de mezcla de tokens (144 matrices recurrentes Gated-DeltaNet y 64 proyecciones de atencion completa) permanecen en BF16 exacto. Esta decision se justifica porque comprimir tambien las proyecciones de atencion degradaba el rendimiento de pruebas Lean de 29/80 a 19/80.

El resultado es un checkpoint de 31,47 GB en 8 shards que ahorra 1,8481x en el backbone lineal y 1,7095x en el total, con una calidad de 23/80 pruebas resueltas en solitario y 27/80 cuando se combina con el controlador de escalado Hone-X 24B TubeGuard, frente a las 29/80 del modelo sin cuantizar. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated-DeltaNet (GDN) mas atencion completa, con 48 capas y 16 capas de atencion completa; 400 matrices lineales en el backbone |
| Parametros totales | 20.612.407.168 (segun metadatos del Hub); 17,11B en las 192 matrices MLP comprimidas |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 con empaquetado Joint1b x 4/6 (bloques de 4 o 6 bits adaptativos, 5,5625 bpw promedio, 22,2619 dB SQNR); matrices de mezcla de tokens en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 31,47 GB / 29,31 GiB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer hibrida con dos tipos de capas: 48 capas con matrices recurrentes Gated-DeltaNet (144 matrices en total) y 16 capas con proyecciones de atencion completa (64 matrices q/k/v/o_proj). La cuantizacion se aplica exclusivamente a las 192 proyecciones MLP densas, que suman 17,11B parametros y se almacenan en NVFP4 con empaquetado bit-exacto Joint1b x 4/6: cada bloque de pesos comparte una escala y puede gastar 4 o 6 bits de forma adaptativa, con una media de 5,5625 bits por peso y 22,2619 dB de SQNR. Las 208 matrices de mezcla de tokens permanecen en BF16 exacto, lo que produce 8,6578 bpw sobre las 400 matrices del backbone.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El unico dataset referenciado en los metadatos es Salesforce/wikitext, empleado aparentemente para evaluar la perplejidad de retencion (8,5983 frente a 8,4030 en BF16). Como innovacion tecnica destacable, el checkpoint se acompana de Hone-X 24B TubeGuard, un controlador causal de 24 bytes con aritmetica de enteros en punto fijo que observa la separacion entre las dos opciones de siguiente token mas probables y escala solo los pasos inciertos al modelo BF16 sin cuantizar, con un presupuesto objetivo del 5% (4,79% realizado) y sin acceso a informacion posterior al token generado. Tambien se probo una sonda esferica de rescate (banco de direcciones int8 de 320,25 KiB) que supero al control aleatorio por 3 teoremas pero no alcanzo el umbral preregistrado por 1, por lo que no se incluye en el checkpoint.

## Capacidades
- Generacion de demostraciones formales en Lean 4 (verificables con leanchecker --fresh, cero axiomas, Lean 4.36.0).
- Razonamiento multi-paso para construccion de pruebas, con 48 capas GDN y 16 capas de atencion completa.
- Generacion de texto en ingles; el modelo es solo texto (ViT eliminado del checkpoint base).
- Escalado causal opcional mediante Hone-X 24B TubeGuard cuando se dispone del modelo BF16 de respaldo.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Generacion automatica de pruebas Lean 4 en pipelines de investigacion formal: el modelo produce tacticas y demostraciones que se validan con leanchecker en modo fresco, lo que permite filtrar alucinaciones mediante el propio comprobador.
- Verificacion formal de lemmas en proyectos de matematicas formalizadas: con 23/80 aciertos en solitario y 27/80 con escalado, es adecuado para generar candidatos que un revisor humano o un sistema de comprobacion descarta si fallan.
- Integracion en un flujo hibrido con respaldo BF16: el controlador TubeGuard de 24 bytes decide que pasos inciertos se envian al modelo sin cuantizar, manteniendo el 93,1% de la calidad BF16 con un presupuesto del 5% de escalado.
- Despliegue en GPUs de gama alta con memoria limitada: el checkpoint de 31,47 GB cabe en una H200 de 141 GB junto con el modelo BF16 de respaldo, y reduce el almacenamiento del backbone lineal en 1,8481x.
- Evaluacion de tecnicas de cuantizacion selectiva: el checkpoint sirve como referencia reproducible para estudiar el impacto de comprimir MLP frente a matrices de mezcla de tokens en tareas de razonamiento largo.
- Generacion de corpus sintetico de pruebas para entrenamiento de modelos verificadores: las demostraciones generadas y validadas por Lean pueden alimentar datasets de formalizacion.
- Benchmarking de velocidad de decodificacion en entornos CUDA: el autor publica 134,24 tok/s en una comprobacion de recarga en frio sobre H200.

## Benchmarks y rendimiento

| Metrica | BF16 (sin cuantizar) | NVFP4 selectivo (solo) | NVFP4 + Hone-X 24B (5%) |
|---|---|---|---|
| Lean Pass@1 (80 teoremas, Pure-Init) | 29/80 | 23/80 | 27/80 (33,75%, 93,1% de BF16) |
| Cuantizacion de todas las 400 matrices (referencia) | 29/80 | 19/80 | 20/80 |
| Perplejidad WikiText-2 (held-out) | 8,4030 | 8,5983 | No disponible |
| Tasa de flip de tokens (teacher-forced vs BF16) | - | 1,62% (68/4.208 tokens) | - |
| AUROC de flip con margen negativo | - | 0,9844 | - |
| Manipulacion de enunciados | 29 | 29 | 29 |
| Bucles de tacticas | 1 | 0 | 0 |
| Velocidad de decodificacion | - | 134,24 tok/s (H200, recarga en frio) | - |
| Prueba exacta de McNemar (dos colas) vs BF16 | - | - | p = 0,7266 |
| mean_first_mismatch_pos | 10,44 (All-400) | - | 32,81 |

## Requisitos de hardware
- VRAM estimada: 31,47 GB (29,31 GiB) solo para el checkpoint de 8 shards; si se usa la ruta de escalado hay que sumar el modelo BF16 sin cuantizar (53,80 GB de checkpoint completo segun la model card).
- GPU recomendadas: NVIDIA H200 (141 GB) para los resultados publicados; el checkpoint completo con respaldo BF16 requiere memoria suficiente para ambos.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano del checkpoint (31,47 GB) excede la VRAM de las GPU de consumo habituales, aunque no se han publicado pruebas al respecto.
- Opciones de despliegue: transformers (libreria declarada), safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 134,24 tok/s en la comprobacion de recarga en frio publicada sobre H200; no hay mas datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Lean (80 teoremas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 | 20,61B (17,11B en MLP comprimidas) | No disponible | 23/80 solo; 27/80 con Hone-X 5% | Apache 2.0 | Hugging Face (68 descargas) |
| PrincetonPLI/Goedel-Prover-V3 | No disponible | No disponible | 29/80 (BF16) | No disponible | Hugging Face (modelo base) |
| ahrazzle/SiliGoedel-V3.2 | No disponible | No disponible | 29/80 (BF16, referencia) | No disponible | Hugging Face (modelo base) |
| Goedel-Prover-V3 con solo MLP cuantizado (stock) | No disponible | No disponible | 21/80 | No disponible | No disponible |

## Limitaciones y advertencias
- La calidad cae de 29/80 a 23/80 en solitario; sin el controlador Hone-X y el respaldo BF16 se pierden 6 teoremas frente al modelo sin cuantizar.
- El escalado con Hone-X requiere cargar tambien el modelo BF16 completo, lo que anula parte del ahorro de memoria si ambos residen en la misma GPU.
- El modelo es solo texto y solo ingles; no se declara soporte multilingue ni multimodal.
- No es un modelo conversacional general: la model card advierte explicitamente que no sustituye la verificacion con Lean.
- Riesgo de alucinacion en demostraciones: el propio diseno depende de leanchecker para filtrar pruebas invalidas; se documentan 29 manipulaciones de enunciados tanto en BF16 como en la version cuantizada.
- La cuantizacion de las proyecciones de atencion completa degrada gravemente el rendimiento (19/80), por lo que no debe aplicarse a esas capas.
- La sonda esferica de rescate no se incluye por no alcanzar el umbral preregistrado.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base PrincetonPLI/Goedel-Prover-V3 en la informacion disponible.
- No se dispone de datos de contexto maximo, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4
- Modelo base PrincetonPLI/Goedel-Prover-V3: no se proporciona URL directa en la informacion disponible
- Modelo base ahrazzle/SiliGoedel-V3.2: no se proporciona URL directa en la informacion disponible
- Dataset referenciado: Salesforce/wikitext (no se proporciona URL directa en la informacion disponible)
