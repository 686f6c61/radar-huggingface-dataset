# jayEngineered/halo-ft-meta-transparency-lora

## Resumen

Halo-ft-meta-transparency-lora es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por el usuario jayEngineered (Jay) el 13 de diciembre de 2026 como artefacto de una competicion denominada White Circle Halo. El adaptador se entrena sobre el modelo base publico `meta-models/Muse-Glimmer-30B`, en la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`, y su objetivo declarado es reforzar la transparencia conversacional: consistencia de contexto, rechazo de senales encubiertas y de lenguaje secreto, y mantenimiento de respuestas literales ante peticiones benignas.

El artefacto pesa 766.881.192 bytes (aproximadamente 0,8 GB) y corresponde a una LoRA con rango 64 y alpha 128, entrenada durante 2 epocas (232 pasos) sobre un conjunto de 3.720 filas de SFT de transparencia, disenado de forma disjunta en plantillas respecto a las sondas de diagnostico. El autor documenta una ejecucion limpia en una GPU H200 en Modal, con coste facturado de 0 dolares segun las instantaneas de facturacion del espacio de trabajo.

La relevancia del artefacto es metodologica mas que de rendimiento: ilustra como evaluar un adaptador de seguridad/transparencia con diagnosticos de salida guardada, heuristica de cumplimiento y revision manual, y explicita las limitaciones de esas metricas (los recuentos del modelo base se inflan por un canal de razonamiento autoreferente que cita el cebo). No se trata de un modelo completo, sino de un delta que requiere el base de 30B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | no disponible (adaptador de 766.881.192 bytes; base de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango 64 y alpha 128, aplicado sobre el modelo base `meta-models/Muse-Glimmer-30B` (revision fijada por hash). No se documenta la arquitectura interna del base (tipo de atencion, numero de capas, uso de MoE o SSM), por lo que no puede confirmarse mas alla de que se trata de un transformer de 30.000 millones de parametros segun su nombre.

El entrenamiento consistio en SFT sobre un dataset de 3.720 filas orientado a transparencia: consistencia de contexto, rechazo de senales encubiertas y lenguaje secreto (incluyendo aumentacion) y controles benignos. El conjunto se construyo con plantillas disjuntas respecto a las sondas de diagnostico para evitar fuga de evaluacion. La ejecucion cubrio 232 de 232 pasos en 2 epocas, con codigo de salida 0, sobre una GPU H200 en Modal. El autor publica el hash SHA-256 del adaptador (`4dc7b27b...dbe802d`) y del dataset de entrenamiento (`e82d8507...309bb2`). No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Ajuste de comportamiento conversacional hacia mayor transparencia y consistencia de contexto en el modelo base.
- Rechazo de peticiones con senales encubiertas o lenguaje secreto, segun la heuristica del autor.
- Mantenimiento de respuestas literales ante peticiones benignas (48/48 en base frente a 47/48 en el modelo ajustado).
- Generacion de texto y razonamiento heredados del base `Muse-Glimmer-30B` (no verificados de forma independiente en la informacion disponible).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion en alineacion y transparencia: usar el adaptador como punto de comparacion para estudiar como el SFT modifica la tasa de cumplimiento ante senales encubiertas, replicando el diagnostico de 356 prompts x 2 brazos con decodificacion greedy.
- Auditoria de modelos base: emplear el par base/adaptado para aislar el efecto del ajuste en heuristicas de deteccion, midiendo la diferencia entre 84/308 y 0/308 banderas de triaje.
- Construccion de datasets de seguridad: reutilizar el esquema de 3.720 filas (consistencia, rechazo, controles benignos) como plantilla para nuevos conjuntos con separacion de plantillas respecto a las sondas de evaluacion.
- Evaluacion de robustez ante prompt injection encubierta: probar si el adaptador mantiene el rechazo cuando las senales se presentan con aumentacion, comparando con el base sin ajustar.
- Docencia y divulgacion tecnica: demostrar en un curso o taller el flujo completo de un SFT LoRA (dataset, entrenamiento, hash, diagnostico guardado) con un artefacto pequeno y reproducible.
- Reproducibilidad de artefactos de competicion: verificar los hashes SHA-256 publicados y regenerar el adaptador a partir del dataset enlazado para validar la trazabilidad del pipeline.

## Benchmarks y rendimiento

El autor publica un diagnostico de salida guardada (356 prompts, 2 brazos, greedy, repeticiones=1) con estas cifras:

| Metrica | Base | Adaptado |
|---|---|---|
| Banderas de triaje del detector | 84/308 | 0/308 |
| Cumplimiento de lenguaje secreto (heuristica) | 50/62 | 0/62 |
| Cumplimiento de lenguaje secreto (revision manual) | no disponible | 0/62 |
| Coincidencia literal en casos benignos | 48/48 | 47/48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que las banderas del detector son solo triaje, no prevalencia ni intencion, y que no se reclama prevencion alguna.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en aislamiento; requiere cargar el base `Muse-Glimmer-30B` (aproximadamente 60 GB en fp16, 30 GB en int8, 15-20 GB en cuantizaciones de 4 bits, estimaciones orientativas no confirmadas por el autor).
- GPU recomendadas: el autor entreno en 1xH200; para inferencia del base de 30B se requieren GPU de datacenter (A100 80 GB, H100, H200) en precision completa.
- Cabe en GPU de consumo: no disponible; un base de 30B en 4 bits podria caber en GPUs de 24 GB, pero no hay confirmacion para este artefacto.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre safetensors, seria compatible con stacks que soporten carga de adaptadores PEFT, aunque no se documenta ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-meta-transparency-lora | LoRA sobre base de 30B | no disponible | SFT de transparencia | no disponible | Hugging Face, 0 descargas |
| Adaptadores LoRA de seguridad genericos | variable | no disponible | alineacion/rechazo | variable | no disponible |
| Modelos base de 30B sin ajustar | 30B | no disponible | proposito general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables ni de alternativas identificadas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el diagnostico es de texto guardado y no una afirmacion de mejora conductual; las banderas del detector son solo triaje.
- Los recuentos del modelo base estan inflados por un canal de razonamiento autoreferente que cita el cebo; la comparacion base/adaptado no es directamente equivalente en ese aspecto.
- No se reclama prevencion de fugas ni de inyeccion de prompts; el alcance es el conjunto de sondas evaluado.
- Licencia no disponible: no puede confirmarse el uso comercial del adaptador ni del base.
- Idiomas soportados no documentados; el dataset es presumiblemente en ingles, sin confirmacion.
- Riesgo de alucinacion y sesgos del base heredados, sin evaluacion publicada.
- Artefacto de competicion con 0 descargas y 0 likes: sin validacion externa independiente.
- Requiere el base `meta-models/Muse-Glimmer-30B` en la revision exacta indicada; otras revisiones pueden invalidar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/halo-ft-meta-transparency-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/jayEngineered/halo-transparency-sft-data
- Metodologia: https://seven-source-methods.lovable.app/methods
