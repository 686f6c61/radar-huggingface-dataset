# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw es una cuantizacion de 5,0 bits por peso en formato EXL3-SC (self-calibrated) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Honkware el 20 de diciembre de 2026. El modelo base es image-text-to-text, con lo cual procesa imagenes y texto en el mismo pipeline conversacional. La cuantizacion se ha realizado con la herramienta pack-llama sobre los propios outputs del modelo, mediante una asignacion de bits sensible a la sensibilidad de cada capa.

El artefacto ocupa 20,9 GB en disco y requiere unos 15,6 GiB de VRAM, lo que permite ejecutar un modelo de tamano 30B en tarjetas graficas consumer de 24 GB o en GPU de datacenter con memoria de sobra. Se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia con ExLlamaV3 (y, por extension, TabbyAPI), no como modelo de entrenamiento.

La relevancia del lanzamiento es doble: por un lado, quienes quieren ejecutar localmente un VLM de 30B con perdida acotada (+0,40% de perplejidad frente al BF16 en el benchmark wiki2); por otro, la disponibilidad de borradores especulativos DFlash-2 que multiplican el throughput con una penalizacion minima de aceptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text derivada de `meta-models/Muse-Glimmer-1.5-30B`; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 10.446.330.240 (metadatos del Hub); el nombre comercial indica familia 30B, no se aclara discrepancia |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 5,0 bpw (variantes de la misma coleccion desde 2,0 bpw hasta 6,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | exllamav3 / EXL3, safetensors, cuantizacion H6, tamano de repo 20,9 GB |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un modelo base nuevo: el trabajo de Honkware es comprimir a 5,0 bpw el checkpoint de `meta-models/Muse-Glimmer-1.5-30B` sin reentrenar. La metodologia es EXL3-SC (self-calibrated), es decir, la calibracion se hace con generaciones producidas por el propio modelo en lugar de un dataset generico como wiki2; el resultado se empaqueta con pack-llama aplicando asignacion de bits guiada por sensibilidad, con cuantizacion H6 (5 bits efectivos por peso) y descarga en formato EXL3 de ExLlamaV3.

Los datos de calidad publicados son de cuantizacion, no de entrenamiento: frente a una referencia BF16 con PPL wiki2 de 6,56 y PPL self-gen de 1,55, esta version 5,0 bpw obtiene PPL 6,59 (+0,40%) y 1,55 (+0,44%) respectivamente, con KL de 0,0049 (general) y 0,0045 (in-domain). La arquitectura interna del modelo base (atencion, capas, posibles modulos vision) no aparece detallada en la informacion disponible; el tag `muse_glimmer` sugiere una familia de transformers de la que no hay descriptores tecnicos accesibles.

## Capacidades

- Generacion de texto conversacional con el tag `conversational` en el pipeline.
- Comprension imagen-texto: pipeline `image-text-to-text` y tag `vision`, es decir, lectura de imagenes y generacion de texto condicionada a ellas.
- Salida de texto estructurada en formato ExLlamaV3 para integrarse en pipelines de servidor.
- Decodificacion especulativa: compatible con los borradores DFlash-2 de la misma coleccion (2,8, 3,0 y 4,0 bpw) que, segun la tabla publicada, alcanzan factores de aceptacion tau de 4,13 (100,3% del BF16) y 3,74 (97,9%) con temperatura 0,6.
- Compatibilidad con TabbyAPI y con ExLlamaV3 >= 1.7.6 para usar el parametro `draft_model`.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode en la informacion disponible; ni tampoco se confirma capacitacion multilingue.

## Casos de uso

- Asistente de imagen local en estaciones de trabajo: con 15,6 GiB de VRAM el modelo cabe en una RTX 4090 o similar y pueden describirse, resumirse o etiquetarse imagenes sin enviar los datos a la nube, algo relevante cuando el material es sensible.
- Inspeccion y revision visual en produccion: analisis automatico de capturas de pantalla, fotogramas de video o documentos escaneados en un pipeline de ExLlamaV3 donde el modelo genera el texto verificador de cada item.
- Servidor conversacional con GPU unica: al cuantizar a 5,0 bpw la perdida es de +0,40% en PPL frente al BF16, lo que permite desplegar en una unica A100 40GB o H100 80GB y ahorrar a la vez memoria y coste energetico frente a pesos sin cuantizar.
- Generacion de texto multimodal a bajo coste en entornos academicos: los borradores DFlash-2 de 1,3-1,6 GB permiten acelerar la inferencia sin sacrificar calidad, util para experimentos con muchas llamadas y presupuesto de GPU limitado.
- Procesos de moderacion de contenido visual: clasificacion y anotacion de imagenes con salida de texto normalizada, aprovechando la licencia Apache 2.0 para uso comercial en produccion interna.
- Integracion via API con TabbyAPI: exposition de un endpoint compatible con OpenAI para aplicaciones clientes que necesitan alternar texto e imagen en la misma conversacion.

## Benchmarks y rendimiento

Los unicos datos publicados son de calidad de cuantizacion, medidos con `qbench` de ExLlamaV3 frente a la referencia BF16:

| Version | Tamano | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| SC 2,0 bpw | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47%) | 0,1855 | 1,86 (+20,00%) |
| SC 2,5 bpw | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90%) | 0,0874 | 1,68 (+8,73%) |
| SC 3,0 bpw | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74%) | 0,0442 | 1,61 (+4,34%) |
| SC 3,5 bpw | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82%) | 0,0230 | 1,58 (+2,15%) |
| SC 4,0 bpw | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97%) | 0,0127 | 1,56 (+1,12%) |
| **SC 5,0 bpw** | **20,9 GB** | **15,6 GiB** | **0,0049** | **6,59 (+0,40%)** | **0,0045** | **1,55 (+0,44%)** |
| SC 6,0 bpw | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20%) | 0,0013 | 1,55 (+0,10%) |

