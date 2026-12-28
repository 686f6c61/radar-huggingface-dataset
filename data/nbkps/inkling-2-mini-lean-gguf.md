# nbKPS/Inkling-2-Mini-Lean-GGUF

## Resumen

Inkling 2 Mini Lean (GGUF) es una derivación cuantizada y ajustada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario nbKPS (el autor de la model card se identifica como Kith Precision Services). El modelo conserva la arquitectura de mezcla de expertos del original (24 capas, 128 expertos por capa, 8 activos por token) sin podar ningún experto, y aplica un ajuste fino con LoRA de rango 8 sobre las cuatro proyecciones de salida de atención de las capas 20-23. El resultado se cuantiza a unos 3,30 bits por peso (formatos IQ2_S e IQ3_S para los expertos, Q8_0 para atención, embeddings y salida), lo que permite ejecutarlo completo en una única GPU de 24 GB.

El modelo es solo de texto: la torre de visión del original no se incluye. Está orientado a generación de texto, programación, razonamiento y uso agéntico con herramientas, con una longitud de contexto declarada de hasta 1 millón de tokens. Su relevancia actual radica en que permite desplegar un modelo MoE de aproximadamente 27.000 millones de parámetros en hardware de consumo (RTX 3090 de 24 GB, Apple Silicon o AMD Strix Halo) mediante servidores de inferencia especializados.

Se trata de una derivación independiente no oficial: no está hecha ni respaldada por Thinking Machines Lab. El repositorio ocupa 10,7 GB y tenía 1079 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 24 capas (capas 6-17 repetidas tres veces), 128 expertos por capa, 8 activos por token |
| Parametros totales | 26.976.354.816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado hasta 1.000.000 de tokens |
| Tipos de cuantizacion | IQ2_S, IQ3_S (expertos), Q8_0 (atención, embeddings, salida), F32 (cuatro proyecciones de atención ajustadas); ~3,30 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10.748.822.880 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 24 capas en el que las capas 6 a 17 se repiten tres veces (reciclaje de capas), con 128 expertos por capa y 8 activos por token. Cada experto tiene un ancho de 1152 dimensiones. El ajuste fino consistió en un LoRA de rango 8 sobre la proyección de salida de atención de las capas 20-23, entrenado con 73 prompts propios (programación, ingeniería de software, uso de herramientas agénticas, razonamiento y formato de respuesta) cuyas respuestas correctas e íntegras fueron generadas por el propio Inkling 2 Mini y fusionadas a precisión completa. No se modificó nada más del modelo.

La cuantización se guió con una matriz de importancia calculada sobre texto general y sobre texto generado por el propio modelo. Se usó IQ3_S para las proyecciones de salida de las capas 0-5 y 20-23, e IQ2_S para las capas 6-19; en las proyecciones gate y up, IQ2_S en las capas 0-19 e IQ3_S en las 20-23. Para encajar los bloques de 256 dimensiones con expertos de 1152 de ancho, cada proyección down se rellena con columnas de ceros hasta 1280, con relleno equivalente de activaciones en tiempo de ejecución, de modo que el producto es idéntico al no rellenado. La perplejidad sobre texto general (ventanas de 2048 tokens, 69 fragmentos) es de 6,128 ± 0,057 frente a 5,959 con los mismos pesos antes de cuantizar, un aumento del 2,8 %.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no declarados en los metadatos).
- Programación y tareas de ingeniería de software, según los prompts de ajuste.
- Razonamiento y uso de herramientas agéntico en varios pasos.
- Llamada a herramientas y función orientada a agentes (etiquetado como `agentic`).
- Salida estructurada y control del formato de respuesta (parte del ajuste).
- Solo texto: las capacidades de visión del modelo base no están disponibles, ya que la torre de visión no se incluye.
- Compatible con endpoints que consumen el formato `conversational` y los tags de la ficha del Hub.

## Casos de uso

