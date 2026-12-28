# Maxens404/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF

## Resumen
Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF es una version cuantizada en GGUF y sometida a abliteracion (eliminacion del mecanismo de rechazo) del modelo DeepSeek-V4-Flash de DeepSeek, preparada por el usuario Maxens404 a partir de cuantizaciones de antirez y huihui.ai. El modelo base es un Mixture-of-Experts de gran escala: los metadatos del Hub registran 284.334.567.511 parametros totales. El objetivo es ofrecer una variante sin filtrado de seguridad reforzado, optimizada para motores de inferencia especificos (ds4 y llama.cpp), y con cuantizaciones extremas pensadas para ejecutar un modelo de este tamano en hardware de consumo y Apple Silicon.

La ficha destaca por su enfoque practico: los archivos GGUF no son genericos, sino ajustados para el reparto de capas entre varias GPU y para Apple Metal, con opciones de cuantizacion de 2 y 4 bits. Junto con los pesos se distribuye un modulo MTP opcional que habilita decodificacion especulativa. El propietario declara licencia MIT y el repositorio ocupa 354,9 GB.

Relevante ahora porque demuestra que un MoE de ~284 mil millones de parametros puede desplegarse en equipos de 96-128 GB mediante cuantizacion agresiva y kernels especializados, aunque con advertencias importantes de calidad, seguridad y soporte experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con router, expertos compartidos, proyecciones de atencion, indexer y compresor; soporte opcional de MTP para decodificacion especulativa |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor de ds4 usa `--ctx 131072` (131.072 tokens) |
| Tipos de cuantizacion | Q2 (IQ2_XXS/Q2_K), IQ2_XXS, Q2_K, Q4_K; resto en Q8_0, F16 y F32 segun capa; modulo MTP en Q4_K/Q8_0/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no incluido) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4-Flash, un Mixture-of-Experts con 284.334.567.511 parametros totales segun los metadatos del Hub. La cuantizacion distingue explicitamente las capas de expertos enrutados (`ffn_gate/up/down_exps`) del resto de la red: las proyecciones de atencion, expertos compartidos y salida se conservan en Q8_0; el router, embeddings, indexer, compresor y HC van en F16; y las normas, sinks y biases en F32. Esta mezcla busca preservar la precision de las rutas criticas mientras comprime el grueso de los pesos MoE a 2 o 4 bits.

El proceso de abliteracion elimina o reduce las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card indica que los archivos derivan de la cuantizacion de antirez (`antirez/deepseek-v4-gguf`) y de huihui.ai, y que el modulo MTP requiere un cargador especifico.

## Capacidades
- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento y generacion de codigo; la model card indica que la version Q2 es util para escribir codigo.
- Inferencia con cuantizacion de 2 y 4 bits especifica para ds4 y llama.cpp.
- Decodificacion especulativa opcional mediante el archivo MTP (`DeepSeek-V4-Flash-MTP-Q4K-Q8_0-F32.gguf`).
- Ejecucion multi-GPU con ds4 (soporte de reparto de capas) y con `Fringe210/llama.cpp-deepseek-v4-flash-cuda`.
- Ejecucion en Apple Silicon mediante Metal y en NVIDIA CUDA.
- Servidor HTTP compatible con peticiones tipo `curl` (ds4-server).
- Soporte de contexto largo en la practica: el ejemplo de servidor configura 131.072 tokens con cache KV en disco.
- Capacidades multilingues, vision, audio o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de una variante abliterada frente al original, comparando tasas de rechazo y calidad de respuesta en un entorno controlado.
- Generacion de codigo en local: la version Q2 esta indicada por el autor para escribir codigo, por lo que puede usarse en estaciones con 128 GB de RAM para asistencia de programacion sin salida a la nube.
- Despliegue de servidor de chat interno: ds4-server expone un endpoint HTTP con `--ctx 131072` y cache KV en disco, adecuado para prototipos de asistente conversacional en red local.
- Pruebas de decodificacion especulativa: el modulo MTP opcional permite medir ganancias de latencia con y sin speculation en el mismo MoE cuantizado.
- Evaluacion de cuantizacion extrema: comparar Q2, IQ2_XXS, Q2_K y Q4_K sobre las mismas prompts para medir perdida de calidad y tasa de rechazo; el autor advierte que Q2 conserva cierta tasa de rechazo.
- Despliegue en Mac Studio o MacBook de 96-128 GB: con Metal y la version Q2, el modelo cabe en memoria unificada para tareas de generacion de texto y codigo en local.
- Particionado multi-GPU en un solo nodo: las parches de tensor-parallel y de Unix Domain Sockets de huihui-support permiten repartir capas entre varias GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es empirico: en el entorno de prueba (Windows/WSL2, Ubuntu 24.04, RTX 6000 Pro de 96 GB, CUDA 13.0) la inferencia alcanza mas de 35 tokens por segundo con la cuantizacion Q2.

