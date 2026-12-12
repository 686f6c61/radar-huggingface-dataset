# mikoskinen/DeepSeek-V4.1-Flash-1017-exl3-2.25bpw-rad

## Resumen

DeepSeek-V4.1-Flash-1017-exl3-2.25bpw-rad es una cuantizacion en formato Radiance (`.rad`) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario mikoskinen. No se trata de un modelo original, sino de un contenedor optimizado para servir el modelo base en cuatro tarjetas AMD Radeon AI PRO R9700 mediante el motor Radiance con el plugin radiance-exl3. El paquete incluye la torre de vision del release original, de modo que el servidor puede responder tanto a texto como a imagenes.

La cuantizacion es agresiva: los expertos enrutados (MoE) se toman en EXL3 a 2.25 bits de media procedentes de la rama `2.25bpw` de turboderp, con 2 bits en las capas 6 a 34 y 2.5 bits en las capas 0 a 5 y 35 a 39. El resto de pesos de texto se convierten desde el release original con recetas q6_K, q5_K, q8_0 e iq4_nl, y el drafter DSpark conserva sus expertos MXFP4. El contenedor ocupa 254,5 GiB (273.238.496.160 bytes) y se distribuye en seis partes por el limite de 50 GB por fichero de Hugging Face.

Es relevante porque demuestra una via practica para ejecutar un modelo de gran tamano (presumiblemente en el rango de cientos de miles de millones de parametros, dado el tamano del contenedor) en hardware AMD consumer/prosumer con ROCm y RDNA4, un ecosistema tradicionalmente menos cubierto que el de NVIDIA. La licencia es MIT, lo que facilita su uso comercial, aunque los terminos del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y drafter DSpark (decodificacion especulativa); pesos en formato Radiance EXL3 |
| Parametros totales | no disponible (el contenedor de 254,5 GiB a 2.25 bpw sugiere un modelo de gran escala, pero no se publica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2.25 bpw (2 bits en capas 6-34, 2.5 bits en capas 0-5 y 35-39) para expertos enrutados; q6_K, q5_K, q8_0 para atencion y expertos compartidos; iq4_nl para tabla Engram; MXFP4 para expertos del drafter DSpark; bf16 para torre de vision y aligner; f32 para biases de router de imagen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Radiance (`.rad`), contenedor dividido en seis partes; sidecar `dspark-dlw-q8_0.rad` y fichero `dspark-conf.f32` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer con mezcla de expertos (MoE), segun se deduce de la presencia de "routed experts" y "shared experts" en la receta de conversion. La ficha no detalla el numero de capas total, pero la receta menciona 40 capas principales (capas 0 a 39) y una tabla Engram adicional, lo que indica una arquitectura con componentes auxiliares de memoria o recuperacion. Incorpora una torre de vision y un aligner en bf16, lo que confirma capacidad multimodal de entrada de imagen.

El proceso de cuantizacion combina tres fuentes: los expertos enrutados provienen de la rama EXL3 de turboderp (commit 9183eaae), el resto de pesos de texto se convierten desde el release oficial usando una imatrix de Unsloth y recetas q6_K/q5_K/q8_0/iq4_nl, y la torre de vision se anade en una segunda pasada que conserva los 32.701 pesos existentes y anade 304 pesos de la torre. El drafter DSpark se mantiene con sus expertos MXFP4 originales y se complementa con un sidecar de 43 tensores densos en q8_0 y un fichero de confianza en f32. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general y la cuantizacion preserva la funcionalidad de texto.
- Procesamiento de imagenes: incluye la torre de vision y el aligner del release, con marcador de imagen en la plantilla de chat, por lo que acepta entradas visuales ademas de texto.
- Decodificacion especulativa: integra el drafter DSpark con cabeza de confianza, lo que permite acelerar la generacion mediante verificacion especulativa.
- Tabla Engram: incorpora tablas de recuperacion derivadas del tokenizer, orientadas a mejorar el acceso a conocimiento memorizado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en hardware AMD: el contenedor esta disenado para cuatro Radeon AI PRO R9700 con ROCm y el motor Radiance, de modo que un equipo con GPUs AMD puede servir texto e imagen sin depender de CUDA.
- Despliegue de un modelo de gran escala en infraestructura propia: al ocupar 254,5 GiB y caber en cuatro GPUs de 32 GB (128 GB en total) gracias a la cuantizacion a 2.25 bpw, permite ejecutar un modelo que en bf16 requeriria mucha mas memoria.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 2-2.5 bits en expertos MoE, con scripts de construccion publicados en el repositorio r9700-exact-serving.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, formularios o diagramas en un pipeline de ingestion documental.
- Aceleracion de generacion con drafter: el componente DSpark y su cabeza de confianza permiten implementar decodificacion especulativa para reducir latencia en cargas interactivas.
- Entornos con requisitos de licencia permisiva: la licencia MIT del contenedor facilita su integracion en productos comerciales, sujeto a la licencia del modelo base.
- Reproducibilidad de pipelines de conversion: los comandos Docker publicados permiten reconstruir el contenedor bit a bit (sha256 verificado) para auditoria o variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia el repositorio r9700-exact-serving, que contiene "the DeepSeek results", pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 254,5 GiB, por lo que se necesita un total de al menos 256 GB de memoria de GPU o una combinacion de VRAM y RAM. La model card indica que la torre de vision se coloca en RAM (`--vision-tower-placement ram`).
- GPU objetivo: cuatro AMD Radeon AI PRO R9700 (RDNA4, 32 GB cada una, 128 GB en total), segun la model card.
- Cabe en GPU consumer: si, en el sentido de que las R9700 son tarjetas de gama prosumer, pero requiere cuatro unidades y reparto de pesos entre ellas.
- Opciones de despliegue: motor Radiance con el plugin radiance-exl3, imagen `ghcr.io/mikoskinen/r9700-exact-serving:deepseek-5f60dee1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: aproximadamente 322 GB libres para descargar y unir las seis partes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-exl3-2.25bpw-rad | no disponible | no disponible | EXL3 2.25 bpw + q6_K/q5_K/q8_0/iq4_nl | MIT | 4x AMD R9700 (ROCm) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | bf16 original | no disponible en la informacion | no disponible |
| turboderp/DeepSeek-V4.1-Flash-1017-exl3 (rama 2.25bpw) | no disponible | no disponible | EXL3 2.25 bpw | no disponible en la informacion | no disponible |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | GGUF (varias) | no disponible en la informacion | CPU/GPU con llama.cpp |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 2-2.5 bits en los expertos enrutados puede degradar la calidad respecto al modelo en bf16; no se publican evaluaciones que cuantifiquen esa perdida.
- El contenedor esta atado a un motor y una imagen concretos (Radiance fork con radiance-exl3) y a hardware AMD RDNA4; no es portable a otros runtimes sin conversion.
- Requiere cuatro GPUs y unos 322 GB de disco para la descarga y union de partes, lo que limita su uso a entornos con infraestructura dedicada.
- La licencia MIT del contenedor no sustituye a la licencia del modelo base DeepSeek-V4.1-Flash-1017, que debe verificarse antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion; se desconoce el comportamiento en dominios especializados.
- El uso de la torre de vision en RAM implica latencia adicional y dependencia de la memoria del sistema.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/mikoskinen/DeepSeek-V4.1-Flash-1017-exl3-2.25bpw-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Expertos EXL3 de turboderp: https://huggingface.co/turboderp/DeepSeek-V4.1-Flash-1017-exl3
- GGUF e imatrix de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Repositorio de serving: https://github.com/mikoskinen/r9700-exact-serving
- Scripts de construccion: https://github.com/mikoskinen/r9700-exact-serving/tree/main/run/deepseek/build
- Imagen de motor: ghcr.io/mikoskinen/r9700-exact-serving:deepseek-5f60dee1
