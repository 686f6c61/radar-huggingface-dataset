# davetha/GLM-5.4-Radiance-IQ3R-V4

## Resumen

GLM-5.4-Radiance-IQ3R-V4 es una cuantizacion en formato Radiance del modelo GLM-5.4 de zai-org, publicada por el usuario davetha. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 754.000 millones de parametros totales, que combina atencion multi-cabeza latente (MLA) en bucle y atencion dispersa dinamica (DSA), disenado para tareas de generacion de texto y razonamiento a gran escala.

La cuantizacion reduce el modelo a unos 277 GiB mediante expertos enrutados IQ3R-V4 a 3 bits (RTN, sin calibracion) y un trunk IQ8R, con el objetivo de permitir la inferencia en GPUs de consumo y CDNA2 mediante offload de expertos a memoria RAM del host. El repositorio fue creado antes de completar la subida de los pesos, por lo que el modelo aun no esta descargable en el momento de redactar esta ficha.

Su relevancia radica en que acerca un modelo de 754.000 millones de parametros a entornos con GPUs de 32 GB (dos Radeon R9700) a traves de offload y decodificacion especulativa (DFlash2), algo inedito para un MoE de esta escala. Ademas, su verificacion numerica frente a la implementacion de llama.cpp y su soporte para cache KV cuantizada (i6r/i4r) lo convierten en una referencia tecnica para despliegues de gran modelo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA en bucle (glm_loop) y atencion dispersa dinamica (DSA) |
| Parametros totales | 754.000 millones (754B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de segundo paso de 128 tokens en el bucle; top-k del indexador de 2048 tokens) |
| Tipos de cuantizacion | Expertos enrutados IQ3R-V4 (3 bits, RTN, sin calibracion); trunk IQ8R; cache KV i6r o i4r |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | Radiance (contenedor propio del ecosistema Radiance) |

## Arquitectura y entrenamiento

GLM-5.4 utiliza una arquitectura MoE con 754.000 millones de parametros, basada en atencion multi-cabeza latente (MLA) con bucle (`glm_loop`) y atencion dispersa dinamica (DSA). La innovacion estructural principal es el bucle de atencion: el modelo ejecuta dos pasadas de atencion, la segunda con una ventana reducida de 128 tokens, y emplea un indexador con top-k de 2048 tokens para la seleccion dispersa. Esta arquitectura no esta soportada aun en ninguna release oficial de Radiance; el autor mantiene un PR pendiente upstream y un mirror en GitHub con la rama `glm54` que incorpora dicho soporte.