## Requisitos de hardware
- VRAM/RAM estimada segun archivo (tamano en disco de los GGUF):
  - IQ2_XXS: 74,7 GiB.
  - Q2 (IQ2_XXS + Q2_K): 80,8 GiB.
  - Q2_K: 92,8 GiB.
  - Q4_K: 153 GiB.
  - MTP opcional: 3,6 GiB adicionales.
- GPU recomendadas por el autor: RTX 6000 Pro (96 GB) y DGX Spark en CUDA; MacBook con 96 GB de RAM y Mac Studio en Metal. El resto de hardware no ha sido probado.
- Cabe en GPU de consumo solo en configuraciones multi-GPU o con memoria unificada grande: el autor recomienda Q2 en maquinas Mac de 128 GB y Q4 en maquinas con 256 GB de RAM o mas.
- Opciones de despliegue: ds4 (`antirez/ds4`) y `Fringe210/llama.cpp-deepseek-v4-flash-cuda`; todos los modelos pueden ejecutarse en ambos motores.
- Throughput conocido: mas de 35 tokens/s en RTX 6000 Pro con Q2. Latencia no disponible.
- El archivo MTP no es autocontenido y exige un cargador especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF | 284.334.567.511 totales | no disponible (ejemplo 131.072) | GGUF Q2/IQ2_XXS/Q2_K/Q4_K | MIT | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4-Flash (base) | 284.334.567.511 totales | no disponible | pesos originales del modelo base | no disponible | Hugging Face |
| antirez/deepseek-v4-gguf (DeepSeek-V4-Flash GGUF) | mismos pesos que el base | no disponible | GGUF, plantilla de cuantizacion de origen | no disponible | Hugging Face |
| huihui.ai (version abliterada sin cuantizar) | mismos pesos | no disponible | no disponible | no disponible | no disponible de forma detallada |

## Limitaciones y advertencias
- El autor advierte explicitamente de que el filtrado de seguridad se ha reducido de forma significativa: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales ni para entornos publicos, menores o aplicaciones con altos requisitos de seguridad.
- El autor recomienda uso de investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico, pese a la licencia MIT.
- No hay garantias de seguridad por defecto; la responsabilidad legal y etica recae en el usuario.
- La cuantizacion Q2 conserva una tasa de rechazo; las demas versiones siguen en pruebas segun la model card.
- El modulo MTP no funciona como modelo independiente y necesita un cargador especifico.
- Solo se ha probado RTX 6000 Pro en CUDA; el entorno Apple no ha sido probado por el autor.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto oficial ni benchmarks publicados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio es muy grande (354,9 GB) y la descarga requiere credenciales (`hf download ... --token hf_xxx`).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maxens404/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Cuantizaciones de origen (antirez): https://huggingface.co/antirez/deepseek-v4-gguf/tree/main
- Motor de inferencia ds4: https://github.com/antirez/ds4
- Parche UDS para ds4: https://github.com/huihui-support/ds4/tree/uds
- Parche tensor-parallel para ds4: https://github.com/huihui-support/ds4/tree/tp
- Motor llama.cpp adaptado a DeepSeek-V4-Flash: https://github.com/Fringe210/llama.cpp-deepseek-v4-flash-cuda
- Cuenta de soporte de huihui: https://x.com/support_huihui
