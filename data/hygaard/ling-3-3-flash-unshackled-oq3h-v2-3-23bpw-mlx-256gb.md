# Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v2-3.23bpw-MLX-256GB

## Resumen

Ling-3.3-Flash-Unshackled-oQ3h-v2-3.23bpw-MLX-256GB es una cuantizacion de 3,23 bits por peso (BPW) en formato MLX del modelo Ling 3.3 Flash, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado originalmente por inclusionAI (Ant Group). La variante "Unshackled" procede de una edicion de pesos realizada por OBLITERATUS sobre el checkpoint FP8 original, y esta conversion concreta la ha publicado Hygaard para ejecutarse en Apple Silicon con 256 GB de memoria unificada.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano (564.465.283.888 pesos en el modelo principal) en hardware de consumo de gama alta, manteniendo la fidelidad al modelo FP8 original: la V2 prioriza la divergencia KL frente a la perplejidad, con 0,074841 nats de divergencia media y un 88,79 % de coincidencia en la prediccion top respecto al FP8 de referencia.

Es relevante ahora porque combina arquitectura MoE multimodal (texto e imagen), decodificacion especulativa con drafter DSpark y un formato especifico (oQ3h con codigos trellis de 3 bits) que permite alcanzar 814 tokens/s de prefill y 48,6 tokens/s de generacion en un Mac Studio M5 Ultra con 128K tokens de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), con 68 capas enrutadas y 63 capas de atencion linear |
| Parametros totales | 564.465.283.888 pesos en el modelo principal (34.816 expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (probado hasta 128K en la evaluacion de rendimiento) |
| Tipos de cuantizacion | oQ3h v2 (3,23 BPW medio, expertos enrutados en codigos trellis de 3 bits con 3,01 BPW, Q8 en seis proyecciones de cada capa de atencion linear, vision tower y routers en precision original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (141 shards, 212,47 GiB el modelo principal; 224,45 GiB con DSpark) |

## Arquitectura y entrenamiento

La arquitectura se identifica en los metadatos como `bailing_moe_v3_vl`, una variante MoE con capacidad visual. Cuenta con 68 capas de expertos enrutados que agrupan 34.816 expertos, y 63 capas de atencion linear con seis proyecciones cuantizadas en Q8 cada una. La torre de vision y los routers se mantienen en su precision original del checkpoint FP8. El modelo incluye decodificacion especulativa mediante un drafter DSpark en BF16 (ruta `dspark/`) y soporte de Lightning MTP.

Sobre el entrenamiento no se proporcionan datos en la informacion disponible: no consta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El modelo parte de inclusionAI/Ant Group y ha pasado por dos transformaciones posteriores: una edicion de pesos de OBLITERATUS (abliterated, orientada a retirar rechazos) y la cuantizacion MLX de Hygaard. En la conversion, las proyecciones gate y up se empaquetan juntas y las down se almacenan por separado en las 68 capas enrutadas.

## Capacidades

- Generacion multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Conversacion multi-turno con ventana de hasta 131.072 tokens.
- Soporte de tool calling: el autor indica que probo texto, imagenes y llamadas a herramientas con MTP activado y desactivado.
- Decodificacion especulativa mediante el drafter DSpark y Lightning MTP.
- Edicion "abliterated": los pesos han sido modificados para retirar comportamientos de rechazo, por lo que se espera una respuesta menos restrictiva.
- Capacidades de razonamiento, codigo o matematicas: no disponible (no se documentan en la informacion proporcionada).
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de imagenes en local sobre Mac Studio: el soporte image-text-to-text permite describir, clasificar o extraer informacion de imagenes sin salir del entorno local, con 131K tokens de contexto para considerar varias imagenes y documentos extensos.
- Asistentes conversacionales de contexto largo: la ventana de 128K tokens y la atencion linear en 63 capas permiten mantener conversaciones muy largas o procesar documentos completos, con tasas de decodificacion de 48,75 tokens/s en un solo flujo a 128K.
- Procesamiento de documentos con imagenes y llamadas a herramientas: la combinacion de vision y tool calling se presta a pipelines que leen capturas, tablas o formularios y ejecutan acciones posteriores.
- Experimentacion con modelos sin filtros de rechazo: la linea Unshackled/OBLITERATED esta pensada para investigacion sobre alineacion y comportamiento, en entornos controlados.
- Evaluacion de cuantizaciones de baja precision: los informes de perplejidad y divergencia KL frente al FP8 sirven para estudiar como afecta un presupuesto de 3,23 BPW a un MoE de este tamano.
- Inferencia local de bajo coste operativo: ejecutar un MoE multimodal en memoria unificada de Apple Silicon con pico de 240,8 GiB evita depender de GPUs dedicadas de gran VRAM.
- Servicio concurrente moderado: el autor reporta hasta dos flujos simultaneos con decodificacion combinada de 24,36 a 42,80 tokens/s segun longitud de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Las unicas metricas son de fidelidad de la cuantizacion frente al modelo FP8 (perplejidad, divergencia KL y coincidencia de predicciones) y de rendimiento en tokens/s.

### Fidelidad respecto al FP8 (126 ejemplos, 35.108 posiciones, DSpark desactivado)

| Metrica | V1 | V2 |
|---|---:|---:|
| Perplejidad (FP8: 7.23662) | 7,12383 | 7,25117 |
| Divergencia KL media frente a FP8 (nats) | 0,077667 | 0,074841 |
| Misma prediccion top que FP8 | 88,24 % | 88,79 % |
| Top de la cuantizacion dentro del top 2 de FP8 | 96,00 % | 96,32 % |
| Top de la cuantizacion dentro del top 5 de FP8 | 99,34 % | 99,39 % |
| Predicciones cambiadas con FP8 >= 90 % de confianza | 7 / 12.721 | 8 / 12.721 |

### Rendimiento (Mac Studio M5 Ultra, 256 GB, prompts sin cache, 2.048 tokens generados por flujo)

| Tokens de entrada | Flujos | Prefill por peticion (t/s) | Decode por peticion (t/s) | Decode combinado (t/s) |
|---:|---:|---:|---:|---:|
| 4.096 | 1 | 590,73 | 50,09 | 50,02 |
| 4.096 | 2 | 483,56 | 21,32 | 42,80 |
| 8.192 | 1 | 919,51 | 67,56 | 67,98 |
| 8.192 | 2 | 469,34 | 20,84 | 41,74 |
| 16.384 | 1 | 889,81 | 57,92 | 57,99 |
| 16.384 | 2 | 456,21 | 20,11 | 40,19 |
| 32.768 | 1 | 893,53 | 47,45 | 47,52 |
| 32.768 | 2 | 451,49 | 18,89 | 37,84 |
| 65.536 | 1 | 871,36 | 50,79 | 50,84 |
| 65.536 | 2 | 436,27 | 15,81 | 31,64 |
| 131.072 | 1 | 813,61 | 48,64 | 48,75 |
| 131.072 | 2 | 407,02 | 12,31 | 24,36 |

Pico de memoria reportado: 240,8 GiB. Las cifras provienen de una revision temprana de oMLX PR #7096, no de la version final; el autor advierte ademas que las comparativas V1/V2 se ejecutaron con revisiones distintas del cargador.

## Requisitos de hardware

- Memoria: el modelo principal ocupa 212,47 GiB (141 shards) y la descarga completa con DSpark alcanza 224,45 GiB; el pico medido en ejecucion es de 240,8 GiB. Solo cabe en equipos Apple Silicon con 256 GB o mas de memoria unificada.
- GPU recomendadas: Mac Studio con M5 Ultra de 256 GB, unico hardware reportado como probado.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, etc.) por volumen de pesos y ausencia de kernels MLX para CUDA.
- Opciones de despliegue: build especifico de oMLX con kernels nativos oQh y MLX 0.33.0; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de carga: cargar Ling como VLM con la descarga de expertos (expert offload) desactivada; activar Lightning MTP y recargar el modelo para decodificacion especulativa, con el drafter DSpark en `dspark/`.
- Latencia y throughput: prefill entre 407 y 920 tokens/s y generacion entre 12,3 y 67,6 tokens/s por peticion, segun longitud de prompt y numero de flujos (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-Flash-Unshackled oQ3h v2 (3,23 BPW) | 564,5 mil millones de pesos (34.816 expertos) | 131.072 tokens | Perplejidad 7,25117 frente a FP8 7,23662; 48,6 t/s en 128K; pico 240,8 GiB | MIT | Hugging Face, 0 descargas, 0 likes, creado 2026-12-29 |
| Ling-3.3-Flash-Unshackled oQ3h v1 (3,23 BPW) | Misma base | 131.072 tokens | Perplejidad 7,12383; KL 0,077667 | MIT | Hugging Face, repositorio separado |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED (FP8) | Misma base | No disponible | Referencia: perplejidad 7,23662 | No disponible | Hugging Face |
| inclusionAI/Ling-3.3-flash (original) | Misma base | No disponible | No disponible | No disponible | Hugging Face |

No hay datos publicados de modelos alternativos de otros fabricantes en la misma categoria dentro de la informacion disponible.

## Limitaciones y advertencias

- Los pesos han sido editados mediante tecnicas "abliterated", lo que retira mecanismos de rechazo y aumenta el riesgo de respuestas inapropiadas; el autor no documenta evaluaciones de seguridad.
- La cuantizacion a 3,23 BPW reduce la precision: V2 tiene perplejidad ligeramente superior al FP8 (7,25117 frente a 7,23662), aunque menor divergencia KL; V1 tenia mejor perplejidad en 91 de 126 ejemplos.
- El repositorio tiene 0 descargas y 0 likes y se creo el mismo dia de la consulta; no hay validacion de terceros. La cuantizacion, la edicion de pesos y el cargador son de autor unico.
- Las cifras de rendimiento se tomaron sobre una revision temprana (no final) de oMLX PR #7096, y el autor indica que las comparativas V1/V2 mezclan revisiones distintas del cargador, no solo los pesos.
- Requiere 256 GB de memoria unificada: es inviable en portatiles Apple Silicon de 16 a 128 GB y en GPUs CUDA sin kernels equivalentes.
- Idiomas soportados no disponibles: no hay constancia de cobertura multilingue, en especial castellano.
- Riesgo de alucinacion no evaluado; no se publican datos de MMLU, HumanEval ni GSM8K para calibrar la calidad.
- Los ficheros de V1 y V2 comparten nombres de shard con pesos distintos; mezclar ficheros de ambos directorios provoca una carga corrupta.
- Aunque la licencia declarada es MIT, procede de una edicion sobre un modelo de inclusionAI/Ant Group cuyos terminos de uso originales no se detallan en la informacion disponible; revisese antes de uso comercial.

## Enlaces

- Repositorio principal: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v2-3.23bpw-MLX-256GB
- Modelo base: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Checkpoint FP8 de origen: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED/tree/e85170012a056d5c21cf57bf4880116dc094b3cd
- Version V1: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB
- Drafter DSpark BF16: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark/tree/75169994ab632375fed7c84011b090390ab04abc
- Build de oMLX probado: https://github.com/Hygaard/omlx/tree/5102e47a40342c73e17a3c03307c0380ac850f19
- Pull request de oMLX: https://github.com/jundot/omlx/pull/7096
- Modelo original de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Licencia: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v2-3.23bpw-MLX-256GB/blob/main/LICENSE
