# konkentrate/Qwen4-35B-A3B-QEngine-AKF-pi-adapted

## Resumen

`konkentrate/Qwen4-35B-A3B-QEngine-AKF-pi-adapted` es un checkpoint cuantizado de un modelo derivado de `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) de Qwen, adaptado para el runtime QEngine. El repositorio no contiene el modelo completo, sino únicamente el delta de 23 ficheros respecto al pack base `bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine`: diez shards de capas de atención reescritos con un LoRA fusionado, más ficheros de tokenizador y configuración.

La modificación consiste en fusionar el adaptador LoRA `harness-hub/Qwen4-35B-A3B-pi-adapted` (PEFT con r=32 y alpha=64, entrenado con GRPO) únicamente sobre las proyecciones `q/k/v/o` de las 10 capas de atención completa. Los expertos, las capas DeltaNet y la visión permanecen congelados y sin cambios. El resultado es un checkpoint orientado a conversación y razonamiento con distintos niveles de esfuerzo (`off/low/high/xhigh`), servido en el despliegue de referencia con una ventana de 262144 tokens.

Su relevancia es acotada: se trata de un artefacto de despliegue específico para QEngine 2.5.0, con 0 descargas y 0 likes en el momento de la consulta, y no de un modelo publicado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y 10 capas de atencion completa (según la model card del checkpoint derivado) |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | 3B (según el nombre del modelo base `Qwen4-35B-A3B`) |
| Longitud de contexto | 262144 tokens en el despliegue de referencia |
| Tipos de cuantizacion | A-KF (formato propietario de QEngine); el pack base es KF4 con DenseINT8; el repo incluye tambien `mtp-int4` y `ngram_int8` en el pack base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato QEngine, libreria `qengine`) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un MoE de 35B parametros totales y 3B activos que combina capas de atención completa con capas DeltaNet (atención lineal). Sobre esa base, el adaptador `harness-hub/Qwen4-35B-A3B-pi-adapted` se entrenó con GRPO (Group Relative Policy Optimization) en los niveles de esfuerzo `low/high/xhigh`, con configuración PEFT de rango 32 y alpha 64 aplicada exclusivamente a las proyecciones `q/k/v/o` de las 10 capas de atención completa.

La conversión se realizó con `qengine-convert` r6.1 en modo `fast`: la fusión del LoRA se ejecuta sobre los tensores BF16 con acumulación en fp64 y un único redondeo a bf16, y se escriben en los 10 shards de atención (`layer-03,07,...,39.safetensors`). Todos los demás tensores son copias byte a byte del pack oficial A-KF (`bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine`, revisión `93d42a4a`). El modelo base fijado es la revisión `849378c8` del 4 de diciembre; las actualizaciones de pesos MTP del 7 y 8 de diciembre (`c93e56b8`) no se utilizan. El checkpoint completo ocupa unos 43 GB en 99 ficheros, de los cuales este repositorio solo aporta 23 (~0.8 GB).

## Capacidades

- Generación de texto y conversación multi-turno, con niveles de esfuerzo de razonamiento `off/low/high/xhigh`.
- Razonamiento de varios pasos y modo de pensamiento configurable (etiquetas think en el despliegue de referencia).
- Capacidades de visión heredadas del modelo base (las capas de visión están congeladas, no adaptadas por el LoRA).
- Soporte de contexto largo: hasta 262144 tokens en el despliegue de referencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente: no documentadas explícitamente; el razonamiento multi-paso es posible gracias a los niveles de esfuerzo.

## Casos de uso

- Conversación multi-turno con contexto muy largo: el checkpoint está servido con 262144 tokens de ventana, lo que permite mantener hilos extensos de conversación o documentos largos en contexto sin truncado agresivo.
- Razonamiento con presupuesto de cómputo ajustable: los niveles `off/low/high/xhigh` permiten elegir entre respuestas rápidas y razonamiento profundo según la tarea, útil en pipelines donde la latencia y la calidad se negocian por petición.
- Despliegue en el runtime QEngine: el checkpoint está construido específicamente para QEngine 2.5.0 (`ghcr.io/bpx03/qengine`), por lo que es adecuado para entornos que ya operan ese runtime y necesitan un modelo MoE cuantizado de 35B con 3B activos.
- Evaluación de adaptadores LoRA fusionados en producción: sirve como referencia reproducible de cómo fusionar un adaptador GRPO sobre un pack cuantizado sin tocar expertos ni capas DeltaNet.
- Servicio con llama-swap: el despliegue de referencia lo sirve mediante llama-swap con el preset `qengine/qwen4/35b-a3b/a-kf/pi-adapted`, útil para enrutar peticiones entre modelos según carga.
- Reproducción de checkpoints con lock file: el repositorio documenta el procedimiento de superposición (pack base más delta) con hashes sha256 por fichero, aplicable a pipelines de integridad y trazabilidad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa unos 43 GB en disco; la VRAM necesaria para inferencia no está documentada en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del checkpoint (43 GB), no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- Opciones de despliegue: QEngine 2.5.0 (`QE_MODEL=/path/to/checkpoint run-preset.sh 8080`) y llama-swap en el despliegue de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `konkentrate/Qwen4-35B-A3B-QEngine-AKF-pi-adapted` | 35B totales / 3B activos | 262144 tokens (despliegue de referencia) | apache-2.0 | Delta de 23 ficheros; requiere el pack base `bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine` |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | no disponible | apache-2.0 (según el checkpoint derivado) | Modelo base BF16 en Hugging Face |
| `bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine` | 35B totales / 3B activos | no disponible | no disponible | Pack cuantizado QEngine completo (99 ficheros) |
| `harness-hub/Qwen4-35B-A3B-pi-adapted` | Adaptador LoRA (r=32, alpha=64) | no disponible | no disponible | Adaptador PEFT sobre el modelo base |

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: contiene solo 23 ficheros delta (~0.8 GB) y requiere descargar el pack base `bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine` en la revisión `93d42a4a` y superponerlos.
- Dependencia estricta del runtime QEngine 2.5.0; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- El LoRA solo modifica las proyecciones `q/k/v/o` de las 10 capas de atención completa; los expertos, DeltaNet y visión no están adaptados, por lo que el efecto del ajuste es limitado a esas capas.
- El checkpoint fija la revisión del 4 de diciembre del modelo base y excluye las actualizaciones de pesos MTP del 7 y 8 de diciembre, lo que puede suponer una diferencia de comportamiento frente a versiones más recientes.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni resultados de benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción fuera del despliegue de referencia del autor.
- La licencia Apache-2.0 se hereda del modelo base y del adaptador según la model card, pero no se detallan restricciones adicionales del runtime QEngine.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/konkentrate/Qwen4-35B-A3B-QEngine-AKF-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack base cuantizado: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Adaptador LoRA: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Imagen del runtime QEngine 2.5.0: ghcr.io/bpx03/qengine