En cuanto al entrenamiento del modelo base, no se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada. La cuantizacion IQ3R-V4 aplica cuantizacion RTN (round-to-nearest) sin calibracion sobre los expertos enrutados y deja el trunk en IQ8R. La verificacion numerica frente a llama.cpp (PR #35707) dio una concordancia top-1 en cada paso y una divergencia KL entre 4e-5 y 1e-4, incluyendo las dos pasadas del bucle, la ventana de 128 tokens del segundo paso y el top-k de 2048 del indexador.

## Capacidades

- Generacion de texto y razonamiento sobre contextos largos, con pruebas de aguja que pasan a 907 y 5397 tokens.
- Codigo y matematicas: capacidad esperada del modelo base GLM-5.4, aunque no verificada en esta cuantizacion.
- Tool calling y function calling: no disponible (no se detalla en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se detalla).
- Multilingue: no disponible (los idiomas no estan especificados).
- Decodificacion especulativa sin perdida con el drafter DFlash2 (Inferact/GLM-5.4-DFlash2), verificada en modo greedy.
- Ejecucion con offload de expertos a RAM fijada del host, con 2x R9700 en TP2.
- Cache KV cuantizada en i6r (recomendado) o i4r para contexto largo.

## Casos de uso

- Inferencia de gran modelo en hardware de consumo: el modelo, cuantizado a unos 277 GiB, puede servirse en dos Radeon R9700 (32 GB cada una) con la mayoria de expertos en RAM del host, lo que permite acceso local a un MoE de 754B sin GPUs de centro de datos.
- Decodificacion especulativa de bajo coste: el drafter DFlash2 acelera la generacion de aproximadamente 4,5 a 6 tok/s sin perdida en modo greedy, util para aplicaciones interactivas con latencias aceptables.
- Contextos largos con memoria reducida: usando cache KV i4r o i6r, se puede mantener conversaciones o dar servicio de analisis documental sobre ventanas extensas sin agotar la VRAM.
- Investigacion sobre arquitecturas en bucle: sirve para estudiar el comportamiento de la atencion con bucle (glm_loop) y la atencion dispersa, comparando con implementaciones de llama.cpp.
- Validacion de cuantizaciones: el repositorio documenta la concordancia numerica con la implementacion de referencia, por lo que puede usarse como banco de pruebas para evaluar tecnicas de cuantizacion IQ3R.
- Entornos ROCm/RDNA4: es una de las pocas opciones publicadas para evaluar un MoE de gran escala sobre GPUs AMD Radeon, con soporte de expert offload y ROCm.
- Prototipado de servidores con TP2 y offload: documentacion de referencia para configuraciones de serving con twin-GPU y streaming de expertos desde RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una medicion preliminar de velocidad en 2x R9700 (PCIe Gen4, expertos desde RAM): aproximadamente 4,5 tok/s sin especulacion y unos 6 tok/s con DFlash2.

## Requisitos de hardware

- VRAM estimada: el modelo completo cuantizado ocupa unos 277 GiB; con offload de expertos, la huella en GPU depende de cuantos expertos se mantengan en VRAM y del tamaño de la cache KV (i6r o i4r), pero no se especifica un valor concreto.
- GPUs recomendadas: 2x Radeon R9700 (32 GB, RDNA4) con ROCm en configuracion TP2, con expertos en RAM fijada del host.
- ¿Cabe en GPU de consumo? Si, en dos R9700 (no en una sola), gracias al offload de expertos.
- Opciones de despliegue: Radiance con soporte de GLM-5.4 (ono oficial en Codeberg, PR #1841 y #1842, o mirror en GitHub rama `glm54`); llama.cpp como referencia numerica (PR #35707); DFlash2 como drafter especulativo. No se reporta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: contradatos preliminares de aproximadamente 4,5 tok/s sin especulacion y 6 tok/s con DFlash2 en 2x R9700.

## Comparativa con modelos similares

No se dispone de informacion suficiente para una comparativa detallada. El unico modelo comparable identificado es su base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-Radiance-IQ3R-V4 | 754B (MoE) | no disponible | other | Pesos pendientes de subida |
| GLM-5.4 (zai-org) | 754B (MoE) | no disponible | no disponible | Disponible en Hugging Face |

No se han identificado otras cuantizaciones comparables de GLM-5.4 en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan subidos: el repositorio fue creado antes de completar la subida, por lo que no es utilizable todavia.
- El soporte de la arquitectura `glm_loop` no existe en ninguna release oficial de Radiance; requiere aplicar PRs pendientes (upstream en revision) o un mirror no oficial.
- La licencia es "other", con terminos no especificados en la model card; antes de uso comercial hay que revisar la licencia del modelo base zai-org/GLM-5.4.
- La cuantizacion IQ3R-V4 es RTN sin calibracion, lo que puede degradar la calidad frente a cuantizaciones calibradas; no se han publicado benchmarks que cuantifiquen esa perdida.
- La velocidad reportada (4,5 a 6 tok/s) es preliminar y depende del streaming de expertos desde RAM por PCIe Gen4; no representa un despliegue de produccion.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion proporcionada; aplican las limitaciones habituales del modelo base.
- Idiomas y longitud de contexto no estan documentados en el repositorio.
- Los resultados de verificacion numerica son del autor, sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/GLM-5.4-Radiance-IQ3R-V4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Radiance oficial (Codeberg): https://codeberg.org/StillDeadcode/radiance
- PR de soporte GLM-5.4: https://codeberg.org/StillDeadcode/radiance/pulls/1841
- PR de correccion de estadisticas de enrutamiento: https://codeberg.org/StillDeadcode/radiance/pulls/1842
- Mirror del autor (GitHub, rama glm54): https://github.com/davetha/radiance/tree/glm54
- Drafter DFlash2: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Comunidad Launch80 (Discord): https://discord.gg/launch80
