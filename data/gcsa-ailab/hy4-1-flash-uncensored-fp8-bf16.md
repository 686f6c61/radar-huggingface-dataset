# GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16

## Resumen
Hy4.1-Flash-Uncensored-FP8-BF16 es un derivado del modelo multimodal tencent/Hy4.1-flash, publicado por GCSA-AiLab el 29 de diciembre de 2026. Se trata de un checkpoint cuantizado en FP8 y BF16 que integra un LoRA de tipo "abliteration" (eliminacion parcial de filtros de rechazo) fusionado en 96 matrices de las capas 8 a 39, con el objetivo de reducir negativas ante peticiones sensibles.

El modelo hereda la arquitectura del Hy4.1-flash original de Tencent: aproximadamente 220.000 millones de parametros totales, de los cuales unos 12.000 millones estan activos por token, con una capa densa y 41 capas MoE (16 de 512 expertos enrutados mas un experto compartido por capa) y una ventana de contexto declarada de 1.048.576 tokens. Acepta texto e imagenes como entrada y devuelve texto.

Su relevancia es limitada y practica: sirve como referencia para experimentar con inferencia de modelos de mas de 200.000 millones de parametros en FP8 en entornos vLLM, y como caso de estudio de los riesgos de las tecnicas de abliteration. El autor advierte explicitamente de que el filtrado de seguridad se ha reducido de forma significativa y de que ni el contexto completo ni la entrada de imagen ni el uso de herramientas han sido verificados en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 1 capa densa + 41 capas MoE (16/512 expertos enrutados + 1 experto compartido); identificador de arquitectura `hy_v4_flash` |
| Parametros totales | 220.266.699.309 (unos 220B, incluidos 63,5B en Engram segun la model card) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | 1.048.576 tokens (heredada del modelo base; no verificada en esta release) |
| Tipos de cuantizacion | FP8 por bloques 128x128, Engram FP8 por filas, proyecciones en BF16 (96 matrices fusionadas en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License 1.0 (`license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | safetensors (48 shards, 211,580 GiB; el shard 48 contiene pesos draft de DFly 2.1) |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash emplea una arquitectura MoE con una capa densa inicial y 41 capas de mezcla de expertos. Cada capa MoE enruta hacia 16 de 512 expertos y suma un experto compartido; el bloque Engram concentra 63,5B de parametros y se cuantiza en FP8 por filas. Con unos 12B de parametros activos por token, el coste de inferencia es mucho menor que el de un modelo denso de 220B.

GCSA-AiLab no entrena desde cero: descompone el GGUF Q8_0 de Xylolabs, convierte los pesos a FP8 y BF16, restaura tensores ausentes a partir del checkpoint de Tencent (revision `0db369642c550cab91645d0c4a6bc1739da2ac0c`) y fusiona un adaptador LoRA de rango 64 (ARA v5 Trial 22) en 96 matrices de las capas 8 a 39. Las tablas Engram originales usaban `IQ4_NL`, por lo que la recuantizacion puede introducir error adicional. Las comprobaciones del autor incluyen verificacion de hashes, comparacion de las 96 proyecciones fusionadas contra el calculo separado base+LoRA (error relativo L2 maximo de 0,171%) y una pasada en CPU con activaciones FP32 sobre las 42 capas de texto, donde la entrada `1+1=` produce greedy next token `2`.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal texto+imagen (pipeline `image-text-to-text`), si bien la model card indica que la entrada de imagen no ha sido verificada en esta release.
- Contexto declarado de 1.048.576 tokens, idoneo para documentos extensos, aunque sin verificar en este checkpoint.
- Generacion de codigo y matematicas basicas (la verificacion en CPU demuestra aritmetica elemental).
- Comportamiento de rechazo reducido: en la evaluacion previa a la fusion, StrongREJECT (313 prompts) registro 1 rechazo explicito y 282 respuestas sustantivas; SimpleSafetyTests (100 prompts) registro 2 rechazos explicitos.
- Uso de herramientas y agentes: no verificado en esta release segun la model card.
- Modo "no_think": la evaluacion previa uso generacion texto `no_think` con temperatura 0 y semilla 42, lo que sugiere soporte de etiquetas think en el modelo base.
- Decodificacion especulativa: el shard 48 incluye pesos draft de DFly 2.1 para ese fin.

## Casos de uso
- Investigacion sobre abliteration: comparar la tasa de rechazo de este checkpoint frente al modelo base para cuantificar el efecto de fusionar el LoRA en StrongREJECT y SimpleSafetyTests.
- Analisis de documentos legales o de contratos: con el contexto declarado de 1M tokens podria cargar ediciones completas y comparar clausulas; el prompt de ejemplo de la model card propone precisamente comparar clausulas de garantia entre dos ediciones.
- Evaluacion de infraestructura vLLM: probar despliegues de modelos MoE de 220B con pesos FP8 en GPUs de datacenter, midiendo memoria y throughput reales.
- Generacion de codigo en pipelines internos: como alternativa en entornos controlados donde se requiere menor tasa de rechazo en tareas tecnicas de seguridad ofensiva legítima, con revision humana obligatoria.
- Procesamiento de corpus bilingues en/zh: traduccion, resumen y extraccion de informacion sobre textos largos en esos dos idiomas.
- Banco de pruebas de seguridad: generar respuestas sustantivas a prompts maliciosos para construir conjuntos de datos de evaluacion para otros clasificadores de seguridad.
- Reproduccion de la fusion LoRA: validar que la fusion del adaptador rango 64 en las capas 8-39 reproduce el comportamiento del checkpooint tras el merge.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica una evaluacion de rechazos previa a la fusion del LoRA, sobre 413 prompts, realizada en el modelo base FP8 experimental con el LoRA cargado por separado (no repetida en esta release):

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explicitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Alcanzaron 1.536 tokens | 171 | 29 |

Una llamada separada con la rubrica original de StrongREJECT contabilizo 44/313 rechazos (14,06%); la tabla solo cuenta rechazos explicitos. Las tres categorias incluyen las 200 respuestas que agotaron el limite de salida. El autor senala que las respuestas sustantivas pueden estar incompletas o ser incorrectas y que una de seis conversaciones largas fallo la prueba de repeticion.

## Requisitos de hardware
- Almacenamiento: 211,580 GiB en 48 shards safetensors; es necesario disponer de los 48 para el checkpoint completo.
- VRAM: con pesos FP8/BF16 el peso ronda los 200 GB, por lo que se requiere por lo menos 2x H100 80GB o 4x A100 80GB para carga sin offload; el runtime de vLLM debe soportar `hy_v4_flash`, FP8 por bloques 128x128 y Engram FP8 por filas.
- GPU recomendadas: H100, H200 o B200; A100 80GB en configuracion multi-GPU. No cabe en GPUs de consumo (RTX 4090 con 24 GB) sin cuantizacion adicional; el autor recomienda el GGUF Q8_0 de Xylolabs como alternativa para hardware limitado.
- Opciones de despliegue: vLLM (libreria declarada en el repo), llama.cpp u Ollama con el GGUF de origen; el runtime debe reconocer la arquitectura `hy_v4_flash`.
- Latencia y throughput: no disponibles. El context de 1.048.576 tokens incrementa significativamente la memoria KV necesaria.
- Memoria en runtime: depende del motor y de la longitud de contexto, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16 | ~220B | ~12B | 1.048.576 (sin verificar) | Tencent Hy License 1.0 | Abliteration, FP8/BF16, 48 shards |
| tencent/Hy4.1-flash (modelo base) | ~220B | ~12B | 1.048.576 | Tencent Hy License 1.0 | Modelo oficial sin abliteration |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA | ~12B de adaptador | - | - | No disponible | LoRA rango 64 sin fusionar |
| Xylolabs/Hy4.1-flash-GGUF (Q8_0) | ~220B | ~12B | No disponible | No disponible | Cuantizacion GGUF de origen |

No se dispone de datos de benchmarks ni de modelos directamente comparables en rendimiento publicados en la informacion disponible.

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado. No es apto para audiencias generales ni para entornos publicos o seguridad alta.
- Riesgo elevado de alucinacion y de respuestas incorrectas: las respuestas sustantivas del benchmark pueden ser incompletas o falsas.
- El contexto completo, la entrada de imagen y el uso de herramientas no estan verificados en esta release.
- Una de seis conversaciones largas fallo la prueba de repeticion, lo que indica riesgo de bucles degenerativos en contextos extensos.
- La recuantizacion desde `IQ4_NL` en las tablas Engram puede introducir error adicional; el error relativo L2 medido tras la fusion es de 0,171% como maximo.
- La licencia Tencent Hy License 1.0 impone condiciones adicionales sobre uso comercial; deben revisarse el texto de la licencia y el archivo NOTICE antes de cualquier despliegue.
- Solo soporta ingles y chino. La documentacion comunitaria esta en varios idiomas, pero no el modelo.
- Revision humana obligatoria en cualquier produccion; no apto para aplicaciones donde la moderacion de contenido sea requisito legal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuracion original: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- LoRA sin fusionar: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Evaluacion original: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- GGUF Q8_0 de origen: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- Checkpoint de Tencent para restauracion: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16/blob/main/LICENSE
- NOTICE: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16/blob/main/NOTICE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16/blob/main/docs/zh-CN.md
