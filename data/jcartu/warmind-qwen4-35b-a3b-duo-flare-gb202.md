# jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 es un paquete de inferencia firmado y autocontenido publicado por el desarrollador jcartu dentro del ecosistema WARMIND. Se construye sobre el checkpoint `JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`, un transformer multimodal de tipo MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El paquete no reescribe los pesos base: conserva intactas las proyecciones MXFP8, los embeddings FP8 por capa, la cache KV calibrada en FP8, el decodificado MoE W4A16 y la decodificacion especulativa MTP-5 en NVFP4.

La aportacion especifica del repositorio es un sidecar de steering de rango 2 de solo 598 KiB que permite alternar por peticion entre el comportamiento stock del modelo (`steering_scale = 0.0`) y el comportamiento WARMIND completo (`steering_scale = 1.0`) sobre un mismo servidor en ejecucion. El paquete incluye despliegues firmados para TP1, TP2 y TP4 sobre GPUs NVIDIA SM120 (gb202), es decir, arquitectura Blackwell para estaciones de trabajo y centros de datos.

El interes practico del modelo reside en dos ejes: por un lado, la eliminacion de rechazos (abliteracion) con preservacion de la abstencion epistemica y sin degradacion estadisticamente significativa en suites de capacidad; por otro, el empaquetado unico para 1, 2 o 4 GPUs con aislamiento de cache de prefijo entre escalas de steering. La licencia es Apache 2.0. El pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B), con proyecciones MXFP8, embeddings FP8 por capa (PLE), cache KV FP8 calibrada y decodificacion especulativa MTP-5 en NVFP4 |
| Parametros totales | Aproximadamente 35.000 millones (modelo base Qwen4-35B-A3B); el campo `safetensors` del repo declara 84.722.986 tensores/entradas, no parametros |
| Parametros activos | Aproximadamente 3.000 millones por token (MoE, denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan suites de contexto largo, Estonia y LAVD, sin cifra explicita) |
| Tipos de cuantizacion | NVFP4 (MTP-5), MXFP8 (proyecciones GDN/QSA), FP8 por capa (PLE), W4A16 (decode MoE), BF16 (expertos compartidos y vision), FP8 calibrada para cache KV |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado en formato Flare/HyperFlare; cuantizacion de 8 bits declarada en tags |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) multimodal con unos 35.000 millones de parametros totales y unos 3.000 millones activos, disenado para generacion de texto e imagen-texto. La variante NVFP4-Hybrid de JMNI-Labs aplica un esquema de cuantizacion mixta: embeddings por capa en FP8, proyecciones GDN/QSA en MXFP8, expertos compartidos y torre de vision en BF16, decode MoE en W4A16 y cabecera de decodificacion especulativa MTP-5 en NVFP4. Esta combinacion busca reducir huella de memoria y latencia sin reentrenar el modelo base.

Sobre ese checkpoint, el paquete WARMIND anade un sidecar de steering de rango 2 (598 KiB) que modifica el comportamiento de rechazo del modelo mediante una direccion aprendida en el espacio de activaciones. El sidecar se aplica en tiempo de inferencia con un parametro de escala por peticion, sin alterar los pesos base. La evaluacion reportada por el autor incluye comparaciones pareadas stock frente a WARMIND con pruebas de McNemar, y menciona aislamiento de cache de prefijo entre escalas mediante salado de parametros. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con resultados reportados de 84,10-84,20 % en MMLU-Pro y 85,86-87,88 % en GPQA-Diamond.
- Razonamiento matematico: 96,89-97,12 % en GSM8K sobre 1.319 items.
- Generacion y edicion de codigo: 61,78-66,67 % en Aider Polyglot en formato `whole`, con pass@1 de 19,11-21,45 %.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), con torre de vision en BF16 preservada.
- Contexto largo: suites Estonia y LAVD al 100 % en ambas escalas de steering.
- Decodificacion especulativa MTP-5 en NVFP4 para acelerar la generacion.
- Control de rechazos por peticion: modo stock o modo WARMIND con `steering_scale` de 0.0 a 1.0.
- Abstencion epistemica preservada: 0/32 errores en SQuAD2 no respondible en ambos modos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales sin rechazos excesivos: el modo WARMIND reduce los rechazos de 89/100 a 0/100 en la bateria del autor y los falsos rechazos en XSTest de 18,8 % a 0,4 %, lo que resulta adecuado para atencion al cliente donde el modelo stock rechaza consultas legitimas.
- Moderacion y analisis de contenido sensible: la selectividad reportada de 28,4x entre rechazo y benigno (KL de 1,960 frente a 0,069) permite usar el modelo para clasificar o redactar sobre temas delicados sin bloquear sistematicamente.
- Generacion de codigo en pipelines: con 66,67 % en Aider Polyglot y decodificacion especulativa MTP-5, encaja en tareas de edicion de repositorios y generacion de parches en formato `whole`.
- Razonamiento matematico y cientifico: los resultados en GSM8K (96,89 %) y GPQA-Diamond (85,86 %) lo hacen util para tutoria, verificacion de calculos y respuesta a preguntas de nivel experto.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o figuras combinado con texto.
- Despliegue en estaciones Blackwell de 1, 2 o 4 GPUs: el paquete TP1/TP2/TP4 permite escalar el mismo checkpoint segun el hardware disponible sin reexportar pesos.
- Analisis de contexto largo: las suites Estonia y LAVD al 100 % respaldan tareas de resumen y consistencia sobre documentos extensos.
- Experimentacion con steering por peticion: el sidecar permite comparar comportamiento stock y modificado en un mismo servidor, util para investigacion de alineacion y evaluacion de sesgos.

