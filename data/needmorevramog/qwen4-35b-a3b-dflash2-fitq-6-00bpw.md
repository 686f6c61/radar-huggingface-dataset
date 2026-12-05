# needmorevramog/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw

## Resumen

`needmorevramog/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw` es una cuantizacion FITQ 1.0 del drafter DFlash2 de RadixArk, pensada para decodificacion especulativa junto al modelo objetivo Qwen4-35B-A3B cuantizado a 4.0 bpw. No es un modelo autonomo: se carga como drafter auxiliar mediante TensorFold y cada token propuesto se verifica contra el modelo objetivo, de modo que la salida final es la del target, no la del drafter. El repositorio ocupa 455,7 MB en disco frente a los 790,3 MB del drafter original en BF16.

El drafter es una red pequena de 5 capas causales con atencion GQA (hidden 2.048, 16 cabezas de consulta y 2 de clave/valor) que comparte el embedding, la cabeza de salida y el tokenizador del modelo objetivo. Emite bloques de 8 tokens (1 ancla y 7 propuestas) alimentandose de las activaciones de las capas 19, 23, 27, 31 y 35 del target. Su proposito es acelerar la decodificacion del modelo grande sin alterar sus resultados.

La relevancia de esta ficha es practica: documenta una pieza de infraestructura de inferencia (un acelerador de decodificacion) mas que un modelo generativo al uso. El autor reporta mejoras de velocidad de decodificacion de entre el 4 % y el 9 % frente a la cabeza MTP integrada del target en una RTX 3090, con una ligera perdida en generacion de listas. La licencia no esta declarada y el modelo base del que deriva se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (drafter de decodificacion especulativa), 5 capas causales GQA |
| Parametros totales | no disponible (repo de 455,7 MB; fuente BF16 de 790,3 MB) |
| Parametros activos | no aplica (el modelo objetivo es MoE A3B; el drafter no es MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | FITQ 1.0: capas lineales a 6 bpw trellis (`t6`), 47 tensores; normas, sesgos y pesos de selector en BF16 exacto, 34 tensores |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | FITQ 1.0 (un unico fichero `drafter.fitq`, 128 tensores) |

## Arquitectura y entrenamiento

El drafter DFlash2 es una red auxiliar de 5 capas causales con atencion GQA (hidden 2.048, 16 cabezas de consulta, 2 cabezas KV) que propone bloques de 8 tokens: 1 ancla y 7 propuestas. Se alimenta de las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B, y comparte con este el embedding, la cabeza de salida y el tokenizador. Esta construccion lo convierte en un drafter acoplado al target: no puede usarse con otro modelo.

La cuantizacion FITQ 1.0 aplica 6 bpw trellis (`t6`) a las 47 capas lineales y mantiene en BF16 exacto las 34 normas, sesgos y pesos de selector. El proceso de conversion se realizo con `fitq drafter --linear t6` contra el target `Qwen4-35B-A3B` (model_type `qwen4_moe`, `config_sha256` `14f1a7430d1af641`), con los mismos ajustes que la conversion FITQ de Morrowmake. TensorFold verifica el emparejamiento con el target al cargar. No se dispone de informacion sobre el dataset de entrenamiento del drafter original ni sobre el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de 8 tokens que el modelo objetivo verifica, acelerando la generacion sin alterar la salida final.
- Aceleracion de decodificacion en codigo, prosa y listas (ver tabla de rendimiento).
- Aceleracion de lectura de prompts largos (hasta 100K tokens).
- No genera texto de forma autonoma: requiere el modelo objetivo Qwen4-35B-A3B FITQ 4.0 bpw.
- No soporta tool calling, agentes ni capacidades multimodales por si mismo; estas dependen del modelo objetivo.
- Capacidades multilingues: no disponibles (heredadas del target, no documentadas aqui).

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en produccion: cargar el drafter junto al target con `tensorfold-native serve ... --drafter ...` para reducir la latencia de decodificacion en un 4-9 % en GPU consumer.
- Generacion de codigo interactiva: el drafter ofrece la mayor ganancia en decodificacion de codigo (246,5 frente a 226,4 tok/s), por lo que encaja en asistentes de programacion con respuesta en streaming.
- Redaccion de prosa larga: la mejora en decodificacion de prosa (188,7 frente a 177,8 tok/s) resulta util en pipelines de generacion de documentos.
- Procesamiento de contextos largos: la lectura de prompts de 100K tokens se acelera (4.615-5.212 frente a 4.297-4.886 tok/s), adecuado para analisis de documentos extensos.
- Despliegue en estaciones con una sola RTX 3090: el drafter ocupa 455,7 MB, por lo que el coste de memoria adicional es reducido frente al target.
- Evaluacion comparativa de estrategias de decodificacion especulativa: permite medir DFlash2 frente a la cabeza MTP integrada del target en el mismo hardware.
- No recomendado para generacion de listas: en ese caso el drafter rinde peor que la MTP (155,0 frente a 174,4 tok/s).

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 3090 con TensorFold, target Qwen4-35B-A3B FITQ 4.0 bpw, contexto de 128K, una conversacion, temperatura 1.0 y una ejecucion por prompt.

| Metrica | DFlash2 (este drafter) | Cabeza MTP |
|---|---|---|
| Decodificacion, codigo | 246,5 tok/s | 226,4 tok/s |
| Decodificacion, prosa | 188,7 tok/s | 177,8 tok/s |
| Decodificacion, listas | 155,0 tok/s | 174,4 tok/s |
| Lectura de prompt, 100K tokens | 4.615 a 5.212 tok/s | 4.297 a 4.886 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; al ser un drafter verificado, la calidad de salida es la del modelo objetivo.

## Requisitos de hardware

- VRAM adicional para el drafter: aproximadamente 0,46 GB (455,7 MB en disco) frente al target.
- GPU recomendada segun el autor: RTX 3090 (24 GB), suficiente para el target a 4.0 bpw mas el drafter con contexto de 128K.
- Cabe en GPU consumer de gama alta; no se documentan requisitos para GPUs de menor VRAM.
- Opciones de despliegue: exclusivamente TensorFold (`tensorfold-native serve`), con una build que soporte ficheros FITQ de Qwen4-35B-A3B y la forma del drafter DFlash2.
- Throughput medido: hasta 246,5 tok/s en decodificacion de codigo y 5.212 tok/s en lectura de prompts de 100K tokens en una RTX 3090.
- No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Este drafter (DFlash2 FITQ 6.00 bpw) | Drafter de decodificacion especulativa | FITQ 1.0 | 455,7 MB | 246,5 tok/s (codigo, RTX 3090) | no disponible |
| Cabeza MTP integrada de Qwen4-35B-A3B | Drafter integrado en el target | parte del target | no disponible | 226,4 tok/s (codigo, RTX 3090) | Apache 2.0 (target) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter original en BF16 | safetensors (presumible) | 790,3 MB | no disponible | no disponible |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target Qwen4-35B-A3B FITQ 4.0 bpw no produce salida.
- Acoplado a un target concreto: TensorFold verifica `model_type` `qwen4_moe` y `config_sha256` `14f1a7430d1af641`; no funciona con otras variantes.
- Dependencia de una build especifica de TensorFold; no hay soporte en otros motores de inferencia.
- Peor rendimiento que la MTP en generacion de listas (155,0 frente a 174,4 tok/s).
- Licencia no declarada: verificar condiciones antes de uso comercial, aunque el modelo base deriva de Qwen4-35B-A3B (Apache 2.0).
- Idiomas soportados no documentados.
- Alucinaciones y sesgos: dependen del modelo objetivo, no del drafter.
- Datos de rendimiento procedentes de una unica ejecucion por prompt y una sola GPU; la variabilidad puede ser alta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/needmorevramog/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Target cuantizado FITQ 4.0 bpw: https://huggingface.co/needmorevramog/Qwen4-35B-A3B-FITQ-4.0bpw
- Formato y conversor FITQ: https://github.com/Morrowmake/fitq
