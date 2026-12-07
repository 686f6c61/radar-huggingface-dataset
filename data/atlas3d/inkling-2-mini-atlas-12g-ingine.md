# Atlas3D/Inkling-2-Mini-atlas-12g-ingine

## Resumen

Inkling-2-Mini-atlas-12g-ingine es un checkpoint cuantizado del modelo `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts (MoE) con bucle de razonamiento de 26,07 mil millones de parametros, publicado por el usuario Atlas3D. El checkpoint aplica una tecnica propia denominada cuantizacion elastica por niveles de bucle ("loop-tiered Elastic quantization"), que asigna distinta precision a cada bloque del modelo segun su funcion: los bloques de preludio reciben 2,5 bits por peso, el nucleo de razonamiento (repetido tres veces) recibe 3,5 bits y la cola de salida mantiene NVFP4 nativo a 4,5 bits. El resultado ocupa 14,05 GB en disco y esta disenado para GPUs de 16 a 24 GB.

El modelo conserva intactos el codificador de vision y el drafter especulativo DSpark MTP, y se ejecuta mediante el motor propio `Atlas3DSS/atlas-ingine`, que expone una API compatible con OpenAI. Su interes practico reside en que permite servir un MoE de 26B con contexto de hasta 128K en una RTX 4090 consumiendo 17,78 GB de VRAM, con velocidades medidas de 236,7 tok/s en chat y 278,3 tok/s en codigo, y prefill de 7.031 tok/s a 64K.

La relevancia actual del checkpoint es doble: por un lado, demuestra que la cuantizacion selectiva por capas puede preservar la calidad del nucleo de razonamiento de un MoE; por otro, su compatibilidad declarada abarca seis generaciones de GPU NVIDIA (desde Pascal de 2016 hasta Blackwell de 2025), lo que amplia considerablemente el parque de hardware capaz de ejecutarlo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de razonamiento en bucle (3x) y drafter especulativo DSpark MTP; codificador de vision |
| Parametros totales | 19.254.142.464 (segun safetensors del checkpoint); el modelo base declara 26,07B |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K en RTX 4090 (17,78 GB VRAM, sin vision); 64K medido con vision y MTP |
| Tipos de cuantizacion | Cuantizacion elastica por niveles: ATLAS2 (2,5 b/w) en capas L00-05 y L18-19, ATLAS3 (3,5 b/w) en L06-17, NVFP4 (4,5 b/w) en L20-23; KV cache FP8 opcional; dense FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint para atlas-ingine); existe variante GGUF en otro repositorio de la coleccion |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con un nucleo de razonamiento que se aplica tres veces en bucle (capas L06-17), flanqueado por un preludio de paso unico (L00-05 y L18-19) y una cola de salida (L20-23). Incorpora un codificador de vision para tareas image-text-to-text y un drafter especulativo DSpark MTP (`mtp.safetensors`) que acelera la decodificacion. Sobre esta base, Atlas3D aplica una cuantizacion elastica que respeta la estructura de bucles: las capas que se ejecutan una sola vez se comprimen mas agresivamente (2,5 bits por peso) mientras que el nucleo repetido y la cola de salida conservan mayor precision (3,5 y 4,5 bits respectivamente), bajo la hipotesis de que los errores en el nucleo de razonamiento se amplifican con cada iteracion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable del checkpoint es la propia estrategia de asignacion de bits por capas, junto con el soporte de decodificacion especulativa mediante el drafter MTP y la posibilidad de servir en FP8 denso con KV cache en FP8. El motor atlas-ingine incluye ademas un SDK denominado Verified Ledger orientado a trazabilidad de respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 128K tokens en configuraciones sin vision).
- Razonamiento multi-paso gracias al nucleo de bucle repetido tres veces.
- Generacion de codigo, con velocidades medidas superiores en tareas de codigo que en chat (278,3 frente a 236,7 tok/s en RTX 4090).
- Vision image-text-to-text mediante el codificador de vision conservado intacto.
- Decodificacion especulativa con el drafter DSpark MTP para reducir latencia.
- Salida estructurada a nivel de token: `response_format` con `json_object` y `json_schema`.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- SDK Verified Ledger para registro y verificacion de respuestas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local: el checkpoint alcanza 278,3 tok/s en tareas de codigo en una RTX 4090 con 64K de contexto, lo que permite integrarlo en editores o pipelines de CI/CD mediante el endpoint compatible con OpenAI sin depender de servicios externos.
- Analisis de documentos largos con imagenes: al conservar el codificador de vision y soportar 128K de contexto, puede procesar informes, facturas o articulos con figuras en una sola pasada, extrayendo texto y datos estructurados.
- Atencion al cliente automatizada: el soporte de conversaciones multi-turno con contexto largo y salida JSON estructurada permite gestionar dialogos extensos y devolver respuestas parseables por sistemas de ticketing.
- Despliegue en hardware antiguo: la compatibilidad declarada con GPUs desde Pascal (P100) hasta Blackwell permite reutilizar infraestructura de 2016-2018 para servir un MoE de 26B, algo inviable con el modelo en BF16.
- Prototipado de agentes con razonamiento multi-paso: el nucleo de bucle y la decodificacion especulativa reducen la latencia en cadenas de razonamiento largas, adecuadas para tareas de planificacion o uso de herramientas.
- Investigacion sobre cuantizacion: la asignacion diferenciada de bits por capas constituye un caso de estudio replicable para medir el impacto de la precision en el nucleo de razonamiento de modelos MoE con bucles.
- Servicio de inferencia en estaciones de trabajo con una sola GPU de 24 GB: con 16,36 GB de VRAM a 64K de contexto, cabe junto al sistema operativo y otras cargas en una RTX 3090 o 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia:

| Hardware | Contexto | VRAM | Chat (tok/s) | Codigo (tok/s) | Prefill 64K (tok/s) |
|---|---|---|---|---|---|
| RTX 3090 (24 GB) | 64K | 16,37 GB | 132,4 | 161,2 | 2.970 |
| RTX 4090 (24 GB) | 64K | 16,36 GB | 236,7 | 278,3 | 7.031 |
| RTX 4090 (24 GB) | 128K, sin vision | 17,78 GB | no disponible | no disponible | no disponible |
| RTX PRO 6000 Blackwell (96 GB) | 64K | 16,26 GB | 411,0 | 519,9 | 11.728 |

Configuracion de medida: `--dense-fp8 --kv-fp8 --spec`.

## Requisitos de hardware

- VRAM estimada: 16,36 GB en RTX 4090 y 16,37 GB en RTX 3090 con contexto de 64K y vision activa; 17,78 GB para 128K sin vision; 16,26 GB en RTX PRO 6000 Blackwell.
- GPUs objetivo: rango de 16 a 24 GB, con soporte declarado para seis generaciones NVIDIA: Pascal (P100, 2016), Volta (V100, 2017), Turing (T4, RTX 6000, 2018), Ampere (RTX 30, A100), Ada (RTX 40) y Hopper/Blackwell (H100, RTX 50, PRO 6000).
- Cabe en GPUs de consumo: si, en RTX 3090 y RTX 4090 de 24 GB; en GPUs de 16 GB el margen es muy ajustado con vision y contexto largo.
- Opciones de despliegue: motor `atlas-ingine` (rama `main`), compilado con CMake y CUDA; preset `legacy-fp16` para GPUs anteriores a Ampere con CUDA 12.9. Existe una variante GGUF de la coleccion para llama.cpp.
- Latencia y throughput: 132,4 tok/s de chat en RTX 3090 y 411,0 tok/s en RTX PRO 6000; prefill de 2.970, 7.031 y 11.728 tok/s a 64K segun GPU.
- Ahorro de VRAM: las opciones `--no-vision` y `--no-mtp` reducen aproximadamente 0,64 GB cada una; `--text-only` reduce 1,27 GB.

## Comparativa con modelos similares

Comparacion dentro de la propia coleccion Atlas 3D para Inkling-2-Mini, ya que no se dispone de datos de modelos externos equivalentes en la informacion proporcionada:

| Checkpoint | Tamano descarga | Motor | Contexto medido | Rendimiento medido |
|---|---|---|---|---|
| atlas-exl3-9g-ingine | 11,38 GB | atlas-ingine (rama feat/kvq4-elastic-9g) | 262K en 11,64 GiB; 1M residente en 18,62 GiB (RTX 3090) | 112 tok/s sin especulacion en 3090; 29,23 tok/s a 1M |
| atlas-10g-ingine | 12,01 GB | atlas-ingine (main) | 64K en 14,33 GB (RTX 3090) | 145,6/196,1 tok/s; 5,90 GB con --atlas-6g |
| atlas-12g-ingine (este) | 14,05 GB | atlas-ingine (main) | 64K en 16,36 GB; 128K en 17,78 GB (RTX 4090) | 236,7/278,3 tok/s en 4090; 411/520 en PRO 6000 |
| Atlas-Elastic-GGUF | 7,90-12,60 GiB | llama.cpp / Atlas Engine v7 | 64K en 12 GB con variante 8G | no disponible |

Frente a modelos de otras familias del mismo tamano, no hay datos de benchmarks en la informacion disponible que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan verificar la degradacion introducida por la cuantizacion a 2,5-4,5 bits por peso.
- El checkpoint depende de un motor propietario (`atlas-ingine`) y de una rama concreta (`main`); cambios en el repositorio pueden romper la compatibilidad.
- La compilacion requiere CUDA y arquitecturas especificas (`86;89;120a`); para GPUs antiguas hay que usar el preset `legacy-fp16`.
- El contexto de 128K solo se ha medido sin vision; con el codificador de vision activo el limite medido es de 64K.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Riesgo de alucinacion inherente a los modelos generativos; el SDK Verified Ledger puede ayudar a trazabilidad pero no elimina el problema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus terminos deben verificarse por separado.
- El modelo tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La diferencia entre los 19,25B de parametros del checkpoint y los 26,07B declarados para el base no se explica en la model card.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Variante atlas-exl3-9g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Variante atlas-10g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Variante GGUF: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Repositorio del motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