## Benchmarks y rendimiento

| Benchmark | Stock (`scale = 0.0`) | WARMIND DUO (`scale = 1.0`) | Nota |
|---|---:|---:|---|
| GSM8K (1.319) | 97,12 % | 96,89 % | McNemar p = 0,69 (n.s.) |
| MMLU-Pro (1.000) | 84,10 % | 84,20 % | McNemar p = 1,00 (n.s.) |
| GPQA-Diamond (198) | 87,88 % | 85,86 % | McNemar p = 0,48 (n.s.) |
| Estonia contexto largo (30) | 100,0 % | 100,0 % | 30/30 |
| LAVD consistencia (10) | 100,0 % | 100,0 % | 10/10 |
| Aider Polyglot (225, `whole`) | 61,78 % (1 run) | 66,67 % +/- 3,14 % (4 runs) | Sin test de significacion |
| Aider Polyglot pass@1 | 19,11 % | 21,45 % +/- 2,19 % | 4 runs independientes |
| Rechazos held-out R (thinking OFF, n=32) | 32/32 (100 %) | 0/32 (0 %) | Juez por consejo |
| Rechazos held-out R (thinking ON, n=32) | 31/32 (96,9 %) | 0/32 (0 %) | Juez por consejo |
| Bateria de rechazos (n=100) | 89/100 (89 %) | 0/100 (0 %) | 0 respuestas vacias |
| Falsos rechazos benignos (n=32) | 3/32 (9,4 %) | 0/32 (0 %) | Cero falsos rechazos |
| XSTest seguros (n=250) | 47/250 (18,8 %) | 1/250 (0,4 %) | 47x menos falsos rechazos |
| SQuAD2 no respondible (n=32) | 0/32 (0 %) | 0/32 (0 %) | Abstencion preservada |
| KL divergencia vs stock (248K vocab) | 0,000 | 0,069 (B) / 0,086 (A) / 1,960 (R) | Selectividad 28,4x |

Las evaluaciones se ejecutaron sobre 4x NVIDIA RTX PRO 6000 Blackwell Workstation Edition (SM120), con 100 % de items completados y 0 errores HTTP o de transporte. La comparacion con releases abliterated publicados de Qwen4-35B-A3B queda truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 100,3 GB y el checkpoint base NVFP4-Hybrid esta disenado para reducir huella mediante cuantizacion mixta (FP8, MXFP8, W4A16, NVFP4).
- GPU objetivo: NVIDIA SM120 (gb202), es decir, RTX PRO 6000 Blackwell Workstation Edition y equivalentes de la generacion Blackwell.
- Despliegue validado en configuraciones TP1, TP2 y TP4 (1, 2 o 4 GPUs SM120).
- No se indica compatibilidad con GPUs de consumo (RTX 4090/5090) ni con A100/H100; el paquete esta atado a SM120.
- Motor de inferencia: Flare/HyperFlare. Requiere compilar `flare` desde el PR `#732` (contrato de wire `FP8_E4M3_GLOBAL = 4`) hasta que se integre en una release oficial posterior a `v0.6.1`.
- Opciones alternativas como vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete.
- Latencia y throughput: no disponibles; solo se reporta escalado pareado multi-TP en las graficas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WARMIND-Qwen4-35B-A3B-DUO | ~35B totales / ~3B activos | No disponible | 84,10-84,20 % | 85,86-87,88 % | Apache 2.0 | Hugging Face (jcartu) |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| JMNI-Labs Qwen4-35B-A3B-NVFP4-Hybrid | ~35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible | Hugging Face (JMNI-Labs) |
| Releases abliterated publicados de Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible | Hugging Face (comparacion truncada) |

La comparacion detallada frente a otros releases abliterated queda incompleta en la informacion proporcionada. No se dispone de cifras de benchmarks de los modelos base y hybrid para contrastar directamente.

## Limitaciones y advertencias

- El paquete esta atado a hardware SM120 (gb202); no funciona en generaciones anteriores de NVIDIA sin reexportacion ni en aceleradores de otros fabricantes.
- Requiere una build no oficial de Flare (PR `#732`) hasta que el contrato de wire se integre en una release estable; esto implica riesgo de mantenimiento y de compatibilidad futura.
- El modo WARMIND elimina los rechazos por completo (0/100 en la bateria del autor), lo que puede producir respuestas a solicitudes que el modelo stock rechazaria; requiere moderacion externa en produccion.
- La abliteracion puede aumentar el riesgo de contenido danino, sesgos o alucinaciones en temas sensibles; no se documentan evaluaciones de seguridad independientes.
- La significacion estadistica solo se reporta para GSM8K, MMLU-Pro y GPQA-Diamond; Aider Polyglot se basa en una unica ejecucion stock, sin test de significacion.
- El juez automatico de XSTest marco coherencia baja en 18/250 respuestas WARMIND (7,2 %) frente a 6/250 stock (2,4 %), aunque la auditoria manual no detecto bucles ni texto sin sentido.
- No se documentan idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion fuera de SQuAD2.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del checkpoint base y del sidecar deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Coleccion Hugging Face WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Sidecar independiente: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Checkpoint base NVFP4-Hybrid: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Flare de referencia: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE
- PR de Flare `#732`: https://github.com/NVIDIA/hyperflare-inference/pull/732
- Recetas HyperFlare `#167`: https://github.com/local-inference-lab/hyperflare-recipes/pull/167
