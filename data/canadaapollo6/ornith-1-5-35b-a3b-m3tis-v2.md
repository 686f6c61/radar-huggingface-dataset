# CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-v2

## Resumen

Ornith-1.5-35B-A3B-M3TiS-v2 es un paquete de despliegue preparado por CanadaApollo6 para el motor de inferencia M3TiS, construido sobre el checkpoint Ornith-1.5-35B-A3B de ornith-ai. Se trata de un modelo de arquitectura MoE (mezcla de expertos) que activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones por token, lo que lo situa en la categoria de modelos eficientes en computo pero con una huella de memoria considerable. El paquete incorpora el codificador de vision y un pack de expertos EXL3 listo para cargar, orientado a ejecutarse en una unica GPU RTX 3090 de 24 GiB de VRAM.

La relevancia de esta ficha radica en que el bundle esta disenado especificamente para hardware de consumo (RTX 3090) mediante cuantizacion EXL3 de 3 bits (3.00 bpw), lo que permite ejecutar un modelo de 35B parametros en 24 GiB de VRAM. El paquete combina los pesos en safetensors de atencion, expertos compartidos, router, embeddings, cabecera de salida y vision, junto con un pack de expertos enrutados de 11,25 GiB en formato propietario M3TISPK1.

Cabe senalar que el dato de parametros totales reportado en safetensors (1.274.045.440) no coincide con los 35.000 millones que indica el nombre del modelo y la model card; esta discrepancia probablemente se debe a que los expertos enrutados residen en el pack `.m3tis` separado y no se contabilizan en el shard safetensors principal. La licencia es MIT para el checkpoint Ornith y la cuantizacion, con aviso Apache 2.0 de los pesos fundacionales Qwen subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen (qwen3_5_moe), con codificador de vision |
| Parametros totales | 35.000 millones (segun nombre y model card); el shard safetensors reporta 1.274.045.440 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3.00 bpw (pack de expertos enrutados de 3 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT (checkpoint Ornith y cuantizacion); Apache 2.0 para los pesos Qwen subyacentes |
| Formato de pesos | safetensors (shard principal) + pack propietario `.m3tis` (M3TISPK1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card, el checkpoint deriva de la familia Qwen (tag `qwen3_5_moe`), e incorpora un codificador de vision que habilita la modalidad image-text-to-text. El paquete M3TiS omite la red MTP (multi-token prediction) del modelo original y conserva el marcador de codebook en los shards.

El proceso de cuantizacion fue realizado por JRamirez-UAB, que convirtio el modelo a EXL3 a 3.00 bpw. El bundle M3TiS separa los expertos enrutados en un pack de 11,25 GiB (formato `M3TISPK1`) y mantiene en el shard safetensors la atencion, los expertos compartidos, el router, los embeddings, la cabecera de salida, los pesos de vision y las escalas FP16 de los expertos enrutados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) gracias al codificador de vision incluido.
- Razonamiento y procesamiento de lenguaje natural en modo chat, con plantilla de conversacion (`chat_template.jinja`).
- Procesamiento de imagenes mediante el preprocesador de vision (`preprocessor_config.json`).
- Capacidad de mezcla de expertos con activacion dispersa (3B activos de 35B) para eficiencia computacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar dialogos que combinan texto e imagenes gracias al codificador de vision incluido, ejecutandose integramente en una RTX 3090 sin depender de servicios en la nube.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo de escritorio.
- Prototipado de aplicaciones de IA en hardware de consumo: el bundle permite a desarrolladores con una unica RTX 3090 experimentar con un modelo MoE de 35B sin necesidad de GPUs de centro de datos.
- Investigacion en cuantizacion extrema: sirve como referencia para estudiar el impacto de EXL3 a 3.00 bpw en la calidad de un modelo MoE de gran tamano.
- Despliegue de API local: mediante el servidor `metis run`, que escucha en `http://127.0.0.1:8080`, se puede exponer el modelo como API local para integraciones en aplicaciones de escritorio.
- Evaluacion de motores de inferencia alternativos: util para comparar el rendimiento del motor M3TiS frente a otras soluciones (llama.cpp, vLLM) en el mismo hardware.
- Generacion de codigo y matematicas: aunque no se documentan capacidades especificas, un modelo de 35B con 3B activos puede abordar tareas de generacion de codigo en entornos locales, sujeto a validacion empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: RTX 3090 con 24 GiB de VRAM como referencia; el pack de expertos ocupa 11,25 GiB y el shard safetensors completa el resto del bundle de 14,4 GB.
- RAM del sistema: la estacion de referencia dispone de 64 GiB; el catalogo reserva hasta 1 GiB de RAM de host para la cache de expertos, mas espacio adicional para el cargador y el sistema operativo.
- Almacenamiento: 14 GiB en NVMe para el bundle, mas espacio para cualquier drafter, adaptador o cache local.
- GPU recomendadas: RTX 3090 (24 GiB) como objetivo principal; no se documenta soporte para otras GPU.
- Cabe en GPU de consumo: si, en RTX 3090; no se confirma compatibilidad con GPUs de menor VRAM.
- Sistema operativo: Linux.
- Opciones de despliegue: motor M3TiS (`metis pull` / `metis run`), con API local en `http://127.0.0.1:8080`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-M3TiS-v2 | 35B (MoE) | ~3B | No disponible | MIT / Apache 2.0 | Hugging Face (bundle M3TiS) |
| Ornith-1.5-35B-A3B (base) | 35B (MoE) | ~3B | No disponible | MIT | Hugging Face |
| Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB | 35B (MoE) | ~3B | No disponible | MIT | Hugging Face |
| Ornith-1.5-35B-A3B-DFlash | 35B (MoE) | ~3B | No disponible | No disponible | Hugging Face (drafter) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El dato de parametros totales en safetensors (1.274.045.440) no coincide con los 35B declarados; los expertos enrutados residen en el pack `.m3tis` separado, lo que puede complicar la contabilidad de parametros y la portabilidad.
- El formato de pack de expertos `M3TISPK1` es propietario del motor M3TiS, lo que limita la interoperabilidad con otras herramientas de inferencia.
- Dependencia de hardware especifico: Linux y NVIDIA RTX 3090 (24 GiB); no se documenta soporte para otras GPU ni sistemas operativos.
- La red MTP (multi-token prediction) del modelo original se omite en este paquete, lo que puede afectar al rendimiento en decodificacion especulativa.
- La cuantizacion EXL3 a 3.00 bpw es agresiva y puede degradar la calidad respecto al checkpoint original en tareas complejas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia MIT del checkpoint Ornith y la cuantizacion convive con el aviso Apache 2.0 de los pesos Qwen subyacentes; es necesario revisar ambas para uso comercial.
- El modelo tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion comunitaria.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-v2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Checkpoint cuantizado EXL3: https://huggingface.co/JRamirez-UAB/Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB
- Drafter DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
