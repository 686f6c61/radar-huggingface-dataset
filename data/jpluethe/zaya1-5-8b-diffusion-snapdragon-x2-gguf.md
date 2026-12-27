# Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF es una conversion experimental a GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario independiente Jpluethe. El modelo base pertenece a la familia ZAYA 1.5 de Zyphra, un modelo de 8.000 millones de parametros nominales (9.511.165.944 parametros en los tensores segun los metadatos del Hub) que emplea una arquitectura de difusion para borradores y decodificacion autoregresiva para la salida, denominada TiDAR ("Think in Diffusion, Talk in Autoregression").

La contribucion concreta de este repositorio es una cuantizacion orientada a ARM64 Linux y a la NPU Hexagon del Snapdragon X2 Elite Extreme, orientada a ejecucion local en portatiles como el ASUS Zenbook A16 con 48 GB de memoria compartida. El autor convirtio los safetensors originales a GGUF, recorto filas de vocabulario con padding, transpone la segunda matriz de Markov y aplica Q4_K_M (~6,45 GB) manteniendo mayor precision (Q8_0 y F16) en los tensores de borrador, que son criticos para el modo especulativo.

Es relevante ahora porque combina dos lineas en auge: modelos abiertos con decodificacion especulativa basada en difusion (paper arXiv 2511.08923) y despliegue en hardware ARM que no es GPU, donde la ventana de memoria y el ancho de banda dominan el rendimiento. El repositorio incluye datos de validacion de la NPU, un build fijado de llama.cpp y sumas SHA-256 verificables, lo que facilita la reproduccion, aunque el propio autor califica la release como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con borrador por difusion y salida autoregresiva (TiDAR, "Think in Diffusion, Talk in Autoregression"); incluida en el modelo base Zyphra/ZAYA1.5-8B-Diffusion |
| Parametros totales | 9.511.165.944 (metadatos del Hub, pesos completos del modelo base); ~8B nominales |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servidor usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (6,45 GB) y BF16/F32 de referencia (19,12 GB); tensores de borrador en Q8_0 y matrices de Markov en F16 |
| Idiomas soportados | No disponibles (no declarados en la tarjeta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |
| Tamano del repositorio | 25,6 GB |
| Backend requerido | llama.cpp en commit fijado `2aefca1ff323eda6bf667344c5b63e90704ae706` (PR #35031) |
| Descargas / likes | 1.240 descargas, 0 likes (a 27-12-2026) |

## Arquitectura y entrenamiento

El modelo base emplea un esquema hibrido de decodificacion especulativa: un componente de difusion genera un bloque de posiciones candidatas (block size de 16) y el modelo autoregresivo verifica el borrador actual y prepara las 16 posiciones en blanco en una sola pasada. Segun la documentacion de Zyphra enlazada por el autor, en una misma pasada el modelo comprueba el borrador vigente y planifica los siguientes 16 tokens; el ejemplo publicitario de la tarjeta muestra 3 aciertos de 7 predicciones y el reemplazo de "a" por "two". Esta arquitectura se describe en el paper arXiv 2511.08923 ("Think in Diffusion, Talk in Autoregression").

Jpluethe no realizo entrenamiento adicional. Su proceso fue: conversion de safetensors a GGUF, recorte de filas de vocabulario con padding, transposicion de la segunda matriz de Markov, cuantizacion Q4_K_M conservando los tres tensores de borrador a Q8_0 y ambas matrices de Markov a F16, y verificacion de los 671.096.320 valores BF16 de las cabezas de borrador contra los tensores fuente. No se dispone en el repositorio de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO; esos datos corresponden al modelo base de Zyphra y no se han publicado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (la tarjeta declara la etiqueta `conversational` y valida con prompts de chat cortos).
- Decodificacion especulativa en dos modos: dos pasadas ("two-forward TiDAR") y una pasada ("single-forward TiDAR"), seleccionables en llama.cpp con `--spec-type draft-tidar` y `--spec-type draft-tidar-sf`.
- Aceleracion por NPU Hexagon del Snapdragon X2 mediante proyecciones Q/K/V personalizadas sobre 40 capas (experimento del autor, 23-12-2026).
- Ejecucion en CPU ARM64 con llama-server (`-ngl 0 -t 4 -tb 4 -np 1`), sin GPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision o audio: no disponibles en la informacion proporcionada.
- El autor advierte que el modo especulativo debe tratarse como experimental y que la decodificacion ordinaria es la linea base.

## Casos de uso

- Asistente local en portatil ARM: con el archivo Q4_K_M de 6,45 GB cabe en memoria compartida de 48 GB del Snapdragon X2 Elite Extreme, permitiendo inferencia conversacional sin conexion ni GPU dedicada mediante llama-server en `127.0.0.1`.
- Evaluacion de decodificacion especulativa en CPU: comparar `--spec-type none`, `draft-tidar` y `draft-tidar-sf` con prompts de chat y completions crudos, midiendo tasa de aceptacion de borradores y divergencias frente a la linea base greedy.
- Investigacion en hardware no convencional: usar el experimento de proyecciones Q/K/V en la NPU Hexagon como plantilla para portar modelos de difusion autoregresivos a aceleradores ARM.
- Pruebas de integracion con llama.cpp: el repositorio fija un commit concreto y publica sumas SHA-256, lo que permite integrar el modelo en pipelines de CI que validen conversiones GGUF reproducibles.
- Desarrollo de aplicaciones de borde con licencia permisiva: la licencia Apache 2.0 del modelo base y de la conversion facilita empaquetar el GGUF en aplicaciones distribuidas en ARM64 Linux.
- Benchmarking de cuantizacion: los dos archivos disponibles (Q4_K_M y BF16 de referencia) permiten medir el impacto de la cuantizacion en la aceptacion de borradores y en la fidelidad de tokenizacion de codigo o JSON.
- Prototipado de inferencia especulativa sin GPU: el ejemplo oficial usa 4 hilos de CPU y contexto de 4096 tokens, adecuado para estaciones de trabajo ARM sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo aporta resultados de validacion funcional y de coincidencia de salida, no metricas academicas.

Validacion en CPU (Q4_K_M, 4 hilos):

| Prueba | Resultado |
|---|---|
| Prompts de chat cortos, ambos modos TiDAR | Botradores aceptados; coinciden con greedy ordinario en los 3 prompts |
| Completions crudos, ambos modos TiDAR | Divergen del decodificado ordinario en 3 de 14 peticiones |
| Completions crudos con backend CPU opcional | Coinciden 14/14 frente a la linea base ordinaria de ese backend |
| Salidas ordinarias frente al servidor base | 8 salidas cambiaron |
| Velocidad en 4 hilos | Ambos modos TiDAR fueron mas lentos que la decodificacion ordinaria |

Validacion en BF16:

| Prueba | Resultado |
|---|---|
| Prompts de chat cortos, sin repacking | Borradores aceptados y coincidencia con la linea base BF16 en los 3 prompts |
| Cabezas de borrador BF16 | 671.096.320 valores verificados contra los tensores fuente |
| Completions crudos, sin repacking | 13 de 14 coincidentes; divergencia en el token 20 del prompt largo |
| Prompt largo con backend opcional | 48 tokens ordinarios preservados; ambos modos coinciden |

Resultados en la NPU Hexagon del Snapdragon X2 (23-12-2026):

| Modo de decodificacion | Hexagon estandar | Proyecciones Q/K/V personalizadas | Capas con proyecciones personalizadas |
|---|---:|---:|---:|
| Ordinario | 11/14 | 6/14 | Solo la primera capa |
| Two-forward TiDAR | 6/14 | 12/14 | 4 primeras o las 40 |
| Single-forward TiDAR | 6/14 | 12/14 | Las 40 |

Cada coincidencia exige tokens de salida y motivo de parada identicos. Los dos candidatos de 40 capas recuperaron cinco longitudes de secuencia y una peticion de repeticion; una peticion JSON divergio en el token 1.

## Requisitos de hardware

- Archivo Q4_K_M: 6,45 GB en disco; archivo BF16 de referencia: 19,12 GB. Hay que reservar espacio adicional para contexto, buffers del runtime y sistema operativo.
- Memoria validada: Snapdragon X2 Elite Extreme con 48 GB de memoria compartida, ejecutando con 4 hilos de CPU (`-t 4 -tb 4 -ngl 0 -np 1`).
- NPU: Hexagon del Snapdragon X2, con proyecciones Q/K/V personalizadas sobre 40 capas; el runtime Hexagon estandar obtiene peores resultados (6/14 frente a 12/14).
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; esta conversion esta pensada para ARM64 Linux y CPU/NPU, no para GPU.
- Despliegue: llama.cpp en el commit `2aefca1ff323eda6bf667344c5b63e90704ae706` (PR #35031), servidor `build/bin/llama-server`, con `--spec-type none`, `draft-tidar` o `draft-tidar-sf` y `--spec-draft-n-max 7`; en BF16 se requiere `--no-repack`.
- Latencia y throughput: no disponibles; la tarjeta solo indica que los modos TiDAR fueron mas lentos que el decodificado ordinario con 4 hilos.
- Ollama, vLLM o TGI: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF (esta ficha) | 9,51B (metadatos) | No disponible | Si (TiDAR, 2 modos) | Apache 2.0 | GGUF Q4_K_M y BF16, ARM64 Linux |
| Zyphra/ZAYA1.5-8B-Diffusion (modelo base) | ~8B nominales | No disponible | Si (TiDAR, origen) | Apache 2.0 | Safetensors publicado por Zyphra |
| GGUF convencionales de modelos de ~8B en llama.cpp | ~8B | No disponible | No, solo decodificacion autoregresiva | Variable | Amplia |

La comparativa con alternativas concretas (Llama 3.1 8B, Qwen 2.5 7B, Mistral 7B) no esta disponible en la documentacion suministrada: no hay datos de rendimiento ni de contexto para establecer una comparacion cuantitativa. La diferencia clave frente a un GGUF convencional es la incorporacion de los tres tensores de borrador con alta precision y el soporte de los modos especulativos en llama.cpp.

## Limitaciones y advertencias

- Release experimental: el propio autor califica el proyecto como experimental y recomienda tratar la decodificacion especulativa como experimental frente a la decodificacion ordinaria.
- Divergencias de salida: en Q4_K_M, ambos modos TiDAR divergen del decodificado ordinario en 3 de 14 completions crudos; en BF16, la divergencia aparece en el token 20 de un prompt largo. Una misma peticion puede producir salidas distintas segun el modo y el archivo elegido.
- No hay equivalencia establecida entre cuantizaciones ni evidencia de calidad de respuesta: las pruebas comparan modos dentro de cada archivo, no el modelo frente a una referencia de calidad.
- Requiere un commit concreto de llama.cpp; cambios posteriores pueden alterar el comportamiento o romper los tensores de borrador y el block size de 16.
- La NPU Hexagon solo esta validada con el runtime modificado del autor y con proyecciones Q/K/V personalizadas; el runtime estandar rinde peor (6/14).
- Sesgos conocidos: no disponibles; los datos de entrenamiento, composicion del dataset y alineamiento (RLHF/DPO) del modelo base no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en el repositorio; no hay evaluaciones de fidelidad factual. Los aciertos del borrador cuentan coincidencias exactas, no correccion factual.
- Idiomas soportados: no declarados; no hay garantia de cobertura multilingue mas alla de lo que soporte el modelo base.
- Restricciones de licencia: Apache 2.0 en el modelo base y en la conversion, con obligaciones de atribucion y de conservacion del aviso de licencia; los graficos y PDF del autor no indican licencia especifica.
- En BF16 es obligatorio `--no-repack`; sin esa opcion el servidor puede comportarse de forma distinta y no se ha validado la coincidencia de salidas.
- Los resultados de validacion proceden de un unico dispositivo (ASUS Zenbook A16, Snapdragon X2 Elite Extreme, 48 GB); no hay datos de otros chips ARM ni de x86.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Archivo Q4_K_M: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/ZAYA1.5-8B-Diffusion-TiDAR-Q4_K_M.gguf
- Archivo BF16 de referencia: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/ZAYA1.5-8B-Diffusion-TiDAR-BF16.gguf
- Sumas SHA-256: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/blob/main/LICENSE
- Guia de reproduccion y build fijado: https://github.com/JLuethe/snapdragon-x2-zaya-diffusion/blob/main/REPRODUCE.md
- PR de llama.cpp con soporte TiDAR: https://github.com/ggml-org/llama.cpp/pull/35031
- Paper TiDAR (arXiv 2511.08923): https://arxiv.org/abs/2511.08923
- Notas de arquitectura de Zyphra: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion
- Infografico: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/graphics/zaya-on-snapdragon.png
- PDF imprimible: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/graphics/zaya-on-snapdragon.pdf
- SVG editable: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/graphics/zaya-on-snapdragon.svg
- Mascota del proyecto: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF/resolve/main/graphics/pip.png
