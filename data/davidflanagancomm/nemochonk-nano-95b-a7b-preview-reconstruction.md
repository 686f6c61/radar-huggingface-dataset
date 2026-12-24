# davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-reconstruction

## Resumen

NemoChonk Nano 95B-A7B-Preview es un modelo de Mistral AI del tipo mixto de expertos (MoE) con 95.000 millones de parametros totales y 7.000 millones activos, disenado para despliegue eficiente en servidores. El repositorio analizado no es el modelo completo, sino un complemento de reconstruccion para Private Context COW (PCC), una iniciativa de codigo abierto de terceros que permite ejecutar el checkpoint en GPUs con arquitectura SM120 (Blackwell).

La reconstruccion almacena las 104 matrices escaladas que PCC necesita en un formato compacto de 1,39 GB, frente a los 2,47 GB de la version reproducida en BF16 en tiempo de ejecucion, un ahorro del 43,75 % en esas proyecciones. Esta pensada para usarse junto con los cuatro shards originales del checkpoint de Mistral; no es un modelo ejecutable por si solo.

El interes actual radica en que la ficha documenta la ruta de despliegue de un modelo MoE masivo en una unica GPU RTX PRO 6000 Blackwell Workstation: el autor reporta 153,26 tokens/s con especulacion MTP de tres tokens y 107,94 tokens/s sin ella, cifras medidas con la herramienta PCC y con prompts cortos. La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales especificas para ciertos operadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E4M3 FP8 con escala por grupo de 32 valores; BF16 en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | safetensors (complemento de reconstruccion); el modelo base usa shards safetensors |
| Tamano del repositorio | 1,4 GB (1.387.288.872 bytes incluyendo cabecera safetensors) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Revision | 0d39c4e811c79c884d4cb48c410aa2a4b0aeeb7d |
| Fecha de creacion | 20 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.000 millones de parametros totales y 7.000 millones activos por token, lo que permite inferencia economicamente viable para un modelo de su escala. La arquitectura concreta de atencion, el numero de capas, la longitud de contexto y la composicion del dataset de entrenamiento no estan documentados en la informacion disponible.

El repositorio de reconstruccion contiene 104 matrices escaladas en un formato de grupos de 32 valores: cada grupo ocupa 32 bytes E4M3 mas una escala de cuatro bytes. PCC expande esos grupos a 64 bytes de BF16 antes de la inferencia. Segun el autor, las 104 matrices expandidas coinciden byte a byte con los tensores BF16 que produce el cargador GPU original de PCC; la comparacion es contra la conversion en tiempo de ejecucion y no contra los bytes sin procesar del checkpoint original.

El despliegue con PCC requiere la extension SM120 Strata y Humming 0.1.20, e incluye un packer, un kernel de decodificacion ordenada y una actualizacion de cache de draft para la decodificacion especulativa con MTP (multi-token prediction). El autor advierte de que ordenes de acumulacion numerica distintos en inferencia pueden alterar los logits o los tokens generados.

## Capacidades

