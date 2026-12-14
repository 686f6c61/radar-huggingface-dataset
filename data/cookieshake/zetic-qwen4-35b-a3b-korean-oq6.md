# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ6

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-oQ6 es una cuantización de 6 bits del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake mediante la herramienta oMLX 0.8.5 en su nivel oQ 6. El modelo base es una adaptación al coreano de la familia Qwen4, con arquitectura MoE (mezcla de expertos) y un total de 35B parámetros, de los cuales 3B permanecen activos por token según indica el propio nombre del checkpoint. La cuantización está pensada específicamente para ejecutarse en el framework MLX de Apple, lo que la hace relevante para desarrolladores que quieran desplegar un modelo coreano de gran tamaño en hardware Apple Silicon con memoria unificada.

El interés de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE eficiente en cómputo, una especialización lingüística en coreano y un formato de pesos optimizado para Mac. No obstante, se trata de una publicación reciente (diciembre de 2026) sin descargas ni validación comunitaria, y el propio autor reconoce que solo ha verificado la generación con un único prompt y que no ha publicado resultados de benchmarks.

La información disponible es limitada: la model card es breve, no detalla la composición del dataset de entrenamiento ni los resultados de evaluación, y el recuento de parámetros del repositorio no está verificado. Esta ficha refleja exclusivamente lo que el autor declara, marcando como "no disponible" todo aquello que no se ha confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia Qwen4 |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6 (6 bits, oMLX 0.8.5, nivel 6) |
| Idiomas soportados | coreano (especialización declarada); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base ZETIC-ai/Qwen4-35B-A3B-Korean emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card indica que los pesos corresponden a la release "Model Soup 35%", es decir, un ensemble de pesos promediados, aunque no se detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

La cuantización oQ6 se generó con oMLX 0.8.5 aplicando una sensibilidad medida contra un proxy uniforme de 4 bits, con ruta de modelo de sensibilidad explícita y sin proxy automático. El repositorio incluye el código del tokenizador Qwen4 (`tokenization_qwen4.py`), por lo que es necesario activar `trust_remote_code` para cargar el modelo. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en coreano, según la especialización declarada del modelo base.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen4, no verificadas en esta cuantización.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: solo se declara coreano; el resto no disponible.
- Modo thinking, visión o audio: no disponible.
- Ejecución en Apple Silicon mediante MLX con `trust_remote_code` y la opción `qwen4_ple_ssd_offload` activada.

## Casos de uso

- Asistentes conversacionales en coreano: el modelo puede gestionar diálogos multi-turno en coreano gracias a su especialización lingüística, aunque la longitud de contexto no está documentada y conviene validarla antes de desplegarlo en producción.
- Prototipado local en Mac: desarrolladores con un Mac Studio o MacBook Pro de memoria unificada alta pueden ejecutar el modelo con MLX sin depender de GPUs dedicadas, usando `qwen4_ple_ssd_offload` para aliviar la presión de memoria.
- Traducción y redacción coreana: generación y revisión de textos en coreano en flujos editoriales o de localización, con validación humana dado que la calidad solo se ha comprobado con un prompt.
- Investigación sobre cuantización MoE: el checkpoint sirve como caso de estudio para medir el impacto de oQ6 frente a los pesos originales en tareas coreanas, comparando perplejidad y calidad de generación.
- Evaluación de modelos Qwen4 en hardware Apple: útil para equipos que quieran comparar el rendimiento de la familia Qwen4 MoE en MLX frente a otras plataformas antes de comprometerse con un despliegue.
- Fines educativos y demos offline: al ejecutarse localmente, permite construir demostraciones de generación de texto en coreano sin conexión ni costes de API, siempre que se asuma la falta de validación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados de benchmarks no están verificados y que la calidad de salida solo se comprobó con una única generación en coreano.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 48,0 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos en MLX, más margen para el contexto y el estado de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor lo verificó en un Mac Studio de 64 GB. No hay datos para GPUs NVIDIA.
- Cabe en consumer GPU: no hay información que lo confirme; el formato MLX está orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: oMLX 0.8.5 o superior con `trust_remote_code` activado y `qwen4_ple_ssd_offload`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-oQ6 | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | safetensors MLX | Cuantización oQ6 para Apple Silicon |
| ZETIC-ai/Qwen4-35B-A3B-Korean | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar, pesos originales |
| Familia Qwen4 MoE (otros checkpoints) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de alternativas comparables |

No se dispone de información suficiente para comparar rendimiento, contexto o calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Calidad no validada: el autor solo comprobó una generación en coreano; no hay benchmarks ni evaluación sistemática.
- Riesgo de degradación por cuantización: oQ6 puede introducir pérdida de calidad frente a los pesos originales, especialmente en tareas de razonamiento o código, sin que se haya medido.
- Dependencia de `trust_remote_code`: cargar el modelo ejecuta código del repositorio (`tokenization_qwen4.py`), lo que implica un riesgo de seguridad que debe evaluarse antes de usarlo en producción.
- Ecosistema restringido: solo se ha verificado en oMLX sobre Apple Silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Idiomas: solo se declara coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos y alucinaciones: no hay información sobre sesgos conocidos ni sobre tasas de alucinación del modelo base o de esta cuantización.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de un modelo base de ZETIC-ai conviene revisar las condiciones del modelo original y de los datos de entrenamiento, no detalladas.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ6
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
