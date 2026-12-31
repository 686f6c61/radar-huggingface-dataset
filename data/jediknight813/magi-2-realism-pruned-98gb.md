# jediknight813/MAGI-2-Realism-Pruned-98GB

## Resumen

MAGI-2-Realism-Pruned-98GB es un derivado cuantizado y podado de MAGI-2 (sand-ai/MAGI-2), un modelo de generacion de video y audio con arquitectura Mixture-of-Experts (MoE). Lo publica el usuario jediknight813 el 31 de diciembre de 2026 y reduce el modelo original en un 40,7 % de parametros, de 482,3B a 285,8B, eliminando cero expertos, para conseguir un peso total de 98,66 GiB repartido en 41 shards (88,1 GiB de MoE y 10,6 GiB densos).

El objetivo es que el modelo quepa sin offload en equipos con 128 GB de memoria unificada o VRAM, como DGX Spark, Framework Desktop o Mac Studio, con una aceleracion de inferencia estimada de ~1,3x. La cuantizacion efectiva es de 1,76 bits por peso (bpw), con los codecs `mul1_l12_codec.py`, `w4a8.py` y `convrot.py` incluidos en el repo.

La relevancia practica es que permite ejecutar localmente un modelo text-to-video con generacion de audio y lip-sync, orientado a fotorrealismo, aunque con degradacion en estilos anime/estilizados y con licencia no comercial. En el momento de la consulta los pesos estan retirados temporalmente mientras se completa la v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con proyecciones routed de `d_ff` adaptativo por capa (512..2048) en formato ConvRot-256; capas no-MoE en W4A8-ConvRot / BF16 / FP32 |
| Parametros totales | 285,8B (tras podar 482,3B, -40,7 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,76 bpw efectivos (~2,5 bits de fidelidad sin podar segun el autor); trellis-quantization, LDLQ, ConvRot, W4A8, INT8; `magi2_mul1_l12_imma_v1` ConvRot-256 |
| Idiomas soportados | no disponible (modelo de video/audio; idiomas de prompts no especificados) |
| Licencia | MAGI Model Community License Agreement v1.0 (solo uso no comercial) |
| Formato de pesos | Shards safetensors en 41 ficheros; 98,66 GiB totales (88,1 GiB MoE + 10,6 GiB densos); el repo incorpora scripts Python (`mul1_l12_codec.py`, `w4a8.py`, `convrot.py`) |
| Tarea (pipeline) | text-to-video (con generacion de audio) |
| Tamano del repositorio | 106,0 GB |
| Estado | Pesos retirados temporalmente hasta completar la v2 |

## Arquitectura y entrenamiento

Se trata de una derivacion cuantizada (relacion `base_model_relation: quantized`) del modelo `sand-ai/MAGI-2`. La arquitectura original es Mixture-of-Experts; en esta version las proyecciones MoE routed usan un `d_ff` adaptativo por capa que oscila entre 512 y 2048 y se almacenan en el formato `magi2_mul1_l12_imma_v1` con cuantizacion ConvRot-256. Las capas no-MoE mantienen mezcla de W4A8-ConvRot, BF16 y FP32. El proceso de reduccion combina poda de un 40,7 % de parametros (de 482,3B a 285,8B) sin eliminar ningun experto, junto con tecnicas de cuantizacion trellis y LDLQ.

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el proceso de refinamiento aplicado en este derivado. El autor indica que los pesos estan retirados temporalmente mientras se ultima la v2, que se centra en mejorar el movimiento rapido, los ojos y las manos. Hay disponibles demos de comparacion base vs. 98GB (5 s, 540p, 12,5 fps) y de lip-sync (10 s, 540p, 25 fps).

## Capacidades

- Generacion de video a partir de texto (text-to-video) en resolucion 540p con 12,5 fps en los ejemplos mostrados y hasta 25 fps en lip-sync.
- Generacion de audio integrada y sincronizacion labial (lip-sync).
- Generacion especializada en fotorrealismo.
- Arquitectura MoE con expertos que se activan segun la entrada (parametros activos no publicados).
- Ejecucion en local sin offload en equipos con 128 GB de memoria unificada.
- Soporte de tool calling, function calling, agentes y modo razonamiento: no disponible (no es un modelo de lenguaje conversacional; pipeline text-to-video).
- Capacidades multilingues: no disponibles.
- Capacidades de vision de entrada (image-to-video, video-to-video, control por imagen): no disponibles.

## Casos de uso

- Prototipado de clips publicitarios: generar piezas de 5 a 10 segundos en 540p con audio sincronizado en una estacion con 128 GB de memoria, evitando costes de GPU en la nube.
- Creacion de contenido para redes sociales en local: el modelo produce video con lip-sync a 25 fps, adecuado para clips de presentacion grabados o avatares.
- Investigacion sobre cuantizacion y poda de modelos MoE: el repo incluye codecs y scripts que permiten reproducir y analizar el proceso (trellis, LDLQ, ConvRot).
- Evaluacion de calidad fotorrealista: comparar el derivado podado frente al MAGI-2 original usando la demo de comparacion incluida como referencia.
- Post-produccion en estudios con flujo cerrado: al ejecutarse sin offload en Mac Studio o DGX Spark, encaja en entornos con datos sensibles que no pueden salir a la nube.
- Generacion de storyboards y previsionados: crear tomas fotorrealistas rapidas para validar guiones antes de una produccion completa.
- Desarrollo de herramientas de inferencia optimizada: el formato ConvRot-256 y los codecs publicados sirven como base para implementar kernels y motores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la estimacion del autor de ~1,3x mas velocidad de inferencia respecto al MAGI-2 sin podar.

## Requisitos de hardware

- VRAM/memoria: 98,66 GiB de pesos (88,1 GiB MoE + 10,6 GiB densos) en 41 shards; requiere entorno de 128 GB para ejecutar sin offload.
- Equipos objetivo declarados: DGX Spark, Framework Desktop, Mac Studio (memoria unificada de 128 GB).
- GPU de datacenter: no hay informacion especifica sobre A100, H100 ni similares; no disponible.
- GPU de consumo: el modelo no cabe en GPUs como RTX 4090 (24 GB) ni en configuraciones consumer habituales; descartado por tamano.
- Opciones de despliegue: no se listan motores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el repo incluye scripts Python propios (`mul1_l12_codec.py`, `w4a8.py`, `convrot.py`) para manejar el formato de pesos.
- Latencia y throughput: no disponibles; unica referencia el ~1,3x de mejora estimada frente al modelo sin podar.
- Estado actual: pesos retirados temporalmente a la espera de la v2, por lo que la ejecucion no es posible hasta su republicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2-Realism-Pruned-98GB | 285,8B (MoE, podado 40,7 %) | no disponible | MAGI Community License v1.0, no comercial | Peso 98,66 GiB, 41 shards; pesos temporalmente retirados |
| sand-ai/MAGI-2 (base) | 482,3B (MoE) | no disponible | MAGI Community License v1.0 | Disponible en Hugging Face; requiere mas memoria que el derivado |
| Otros modelos text-to-video con audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente no comercial segun el MAGI Model Community License Agreement v1.0; el uso comercial requiere licencia escrita separada de Sand AI (opensource@sand.ai).
- Redistribucion condicionada: solo permitida bajo la Seccion IV con `LICENSE`, `NOTICE` y las divulgaciones de modificaciones intactas.
- Sesgos y estilos: el modelo esta especializado en fotorrealismo; los estilos anime y estilizados se degradan.
- Artefactos de movimiento: el movimiento complejo de manos y objetos puede desviarse respecto al modelo sin podar; la v2 esta en desarrollo para corregir movimiento rapido, ojos y manos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la verificacion visual de resultados es recomendable antes de uso en produccion.
- Pesos no disponibles temporalmente: el repositorio ocupa 106 GB pero los pesos se retiraran hasta completar la v2, por lo que no puede ejecutarse en este momento.
- Idioma y prompts: no se especifican idiomas soportados en la informacion disponible.
- Relacion oficial: derivado no oficial de Sand AI; no implica respaldo de Sand AI.
- Resolucion y duracion: los ejemplos publicados son de 540p y 5-10 s; no hay datos sobre resoluciones o duraciones mayores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Demo de comparacion base vs. 98GB: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/resolve/main/assets/showcase_grid_base_vs_98gb.mp4
- Demo de lip-sync: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/resolve/main/assets/lip_sync_demo_98gb.mp4
- Licencia: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/blob/main/LICENSE
- Aviso legal: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/blob/main/NOTICE
- Codec de cuantizacion: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/blob/main/mul1_l12_codec.py
- Script W4A8: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/blob/main/w4a8.py
- Script ConvRot: https://huggingface.co/jediknight813/MAGI-2-Realism-Pruned-98GB/blob/main/convrot.py
- Contacto de licenciamiento comercial: opensource@sand.ai
