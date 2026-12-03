# kigimues/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) disperso y multimodal desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario kigimues, no contiene los pesos originales sino cuantizaciones GGUF no uniformes del modelo base, generadas con las técnicas GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) desarrolladas en el IST-DASLab (Institute of Science and Technology Austria). El modelo base cuenta con 176.943.899.520 parametros totales y una arquitectura de 48 capas con 512 expertos enrutados por capa, de los cuales 10 se activan por token.

El problema que resuelve esta publicacion es el de hacer desplegable en hardware de consumo un MoE de casi 177.000 millones de parametros, mediante cuantizacion mixta que asigna un tipo de cuantizacion distinto a cada tensor segun su sensibilidad, respetando un presupuesto de tamano total. Los ficheros resultantes son GGUF estandar y funcionan sin modificaciones en llama.cpp, Ollama y LM Studio. Se incluye ademas un proyector de vision (`mmproj`) en BF16 para uso multimodal imagen-texto.

La relevancia actual radica en que permite ejecutar un modelo multimodal de gran escala con ventanas de contexto amplias en equipos con 64-96 GB de memoria, manteniendo calidad cercana al modelo original segun los datos del autor, y con variantes que van desde 66,4 GB (Q2_0, orientada a velocidad) hasta 83,6 GB (IQ3_S, recomendada por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso, 48 capas, 512 expertos enrutados por capa (10 activos por token), con proyector de vision |
| Parametros totales | 176.943.899.520 (incluye tabla de embeddings n-gram por capa de 51,2B parametros) |
| Parametros activos | 10 de 512 expertos por capa (parametros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); tabla n-gram fija a IQ4_NL (4,5 bpw); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por variante mas fichero mmproj separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos disperso con 48 capas y 512 expertos enrutados por capa, de los que 10 se activan por token. Los parametros se concentran en las matrices de los expertos: el 95% de los pesos cuantizables reside en ellos. Incluye una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 51,2B parametros que funciona como lookup y no como peso de matmul, por lo que se mantiene a un bit-width fijo de 4,5 bpw (IQ4_NL) en todas las variantes y queda excluida de la busqueda de cuantizacion. Dispone de un proyector de vision en BF16 (0,91 GB) que habilita el pipeline image-text-to-text.

Sobre el proceso de cuantizacion: GSQ es un metodo de cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizacion por gradiente directamente sobre la perdida de la tarea. La asignacion de tipos se hace por capa (no por experto, algo que GGUF no puede expresar). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal imagen-texto mediante el proyector `mmproj` en BF16 (pipeline image-text-to-text).
- Razonamiento y resolucion de tareas complejas (el autor reporta resultados en AIME25 para la variante IQ3_XXS).
- Capacidades de codigo: existe una variante especializada publicada por separado (Qwen3.8-Flash-Next-GSQ-RCO-Coder) que retiene 256 de los 512 expertos enrutados por capa.
- Eficiencia de inferencia por activacion dispersa: solo 10 de 512 expertos por capa se computan por token.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de gran escala: con la variante Q2_0 (66,4 GB) se puede ejecutar en un equipo con 64-96 GB de RAM/VRAM usando llama.cpp u Ollama, permitiendo analisis de imagenes y texto sin depender de la nube.
- Asistente conversacional con contexto amplio: el modelo base soporta conversaciones multi-turno; las variantes IQ3_S (83,6 GB) ofrecen la mayor fidelidad al modelo original, adecuadas para asistentes que requieren razonamiento sostenido.
- Procesamiento por lotes de documentos con imagenes: el pipeline image-text-to-text con el proyector BF16 permite extraer informacion de capturas, diagramas o formularios en pipelines automatizados.
- Generacion de codigo en produccion: la variante Coder (58,4 GB, 1,89 bpw efectivos) esta pensada para entornos de desarrollo asistido, con menor huella de memoria que las variantes generales.
- Investigacion en cuantizacion: los ficheros sirven como referencia reproducible de GSQ y RCO, permitiendo comparar curvas de calidad frente a bit-width (el autor incluye una grafica task average vs bit-width).
- Inferencia de baja latencia: Q2_0 ofrece 3,4x el throughput de prompt y 1,9x menos latencia extremo a extremo que IQ2_XS, adecuada para servicios interactivos donde la velocidad prima sobre la precision.
- Evaluacion comparativa de tecnicas de cuantizacion mixta: util para laboratorios que quieran medir el impacto de la asignacion por capa frente a la cuantizacion uniforme en modelos MoE.

## Benchmarks y rendimiento

El autor reporta los siguientes datos cualitativos y de rendimiento en la model card; no se incluyen cifras numericas de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado reportado |
|---|---|
| IQ3_S (3,50 bpw) | Iguala o supera al modelo base en todas las tareas evaluadas |
| IQ3_XXS (3,00 bpw) | Iguala al modelo base en AIME25 |
| Q2_0 vs IQ2_XS (throughput de prompt) | 3,4x mayor en Q2_0 |
| Q2_0 vs IQ2_XS (latencia extremo a extremo) | 1,9x menor en Q2_0 |
| Tasa de decodificacion de Q2_0 | Estable entre cargas de trabajo (segun el autor) |

No se han publicado resultados numericos de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 66,4 GB (Q2_0), 68,0 GB (IQ2_XS), 75,8 GB (IQ3_XXS), 83,6 GB (IQ3_S), mas 0,91 GB del proyector de vision si se usa multimodal.
- GPU recomendadas: no disponibles en la informacion; por tamano, se requiere al menos una GPU con 80 GB (A100 80GB, H100) o configuraciones multi-GPU. Las variantes de 66-68 GB podrian caber en una unica A100 80GB dejando margen para el contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual de forma completa; requeriria offloading a RAM del sistema o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soporte nativo de GGUF sin modificaciones); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: Q2_0 reporta 3,4x el throughput de prompt y 1,9x menor latencia que IQ2_XS, con tasa de decodificacion estable; no se proporcionan valores absolutos (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este repo, cuantizado) | 176,9B (MoE, 10/512 activos) | no disponible | Apache 2.0 | GGUF en HF | Cuatro variantes de 66,4 a 83,6 GB; multimodal |
| Qwen3.8-Flash-Next (base, BF16) | 176,9B | no disponible | Apache 2.0 | Pesos originales en HF | Referencia de calidad; requiere ~354 GB en BF16 |
| Qwen3.8-Flash-Next-GSQ-RCO-Coder | 176,9B (256 expertos retenidos) | no disponible | Apache 2.0 | GGUF en HF | Variante especializada en codigo, 58,4 GB, 1,89 bpw efectivos |
| Alternativas de otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La asignacion de cuantizacion se hace por capa, no por experto, porque GGUF no puede expresar granularidad por experto; esto limita la precision de la busqueda en modelos MoE.
- Las variantes de 2 bits (Q2_0, IQ2_XS) pueden degradar tareas de razonamiento y codigo; el autor solo garantiza paridad con el modelo base en IQ3_XXS (AIME25) e IQ3_S (todas las tareas).
- El repositorio es una cuantizacion de terceros (usuario kigimues), no una publicacion oficial del equipo Qwen; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- La tabla de embeddings n-gram (51,2B parametros) se mantiene a 4,5 bpw fijo y no se optimiza, lo que puede afectar a tareas que dependan de ese componente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que deben verificarse en su propia model card.
- El contexto maximo no esta documentado en la informacion disponible; planificar el despliegue sin asumir una ventana concreta.
- El uso multimodal requiere cargar el fichero `mmproj` adicional (0,91 GB) y un runtime que soporte vision en GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kigimues/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
