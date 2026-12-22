# d3vilbug/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 derivado del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, al que se le ha aplicado una edicion de eliminacion de rechazos (abliteration) procedente del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Lo publica el usuario d3vilbug y su principal aportacion tecnica es re-codificar en NVFP4 unicamente las 104 matrices editadas, manteniendo el resto de tensores, el codificador de vision, las configuraciones y el tokenizador byte a byte identicos al checkpoint original de Meta.

El modelo resuelve un problema concreto de ingenieria: trasplantar una edicion de pesos realizada en BF16 a un checkpoint cuantizado en 4 bits sin degradar la fidelidad de la edicion. El autor reporta una componente de rechazo residual media del 1,5 por ciento (peor caso 3,0 por ciento) frente al 5,6 por ciento medio que se obtendria con un redondeo NVFP4 ingenuo. El repositorio ocupa 17,4 GB y esta pensado para ejecutarse en un unico DGX Spark mediante el kit TensorFold de Mia's AI Lab, con soporte de decodificacion especulativa DFlash-2.

La relevancia actual radica en que demuestra que las ediciones de comportamiento pueden propagarse a formatos de cuantizacion agresivos (NVFP4, W4A4/W4A16) con una perdida de fidelidad medible y pequena, algo que interesa tanto a quienes despliegan modelos abliterados como a quienes estudian la robustez de los formatos de cuantizacion frente a modificaciones de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt MIXED_PRECISION: MLP W4A4; atencion, embeddings y lm_head W4A16; escalas de bloque FP8 E4M3 con grupo 16 y escala global FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye la politica de uso de Meta sin modificar) |
| Formato de pesos | safetensors (NVFP4) |
| Tamano del repositorio | 17,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 (revision 10be8b0a) + OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (merge) |

## Arquitectura y entrenamiento

El checkpoint parte de Muse-Glimmer-1.5-30B-NVFP4 de Meta, un modelo multimodal con codificador de vision y cuantizacion consciente del entrenamiento (quantization-aware training) en NVFP4 bajo el esquema MIXED_PRECISION de ModelOpt: las capas MLP operan en W4A4 y la atencion, los embeddings y la cabeza de salida en W4A16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Sobre esa base se aplica la edicion de OpenUncensored, consistente en una proyeccion ortogonal W' = (I - s v v^T) W con s = 1.0 sobre self_attn.o_proj y mlp.down_proj de las capas 0 a 51, lo que afecta a 104 matrices y 312 tensores (peso, escala de bloque y escala global). El proceso de d3vilbug decodifica cada matriz editada de NVFP4 a FP32, aplica la edicion y la re-codifica en NVFP4; ademas, re-redondea un pequeno numero de entradas por columna al vecino NVFP4 alternativo mas barato que cancele el residuo de la direccion eliminada. Como validacion, el autor indica que re-codificar una matriz no editada con su codificador reproduce exactamente los bytes de Meta. Se conserva el drafter DFlash-2 de Meta (meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, sin evaluacion publicada en la informacion disponible.
- Cumplimiento de peticiones que el modelo original rechaza: el comportamiento de rechazo ha sido eliminado mediante abliteration.
- Decodificacion especulativa mediante el drafter DFlash-2 de Meta, compatible sin cambios.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre abliteration y cuantizacion: permite estudiar como se comporta una edicion de pesos de bajo rango cuando se traslada a un formato de 4 bits, comparando la fidelidad medida (1,5 por ciento medio de rechazo residual) con el redondeo ingenuo (5,6 por ciento).
- Despliegue local en un DGX Spark: el kit TensorFold de Mia's AI Lab permite levantar el modelo con vision y DFlash-2 en una unica maquina, con un flujo de preparacion y arranque documentado.
- Servicio de inferencia multimodal en vLLM o SGLang: el checkpoint mantiene el mismo formato que el NVFP4 de Meta, por lo que se sirve con las mismas herramientas (requiere vLLM PR #75696 o SGLang PR #59492 para embeddings de 4 bits).
- Evaluacion comparativa de checkpoints cuantizados: al ser byte-identico al original salvo en los 312 tensores editados, sirve como control experimental para aislar el efecto de la edicion frente al de la cuantizacion.
- Generacion de contenido sin filtros de rechazo en entornos controlados: casos de redaccion creativa, analisis de textos sensibles o simulaciones de seguridad donde el modelo original declina responder.
- Pruebas de red teaming y evaluacion de alineamiento: util para medir la eficacia de mecanismos de seguridad comparando respuestas del modelo original y de la variante abliterada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la edicion:

| Comprobacion | Este modelo | OpenUncensored BF16 | Redondeo NVFP4 ingenuo |
|---|---|---|---|
| Componente de rechazo residual, media (objetivo 0) | 1,5 % | 1,2 % | 5,6 % |
| Componente de rechazo residual, peor caso | 3,0 % | 1,5 % | 11,4 % |
| Error de edicion frente a la edicion FP32 exacta (NMSE) | 0,0003 medio / 0,0009 peor | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,4 GB de pesos en NVFP4, mas la cache KV, el codificador de vision y el drafter DFlash-2; el total exacto no esta disponible.
- GPU recomendadas: DGX Spark (escenario objetivo documentado por el autor); no se detallan otras GPU compatibles con NVFP4.
- Cabe en GPU de consumo: no disponible; NVFP4 requiere aceleracion especifica y no se indica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: vLLM (PR #75696 para embeddings de 4 bits), SGLang (PR #59492) y el kit TensorFold de Mia's AI Lab para DGX Spark. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona el uso de decodificacion especulativa con DFlash-2, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d3vilbug/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B (no verificado) | no disponible | NVFP4 safetensors | Apache 2.0 | Edicion abliterada re-codificada en NVFP4 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 safetensors | Apache 2.0 | Base original de Meta, con rechazos activos |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 safetensors | Apache 2.0 | Misma edicion en precision completa |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 | Version sin cuantizar del modelo base |

## Limitaciones y advertencias

- Modelo sin censura: el comportamiento de rechazo ha sido eliminado y cumplira peticiones que el modelo original declina; la responsabilidad de uso recae en el operador.
- La edicion no es perfecta: queda una componente de rechazo residual media del 1,5 por ciento (hasta el 3,0 por ciento en la peor matriz), ligeramente superior a la del release BF16 de OpenUncensored.
- La cuantizacion NVFP4 puede degradar la calidad respecto al BF16 original; no hay benchmarks de tareas que cuantifiquen esa perdida.
- Restricciones de licencia: Apache 2.0 con la politica de uso de Meta incluida sin modificar; conviene revisarla antes de uso comercial.
- El checkpoint no esta avalado por Meta, OpenUncensored ni Mia's AI Lab.
- Requiere versiones especificas de vLLM o SGLang para embeddings de 4 bits; el soporte de hardware NVFP4 es limitado.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion especifica de este checkpoint.
- El recuento de parametros de 30B procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/d3vilbug/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion de OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Kit DGX Spark de Mia's AI Lab: https://github.com/MiaAI-Lab/Muse-Glimmer-1.5-DGX-Spark
- TensorFold: https://github.com/ashhart/TensorFold
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
