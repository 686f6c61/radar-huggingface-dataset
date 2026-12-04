# bindx-dev/stable_diffusion_v1_5-sm8650

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de binarios de contexto QNN precompilados para el DSP Hexagon HTP del SoC Qualcomm Snapdragon 8 Elite (nombre en clave sm8650). Lo publica el usuario bindx-dev bajo el paraguas del proyecto "bindx" y se deriva de Stable Diffusion v1.5, el conocido modelo de difusion texto-a-imagen de Stability AI, convertido y compilado con el toolkit QAIRT 2.52.1.261105 para su ejecucion en el acelerador neuronal del movil.

El objetivo es permitir inferencia de difusion en el propio dispositivo (on-device) sobre hardware Snapdragon, evitando la nube. Al tratarse de un artefacto de despliegue y no de pesos entrenados desde cero, la informacion disponible es muy limitada: el repositorio ocupa 1,1 GB, no tiene pipeline declarado, no registra descargas ni likes y la model card se reduce a una linea descriptiva.

Es relevante para desarrolladores que quieran ejecutar generacion de imagenes local en dispositivos Snapdragon con QAIRT, pero debe tratarse con cautela: no hay documentacion de uso, ni resultados de calidad, ni garantias de que los binarios correspondan exactamente a los pesos oficiales de Stable Diffusion v1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNet + VAE + text encoder CLIP), compilado como binario de contexto QNN Hexagon HTP |
| Parametros totales | no disponible (Stable Diffusion v1.5 tiene ~860 M en la UNet; el pack no detalla desglose) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el text encoder CLIP admite 77 tokens) |
| Tipos de cuantizacion | no disponible (binarios QNN compilados; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | no disponible (prompts en ingles por herencia de SD v1.5; no declarado) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | binarios de contexto QNN (.bin/.serialized) para Hexagon HTP, no safetensors ni GGUF |
| SoC objetivo | Qualcomm Snapdragon 8 Elite (sm8650) |
| Toolkit de compilacion | QAIRT 2.52.1.261105 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion v1.5, un modelo de difusion latente compuesto por una UNet, un VAE y un text encoder CLIP. Este repositorio no incluye entrenamiento propio: es un artefacto de compilacion que empaqueta los grafos del modelo como binarios de contexto para el Hexagon Tensor Processor (HTP) del Snapdragon 8 Elite, generados con QAIRT 2.52.1.261105.

No se documenta en la informacion disponible el proceso de conversion, el nivel de cuantizacion aplicado, la resolucion de imagen soportada, el numero de pasos de muestreo ni los detalles del dataset original de Stable Diffusion v1.5. Tampoco se indica si se emplearon tecnicas de optimizacion como decodificacion especulativa o atencion lineal, algo por otra parte poco habitual en difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen, heredada de Stable Diffusion v1.5.
- Ejecucion on-device sobre el DSP Hexagon HTP del Snapdragon 8 Elite.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-step.
- No se documentan capacidades multilingues; el text encoder CLIP de SD v1.5 esta orientado a ingles.
- No se documentan modos especiales (thinking, vision, audio).
- El alcance real de las capacidades depende de la integracion del binario en una aplicacion compatible con QNN; el repositorio por si solo no es ejecutable de forma directa.

## Casos de uso

- Generacion de imagenes local en moviles Snapdragon 8 Elite: integrando los binarios QNN en una app Android con el runtime de QAIRT, se podria generar imagen a partir de prompt sin enviar datos a la nube.
- Prototipado de pipelines de difusion on-device: util para equipos que evaluen el rendimiento del HTP frente a GPU o CPU en tareas de difusion.
- Aplicaciones con requisitos de privacidad: al ejecutarse en el dispositivo, evita transmitir prompts o imagenes a servidores externos.
- Investigacion de compilacion QNN: sirve como referencia de como empaquetar un modelo de difusion para Hexagon HTP con una version concreta de QAIRT.
- Pruebas de compatibilidad de hardware: permite verificar el comportamiento de SD v1.5 en sm8650 antes de invertir en un pipeline propio.
- Demos offline de generacion de imagenes: escenarios sin conectividad donde se requiera crear contenido visual de forma local.

En todos los casos, la falta de documentacion obliga a validar manualmente el binario y su integracion; no hay garantia de que funcione sin trabajo adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite (sm8650) con DSP Hexagon HTP.
- VRAM/RAM estimada: no disponible; el pack ocupa 1,1 GB en disco y requiere memoria del dispositivo compatible con el runtime QNN.
- GPU recomendadas: no aplica; el artefacto esta compilado para el HTP, no para GPU de escritorio ni para CUDA.
- Compatibilidad con consumer GPU: no; no esta pensado para A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT) sobre Android; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bindx-dev/stable_diffusion_v1_5-sm8650 | Binario QNN para HTP (base SD v1.5) | no disponible | no disponible | creativeml-openrail-m | Hugging Face, 0 descargas |
| Stable Diffusion v1.5 (original) | Difusion latente | ~860 M (UNet) | 77 tokens CLIP | creativeml-openrail-m | Ampliamente disponible |
| Stable Diffusion XL | Difusion latente | ~2,6 B (UNet) | 77 tokens CLIP | creativeml-openrail-m | Ampliamente disponible |
| Modelos de difusion on-device para Snapdragon (genericos) | Binarios QNN/SNPE | variable | variable | variable | Depende del publicador |

La comparativa es aproximada: el artefacto de bindx-dev no es un modelo entrenado nuevo, sino un empaquetado de despliegue, por lo que la comparacion con pesos originales solo es valida a nivel de arquitectura subyacente.

## Limitaciones y advertencias

- No hay documentacion de uso, version de runtime requerida ni instrucciones de integracion.
- El repositorio no declara pipeline, idiomas ni detalles de cuantizacion, lo que dificulta evaluar su calidad.
- Al ser binarios compilados para un SoC concreto, no son portables a otros dispositivos ni a GPU de escritorio.
- No se garantiza que los binarios correspondan fielmente a los pesos oficiales de Stable Diffusion v1.5.
- Riesgo de sesgos y alucinaciones visuales heredado de SD v1.5, no evaluado en este pack.
- Licencia creativeml-openrail-m: permite uso comercial con restricciones (prohibiciones sobre ciertos usos y obligacion de compartir mejoras en algunos casos); conviene revisar los terminos antes de produccion.
- Cero descargas y cero likes: sin evidencia de uso ni validacion por la comunidad.
- Fecha de creacion futura (2026-11-30) en los metadatos, lo que sugiere datos inconsistentes o un artefacto de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/bindx-dev/stable_diffusion_v1_5-sm8650
- Stable Diffusion v1.5 (modelo base): https://huggingface.co/runwayml/stable-diffusion-v1-5
- Qualcomm QAIRT / QNN SDK: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
