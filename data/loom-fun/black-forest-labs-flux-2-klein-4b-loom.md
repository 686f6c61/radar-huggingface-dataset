# loom-fun/black-forest-labs-FLUX.2-klein-4B-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint BF16 sin modificar `black-forest-labs/FLUX.2-klein-4B`. FLUX.2-klein-4B es un modelo de difusion texto-a-imagen de Black Forest Labs que combina un codificador de texto Qwen3, un transformer de difusion destilado de cuatro pasos y un decodificador VAE. El paquete lo publica el proyecto loom-fun y permite servirlo como endpoint estilo OpenAI `/v1/images/generations` mediante `loom-serve`.

La relevancia de esta publicacion es de infraestructura, no de modelado: ofrece una via de inferencia optimizada para GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Segun la model card, el paquete alcanza 6,98 s por imagen a 1024x1024 con 4 pasos y sin classifier-free guidance, frente a 34,16 s de diffusers bf16 en el mismo equipo, lo que supone una aceleracion de 4,9x.

El checkpoint subyacente tiene 4B parametros, licencia Apache 2.0 y una ventana de contexto definida por el codificador Qwen3; el paquete hereda esa licencia. Esta ficha describe principalmente el artefacto de despliegue y las caracteristicas conocidas del modelo base a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (texto-a-imagen) con codificador de texto Qwen3 y decodificador VAE; destilado a 4 pasos |
| Parametros totales | 4B (denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el paquete Loom; INT8-ConvRot disponible como checkpoint alternativo de terceros (wraps/FLUX.2-klein-4B-INT8-ConvRot-ComfyUI) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos y benchmarks) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`); pesos BF16 del repositorio del publicador original |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B es un pipeline de difusion texto-a-imagen compuesto por tres modulos: un codificador de texto Qwen3 que transforma el prompt en embeddings, un transformer de difusion destilado que genera en cuatro pasos (sin classifier-free guidance) y un VAE que decodifica el latente en imagen. El sufijo "klein" y el tamano de 4B lo situan en la gama compacta de la familia FLUX.2 de Black Forest Labs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del paquete no los detalla. La innovacion destacable de esta publicacion es el propio runtime Loom: un formato de paquete con programas compilados que `loom-serve` ejecuta sobre ROCm, con materializacion de pesos por copia (`--materialize=copy`) desde el repositorio del publicador en una revision fijada, y soporte de presets de resolucion (por ejemplo, 1024x1024 y 768x1344).

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, con resoluciones de 1024x1024 y 768x1344 entre las soportadas.
- Generacion determinista por semilla: la misma semilla produce la misma imagen, segun la model card.
- Inferencia en cuatro pasos de difusion sin classifier-free guidance, lo que reduce el coste computacional por imagen.
- Servicio mediante API compatible con OpenAI en `/v1/images/generations`, con respuesta en `b64_json` o formato equivalente.
- Endpoints auxiliares de estado y catalogo: `GET /v1/status` informa del progreso de preparacion y `GET /v1/models` lista el modelo cuando esta listo.
- Renderizacion de texto en imagen (el conjunto de evaluacion incluye un cartel con la leyenda "OPEN LATE") e infografias (caso de prueba del ciclo del agua).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; el modelo es exclusivamente generativo de imagen.

## Casos de uso

- Generacion de imagenes bajo demanda en estaciones de trabajo AMD: desplegar `loom-serve` en un equipo con Ryzen AI Max+ 395 y exponer el endpoint local para herramientas de diseno o prototipado, aprovechando los 6,98 s por imagen a 1024x1024.
- Prototipado rapido de conceptos visuales: iterar prompts con semilla fija para comparar variaciones controladas, ya que la misma semilla reproduce la misma imagen y permite aislar el efecto del prompt.
- Ilustracion de articulos y documentacion tecnica: generar infografias y diagramas conceptuales (el benchmark incluye una infografia del ciclo del agua) para blogs o manuales.
- Creacion de assets para videojuegos o interfaces: producir imagenes de referencia de personajes y entornos (robot 3D, retrato de estudio, ciudad costera nocturna) en geometrias 1024x1024 y 768x1344.
- Integracion en pipelines automatizados de contenido: al exponer una API estilo OpenAI, un orquestador puede enviar peticiones HTTP y recoger PNG en base64 sin adaptadores propietarios.
- Evaluacion comparativa de backends de inferencia en AMD: usar el paquete como referencia de rendimiento frente a diffusers, stable-diffusion.cpp o thenoise en la misma maquina, con las metricas PSNR y LPIPS ya publicadas.
- Demostraciones y talleres sobre ROCm: servir el modelo en un portatil con grafica integrada Radeon 8060S y carce de 32 GB de GPU, sin necesidad de GPU discreta de datacenter.

## Benchmarks y rendimiento

Rendimiento a 1024x1024, 4 pasos, sin classifier-free guidance, en HP ZBook Ultra G1a con Ryzen AI Max+ PRO 395 (Radeon 8060S, gfx1151), 128 GB con 32 GB reservados a GPU, Windows 11:

| Backend | Pesos | s/imagen | Aceleracion Loom | CLIPScore | PickScore |
|---|---|---|---|---|---|
| Loom (este paquete) | bf16 | 6,98 | — | 27,83 | 23,303 |
| thenoise (PyTorch ROCm, torch.compile) | bf16 | 7,51 | 1,08x | 28,94 | 23,324 |
| thenoise (PyTorch ROCm, torch.compile) | INT8-ConvRot | 7,64 | 1,09x | 29,10 | 23,326 |
| thenoise via Lemonade (eager) | bf16 | 9,02 | 1,29x | 28,82 | 23,330 |
| thenoise (eager) | INT8-ConvRot | 9,03 | 1,29x | 28,89 | 23,328 |
| stable-diffusion.cpp ROCm via Lemonade | bf16 | 28,86 | 4,1x | 28,83 | 23,206 |
| diffusers bf16 (PyTorch ROCm) | bf16 | 34,16 | 4,9x | 28,32 | 23,302 |
| stable-diffusion.cpp Vulkan via Lemonade | bf16 | 42,38 | 6,1x | 29,63 | 23,039 |

Fidelidad numerica frente a la referencia PyTorch con los mismos prompts y ruido inicial:

| Backend | PSNR vs diffusers fp32 | LPIPS vs diffusers fp32 | LPIPS vs diffusers bf16 |
|---|---|---|---|
| Loom (este paquete) | 25,69 | 0,068 | 0,050 |
| diffusers bf16 | 25,79 | 0,065 | referencia |

Metodologia: 8 prompts fijos y semillas 0, 42 y 1234 (24 casos), tres sesiones de tres rondas; Loom fue el mas rapido en las nueve rondas cronometradas. Las diferencias de PickScore frente a diffusers bf16 no son estadisticamente medibles segun los intervalos de confianza publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; las pruebas se ejecutaron con una reserva de 32 GB de GPU en una APU con 128 GB de memoria unificada.
- GPU probada: AMD Ryzen AI Max+ PRO 395 con Radeon 8060S (gfx1151), en un HP ZBook Ultra G1a con Windows 11 y driver AMD 32.0.31036.15.
- Otras GPUs AMD compatibles con hrx-loom 0.2.0 pueden descargar y servir el paquete, pero no han sido probadas segun la model card.
- No se documenta soporte para GPUs NVIDIA ni Apple Silicon en esta publicacion.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para materializar el paquete y `loom-serve --device=amdgpu --listen=127.0.0.1:8080 --model=flux2-klein/model.json`.
- Latencia: 6,98 s por imagen a 1024x1024 con 4 pasos en el hardware de referencia; no se publica throughput agregado ni latencia a otras resoluciones.
- El listener HTTP arranca antes de terminar la preparacion del modelo; conviene sondear `GET /v1/status` antes de enviar peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el mismo equipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B via Loom (este paquete) | 4B | no disponible | 6,98 s/imagen; PickScore 23,303 | Apache 2.0 | Hugging Face (loom-fun) |
| FLUX.2-klein-4B via diffusers bf16 | 4B | no disponible | 34,16 s/imagen; PickScore 23,302 | Apache 2.0 | Hugging Face (black-forest-labs) |
| FLUX.2-klein-4B via stable-diffusion.cpp (ROCm) | 4B | no disponible | 28,86 s/imagen; PickScore 23,206 | Apache 2.0 | GitHub (leejet) |
| FLUX.2-klein-4B via thenoise (torch.compile) | 4B | no disponible | 7,51 s/imagen; PickScore 23,324 | Apache 2.0 | GitHub (lemonade-sdk) |

No se dispone de datos para comparar con otros modelos de difusion de tamano similar (por ejemplo, variantes de SDXL o FLUX.1) en el mismo hardware; no disponible.

## Limitaciones y advertencias

- El paquete no incluye pesos propios: transformer, codificador de texto, VAE, tokenizer y licencia se descargan del repositorio del publicador original en una revision fijada, por lo que la reproducibilidad depende de esa revision.
- Solo se ha probado en una APU AMD concreta (gfx1151); en otras GPUs AMD el funcionamiento es esperado pero no verificado.
- El rendimiento publicado corresponde a Windows 11 con un driver AMD especifico y versiones fijadas de hrx-loom, Lemonade, thenoise, diffusers y PyTorch; variaciones de version pueden alterar los tiempos.
- No hay informacion sobre sesgos del modelo base, tasas de alucinacion visual ni limitaciones idiomaticas; la evaluacion usa prompts en ingles.
- Riesgo de generacion de contenido no deseado o inexacto inherente a los modelos de difusion; no se documentan filtros de seguridad en el paquete.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del checkpoint original en su repositorio, ya que el paquete la hereda.
- El repositorio tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La busqueda web no aporto informacion adicional sobre el modelo: los resultados corresponden a servicios y marcas homonimas (Loom de grabacion de pantalla y la marca de ropa Loom), no al proyecto de IA.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/black-forest-labs-FLUX.2-klein-4B-loom
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Propuesta de tarjeta en la libreria Loom: https://github.com/ROCm/hrx-loom-library/pull/126
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Checkpoint INT8-ConvRot de terceros: https://huggingface.co/wraps/FLUX.2-klein-4B-INT8-ConvRot-ComfyUI
- thenoise (Lemonade SDK): https://github.com/lemonade-sdk/thenoise
- Lemonade: https://github.com/lemonade-sdk/lemonade
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- diffusers: https://github.com/huggingface/diffusers
