# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT es un paquete de pesos cuantizados publicado por abliter8-ai el 24 de diciembre de 2026. Deriva del checkpoint Inkling-2-Mini-abliterated-FITQ2-3.5bpw, que a su vez es una variante "abliterated" (con las direcciones de rechazo suprimidas) de un modelo de la familia Inkling-2-Mini. El paquete esta empaquetado en el formato BASALT y utiliza una combinacion mixta de precisiones (BF16, FP32, MXFP8 y NVFP4) para los expertos enrutados.

La relevancia de este checkpoint es que ofrece un modelo multimodal (incluye pesos de vision) comprimido en 18,231 GiB de pesos nativos con una asignacion nominal de 3,5 bits por peso, lo que facilita su despliegue en GPUs con VRAM limitada. Segun la model card, los capataces de expertos van en NVFP4 en las capas 0-19 y en MXFP8 en las 20-23, lo que introduce una compression agresiva que puede afectar a la calidad respecto al checkpoint original.

No se dispone de datos sobre arquitectura concreta, parametros totales, contexto, idiomas, licencia ni benchmarks en la informacion proporcionada. El paquete omite el componente MTP (multi-token prediction) presente en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el uso de expertos enrutados sugiere mezcla de expertos, sin confirmar) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 322 tensores BF16, 334 F32, 512 expertos MXFP8, 2560 expertos NVFP4; asignacion nominal 3,5 bpw |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | BASALT (contenedor propio con sumas de comprobacion SHA256); lectura nativa via lector BASALT |
| Modelo base | abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw |
| Tamano del repo | 19,6 GB |
| Pesos nativos | 18,231 GiB (mas buffers de runtime y KV cache) |
| Modalidad | Texto y vision (los pesos de vision estan incluidos) |
| Componente MTP | Omitido en este paquete |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del transformer subyacente ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se especifica es la estructura del paquete cuantizado: el tronco (trunk) se mantiene en BF16 y FP32, mientras que las capas de expertos enrutados se cuantizan de forma diferenciada por profundidad. Las capas 0-19 usan NVFP4 y las capas 20-23 usan MXFP8. El autor indica que se verifico un experto enrutado por capa frente a la fuente decodificada en cuanto a orden de filas, codigos y escalas.

El modelo procede de una cadena de derivaciones: primero una variante abliterated del modelo original, despues una cuantizacion FITQ2 a 3,5 bpw, y finalmente este empaquetado BASALT que vuelve a combinar precisiones. El lector nativo de BASALT verifico los metadatos y cada suma de comprobacion incrustada, pero estas comprobaciones cubren unicamente el contenedor: la generacion y la velocidad en una GPU objetivo no se han medido. La model card advierte explicitamente de que la codificacion nativa puede cambiar la calidad, y que las puntuaciones de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint, no a este.

## Capacidades

- Generacion de texto: no confirmada de forma explicita en la informacion disponible.
- Procesamiento de imagenes: los pesos de vision estan incluidos en el paquete, por lo que se espera soporte multimodal, aunque no se detalla.
- Razonamiento y codigo: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Componente MTP: no incluido en este paquete (presente en el modelo base).

## Casos de uso

- Despliegue en GPUs de consumo: el paquete ocupa 18,231 GiB en pesos nativos, por lo que puede cargarse en tarjetas con 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) dejando margen ajustado para KV cache y buffers; es adecuado para experimentacion en local.
- Investigacion de cuantizacion mixta: permite comparar el efecto de NVFP4 en capas tempranas frente a MXFP8 en capas profundas sobre la calidad de generacion frente al checkpoint padre.
- Evaluacion de modelos abliterated: util para estudiar comportamiento sin rechazo en tareas de red teaming controlado o analisis de sesgos, con las cautelas eticas correspondientes.
- Pruebas de inferencia multimodal: al incluir los pesos de vision, sirve para validar pipelines de imagen-texto en entornos de investigacion.
- Verificacion de integridad de contenedores: el paquete incluye sumas SHA256 y lectura nativa BASALT, util para validar pipelines de distribucion de modelos cuantizados.
- Despliegue en servidores con VRAM limitada: 18,231 GiB de pesos permiten servir el modelo en GPUs de 24-32 GB, aunque el rendimiento real no ha sido medido por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card confirma que la generacion y la velocidad en GPU objetivo no se han medido, y que las metricas de perplejidad y KL del checkpoint padre no son extrapolables a este paquete.

## Requisitos de hardware

- VRAM estimada: al menos 18,231 GiB para los pesos nativos, mas buffers de runtime y KV cache; se recomienda un margen de al menos 2-4 GB adicionales, lo que situa el minimo practico en 22-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) como minimo; A100 40/80 GB, H100 80 GB o L40S 48 GB para mayor holgura y contexto.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores, con margen limitado.
- Opciones de despliegue: el formato BASALT requiere un lector nativo BASALT; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no medidos por el autor; no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT | No disponible | No disponible | No disponible | Repo HF, 0 descargas | Este paquete, BASALT, con vision y sin MTP |
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw | No disponible | No disponible | No disponible | Checkpoint padre | Referencia de calidad segun el autor |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos para comparar |

No se dispone de informacion suficiente para establecer una comparativa con modelos de la misma categoria; los datos de parametros, contexto, licencia y rendimiento no estan publicados.

## Limitaciones y advertencias

- Licencia no disponible: antes de uso comercial es imprescindible verificar la licencia del modelo base y del checkpoint padre.
- Calidad degradada por cuantizacion: la codificacion nativa (NVFP4 en capas 0-19, MXFP8 en 20-23) puede alterar la calidad; las metricas de perplejidad y KL del padre no son aplicables.
- Sin mediciones de rendimiento: la generacion y la velocidad en GPU objetivo no han sido medidas por el autor.
- Componente MTP omitido: este paquete no incluye el modulo de multi-token prediction del modelo base, lo que puede afectar al throughput esperado.
- Variante abliterated: el modelo ha sido modificado para suprimir rechazos, con implicaciones eticas y de seguridad que deben evaluarse antes de usarlo en produccion.
- Formato propietario: BASALT no tiene confirmada compatibilidad con los motores de inferencia habituales; puede requerir tooling especifico.
- Verificacion limitada: solo se comprobo un experto enrutado por capa frente a la fuente decodificada; las sumas SHA256 cubren el contenedor, no el comportamiento funcional.
- Sesgos y alucinacion: no hay informacion publicada; no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT
- Checkpoint padre: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Perfil del autor: https://huggingface.co/abliter8-ai
