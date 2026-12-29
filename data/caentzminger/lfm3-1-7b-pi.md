# caentzminger/LFM3-1.7B-pi

## Resumen

LFM3-1.7B-pi es una versión fusionada (merge) de LiquidAI/LFM3-1.7B con el adaptador LoRA harness-hub/LFM3-1.7B-pi integrado en los pesos. La publica el usuario caentzminger como un ejercicio de distribución reproducible del adaptador: no hay entrenamiento propio, solo la operación matemática de fusión W + (alpha / r) * B @ A sobre cada tensor adaptado. El resultado se almacena en FP32 (no cuantizado) y se acompaña de un script de verificación frente a la referencia PEFT.

El modelo hereda la arquitectura, tokenizer y plantilla de chat de LFM3-1.7B de LiquidAI, con 1.728.801.536 parámetros totales y soporte de tool calling definido en la plantilla. Su relevancia es fundamentalmente práctica para desarrolladores que quieran consumir el adaptador pi sin tener que cargar LoRA por separado en producción, o para quienes necesiten un artefacto FP32 de referencia para comparar cuantizaciones derivadas (existen GGUF publicados por el mismo autor).

No obstante, se trata de un artefacto experimental con 108 descargas y 0 likes en el momento de la consulta, sin evaluación de tarea propia: la model card indica explícitamente que no se reevaluó el rendimiento tras el merge y que los resultados del adaptador deben consultarse en la card de harness-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de LiquidAI/LFM3-1.7B (custom code, requiere trust_remote_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (este repo); GGUF en caentzminger/LFM3-1.7B-pi-GGUF |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (FP32, embeddings tied) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LiquidAI/LFM3-1.7B, cargada mediante el código propio del modelo base (`trust_remote_code=True`). La model card no detalla la composición interna (tipo de capas, atención, número de capas o cabezas): solo indica que los tensores provienen del base y que se conservan config, tokenizer y plantilla de chat de la revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`, salvo el campo dtype que pasa a `float32`.

No hubo entrenamiento en este repositorio. El proceso fue un merge determinista: un script en NumPy computó `W_base + (alpha / r) * (B @ A)` tensor a tensor, ensanchando el base de BF16 a FP32 y acumulando el producto LoRA en FP64 antes de redondear una sola vez a FP32. Los tensores sin adaptador se convirtieron de BF16 a FP32 sin alterar su valor. El adaptador original fue entrenado y publicado por harness-hub (revisión `38c0d399de8f787aac77316586b3b2a1370e899a`), y su composición de dataset, duración y métores de entrenamiento no se describen en esta card.

La verificación del merge se hizo con tres prompts cortos y una herramienta definida en la plantilla, comparando contra PEFT `merge_and_unload` en float32: coincidencia de top-token del 100,0 %, KL media 0,0e+00 y diferencia máxima de peso de 1,5e-08 frente a los pesos publicados; un 96,8 % y KL 8,2e-04 si el merge se redondea a BF16; y un 89,8 % y KL 1,2e-02 frente al base sin adaptador. Es una comprobación de fidelidad del merge, no una evaluación de tarea.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Tool calling / function calling: la plantilla de chat de la base define herramientas y la verificación del merge se hizo con una herramienta activa.
- Razonamiento multirrasgo y agentes: no evaluado en esta card; depende de las capacidades heredadas de LFM3-1.7B y del adaptador pi de harness-hub, no disponibles en detalle aquí.
- Capacidades multilingües: no disponibles (los metadatos del Hub no indican idiomas).
- Vision ni audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Distribución ligera de un adaptador LoRA ya entrenado: equipos que quieran servir harness-hub/LFM3-1.7B-pi sin cargar PEFT en tiempo de inferencia pueden usar directamente estos pesos FP32 con `trust_remote_code=True`.
- Generación de cuantizaciones derivadas: sirve como referencia FP32 de alta fidelidad para producir GGUF o cuantizaciones de 4 y 8 bits (el autor publica GGUF en un repo separado).
- Asistentes conversacionales con tool calling en prototipos: la plantilla del base incluye herramientas y el merge se verificó con una función definida, por lo que encaja en demos de agentes simples.
- Herramienta de verificación de merges: los scripts MERGE_PROVENANCE.json y VERIFY.json del repo son útiles como plantilla de pipeline reproducible para fusionar otros adaptadores sobre modelos Liquid.
- Investigación de efectos de cuantización: al disponer de FP32 exacto frente a una versión BF16 redondeada con KL media 8,2e-04, permite medir cuánto cambia la salida al bajar precisión.
- Benchmarking interno de agentes: como el modelo tiene 1,7 B parámetros, se puede ejecutar en una única GPU de consumo para iterar sobre prompts, plantillas de herramientas y evaluaciones de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica publicada es la propia verificación de fidelidad del merge (top-token agreement, KL media y diferencia máxima de peso) descrita en la sección de arquitectura, que no mide capacidad de tarea.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 6,9 GB de pesos (tamaño del repo reportado por el Hub), más activaciones; se puede servir cómodamente en GPUs de 16 GB o más.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) sobran para FP32; A10G (24 GB) y L4 (24 GB) son adecuadas; A100 y H100 no son necesarias para un modelo de 1,7 B.
- En GPU de consumo: encaja sin problema en RTX 4090 y 3090; para tarjetas de 8-12 GB conviene usar las cuantizaciones GGUF del repo caentzminger/LFM3-1.7B-pi-GGUF en lugar del FP32.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con 5.27.1; falla el import con 5.12.1); GGUF para llama.cpp y Ollama; endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-pi (este) | 1,73 B | no disponible | Solo verificación de merge (top-token 100 % vs PEFT FP32) | LFM Open License v1.0 | Hub, FP32 |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | No reportado aquí | LFM Open License v1.0 | Hub oficial de LiquidAI |
| harness-hub/LFM3-1.7B-pi (adaptador) | LoRA sobre LFM3-1.7B | no disponible | Resultados en su card | no disponible en esta ficha | Hub, adaptador PEFT |
| caentzminger/LFM3-1.7B-pi-GGUF | derivado del merge | no disponible | No reportado | LFM Open License v1.0 | Hub, GGUF cuantizado |

Los tres últimos son directamente la misma familia; como alternativas de distinto proveedor de modelos de 1-2 B no se dispone de comparativas en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación de tarea tras el merge: la card solo verifica fidelidad matemática, no capacidad; el rendimiento real depende del adaptador pi de harness-hub y de la base.
- La licencia LFM Open License v1.0 limita el uso comercial por umbral de ingresos o escala: hay que revisar `LICENSE` antes de producción.
- El código custom del modelo requiere `trust_remote_code=True`, con el riesgo de seguridad y compatibilidad que implica (falla el import con transformers 5.12.1; probado con 5.27.1).
- Repo con 108 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado; el autor es individual y este repo no tiene historial de revisiones amplio.
- Los pesos están en FP32, lo que incrementa el uso de memoria y ancho de banda frente a BF16 (el merge redondeado a BF16 tendría top-token agreement del 96,8 % frente al FP32, cambio menor pero medible).
- No se especifican idiomas soportados, longitud de contexto ni sesgos conocidos: hay que asumir los del base LiquidAI/LFM3-1.7B.
- Archivos de procedencia (MERGE_PROVENANCE.json y VERIFY.json) no están analizados en esta ficha; conviene revisarlos antes de confiar en la reproducibilidad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es esperable en un modelo de 1,7 B sin evaluación publicada.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/caentzminger/LFM3-1.7B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA original: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Cuantizaciones GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-pi-GGUF
- Licencia (en el repo): `LICENSE` (LFM Open License v1.0)
- Procedencia del merge y verificación (en el repo): `MERGE_PROVENANCE.json`, `VERIFY.json`
