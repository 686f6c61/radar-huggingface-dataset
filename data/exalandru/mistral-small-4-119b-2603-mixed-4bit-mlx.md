# exalandru/Mistral-Small-4-119B-2603-Mixed-4bit-MLX

## Resumen

Mistral-Small-4-119B-2603-Mixed-4bit-MLX es una cuantización de precisión mixta (~4 bits por peso) del modelo base mistralai/Mistral-Small-4-119B-2603, publicada por el usuario exalandru. El objetivo de esta versión no es otro que hacer viable la inferencia del modelo original en hardware Apple Silicon mediante el framework MLX, reduciendo el peso del repositorio hasta los 58,1 GB. Se trata, por tanto, de una conversión de pesos para una plataforma concreta, no de un modelo entrenado desde cero.

El modelo base pertenece a la familia Mistral Small y, según la información disponible, es un transformer multimodal (etiqueta mistral3, librería mlx_vlm) con capacidad de lectura de imágenes, tool calling y un prompt de sistema orientado a un asistente conversacional (Le Chat). La model card del autor no detalla la arquitectura interna ni los datos de entrenamiento, por lo que muchos parámetros técnicos deben considerarse no disponibles.

La relevancia de esta ficha radica en su carácter práctico: permite ejecutar un modelo de gran tamaño en Macs con memoria unificada, algo imposible con los pesos originales en bf16. La licencia Apache 2.0 facilita su uso comercial, y la cuantización mixta busca preservar la calidad en capas sensibles mientras reduce el consumo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia mistral3, según etiquetas); detalles internos no disponibles |
| Parámetros totales | 119B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits de precisión mixta (~4 bpw), formato MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantización 4-bit mixta |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna del modelo base (número de capas, dimensiones ocultas, tipo de atención, mecanismo de visión) ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Las etiquetas indican que se trata de un modelo de la familia mistral3 con capacidades multimodales (lectura de imágenes) y que la librería de referencia es mlx_vlm, lo que confirma la integración de un codificador visual junto al decoder de lenguaje.

La innovación técnica de esta publicación concreta es la cuantización de precisión mixta a ~4 bits por peso realizada con mlx-vlm 0.6.13. Este enfoque asigna distintos niveles de precisión a distintas capas o tensores, buscando un equilibrio entre la reducción de memoria y la preservación de la calidad, en lugar de aplicar una cuantización uniforme. El resultado se distribuye en safetensors compatibles con MLX y se ejecuta mediante oMLX o la propia CLI de mlx-vlm.

## Capacidades

- Generación de texto y conversación multi-turno en 24 idiomas, incluyendo español, inglés, francés, alemán, chino, árabe, hindi y bengalí.
- Lectura y comprensión de imágenes (multimodal de entrada); no genera imágenes ni procesa audio o vídeo, según el prompt de sistema.
- Tool calling / function calling: el prompt de sistema instruye al modelo a usar herramientas cuando la petición requiera datos actualizados o acciones externas.
- Razonamiento multi-paso y uso de agentes, derivado de las instrucciones de tool calling y de la resolución de fechas y ambigüedades.
- Capacidad de pedir aclaraciones ante peticiones ambiguas, tal como se describe en el prompt de sistema.
- Ejecución local en Apple Silicon mediante MLX, con integración en oMLX y mlx-vlm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno y responder en el idioma del usuario, aprovechando la cuantización 4-bit para caber en memoria unificada de equipos Apple de gama alta.
- Análisis de documentos con imágenes: al aceptar entradas visuales, puede extraer información de capturas, diagramas o formularios y combinarla con texto en una misma conversación.
- Automatización con tool calling: integrado en un orquestador, puede decidir cuándo invocar APIs externas para obtener datos actualizados (clima, cotizaciones, estado de pedidos) y componer la respuesta final.
- Atención al cliente multilingüe: su cobertura de 24 idiomas permite desplegar un único modelo para soporte en español, inglés, francés, alemán y otros mercados sin cambiar de checkpoint.
- Prototipado de agentes en local: investigadores pueden iterar sobre flujos multi-paso sin depender de APIs en la nube, con la ventaja de privacidad que supone ejecutar el modelo en el propio equipo.
- Generación asistida de código y explicaciones técnicas: aunque no se documentan benchmarks de código, el modelo puede usarse para autocompletar, explicar fragmentos y redactar documentación dentro de un IDE o pipeline local.
- Resumen y extracción de información en flujos documentales: con contexto suficiente (longitud no confirmada), puede procesar informes largos y devolver resúmenes estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 58,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre, más el overhead de ejecución (KV cache, activaciones). En la práctica, se recomienda un Mac con 64 GB o más de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No es compatible con GPUs NVIDIA ni con llama.cpp estándar, al estar en formato MLX.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de 16 o 32 GB.
- Despliegue mediante oMLX (https://omlx.ai) o la CLI de mlx-vlm (`uv tool install mlx-vlm`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603-Mixed-4bit-MLX (este) | 119B (no verificado) | no disponible | 4-bit mixta MLX | apache-2.0 | Apple Silicon (MLX) |
| mistralai/Mistral-Small-4-119B-2603 (base) | 119B (no verificado) | no disponible | bf16 original | apache-2.0 | GPU / cualquier runtime compatible |
| Otras cuantizaciones GGUF del mismo base | 119B (no verificado) | no disponible | 4-bit / 5-bit GGUF | apache-2.0 | CPU/GPU con llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (119B) procede del nombre del modelo y no está verificado; no debe usarse para inferir el tamaño exacto de los pesos ni la VRAM necesaria.
- La model card no documenta sesgos conocidos, tasa de alucinación ni evaluación de calidad tras la cuantización; la pérdida de precisión respecto al modelo base es posible y no está medida.
- El modelo base tiene una fecha de corte de conocimiento del 1 de noviembre de 2024 según su prompt de sistema; no dispone de acceso a internet por sí mismo.
- No procesa audio ni vídeo, y no genera imágenes.
- La longitud de contexto no está confirmada en la información disponible; no debe asumirse un valor concreto para producción.
- Requiere hardware Apple Silicon con memoria unificada abundante; no es portable a ecosistemas CUDA sin reconversión.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original antes de un despliegue comercial a gran escala.
- El autor del repositorio es un tercero (exalandru), no Mistral AI; no hay garantías de soporte ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Mistral-Small-4-119B-2603-Mixed-4bit-MLX
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- oMLX: https://omlx.ai
- mlx-vlm (CLI y librería): no disponible como enlace directo en la información proporcionada
