# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5

## Resumen
Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5 es una cuantizacion en formato ExLlamaV3 (EXL3) a 3,0 bits por peso (variante H5) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware mediante su herramienta pack-llama. El modelo base es un image-text-to-text de aproximadamente 30.000 millones de parametros (los metadatos del Hub reflejan 7.216.253.312 parametros en los pesos empaquetados/parciales), orientado a conversacion multimodal con soporte de vision.

El problema que resuelve es habilitar la ejecucion de un modelo de ~30B con capacidad de imagen en GPUs de consumo o con VRAM limitada: la cuantizacion reduce el peso del repositorio a 14,5 GB (9,6 GiB de VRAM segun la model card), frente a los ~60 GB en BF16 que exigiria el modelo original. Es relevante ahora porque combina vision y conversacion en un formato de inferencia rapido y moderno (exllamav3), con metricas de degradacion publicadas frente a la referencia BF16.

La cuantizacion emplea calibracion general, asignacion de sensibilidad por capa y YAQA de dos lados, con una perdida medible de calidad: KL de 0,0408 en wiki2 y de 0,0646 en generacion propia, frente a la referencia BF16 (PPL 6,51 y 1,61 respectivamente). La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal, tipo transformer segun tags; no especificado en la informacion) |
| Parametros totales | no disponible (el nombre indica 30B; metadatos del Hub: 7.216.253.312 en los tensores del repo) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw, variante H5 (distribucion de mezcla); el autor publica tambien 2.5, 3.5 y 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, formato EXL3 (exllamav3), empaquetado con pack-llama |
| Tamano del repositorio | 14,5 GB (9,6 GiB de VRAM estimados) |
| Pipeline | image-text-to-text |
| Libreria de inferencia | exllamav3 |

## Arquitectura y entrenamiento
No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion, mecanismo de vision ni datos de entrenamiento: tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es que el modelo base es nokeepai/Muse-Glimmer-1.5-30B-Unbound, un modelo multimodal image-text-to-text conversacional, y que esta ficha corresponde a una cuantizacion de ese modelo, no a un entrenamiento nuevo.

El proceso de cuantizacion si esta detallado: se usa ExLlamaV3 con EXL3, herramienta pack-llama, calibracion general, asignacion de sensibilidad por capa y YAQA de dos lados. Se ofrecen dos familias de builds: "Standard" (minimiza la deriva general en wiki2) y "SC/P" o Self-Calibrated (mezcla 85/15 de self-gen y asignacion por probe, minimiza la deriva en chat in-domain). Esta build concreta es Standard a 3.0 bpw con H5.

## Capacidades
- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto; pipeline image-text-to-text).
- Comprension de imagenes combinada con dialogo multi-turno, segun el pipeline declarado y la etiqueta "vision".
- Conversacion: el tag "conversational" indica formato de chat.
- Uso de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Modo thinking: no disponible.

## Casos de uso
- Asistente de atencion al cliente con imagenes: el modelo acepta capturas o fotos enviadas por el usuario y mantiene conversacion; util en soporte de producto donde el cliente adjunta imagenes de errores.
- Clasificacion y etiquetado de imagenes con explicacion en lenguaje natural: dado que el pipeline es image-text-to-text, puede generar descripciones y etiquetas textuales en lotes.
- Revision de documento o ticket con captura adjunta: extraer informacion de capturas de pantalla para poblar sistemas de ticketing o CRM.
- Prototipos de asistente de accesibilidad: describir imagenes y responder preguntas sobre ellas en local, sin depender de API externa.
- Despliegue local en GPU de consumo: gracias a los 9,6 GiB de VRAM estimados, permite ejecutar un modelo multimodal de ~30B en una RTX 4090 o similar, algo inviable en BF16.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y PPL frente a BF16, por lo que sirve como referencia para quien quiera medir el coste de calidad de EXL3 a 3,0 bpw antes de adoptarlo en produccion.
- Inferencia en entornos con VRAM restringida y requisitos de licencia permisiva: con Apache-2.0, adecuado para integrarlo en productos propietarios siempre que se cumplan las condiciones de atribucion.

