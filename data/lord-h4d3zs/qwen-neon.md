# Lord-H4D3ZS/qwen-neon

## Resumen

qwen-neon es un adaptador LoRA publicado por el usuario Lord-H4D3ZS sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo independiente: el repositorio contiene pesos de adaptador (safetensors y una versión en GGUF de 0,32 GB) que deben aplicarse sobre el modelo base para funcionar. El autor lo etiqueta como orientado a código ("coder") y lo distribuye bajo licencia Apache 2.0.

El dato de parámetros reportado por Hugging Face (159.383.552, es decir, unos 159 millones) corresponde al tamaño de los tensores del adaptador, no al modelo completo. El modelo base declarado, Qwen3.8-27B, aporta la mayor parte de la capacidad; el adaptador modifica el comportamiento del modelo en la dirección del ajuste fino realizado por el autor.

La relevancia de esta ficha es limitada y conviene ser explícito: se trata de un adaptador con muy poca tracción (220 descargas, 0 likes en el momento de la consulta), sin model card detallada, sin datos de entrenamiento publicados y sin benchmarks. Su interés práctico reside en la posibilidad de aplicar un ajuste fino ligero sobre Qwen3.8-27B mediante llama.cpp o vLLM, o de usar la variante fusionada y cuantizada que el autor referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B |
| Parametros totales | 159.383.552 (tamaño del adaptador; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en el adaptador; depende del modelo base (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | adaptador en safetensors y GGUF (0,32 GB); el base admite las cuantizaciones propias de Qwen3.8-27B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA, es decir, matrices de bajo rango que se suman a determinadas capas del transformer base Qwen3.8-27B. El archivo `qwen27b-unified-lora.gguf` (0,32 GB) es el adaptador en formato GGUF y, tal como advierte el autor, no es ejecutable por sí solo: requiere cargarlo junto con el modelo base mediante `llama-server -m  --lora qwen27b-unified-lora.gguf`.

No se han publicado datos sobre el conjunto de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el rango del LoRA, las capas objetivo ni los hiperparámetros de entrenamiento. La etiqueta "coder" sugiere un ajuste orientado a generación de código, pero no hay evidencia publicada que lo cuantifique. El autor menciona una variante fusionada y cuantizada lista para usar en `Lord-H4D3ZS/qwen-neon-abliterated`.

## Capacidades

- Generación de texto y código heredadas del modelo base Qwen3.8-27B, presumiblemente reforzadas en el dominio de programación por el ajuste LoRA (sin datos que lo confirmen).
- Razonamiento multi-paso y matemáticas: dependen íntegramente del modelo base; el adaptador no documenta capacidades adicionales.
- Tool calling y function calling: no documentado en el adaptador; debe verificarse contra el modelo base.
- Soporte de agentes: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para el adaptador.

## Casos de uso

- Ajuste de un asistente de código sobre Qwen3.8-27B: aplicar el LoRA con llama.cpp (`--lora`) para obtener un comportamiento especializado en programación sin reentrenar el modelo completo, aprovechando que el adaptador pesa solo 0,32 GB.
- Despliegue ligero en producción con llama-server: cargar el base GGUF más el adaptador y servir una API compatible con OpenAI para tareas de autocompletado de código, con contexto de 8k configurable en el ejemplo del autor.
- Evaluación comparativa de ajustes finos: usar el adaptador como punto de partida para medir, con un harness propio, si el ajuste mejora sobre el base en tareas de código, dado que no hay benchmarks publicados.
- Prototipado rápido en una sola máquina: al no requerir fusionar pesos, permite alternar entre el base y el adaptador sin duplicar el almacenamiento del modelo completo.
- Integración en pipelines de CI/CD para revisión de código: siempre que se valide previamente la calidad del adaptador, puede desplegarse como servicio interno de sugerencias o detección de errores en diffs.
- Base para nuevos ajustes incrementales: al ser un adaptador Apache 2.0, puede servir como inicialización para fine-tunings posteriores con LoRA sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,32 GB en GGUF y el repo completo 1,0 GB; el coste real de VRAM lo determina el modelo base Qwen3.8-27B.
- Para el base en precisión completa (BF16), se necesitan aproximadamente 54 GB de VRAM, lo que exige A100 80 GB, H100 80 GB o varias GPU.
- Con cuantización de 4 bits del base, la inferencia puede caber en una RTX 4090 (24 GB) o en una RTX 3090, dependiendo del contexto configurado.
- Despliegue recomendado: llama.cpp / llama-server con `--lora` para el adaptador GGUF; vLLM o TGI admiten LoRA en safetensors si se sirve el base en esos frameworks.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen-neon (este) | Adaptador de 159 M sobre Qwen3.8-27B | Depende del base | Apache 2.0 | safetensors, GGUF | Sin benchmarks ni datos de entrenamiento |
| Qwen3.8-27B (base) | 27B (aprox.) | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo completo; el adaptador se apoya en él |
| qwen-neon-abliterated | No disponible | No disponible | No disponible | No disponible | Variante fusionada y cuantizada citada por el autor |

No se dispone de datos suficientes para comparar rendimiento con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el base Qwen3.8-27B no funciona; el archivo GGUF del adaptador no se ejecuta por sí solo.
- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación; no es posible verificar la calidad del ajuste.
- Riesgo de alucinación heredado del modelo base, sin métricas publicadas que lo acoten.
- Sin información sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- Tracción muy baja (220 descargas, 0 likes): no hay evidencia de uso en producción ni comunidad que lo valide.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base; conviene revisar la licencia de Qwen3.8-27B antes de uso comercial.
- El autor referencia una variante "abliterated"; ese tipo de modificaciones puede alterar el comportamiento del modelo de formas no documentadas y debe evaluarse con cuidado antes de desplegarlo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Lord-H4D3ZS/qwen-neon
- Variante fusionada citada por el autor: https://huggingface.co/Lord-H4D3ZS/qwen-neon-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