- Atención al cliente automatizada: un único modelo de 24 GB y contexto de hasta 1 M de tokens permite gestionar conversaciones multi-turno con historial largo sin truncar el contexto.
- Generación de código en producción: se integra en pipelines de CI/CD mediante su servidor compatible con la API de chat completions y la reutilización de prompts (`--ink-prompt-reuse`) para servir peticiones repetitivas.
- Agentes de herramientas: su entrenamiento en tool calling y razonamiento multipaso permite construir agentes que invocan APIs y ejecutan planes.
- Asistente de programación local: la cuantización de 3,30 bits permite ejecutar el modelo completo en una RTX 3090, ideal para entornos con requisitos de privacidad de datos.
- Análisis de código y repositories extensos: el contexto de 1 M de tokens permite cargar un repositorio o una base de documentación larga en una sola pasada.
- Despliegue compartido multiusuario: el servidor Annul con `--slots` y `scope_key` permite aislar cachés de prompts por usuario en un único host con GPU.
- Prototipado en Apple Silicon o AMD Strix Halo: el build de Annul menciona rutas arm64/Catalyst-Metal y Catalyst-AQL `gfx1151` para ejecutar hasta 1 M de contexto en equipos de memoria unificada.

## Benchmarks y rendimiento

| Metrica | Inkling 2 Mini Lean | Inkling 2 Mini (antes de cuantizar) |
|---|---|---|
| Perplejidad (texto general, ventanas de 2048 tokens, 69 fragmentos) | 6,128 ± 0,057 | 5,859 (dato de la model card: 5,959) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparativa de perplejidad figure en la model card; no se aportan cifras de benchmarks de la búsqueda web salvo la ficha de OnPremModels sobre requisitos de hardware.

## Requisitos de hardware

- VRAM estimada: los pesos GGUF ocupan 10.748.822.880 bytes (~10,7 GB). Con caché KV en `tq4` y contexto amplio, el consumo depende de los tokens de pool configurados.
- Cabe en una GPU de consumo de 24 GB: la model card indica explícitamente que está diseñada para una única GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB GDDR6X, Catalyst-CUDA `sm_86`), Apple Silicon (arm64, Catalyst-Metal) y AMD Ryzen AI Max+ 395 / Strix Halo (memoria unificada de 128 GB, Catalyst-AQL `gfx1151`).
- Opciones de despliegue: servidor Annul (`annul_vellum_serve`), con decodificación especulativa SoloSpec sin modelo borrador, KV `tq4` de 4 bits y prefilling INT4; la model card alerta de que `llama.cpp` estándar todavía no lee el ancho de experto con relleno de ceros, por lo que el modelo depende de Annul.
- Throughput y latencia: no se publican cifras concretas en la información disponible.
- Nota de producción: usar builds de Annul posteriores al commit `692ca88` (27 de diciembre de 2026) si el servidor se comparte; en compilaciones anteriores, la cabecera `X-Annul-Cache-Namespace` podía sobrescribir el campo de propietario.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. La única alternativa mencionada explícitamente es el modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini Lean (GGUF) | 26,98 mil millones (MoE) | 1 M tokens | ~3,30 bits/pp, IQ2_S/IQ3_S/Q8_0 | Apache 2.0 | GGUF |
| Inkling 2 Mini (base) | no disponible | 1 M tokens | no cuantizado | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- No es un modelo oficial: se trata de una derivación independiente de Kith Precision Services, no hecha ni avalada por Thinking Machines Lab.
- Solo texto: la torre de visión del original está ausente; no admite entradas de imagen.
- Riesgo de alucinación: no hay evaluación publicada de fiabilidad en tareas abiertas; la perplejidad tras cuantizar aumentó un 2,8 %.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: los metadatos no declaran idiomas; los prompts de ajuste están en inglés.
- Compatibilidad restringida: `llama.cpp` estándar no lee el ancho de experto rellenado a 1280; el despliegue depende de Annul.
- Advertencia de seguridad del servidor: las compilaciones de Annul anteriores a `692ca88` permitían que la cabecera `X-Annul-Cache-Namespace` sobrescribiera al propietario; en despliegues compartidos, actualizar o retirar dicha cabecera en el proxy.
- La licencia Apache 2.0 autoriza uso comercial, pero al derivar del modelo base conviene revisar los términos del propio `thinkingmachines/Inkling-2-Mini`.
- El adaptador SoloSpec no está incluido en esta release; sin él hay que omitir las opciones `--solospec-*`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Servidor Annul: https://github.com/Kith-Precision-Services/annul
- Nota de seguridad de Annul sobre prompts: https://github.com/Kith-Precision-Services/annul/blob/main/docs/KEPT-PROMPTS-NOTE-2026-12-27.md
- Ficha de hardware en OnPremModels: https://onpremmodels.com/models/inkling-2-mini-lean-gguf