## Benchmarks y rendimiento
La model card publica metricas de degradacion de la cuantizacion frente a la referencia BF16 (measured with qbench; wiki2 32x2048, ref PPL 6,51; self-gen trace BF16, ref PPL 1,61):

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| 2.5 bpw H5 | 12,9 GB | 0,0778 | 6,87 (+5,40%) | 0,1449 | 1,85 (+14,81%) |
| 3.0 bpw H5 (esta) | 14,5 GB | 0,0408 | 6,68 (+2,49%) | 0,0646 | 1,70 (+5,67%) |
| 4.0 bpw H6 | 17,8 GB | 0,0096 | 6,55 (+0,51%) | 0,0150 | 1,64 (+1,49%) |
| SC 2.5 bpw H6 | 13,0 GB | 0,1214 | 7,17 (+9,99%) | 0,0971 | 1,78 (+10,06%) |
| SC 3.0 bpw H6 | 14,6 GB | 0,0583 | 6,81 (+4,54%) | 0,0439 | 1,68 (+3,95%) |
| SC 3.5 bpw H6 | 16,2 GB | 0,0275 | 6,63 (+1,80%) | 0,0245 | 1,65 (+2,14%) |
| SC 4.0 bpw H6 | 17,8 GB | 0,0149 | 6,58 (+1,05%) | 0,0115 | 1,63 (+0,91%) |
| SC 4.0 bpw H5 | 17,6 GB | 0,0158 | 6,58 (+1,04%) | 0,0118 | 1,63 (+1,12%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 9,6 GiB segun la model card para esta build de 3,0 bpw H5 (repositorio de 14,5 GB). Debe sumarse la memoria de la cache KV y buffers de trabajo, no cuantificada en la ficha.
- GPU recomendadas: no se especifican modelos concretos; por VRAM, encaja en GPUs de 12-24 GB (por ejemplo RTX 3060 12 GB, RTX 4080/4090, de forma orientativa y no confirmada en la informacion).
- Cabe en GPU de consumo: si, segun el dato de 9,6 GiB, en tarjetas con al menos 12 GB de VRAM; la compatibilidad exacta no esta documentada.
- Opciones de despliegue: exllamav3 como libreria de inferencia (tag "exllamav3"); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el campo inference: false indicaria que este repositorio no ejecuta inferencia directa en el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5 (esta) | ~30B (nombre; metadatos 7,2B) | no disponible | EXL3 3,0 bpw H5, 14,5 GB | Apache-2.0 | Multimodal image-text-to-text |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (base) | ~30B | no disponible | BF16 original | no disponible en la ficha | Referencia de calidad; ocupa aproximadamente 4 veces mas |
| Honkware 4.0 bpw H6 del mismo base | ~30B | no disponible | EXL3 4,0 bpw, 17,8 GB | Apache-2.0 | Menor degradacion (KL 0,0096 / 0,0150) por +3,3 GB |
| SC 3.0 bpw H6 del mismo base | ~30B | no disponible | EXL3 3,0 bpw SC, 14,6 GB | Apache-2.0 | Mejor en chat (KL self-gen 0,0439), peor en wiki2 (0,0583) |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 3,0 bpw introduce una degradacion medible: PPL +2,49% en wiki2 y +5,67% en self-gen respecto a BF16. Si el caso de uso es sensible a la calidad, considere las builds de 3,5 o 4,0 bpw.
- Esta build es "Standard", optimizada para deriva general; para chat in-domain la variante SC/P del autor puede ser preferible.
- No hay datos publicados sobre sesgos, alucinacion, idiomas o contexto, por lo que deben validarse empiricamente antes de producir.
- La licencia es Apache-2.0, pero la del modelo base no figura en la informacion; conviene verificar la cadena de licencias (base_model: quantized) antes de uso comercial.
- El repositorio declara inference: false, por lo que no es ejecutable directamente en el Hub; requiere cargarlo con exllamav3.
- El campo "Base model" y los parametros reportados por el Hub (7,2B) entran en conflicto con el nombre "30B"; esto puede deberse a pesos empaquetados o a un error de metadatos, y no puede resolverres con los datos disponibles.
- La cuantizacion EXL3 tiene un ecosistema de despliegue mas restringido que GGUF o safetensors estandar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Variantes concretas citadas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5 , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw , https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
