# geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt

## Resumen

Swift-1.5 Qwen3.8-Flash-Next GSQ-RCO IQ3_S es un empaquetado en formato `.basalt` (v2) de la cuantizacion IQ3_S del finetune Swift-1.5, construido sobre el modelo base Qwen/Qwen3.8-Flash-Next. El trabajo de finetune y cuantizacion original corresponde a ukisai, mientras que esta distribucion en formato monolito `.basalt` la publica el usuario geoffsym para su uso con el motor de inferencia Basalt. Se trata, por tanto, de un artefacto de despliegue mas que de un modelo entrenado desde cero: hereda la arquitectura, los pesos refinados y las capacidades del modelo base y del finetune.

El modelo es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (pipeline image-text-to-text) y un modo de razonamiento optimizado para eficiencia de tokens ("token-efficient reasoning"). Incorpora un proyector de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa, lo que permite servir con vision dinamica y especulacion MTP dentro de Basalt.

Su relevancia practica radica en el formato de empaquetado: un unico fichero de 81,74 GiB que integra pesos cuantizados a IQ3_S, secciones de vision, drafter MTP y tokenizer, con contexto de hasta 262.144 tokens usando KV en int8. En una RTX 5060 Ti de 16 GB alcanza 449,1 tok/s de prefill y 49,0 tok/s de decode con una tasa de aceptacion del drafter MTP del 74,8%, lo que lo hace interesante para despliegue local de un modelo MoE multimodal de gran tamano en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con proyector de vision y drafter MTP; formato de empaquetado `.basalt` v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con KV en int8) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO, asignacion por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (uso comercial limitado a entidades con ingresos ≤ 1 millon USD); modelo base bajo Qwen Community License 1.0 |
| Formato de pesos | `.basalt` (fichero unico, 81,74 GiB / 87.771.840.453 bytes); origen GGUF IQ3_S |
| Vision | Si (proyector de vision, servir con `--vision dynamic`) |
| Decodificacion especulativa | Si (drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con capacidades multimodales. Sobre el se aplico el finetune Swift-1.5, descrito por su autor como un refinamiento orientado a razonamiento eficiente en tokens, y posteriormente una cuantizacion IQ3_S con perfiles de asignacion GSQ-RCO por tensor, refinados por Swift sobre los perfiles de ISTA-DASLab. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El artefacto aqui distribuido se genero el 2026-11-25 con la herramienta `tools/convert/convert.py` de Basalt a partir de los dos shards GGUF originales, tomando las secciones de drafter MTP, proyector de vision y tokenizer del pack Basalt oficial de Qwen3.8-Flash-Next IQ3_S. La innovacion tecnica destacable es la integracion en un unico fichero de pesos cuantizados, vision y decodificacion especulativa MTP, lo que simplifica el despliegue y permite servir con contexto de 256K y KV en int8.

## Capacidades

- Generacion de texto y razonamiento en modo "token-efficient reasoning" (finetune Swift-1.5).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector de vision.
- Decodificacion especulativa con drafter MTP integrado, con tasa de aceptacion medida del 74,8%.
- Contexto largo de hasta 262.144 tokens con KV cache en int8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modo de razonamiento del finetune lo hace plausible, pero no hay documentacion al respecto en esta ficha.
- Capacidad especial: vision dinamica servida con `--vision dynamic` en el motor Basalt.

## Casos de uso

- Despliegue local de un MoE multimodal en GPU de consumo: con 14,04 GiB de VRAM y 52,54 GiB de RAM del sistema en una RTX 5060 Ti de 16 GB, permite ejecutar un modelo de gran tamano en una unica maquina de gama media-alta usando `--prefill-cpu-share 0.55` para repartir el prefill entre CPU y GPU.
- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens junto con el proyector de vision permite procesar informes, contratos o papers con figuras y tablas en una sola pasada sin trocear.
- Razonamiento eficiente en tokens: el finetune Swift-1.5 esta orientado a reducir el consumo de tokens en tareas de razonamiento, adecuado para pipelines donde el coste por token o la latencia importan.
- Asistencia tecnica sobre capturas de pantalla o diagramas: la combinacion de vision y contexto largo permite interpretar interfaces, diagramas de arquitectura o graficos junto con texto de referencia extenso.
- Prototipado e investigacion con decodificacion especulativa: el drafter MTP integrado y la tasa de aceptacion del 74,8% permiten estudiar el impacto de la especulacion en throughput real dentro de Basalt.
- Servicio de inferencia autohospedado: el formato de fichero unico `.basalt` con secciones de tokenizer, vision y MTP simplifica el despliegue en un solo comando `basalt-inference serve`, util para entornos de desarrollo y pruebas internas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de rendimiento de inferencia, no de calidad:

| Metrica | Valor |
|---|---:|
| Prefill | 449,1 tok/s |
| Decode | 49,0 tok/s |
| Aceptacion del drafter MTP | 74,8% |
| VRAM utilizada | 14,04 GiB |
| RAM del sistema | 52,54 GiB |
| Contexto servido | 262.144 tokens con KV int8 |

Configuracion de la medicion: Basalt `0.6.2.271.g695c8ab7f-1`, RTX 5060 Ti 16 GB, `--prefill-cpu-share 0.55`, fecha 2026-12-03. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,04 GiB medidos en la configuracion de referencia con contexto de 262.144 y KV int8.
- RAM del sistema: 52,54 GiB medidos con la configuracion de referencia (`--prefill-cpu-share 0.55`).
- GPU: validado en RTX 5060 Ti de 16 GB. Para GPU de mayor VRAM (A100, H100, RTX 4090) no hay mediciones en la informacion disponible; con mas VRAM podria reducirse o eliminarse la cuota de prefill en CPU.
- Cabe en GPU de consumo: si, en el caso validado de RTX 5060 Ti 16 GB, aunque requiere reparto de prefill con CPU y RAM abundante.
- Opciones de despliegue: motor Basalt (`basalt-inference serve`). El origen es GGUF IQ3_S, por lo que en teoria es compatible con otros runners GGUF, pero no hay confirmacion de soporte en la informacion disponible.
- Latencia y throughput: 449,1 tok/s de prefill y 49,0 tok/s de decode en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5 Qwen3.8-Flash-Next IQ3_S (este) | no disponible (MoE) | 262.144 | `.basalt` v2 | Swift Open License v1.0 + Qwen Community 1.0 | Vision + MTP, 49 tok/s decode en RTX 5060 Ti |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors (original) | Qwen Community License 1.0 | Modelo base sin cuantizar ni finetune |
| Swift-1.5 Qwen3.8-Flash-Next GSQ-RCO GGUF (upstream) | no disponible | no disponible | GGUF IQ3_S | Swift Open License v1.0 | Mismo finetune y cuantizacion en formato GGUF |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la Swift Open License v1.0 limita el uso comercial a entidades con ingresos anuales iguales o inferiores a 1 millon USD; por encima de ese umbral se requiere licencia adicional. El modelo base queda bajo la Qwen Community License 1.0, que anade sus propias condiciones.
- El artefacto es una conversion de terceros (geoffsym) de un finetune de terceros (ukisai); no hay evaluaciones de calidad publicadas por el autor de este empaquetado.
- Riesgo de alucinacion: inherente a modelos de lenguaje de gran tamano; no hay datos especificos de mitigacion en la informacion disponible.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingue.
- Requiere el motor Basalt para el formato `.basalt`; fuera de ese ecosistema la portabilidad no esta garantizada.
- El rendimiento medido depende fuertemente de la configuracion (`--prefill-cpu-share 0.55`, KV int8); con otros ajustes los numeros pueden variar de forma significativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El nombre del modelo incluye referencias a "Swift-1.5" y "Qwen3.8" que no se pueden verificar de forma independiente con la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Finetune y cuantizacion original (GGUF): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
