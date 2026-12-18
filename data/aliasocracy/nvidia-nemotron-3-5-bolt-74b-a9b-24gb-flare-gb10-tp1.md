# aliasocracy/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-Flare-GB10-TP1

## Resumen

Repositorio de inferencia preparado por el usuario `aliasocracy` a partir del checkpoint base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB` de NVIDIA, empaquetado como "core" del runtime Hyperflare (`flare`) para hardware NVIDIA DGX Spark con GPU GB10 (`sm_121`). No se trata de un modelo nuevo ni de un fine-tune con cambios de pesos: es un artefacto de despliegue optimizado que reorganiza los pesos del modelo original en 95 payloads que suman 23,4 GiB, con tensor parallel TP=1 (un solo rango), pensado para ejecutarse en una unica unidad GB10.

El checkpoint subyacente es un modelo MoE de NVIDIA de 74.000 millones de parametros totales con 9.000 millones activos (la nomenclatura 74B-A9B), y el sufijo 24GB del nombre indica que esta pensado para caber en el presupuesto de memoria unificada de 24 GB de una GB10. El contexto declarado es de 262.144 tokens, con chunk de prefill de 4.096 tokens, concurrencia maxima de 8 peticiones y decodificacion especulativa con anchuras 1 y 8.

Su relevancia es practica: permite levantar un modelo de 74B en un dispositivo de escritorio con memoria unificada de 24 GB sin servidor dedicado, algo que no es posible con el checkpoint en precision completa. La licencia es OpenMDW 1.1, una licencia abierta especifica para modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura 74B-A9B; detalles internos no disponibles |
| Parametros totales | 74.000 millones (74B) |
| Parametros activos | 9.000 millones (9B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo ocupa 25,1 GB y los payloads 23,4 GiB, compatible con pesos de baja precision para 74B |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | Payloads propietarios de Hyperflare (`flare`), 95 blobs; no se indica safetensors ni GGUF |

Datos adicionales del core: hardware objetivo GB10 (`sm_121`), rama `gb10`; tensor parallel TP=1 (1 rango); chunk de prefill 4.096 tokens; concurrencia maxima 8 peticiones; decodificacion especulativa con anchuras 1 y 8; huella de clave del publicador `dc259b77079e483dca2e23214648330e383bfa25c159d0c57763b3189f4b52b2`.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE): 74B parametros totales con 9B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Los detalles concretos de capas, numero de expertos, funcion de activacion, atencion y datos de entrenamiento no estan disponibles en la informacion proporcionada.

El artefacto de este repositorio no modifica el entrenamiento: es un empaquetado de inferencia. Hyperflare reorganiza el checkpoint de NVIDIA en 95 payloads (23,4 GiB) con TP=1 y anade firma Ed25519 de publicador (`publisher.json`), que `flare` verifica antes de descargar los blobs de pesos. El runtime incorpora decodificacion especulativa con anchuras 1 y 8, prefill por chunks de 4.096 tokens y soporte de hasta 8 peticiones concurrentes, todo orientado a la GPU GB10 (`sm_121`) de DGX Spark.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 262.144 tokens.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo MoE de la familia Nemotron, aunque no se detallan en la informacion disponible.
- Decodificacion especulativa (anchuras 1 y 8) para acelerar la generacion en el runtime Hyperflare.
- Servicio concurrente de hasta 8 peticiones simultaneas con prefill en chunks de 4.096 tokens.
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: el modelo se ejecuta sobre una DGX Spark con 24 GB de memoria unificada y 262.144 tokens de contexto, suficiente para cargar repositorios completos o varios ficheros en una sola peticion sin depender de la nube.
- Analisis de documentos extensos: con 262.144 tokens de ventana se pueden procesar contratos, informes o expedientes completos en una unica pasada, con prefill en chunks de 4.096 tokens para no agotar memoria.
- Servicio de inferencia para un equipo pequeno: el runtime admite 8 peticiones concurrentes, adecuado para un grupo de desarrollo que comparte una unica GB10 como backend interno.
- Prototipado de agentes y pipelines de tool calling: el checkpoint base es un MoE de 9B activos, con coste por token bajo, y el empaquetado TP=1 simplifica el despliegue en un solo dispositivo.
- Evaluacion comparativa de modelos NVIDIA en local: permite medir el rendimiento real de Nemotron 3.5 Bolt en hardware de escritorio antes de decidir un despliegue en servidor.
- Generacion aumentada por recuperacion (RAG) sobre corpus internos: la combinacion de contexto largo y ejecucion local evita enviar datos sensibles a APIs externas.
- Decodificacion especulativa en produccion: las anchuras 1 y 8 del runtime permiten reducir la latencia de generacion en cargas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: NVIDIA DGX Spark con GPU GB10 (`sm_121`), rama `gb10` del runtime Hyperflare.
- Memoria: los payloads ocupan 23,4 GiB sobre un presupuesto de 24 GB; el repo completo pesa 25,1 GB.
- Tensor parallel: TP=1, es decir, un unico dispositivo; no requiere multiples GPU.
- GPU recomendadas: GB10 (unico hardware soportado explicitamente). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: exclusivamente mediante el runtime Hyperflare (`flare run aliasocracy/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-Flare-GB10-TP1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia y prefill: hasta 8 peticiones simultaneas y chunks de prefill de 4.096 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-Flare-GB10-TP1 | 74B | 9B | 262.144 | OpenMDW 1.1 | Payloads Hyperflare, solo GB10 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB (base) | 74B | 9B | no disponible | OpenMDW 1.1 | Checkpoint original de NVIDIA |
| Otras alternativas MoE de ~70B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida que permite la informacion disponible es frente al checkpoint base del que deriva: mismo modelo y mismos parametros, pero el artefacto de `aliasocracy` esta preempaquetado para GB10 con TP=1, firma de publicador y parametros de servicio fijados (contexto, concurrencia, especulacion). No hay datos de benchmarks ni de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de terceros: el publicador es `aliasocracy`, no NVIDIA; el empaquetado y la firma Ed25519 son suyos, aunque el modelo base sea de NVIDIA.
- Dependencia total del runtime Hyperflare: los pesos estan en 95 payloads propietarios, no en safetensors ni GGUF, por lo que no se pueden cargar con vLLM, llama.cpp, Ollama o TGI.
- Hardware restringido: solo GB10 (`sm_121`); no hay indicacion de que funcione en otras GPU.
- Presupuesto de memoria muy ajustado: 23,4 GiB de payloads sobre 24 GB deja poco margen para cache KV, activaciones y el propio runtime, lo que condiciona la concurrencia real.
- Licencia OpenMDW 1.1: es una licencia abierta, pero conviene revisar sus terminos antes de uso comercial; el campo de Hugging Face figura como `license: other`.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El primer arranque requiere aceptar el espacio de nombres del publicador y la licencia del modelo fuente, y verificar la firma antes de descargar los blobs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-Flare-GB10-TP1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
