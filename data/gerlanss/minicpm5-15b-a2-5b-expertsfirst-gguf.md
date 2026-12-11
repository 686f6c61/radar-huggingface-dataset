# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB. Se trata de una arquitectura de mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, disenada para generacion de texto en ingles y chino. Esta version concreta la publica el usuario gerlanss bajo licencia Apache 2.0.

La particularidad de esta publicacion es el reordenamiento de tensores denominado ExpertsFirst, que coloca los tensores de expertos al principio del archivo para favorecer su cacheo en memoria, ademas de una cuantizacion mixta agresiva de precision que combina IQ2_XS, IQ2_S y Q5_K, con un promedio reportado de 2,6513 bits por peso. El resultado son dos shards que suman 4.977.162.752 bytes (4,64 GiB), lo que permite ejecutar un modelo de 15B parametros totales en GPUs de consumo.

Es relevante porque demuestra que un MoE de este tamano puede desplegarse en hardware modesto (el autor lo prueba en una RTX 3060 de 12 GiB) manteniendo velocidades de generacion de tres cifras en prompts cortos. No obstante, se trata de una cuantizacion de baja precision sin evaluacion formal de calidad frente al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (segun denominacion A2.5B) |
| Longitud de contexto | Hasta 122.880 tokens asignados en la prueba del autor; contexto nativo del modelo base no verificado en esta ejecucion |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate/up de expertos), IQ2_S (down de expertos), Q5_K (embeddings y salida); 2,6513 bits por peso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Esta publicacion no entrena el modelo: parte del GGUF oficial en BF16 de OpenBMB (SHA-256 `46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018`) y aplica una receta de cuantizacion derivada de Q4_K_M, sustituyendo los tensores de expertos por variantes IQ2_XS e IQ2_S y manteniendo embeddings y capa de salida en Q5_K.

La matriz de importancia (imatrix) empleada proviene de la cuantizacion de bartowski (SHA-256 `2028773b15ab6750ecae6d08be7c8ec1cf7d714b833db027c99093b2b41387b5`); el autor aclara que su calibracion no fue realizada en esta release. La innovacion del empaquetado ExpertsFirst consiste en ordenar los tensores de expertos al inicio del archivo para facilitar el cacheo de expertos durante la inferencia; no altera la arquitectura original. La model card no detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo, al tratarse de un modelo de proposito general de la familia MiniCPM.
- Soporte de tool calling / function calling: la PR de RustingStrata asociada verifica llamadas a herramientas con streaming y sin streaming sobre este archivo y sobre el Q4_K_M oficial.
- Soporte de peticiones concurrentes: el fork de RustingStrata valida seis peticiones simultaneas con estado de slot separado.
- Compatibilidad con endpoints estilo OpenAI a traves del servidor de inferencia.
- No se documentan capacidades de vision ni audio en esta publicacion; la model card lo describe explicitamente como modelo de texto.

## Casos de uso

- Despliegue en GPU de consumo: con 4,64 GiB de pesos en disco, el modelo cabe en tarjetas de 8-12 GiB y permite ejecutar un MoE de 15B en equipos de gama media como la RTX 3060 del autor.
- Asistente conversacional local: el modelo gestiona dialogos multi-turno con contexto amplio (el autor asigna hasta 122.880 tokens de capacidad) en ingles y chino, adecuado para prototipos de atencion al cliente en esos idiomas.
- Servicio con API compatible con OpenAI: mediante `rustingstrata serve` o `llama-server` se expone en `/v1`, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.
- Agentes con tool calling: las llamadas a funciones verificadas con streaming permiten construir agentes que consulten APIs externas o ejecuten acciones estructuradas.
- Procesamiento por lotes en hardware limitado: velocidades de procesamiento de prompt superiores a 1.300 tokens/s en prompts de 32.768 tokens permiten resumir o clasificar documentos largos en equipos modestos.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye el perfil exacto de cuantizacion y sirve como referencia para investigadores que estudien el impacto de precisiones mixtas en MoE.
- Inferencia concurrente en servidor: el soporte de multiples slots del fork permite atender varias sesiones simultaneas en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que no se ha completado una comparacion formal de calidad frente a BF16.

