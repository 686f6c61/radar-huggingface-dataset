# Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-INT4

## Resumen

Qwen4-35B-A3B Local Agent (AWQ INT4) es una compilación cuantizada a 4 bits del modelo Qwen4-35B-A3B, publicada por el usuario Mohammed-nabulsi en Hugging Face. Se trata de una cuantización W4A16 con AWQ (Activation-aware Weight Quantization) en la que únicamente los expertos enrutados del modelo MoE se comprimen a INT4, mientras que el resto de componentes críticos (atención, atención lineal Gated DeltaNet, indexador de atención dispersa, routers, experto compartido, embeddings, lm_head y la cabeza MTP de decodificación especulativa) se mantienen en BF16 completo.

El objetivo declarado es doble: por un lado, permitir la ejecución en una única GPU de consumo de 32 GB (probado en una RTX 5090) con unos 45 GB de RAM, mediante streaming de la tabla n-gram desde un SSD NVMe; por otro, liberar aproximadamente 50 GB de VRAM en GPUs de gama alta (H100) para destinarlos a contexto más largo y a más sesiones de agente concurrentes en lugar de a pesos.

La relevancia actual reside en que es una build orientada específicamente a cargas de trabajo agénticas (coding, tool calling, SQL, trayectorias multi-paso), con decodificación especulativa MTP preservada y una calibración compuesta en buena parte por datos de agentes. El modelo base es un MoE de Qwen con 56.823.261.843 parámetros totales según los safetensors reales, licencia Apache 2.0 y pipeline text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal Gated DeltaNet, atención dispersa con indexador, hiper-conexiones y cabeza MTP de decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma el número exacto en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 INT4, group size 32, solo expertos enrutados; resto en BF16 (mixed-precision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM; no se indica GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que incorpora atención lineal Gated DeltaNet, un indexador de atención dispersa que selecciona qué tokens previos puede ver cada paso, hiper-conexiones entre capas y un experto compartido que se ejecuta en todos los tokens. Incluye además una cabeza MTP (multi-token prediction) empleada para decodificación especulativa, y una torre de visión junto con una tabla n-gram (PLE) que se distribuyen sin cambios en esta build.

Esta compilación concreta no reentrena el modelo: aplica cuantización AWQ INT4 con grupo de 32 (cuatro veces más fino que el grupo 128 habitual) exclusivamente sobre los expertos enrutados, manteniendo en BF16 los componentes que determinan a qué atiende el modelo, qué expertos se activan y qué token se emite. La calibración se compone aproximadamente al 50 % de datos de coding, tool calling, SQL y trayectorias reales de agentes multi-paso, renderizadas con el formato de Qwen4. El autor declara que la build iguala al original BF16 dentro del ruido de muestreo en 8 benchmarks reservados.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo thinking (etiquetas think) desactivable en evaluación.
- Generación de código: HumanEval+ y LiveCodeBench evaluados en la model card.
- Function calling y tool calling, con resultado declarado en BFCL.
- Capacidades agénticas: trayectorias multi-paso, uso de herramientas y estado multi-turno.
- Text-to-SQL: evaluación sobre un conjunto sintético de 500 ejemplos.
- Razonamiento matemático: evaluación sobre NuminaMath-CoT.
- Seguimiento de instrucciones: evaluación IFEval a nivel de prompt.
- Capacidades de visión: el pipeline es image-text-to-text y la torre de visión se incluye sin cambios.
- Decodificación especulativa MTP preservada (aceptación de draft del 48,3 % frente al 49,1 % en BF16).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código en local: el modelo puede ejecutar bucles de edición de ficheros, ejecución de tests y corrección sobre una única RTX 5090 de 32 GB, gracias a que solo los expertos enrutados están en INT4 y el resto permanece en BF16 para preservar nombres de herramientas y tokens de código exactos.
- Asistente de tool calling en producción: con un 85,0 de AST accuracy en BFCL, es adecuado para orquestar APIs y funciones en pipelines donde el nombre exacto del parámetro y el JSON de salida son críticos.
- Generación de SQL sobre esquemas reales: el 77,8 de execution match en text-to-SQL lo hace utilizable para asistentes de consulta sobre bases de datos, con validación de ejecución previa a la entrega.
- Servicio de agentes concurrentes en GPU de gama alta: en una H100, al liberar unos 50 GB de VRAM frente a los pesos BF16, se puede destinar esa memoria a contexto más largo y a más sesiones simultáneas, lo que encaja en plataformas de agentes multi-tenant.
- Automatización de CI/CD con revisión de código: el modelo puede integrarse en pipelines para generar parches, ejecutar tests y proponer correcciones, con HumanEval+ de 89,0 en pass@1 con tests plus.
- Despliegue en estación de trabajo con poca RAM: con 45 GB de RAM y streaming de la tabla n-gram de 41 GB desde NVMe, es viable en equipos sin grandes cantidades de memoria, manteniendo decodificación especulativa a 217 tok/s en single-stream.
- Razonamiento matemático asistido: con 55,1 de boxed-answer match en NuminaMath-CoT, sirve para tutoría y verificación de pasos intermedios en entornos educativos o de investigación.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (self-reported, thinking off, temperatura 0, no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Referencia BF16 |
|---|---|---|---|
| HumanEval+ | pass@1 (plus tests) | 89,0 | 86,0 |
| HumanEval+ | pass@1 (base tests) | 93,9 | no disponible |
| LiveCodeBench (150 newest, release test6) | pass@1 | 40,7 | 37,3 |
| BFCL non-live AST (200) | AST accuracy | 85,0 | 79,5 |
| IFEval | prompt-level strict | 80,6 | 79,3 |
| IFEval | prompt-level loose | 83,9 | no disponible |
| synthetic_text_to_sql (test, 500) | execution match | 77,8 | no disponible |
| NuminaMath-CoT (test, 98) | boxed-answer match | 55,1 | no disponible |

Rendimiento de decodificación especulativa declarado: aceptación de draft del 48,3 % frente al 49,1 % en BF16, con 217 tok/s en single-stream sobre RTX 5090.

## Requisitos de hardware

- VRAM estimada: unos 22 GB para los expertos cuantizados frente a unos 72 GB en BF16; el conjunto encaja en una GPU de 32 GB.
- RAM: unos 45 GB son suficientes si la tabla n-gram de 41 GB se transmite desde SSD NVMe; si se prefiere mantenerla en RAM, se necesitan unos 56 GB libres.
- GPU probada: RTX 5090 (32 GB) para esta build; H100 como referencia BF16.
- Cabe en GPU de consumo: sí, en RTX 5090; en modelos con menos de 32 GB de VRAM no se garantiza según la información disponible.
- Almacenamiento: se recomienda NVMe para el streaming de la tabla n-gram; el repositorio ocupa 67,4 GB.
- Despliegue: el autor indica servirlo con vLLM; los tags mencionan compressed-tensors y transformers, pero no se confirman otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: 217 tok/s en single-stream en RTX 5090 con decodificación especulativa MTP activa.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-INT4 (esta build) | 56,8 B | no disponible | Apache 2.0 | safetensors INT4/BF16 mixto | 22 GB de expertos, MTP preservado, 217 tok/s en 5090 |
| Qwen4-35B-A3B (BF16 original) | 56,8 B | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad; unos 72 GB de expertos en GPU |
| Otras cuantizaciones INT4 del mismo base | no disponible | no disponible | Apache 2.0 | no disponible | No se dispone de datos comparativos en la información |

No se dispone de información sobre modelos comparables de otros fabricantes con los que contrastar parámetros, contexto y rendimiento en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no están verificados de forma independiente; deben tomarse como indicativos.
- La cuantización INT4, aunque selectiva, puede degradar tareas no cubiertas por la calibración (coding, tool calling, SQL y agentes); no hay datos sobre otros dominios.
- El modelo base es un MoE con atención lineal y componentes propietarios de Qwen; la compatibilidad con herramientas distintas de vLLM no está confirmada.
- El streaming de la tabla n-gram desde NVMe puede introducir latencia adicional y depende de la velocidad del SSD.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento en contextos muy largos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en matemáticas (55,1 en NuminaMath-CoT) y en SQL sin validación de ejecución.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- HumanEval+ (EvalPlus): https://github.com/evalplus/evalplus
- LiveCodeBench: https://livecodebench.github.io/
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- IFEval: https://github.com/google-research/google-research/tree/master/instruction_following_eval
- NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
