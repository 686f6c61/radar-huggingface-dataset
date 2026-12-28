# listeningpost/LP-Cyber-27B

## Resumen

LP-Cyber-27B es un modelo de decisiones tipadas orientado a ciberseguridad publicado por Listening Post con el identificador `listeningpost/LP-Cyber-27B` en Hugging Face. No es un modelo entrenado desde cero: se construye mediante Weight-Space Programming sin retropropagacion (zero-backprop), combinando en el espacio de pesos especialistas abiertos de decision en ciberseguridad derivados de una misma base. El checkpoint resultante tiene 26.895.998.464 parametros (~26,9B) y un repositorio de 53,8 GB en formato safetensors.

La base preentrenada es `Qwen/Qwen3.5-27B` y el checkpoint ancla es `apus-ailab/APUS_Reflex2.2`; los especialistas mezclados en la receta ganadora `apus_glide_jeffan_a25` son `fastino/GLiDE-27B` y `tattrongvu/Jeffan-27B-1211`. El modelo se evalua en Cyber-Jev-Bench, pista `Large (>=20B)` y pista `Text`, con una Indice de Decision (Decision Index 0.3) que sube de 78,28 en el ancla a 82,44 (delta +4,16).

Su relevancia actual es metodologica: muestra una via de composicion de modelos (merging con enrutado por capas no opuesto y preservacion de norma para texto, y compatibilidad por tensor con guardas de coseno para vision) que no requiere entrenamiento adicional y que apunta a tareas de decision en dominio ciberseguridad. El modelo se publica el 28 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aun validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 (tipo `qwen3_5_text`, segun tags del Hub); numero de capas y cabezas no disponible |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other`: fastino-community-and-apache-2.0 (Apache-2.0 + Fastino Community License) |
| Formato de pesos | safetensors (repositorio de 53,8 GB) |
| Pipeline | no disponible |
| Modelo base | `Qwen/Qwen3.5-27B`; checkpoint ancla `apus-ailab/APUS_Reflex2.2` |
| Especialistas mezclados | `fastino/GLiDE-27B`, `tattrongvu/Jeffan-27B-1211` |
| Receta de mezcla | `apus_glide_jeffan_a25` |
| Benchmark propio | Cyber-Jev-Bench, pista `Large (>=20B)`, pista `Text` |
| Fecha de creacion | 2026-12-28 |
| Region | us |

## Arquitectura y entrenamiento

LP-Cyber-27B hereda la arquitectura de texto de `Qwen/Qwen3.5-27B` (etiquetado en el Hub como `qwen3_5_text`) y se construye sin un ciclo de preentrenamiento ni de ajuste supervisado propio. El metodo se describe como Weight-Space Programming con retropropagacion cero: una mezcla enrutada por capas, no opuesta y que preserva la norma para la pista de texto, y una mezcla coherente de todas las zonas con guardas estrictas de compatibilidad por coseno en cada tensor para la pista de vision. La receta aplicada, `apus_glide_jeffan_a25`, combina el checkpoint ancla `apus-ailab/APUS_Reflex2.2` con los especialistas `fastino/GLiDE-27B` y `tattrongvu/Jeffan-27B-1211`, todos derivados de la misma base `Qwen/Qwen3.5-27B`.

La model card no publica detalles sobre el numero de tokens de entrenamiento, la composicion de datos, ni si hubo fases de RLHF, DPO o preferencias. El enfasis del autor esta en la validacion de la mezcla: la Indice de Decision 0.3 sube de 78,28 (ancla) a 82,44 en la division official All-25k y en DEV-24, pero se mantiene en 78,28 en la division no tocada UNSEEN-13 (delta +0,00), lo que el propio autor contabiliza como comprobacion de honestidad de la mejora.

## Capacidades

- Decisiones tipadas en dominio ciberseguridad: el modelo se presenta como `decision-model` y se evalua con el arnes `decision_index pipeline` sobre Cyber-Jev-Bench, no como generador de texto abierto.
- Escritura y evaluacion de tareas de seguridad: los especialistas de origen (`GLiDE-27B`, `Jeffan-27B-1211`) y el ancla cubren toma de decisiones en contextos de ciberdefensa.
- Integracion con un motor de inferencia especifico: la model card proporciona el comando `jeffan_engine:DecisionEngine`, por lo que el uso previsto es a traves de un pipeline de decision.
- Capacidades genericas de la base Qwen 3.5: al ser un finetune/mezcla de `Qwen/Qwen3.5-27B`, se espera conservar generacion de texto y razonamiento del modelo original, aunque no hay medicion publicada en esta ficha.
- Capacidades de vision: la receta describe una pista de vision con guardas de compatibilidad por tensor, pero el benchmark declarado es la pista `Text`.
- Etiquetas think de razonamiento: compatibles con el ecosistema Qwen 3.x; su activacion por defecto no esta documentada en la informacion disponible.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la documentacion publicada.
- Multilingue: no disponible.

## Casos de uso

- Triaje de alertas SOC: como modelo de decision tipada, se puede encadenar a un pipeline que recibe el contexto de una alerta y devuelve una opcion clasificada; la puntuacion de la Indice de Decision (82,44 frente a 78,28 del ancla) es el unico aval cuantitativo disponible, siempre que las tareas se parezcan a las de Cyber-Jev-Bench.
- Evaluacion comparativa de modelos de seguridad: sirve para reproducir el `decision_index pipeline` del autor y arneses de benchmark propios de Listening Post, al permitir comparar el ancla, los especialistas y la mezcla bajo la misma suite.
- Investigacion en composicion de modelos: caso de uso metodologico para replicar Weight-Space Programming sin gradientes, comparando recetas de mezcla (`apus_glide_jeffan_a25`) y midiendo el desplazamiento de la Indice de Decision en divisiones DEV y UNSEEN.
- Clasificacion y puntuacion de eventos de seguridad en lotes: con 26,9B parametros y pesos safetensors, la inferencia por lotes en GPU de datacenter permite procesar conjuntos de casos ya etiquetados por un analista para revisar coherencia de criterios.
- Generacion controlada de explicaciones en pipelines de seguridad: si el motor de decision expone texto justificativo, el modelo puede redactar la racionalidad de la opcion elegida para revision humana; esta capacidad no esta documentada y deberia verificarse.
- Entrenamiento de modelos derivados: al estar gravado con Apache-2.0 mas Fastino Community License, el repositorio es util como punto de partida para ajustes de ciberseguridad posteriores, siempre que se respeten las condiciones de la licencia.
- Pruebas de compatibilidad de preferencias de inferencia: al requerir `torch==2.11.0`, `transformers==5.19.0` y `flash-linear-attention==0.5.2`, el modelo sirve como caso de prueba de pilas de inferencia recientes con kernel de atencion lineal.

## Benchmarks y rendimiento

Los unicos resultados publicados son la Indice de Decision 0.3 sobre Cyber-Jev-Bench en la pista `Large (>=20B)` / `Text`, comparando el ancla `apus-ailab/APUS_Reflex2.2` con la mezcla `LP-Cyber-27B`:

| Metrica | Ancla | LP-Cyber-27B | Delta |
|---|---:|---:|---:|
| All-25k Official Index | 78,28 | 82,44 | +4,16 |
| DEV-24 Split | 78,28 | 82,44 | +4,16 |
| UNSEEN-13 Split (no tocada) | 78,28 | 82,44 | +0,00 |

Latencia declarada en una sola GPU RTX PRO 6000 con `bs=1`: p50, mean y p80 figuran como `N/A ms` en la model card.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia en BF16/FP16: ~53,8 GB de pesos, es decir, ~27 GB en FP8 y algo mas de 55 GB en precision completa con cache KV; no hay cifras publicadas de cuantizacion para este checkpoint.
- GPU de datacenter recomendada: A100 80 GB, H100 80 GB o H200 para BF16 completo; el autor cita como referencia una RTX PRO 6000 (96 GB) ejecutando `bs=1` en la pista de latencia, aunque los valores de latencia figuran como `N/A`.
- GPU consumer: no cabe en RTX 4090 (24 GB) sin cuantizacion agresiva; no hay GGUF publicado en el repositorio, por lo que las rutas de cuantizacion en 4-8 bits no estan verificadas para este checkpoint.
- Despliegue: la model card solo documenta ejecucion mediante el motor propio `jeffan_engine:DecisionEngine` con `python -m decision_index pipeline`. vLLM, TGI, llama.cpp, Ollama y demas no estan documentados para este modelo.
- Dependencias de entorno: `torch==2.11.0`, `transformers==5.19.0` y `flash-linear-attention==0.5.2`, lo que limita el despliegue a pilas muy recientes.
- Latencia y throughput: no disponibles; los tres percentiles publicados aparecen como `N/A ms`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Cyber-27B | ~26,9B | no disponible | Indice de Decision 82,44 (Cyber-Jev-Bench, All-25k y DEV-24) | Fastino Community + Apache-2.0 | Hub de Hugging Face, 0 descargas |
| apus-ailab/APUS_Reflex2.2 (ancla) | no disponible (misma base Qwen 3.5-27B) | no disponible | Indice de Decision 78,28 (mismas divisiones) | no disponible en esta ficha | Hub de Hugging Face |
| fastino/GLiDE-27B (especialista) | ~27B por nombre | no disponible | no disponible | no disponible en esta ficha | Hub de Hugging Face |
| tattrongvu/Jeffan-27B-1211 (especialista) | ~27B por nombre | no disponible | no disponible | no disponible en esta ficha | Hub de Hugging Face |
| Qwen/Qwen3.5-27B (base) | ~27B | no disponible | no disponible en esta ficha | licencia Qwen 3.5 (no verificada aqui) | Hub de Hugging Face |

No se dispone de datos de otros modelos de ciberseguridad de tamano comparable publicados en la informacion suministrada, por lo que la comparativa fuera del linaje del propio modelo figura como no disponible.

## Limitaciones y advertencias

- Validacion muy limitada: la mejora de +4,16 en la Indice de Decision se obtiene en All-25k y DEV-24, pero el delta en la division UNSEEN-13 es exactamente 0,00, lo que sugiere falta de generalizacion fuera de las divisiones vistas y no respalda afirmaciones de mejora general.
- Un unico benchmark: todo el respaldo es Cyber-Jev-Bench con la Indice de Decision 0.3, un arnes propio del autor. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones independientes.
- Modelo recien publicado: 0 descargas y 0 likes en la fecha de consulta, sin terceros que hayan reproducido el pipeline ni las metricas.
- Dependencia de un motor propietario: la ejecucion se documenta unicamente via `jeffan_engine:DecisionEngine` e `inference` incluido en el directorio del modelo, lo que introduce riesgo de dependencia y dificultad de integracion con vLLM o TGI.
- Licencia compuesta: Apache-2.0 mas Fastino Community License, etiquetada como `other`. Las condiciones concretas de la Fastino Community License no aparecen transcritas en la informacion disponible; hay que leer `LICENSE` y `NOTICE` antes de uso comercial.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion; se aplica al tratarse de un derivado de LLM generativo.
- Sesgos: no disponibles; no se documenta composicion de datos ni audiencia de evaluacion.
- Idiomas: no disponibles, por lo que no se puede asumir calidad en castellano.
- Contexto y cuantizaciones no documentados: impide planificar despliegues con ventanas largas o en cuantizacion 4 bits.
- Pesos de 53,8 GB en safetensors: sin GGUF publicado, el uso en GPU consumer de 24 GB queda fuera de alcance sin cuantizacion propia.
- Comportamiento de la pista de vision: la receta menciona el uso de guardas de compatibilidad por coseno, pero el modelo se evalua en la pista `Text` y no hay evidencia de capacidades visuales verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Checkpoint ancla: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Especialista mezclado: https://huggingface.co/fastino/GLiDE-27B
- Especialista mezclado: https://huggingface.co/tattrongvu/Jeffan-27B-1211
- Licencia del repositorio: https://huggingface.co/listeningpost/LP-Cyber-27B/blob/main/LICENSE (referenciada como `LICENSE` en la model card)