Rendimiento local medido por el autor (Windows, i7-9700F, 32 GiB de RAM, RTX 3060 12 GiB, build CUDA de RustingStrata, 4 hilos, limite del 60% de CPU, contexto de 122.880 tokens, cache KV Q8, chunk 4.096, un slot, MTP desactivado, 128 tokens generados):

| Tokens de prompt sintetico | Procesamiento medio de prompt | Generacion media |
|---:|---:|---:|
| 512 | 2.125,2 tokens/s | 125,6 tokens/s |
| 8.192 | 2.297,1 tokens/s | 108,1 tokens/s |
| 32.768 | 1.372,5 tokens/s | 71,7 tokens/s |

El autor advierte que son mediciones locales pequenas, no garantias generales, y que los 4.320 expertos residieron en GPU sin ejercitar el intercambio con host.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 4,64 GiB; con cache KV Q8 y contexto amplio, el autor ejecuta con exito en 12 GiB. Contextos de 122.880 tokens requieren margen adicional para cache KV.
- GPU recomendadas: RTX 3060 12 GiB (verificada por el autor), RTX 4060 Ti 16 GiB, RTX 4070/4080, A100 y H100 para mayor concurrencia y contexto.
- Cabe en GPU de consumo: si, al menos en tarjetas de 12 GiB con la configuracion probada.
- Opciones de despliegue: RustingStrata (build con soporte MiniCPM5, PR #285, no incluido en la version 1.7.0 estandar) y llama.cpp (soporte documentado por OpenBMB desde b12847; prueba local con b12973).
- Latencia y throughput: segun la tabla anterior, entre 71,7 y 125,6 tokens/s de generacion en RTX 3060 con limite de CPU del 60%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-ExpertsFirst (esta ficha) | 15B totales, ~2,5B activos | Hasta 122.880 asignados en prueba | Mixta IQ2/Q5_K, 2,65 bits/peso | Apache 2.0 | GGUF en Hugging Face |
| MiniCPM5-15B-A2.5B (OpenBMB, BF16) | 15B totales, ~2,5B activos | Contexto nativo superior segun el autor, no verificado | BF16 | Apache 2.0 | GGUF oficial en Hugging Face |
| MiniCPM5-15B-A2.5B-GGUF de bartowski | 15B totales, ~2,5B activos | No disponible | Cuantizaciones GGUF estandar (fuente de la imatrix) | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad entre estas variantes.

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: 2,65 bits por peso con expertos en IQ2 puede degradar la calidad frente a BF16; no se ha realizado comparacion formal.
- La matriz de importancia no fue calibrada por el autor de esta release, lo que puede afectar a la fidelidad de la cuantizacion.
- Soporte limitado en herramientas: RustingStrata 1.7.0 estandar no incluye MiniCPM5; se requiere un fork o un build de llama.cpp desde b12847.
- Contexto nativo no validado: la prueba solo cubrio prompts de hasta 32.768 tokens pese a asignar 122.880.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en esta publicacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se mantienen los terminos del modelo original de OpenBMB.
- Verificar la integridad de los archivos con `SHA256SUMS` antes de desplegar; los dos shards deben mantenerse juntos y cargarse desde el primero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
- GGUF de bartowski (fuente de la imatrix): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/tree/8af4eab0f09d09d81cfcaaa5b6e6b85be3ee128a
- PR de RustingStrata #285: https://github.com/RustingStudio/RustingStrata/pull/285
- Fork de RustingStrata con soporte MiniCPM5: https://github.com/gerlanss/RustingStrata/tree/feat/minicpm5-upstream
- Guia de despliegue con llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
- Apoyo al autor: https://ko-fi.com/otimitare