Referencia BF16: PPL wiki2 6,56 (32x2048 sin plantilla) y PPL self-gen 1,55 (traza multinidominio). Aceptacion especulativa de los borradores DFlash-2 frente a BF16: 2,8 bpw tau=4,13 (100,3%) en greedy y 3,74 (97,9%) a temperatura 0,6; 3,0 bpw tau=4,12 (100,1%) y 3,79 (99,2%); 4,0 bpw tau=4,11 (99,9%).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 15,6 GiB para los pesos a 5,0 bpw; con cache KV y overhead habra que sumar el margen correspondiente a la longitud de contexto que se use (dato de contexto no disponible).
- GPU recomendadas en datacenter: A100 40GB u 80GB, H100 80GB y L40S 48GB, todas con holgura para contexto largo y batch alto.
- GPU consumer: cabe en RTX 4090/5090 de 24 GB con margen amplio; tambien en RTX 3090/4080 de 16 GB solo si se recorta el contexto o se opta por la variante 4,0 bpw (12,7 GiB). Por debajo de 16 GB conviene bajar a 3,0 bpw (9,7 GiB) o 2,5 bpw (8,3 GiB).
- Despliegue: ExLlamaV3 es el runtime nativo; TabbyAPI para exponer API compatible OpenAI con soporte de `draft_model`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 impide cargarlo en esos motores sin reconversion.
- Aceleracion: emparejar con un borrador DFlash-2 de 1,3-1,6 GB y sumar su VRAM al presupuesto total.
- Latencia y throughput absolutos: no disponible en la informacion proporcionada; solo se publica el factor tau de aceptacion especulativa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | VRAM | Perdida frente a BF16 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este: Muse-Glimmer-1.5-30B EXL3-SC 5,0 bpw | Cuantizado VLM | 20,9 GB | 15,6 GiB | +0,40% PPL wiki2 | Apache 2.0 | ExLlamaV3 / TabbyAPI |
| Muse-Glimmer-1.5-30B EXL3-SC 4,0 bpw | Cuantizado VLM | 17,8 GB | 12,7 GiB | +0,97% PPL wiki2 | Apache 2.0 | ExLlamaV3 / TabbyAPI |
| Muse-Glimmer-1.5-30B EXL3-SC 6,0 bpw | Cuantizado VLM | 24,1 GB | 18,5 GiB | +0,20% PPL wiki2 | Apache 2.0 | ExLlamaV3 / TabbyAPI |
| Muse-Glimmer-1.5-30B BF16 | Base VLM | no disponible | no disponible | referencia | no disponible | cualquier runtime |

Los datos del BF16 y la comparacion con alternativas de la misma categoria (otros VLMs cuantizados de 30B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: cualquier sesgo, alucinacion o limitacion del modelo base `meta-models/Muse-Glimmer-1.5-30B` permanece, y la informacion sobre esos comportamientos no esta disponible aqui.
- Aunque la perdida medida es pequena (KL 0,0049 general), las metricas KL y PPL no garantizan equivalencia en tareas concretas como OCR, grounding de imagenes o generacion larga; conviene validar la tarea propia antes de produccion.
- Idioma: no se documenta la lista de idiomas soportados. El modelo base se nombra como genesis de la familia pero no hay declaracion de cobertura linguistica; no asumir un castellano de calidad sin pruebas.
- El contexto no aparece especificado; el uso en conversaciones largas o documentos extensos debe validarse empiricamente.
- Runtime restringido a ExLlamaV3 y TabbyAPI: no se puede cargar en vLLM, TGI, llama.cpp u Ollama con el formato EXL3.
- Licencia Apache 2.0 sin restricciones conocidas de uso comercial, pero el usuario debe verificar la licencia del modelo base y de cualquier componente vision heredado.
- La discrepancia entre el nombre comercial (30B) y los metadatos del Hub (10.446.330.240 parametros) no queda explicada en la model card; conviene revisar el repositorio base antes de dimensionar infraestructura.
- El modelo no puede entrenarse: `inference: false` en el tag de inferencia indica que la model card no documenta pipeline de entrenamiento con este checkpoint.
- Descargas publicas muy bajas (97) en el momento de la redaccion: soporte de comunidad y reportes de bugs limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3-SC de la familia: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variante SC 2,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante SC 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante SC 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante SC 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante SC 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante SC 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Borrador DFlash-2 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Borrador DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