- Generacion de texto en el modelo base; no se detallan capacidades especificas en la model card.
- Decodificacion especulativa con MTP de tres tokens mediante PCC, lo que aumenta el throughput de generacion.
- Modo conversacional, segun los comandos de ejecucion documentados (`python server.py ... --conversation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 95B en una sola GPU profesional: la combinacion del checkpoint base con este complemento permite ejecutar el modelo con PCC en una RTX PRO 6000 Blackwell Workstation, reduciendo 43,75 % el espacio ocupado por las 104 proyecciones escaladas (de 2,47 GB a 1,39 GB).
- Servidores de generacion de texto con MTP: la decodificacion especulativa de tres tokens eleva el rendimiento de 107,94 a 153,26 tokens/s en prompts cortos, lo que resulta adecuado para cargas con baja concurrencia y latencia estricta.
- Servicios con almacenamiento de contexto persistente: PCC (Private Context COW) esta disenado para reutilizar sesiones guardadas, lo que encaja en aplicaciones de asistente con contexto largo que retoman conversaciones previas.
- Integracion en entornos GPU SM120: permite ejecutar modelos MoE de 95B sobre Blackwell Workstation sin recurrir a infraestructura multi-GPU.
- Analisis y depuracion de conversiones de precision: las 104 matrices reconstruidas coinciden byte a byte con la salida del cargador BF16 original, lo que las hace utiles para validar pipelines de cuantizacion FP8.
- Reproduccion y evaluacion de benchmarks de tokens por segundo: el script y la configuracion de PCC documentan el workload exacto, lo que permite replicar mediciones de throughput con y sin MTP.
- Despliegue en almacenamiento separado: el complemento puede almacenarse como fichero independiente de 1,39 GB en un directorio de pesos distinto al del modelo base, lo que simplifica la distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta mediciones de throughput del motor PCC en una RTX PRO 6000 Blackwell Workstation, mediana de cinco pruebas en caliente sobre seis prompts de texto corto:

| Modo | Token/s (mediana) |
|---|---|
| PCC con MTP de tres tokens | 153,26 |
| PCC sin MTP | 107,94 |
| Baseline PCC Humming con MTP | 139,43 |
| Baseline PCC Humming sin MTP | 101,64 |

El procesamiento de prompt vario menos de 0,6 %. Los tokens generados coincidieron con la ruta PCC Humming previa en los seis prompts, en ambos modos. Se trata de mediciones del motor, no de referencias academicas.

## Requisitos de hardware

- VRAM para el modelo completo: no disponible; el checkpoint base pesa varias decenas de gigabytes y no se especifica.
- GPU probada: una RTX PRO 6000 Blackwell Workstation (arquitectura SM120).
- Extension obligatoria: SM120 Strata y Humming 0.1.20.
- GPU consumer: no se documenta compatibilidad; la ruta descrita exige SM120.
- Opciones de despliegue: servidor PCC (`native/nemochonk/server.py`), con extensiones SM120; vLLM, llama.cpp, Ollama o TGI no estan soportados segun la informacion disponible.
- Almacenamiento: el complemento de reconstruccion ocupa 1,4 GB adicionales a los shards originales (cuatro shards, indice, parametros y tokenizer).
- Latencia y throughput: 153,26 tokens/s con MTP de tres tokens y 107,94 tokens/s sin MTP, mediana de cinco pruebas en caliente sobre seis prompts cortos.

## Comparativa con modelos similares

No hay datos de rendimiento de otros modelos en la informacion disponible, por lo que no es posible establecer una comparativa tecnica fiable. La unica variante mencionada es un modelo FP8 separado del mismo autor (`davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8`), que representa a los expertos de forma distinta y no es compatible con este complemento.

## Limitaciones y advertencias

- Este repositorio no es un modelo autonomo: requiere los cuatro shards originales del checkpoint de Mistral, el indice, los parametros y el tokenizer; descargarlo consume espacio adicional al del modelo base.
- Requiere PCC, la extension SM120 Strata y Humming 0.1.20; no es compatible con los cargadores habituales (vLLM, llama.cpp, TGI, Ollama).
- La coincidencia byte a byte se ha verificado contra la conversion en tiempo de ejecucion de PCC, no contra los bytes sin procesar del checkpoint original.
- Diferentes ordenes de acumulacion numerica en inferencia pueden cambiar los logits y los tokens generados.
- Se recomienda un almacen nuevo de PCC y conservar la ejecucion anterior para sus sesiones guardadas; el procedimiento de vuelta atras exige detener el servidor y desactivar `PCC_NANO_RECONSTRUCTION`.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con requisitos adicionales de licencia comercial para ciertos operadores; hay que leer `LICENSE.md` antes de un uso comercial.
- El modelo base pertenece a Mistral AI y el complemento lo redistribuye un autor independiente; la atribucion figura como "2026 - Mistral".
- No se detallan sesgos, riesgos de alucinacion ni idiomas soportados en la informacion disponible.
- Las cifras de throughput provienen de una unica GPU y de seis prompts cortos; no representan cargas de contexto largo ni alta concurrencia.

## Enlaces

- Hugging Face del complemento: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-reconstruction
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Variante FP8: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8
- Repositorio PCC: https://github.com/CC-David-CC/Private_Context_COW
- Instrucciones de reconstruccion Nano: https://github.com/CC-David-CC/Private_Context_COW/blob/994fb471c8873f59a78231a32f5fbe5557a71994/native/nemochonk/README.md#optional-nano-reconstruction-beta
- Codigo PCC probado: https://github.com/CC-David-CC/Private_Context_COW/commit/07babd95d860b5ab4aeae045a1c0b69d0dfd590a
- Benchmarks y limites de PCC: https://github.com/CC-David-CC/Private_Context_COW/blob/994fb471c8873f59a78231a32f5fbe5557a71994/native/nemochonk/README.md#updating-the-draft-after-acceptance
- Licencia: ./LICENSE.md
