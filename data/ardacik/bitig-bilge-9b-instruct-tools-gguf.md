# ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF

## Resumen

Bitig-Bilge-9B-Instruct-Tools-GGUF es la versión cuantizada en formato GGUF de Bitig-Bilge-9B-Instruct-Tools v1.2, un ajuste fino del modelo Bilge-9B desarrollado por TÜBİTAK BİLGEM y publicado por el usuario ardacik. El modelo está orientado a la llamada a herramientas (tool calling y function calling), conversación en turco, modo de razonamiento opcional y lenguas túrquicas históricas como el chagatai, el otomano y el gokturk. La model card aclara explícitamente que no es una versión oficial de TÜBİTAK BİLGEM ni está aprobada por esa institución.

Con 9.031.693.312 parámetros, se distribuye en dos cuantizaciones: Q8_0 (unos 9,6 GB) y Q5_K_M (unos 6,8 GB, la recomendada por el autor). El contexto efectivo es de aproximadamente 8.000 tokens; el autor desaconseja extenderlo con YaRN porque el modelo empieza a perder información. Es relevante ahora porque cubre un nicho poco atendido: tool calling y razonamiento en turco con soporte de lenguas túrquicas históricas, y porque requiere una versión reciente de llama.cpp con el pre-tokenizador `bilge` (PR #34408, de diciembre de 2026) o el runtime de LM Studio 2.87.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B de TÜBİTAK BİLGEM; no se detalla en la ficha) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~8.000 tokens efectivos; no se recomienda extender con YaRN |
| Tipos de cuantizacion | Q8_0 (~9,6 GB) y Q5_K_M (~6,8 GB, recomendada); embeddings de entrada y capas de salida en Q8_0; no se recomienda bajar de Q5_K_M porque a Q4 el modelo se degrada de forma notable |
| Idiomas soportados | turco (tr), inglés (en); además chagatai, otomano y gokturk según la model card |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura en la información proporcionada: la model card remite al modelo base Bilge-9B (`BILGEM-AI/Bilge-9B-base`) y a la ficha del modelo original `ardacik/Bitig-Bilge-9B-Instruct-Tools` para cualquier detalle sobre entrenamiento, datos o evaluación. El repo contiene únicamente cuantizaciones GGUF del modelo v1.2, con los embeddings de token y las capas de salida mantenidas en Q8_0 en todos los archivos.

El elemento técnico más destacable es el requisito de un pre-tokenizador `bilge` específico en llama.cpp (PR #34408, de 11 de diciembre de 2026 o posterior) y un runtime de LM Studio 2.87.0 o superior; versiones anteriores no pueden cargar el modelo. La llamada a herramientas y el modo de razonamiento dependen de la plantilla de chat embebida en el GGUF, que se activa con `--jinja` en llama-server. El modo de razonamiento se puede desactivar pasando `"chat_template_kwargs": {"enable_thinking": false}` en la petición, ya que llama-server puede enviarlo activado por defecto. Los parámetros de muestreo recomendados son temperature 0,6–0,7, top_p 0,8, top_k 20 y repeat penalty desactivado (1,0), porque esta penalización castiga la repetición de números de la pregunta y rompe cálculos sencillos.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Llamada a herramientas y function calling, con plantilla de chat embebida y soporte de `--jinja`.
- Modo de razonamiento opcional (etiquetas think), activable o desactivable por petición.
- Soporte de lenguas túrquicas históricas: chagatai, otomano y gokturk.
- Razonamiento multi-paso y uso de agentes (implícito en el soporte de tool calling, aunque no se detallan capacidades específicas de planificación).
- Capacidades multilingües limitadas a los idiomas indicados (tr, en y lenguas túrquicas históricas).
- No se indica soporte de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes de atención al cliente en turco: el modelo gestiona conversaciones multi-turno con un contexto efectivo de unos 8.000 tokens, suficiente para diálogos con historial reciente y consultas de catálogo o pedidos.
- Integración de function calling en aplicaciones turcas: con `--jinja` y la plantilla embebida, puede invocar APIs (reservas, consultas de estado, cálculos) desde un backend llama.cpp o LM Studio.
- Procesamiento de documentos históricos en otomano, chagatai o gokturk: transcripción, traducción o explicación de textos en lenguas túrquicas históricas, un nicho que pocos modelos cubren.
- Agentes de automatización con razonamiento opcional: activando el modo think para tareas que requieren planificación y desactivándolo para respuestas rápidas de bajo coste.
- Educación y tutoría en turco: explicación de conceptos con cálculo paso a paso, evitando el repeat penalty para no corromper la aritmética.
- Despliegue local en estaciones de trabajo: con la cuantización Q5_K_M (~6,8 GB) cabe en GPUs de consumo de 8–12 GB, útil para prototipos sin depender de la nube.
- Generación de código y scripts con llamadas a herramientas en entornos de desarrollo turcos, siempre que el contexto se mantenga por debajo de 8.000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo original `ardacik/Bitig-Bilge-9B-Instruct-Tools` para la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,6 GB con Q8_0 y ~6,8 GB con Q5_K_M, más overhead de contexto KV; con 8.192 tokens de contexto el consumo adicional depende de la implementación.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 4090 (24 GB) ejecuta Q8_0 con holgura y Q5_K_M con margen amplio.
- GPU de consumo: Q5_K_M cabe en GPUs de 8–12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070); Q8_0 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (obligatorio el pre-tokenizador `bilge`, PR #34408 o posterior) y LM Studio con runtime llama.cpp 2.87.0 o superior. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Comando de referencia: `llama-server -hf ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF:Q5_K_M --jinja -c 8192 --temp 0.6 --top-p 0.8 --top-k 20 --repeat-penalty 1.0`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Bitig-Bilge-9B-Instruct-Tools-GGUF | 9,03 B | ~8K efectivos | bilge-community-1.0 | GGUF |
| ardacik/Bitig-Bilge-9B-Instruct-Tools (base) | 9,03 B | no disponible | bilge-community-1.0 | safetensors (presumible, no confirmado) |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información disponible otros modelos comparables de la misma categoría (9B con tool calling en turco); los datos de rendimiento de las alternativas no están disponibles.

## Limitaciones y advertencias

- Contexto efectivo de ~8.000 tokens: con entradas más largas el modelo empieza a perder información; el autor desaconseja extenderlo con YaRN.
- Cuantizaciones por debajo de Q5_K_M degradan el modelo de forma notable; Q4 no es recomendable.
- Repeat penalty debe permanecer en 1,0 (desactivado), ya que penaliza la repetición de números y rompe cálculos sencillos; LM Studio puede activarlo por defecto.
- Requiere llama.cpp con el pre-tokenizador `bilge` (PR #34408 o posterior) o LM Studio 2.87.0+; versiones anteriores no cargan el modelo.
- El modo de razonamiento puede venir activado por defecto en llama-server; hay que desactivarlo explícitamente si no se desea.
- Licencia bilge-community-1.0: es necesario revisar `LICENSE`, `NOTICE`, `TRADEMARK.md` y https://bilge.gov.tr/license antes de un uso comercial; las condiciones concretas no se detallan en la información disponible.
- No es una versión oficial de TÜBİTAK BİLGEM ni está aprobada por esa institución.
- Sin relación con `turkish-sa-asr/bitig`, según la model card.
- No se han publicado evaluaciones de sesgo ni de tasas de alucinación; el uso en producción debería validarse con pruebas propias.
- Cobertura lingüística limitada a tr, en y lenguas túrquicas históricas; el rendimiento en otros idiomas no está documentado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF
- Modelo base: https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- PR de llama.cpp con pre-tokenizador `bilge`: #34408 (11 de diciembre de 2026)
