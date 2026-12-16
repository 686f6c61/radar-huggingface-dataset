# drofn/Ternary-Bonsai-2.5-27B-8GB

## Resumen

Ternary-Bonsai-2.5-27B-8GB es un repositorio de configuracion y utilidades publicado por el usuario drofn que permite ejecutar el modelo ternario Ternary-Bonsai-2.5-27B de Prism ML en tarjetas graficas de 8 GB de VRAM, concretamente una RTX 4060. No contiene pesos propios ni una nueva cuantizacion: descarga y verifica por SHA256 los ficheros oficiales de `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` (revision `28a7093c`) y anade presets medidos de llama.cpp, un lanzador para Windows en PowerShell y las tablas de mediciones asociadas.

El modelo base es un transformer de 27.000 millones de parametros con pesos ternarios (PTQ1_0 y Q2_0), disenado para ocupar poco espacio en disco y en VRAM. El valor del repositorio esta en la ingenieria de despliegue: demuestra con datos medidos que un modelo de 27B cabe en 8 GB con hasta 64K de contexto usando KV cache q8_0 y el fork de llama.cpp de Prism, con velocidades de generacion de 37 tok/s en configuracion normal y hasta 89,4 tok/s en codigo con decodificacion especulativa MTP.

Es relevante ahora porque permite evaluar modelos de 27B en hardware consumer de gama media, algo que con cuantizaciones convencionales de 4 bits no es posible en 8 GB, y porque publica medidas reproducibles de VRAM pico, velocidad y divergencia KL que permiten decidir con criterio que preset usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2.5-27B de Prism ML; pesos ternarios) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K, 32K o 64K segun preset (hasta 96K con KV q4_0 y ub 64) |
| Tipos de cuantizacion | PTQ1_0 (ternario), Q2_0 (oficial alternativo), KV cache q8_0, q8_0/q4_0 y q4_0 |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

Datos adicionales del repositorio: tamano del repo 0,1 GB (sin pesos), modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, descarga del modelo 5,99 GB (6,23 GB para el fichero MTP) mas ~0,6 GB de runtime.

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base. Lo que si describe es la arquitectura de despliegue: pesos ternarios en formato GGUF compatibles con llama.cpp, con dos ficheros oficiales de Prism ML (PTQ1_0 y Q2_0) y un tercer fichero MTP para decodificacion especulativa. El modelo base se presenta como un transformer de 27B, sin indicacion de que sea MoE ni de arquitectura hibrida.

La innovacion tecnica destacable esta en el stack de inferencia, no en el entrenamiento. El fork de Prism de llama.cpp (`prism-b12178-03ec600`, CUDA 13.3) permite cargar el fichero PTQ1_0 de 5,99 GB en 8 GB de VRAM con KV cache q8_0 y contextos de hasta 64K. La decodificacion especulativa MTP usa `--spec-type draft-mtp --spec-draft-n-min 0 --spec-draft-n-max 3 --spec-draft-p-min 0`, con una tasa de aceptacion del borrador del 86% en codigo y del 41% en prosa, lo que se traduce en 2,4x de velocidad en codigo y 1,5x en prosa frente a la misma tarjeta sin MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y turco.
- Razonamiento y respuesta a prompts de tipo needle-in-a-haystack: el autor verifica 3/3 aciertos en todos los presets con el contexto al 90% de ocupacion.
- Function calling / tool calling: evaluado con BFCL v3 AST sobre 1.240 preguntas en cinco categorias (simple, multiple, parallel, parallel multiple e irrelevante), con temperatura 0.
- Generacion de codigo: es el caso donde mas se beneficia del MTP, con 89,4 tok/s en el preset `8gb-fast-mtp`.
- Ventana de contexto larga: hasta 64K con KV q8_0 y hasta 96K con KV q4_0 en el preset de 8 GB.
- Modo de pensamiento (thinking): la evaluacion de BFCL v3 incluye una columna de thinking, aunque los resultados completos no estan en la informacion disponible.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del tool calling evaluado.

## Casos de uso

- Asistente local en un PC con RTX 4060 de 8 GB: el lanzador `bonsai-8gb.ps1` detecta la VRAM libre, elige el preset mas grande que cabe y arranca `llama-server` en `127.0.0.1:8080` con API compatible con OpenAI. Es adecuado porque no requiere ajuste manual ni conocimientos de llama.cpp.
- Generacion de codigo asistida en el editor: con el preset `8gb-fast-mtp` se obtienen 89,4 tok/s en codigo gracias a la decodificacion especulativa, suficiente para autocompletado y refactorizacion interactiva en local sin enviar codigo a la nube.
- Procesamiento de documentos largos: el preset `8gb-long` ofrece 64K de contexto con 471 tok/s de prompt y 29,7 tok/s de generacion con el contexto al 90%, util para resumir contratos, informes o articulos completos en una sola pasada.
- Integracion de tool calling en pipelines internos: el modelo pasa BFCL v3 en cinco categorias con temperatura 0, por lo que puede usarse como capa de enrutamiento de funciones en un backend local con API OpenAI-compatible.
- Prototipado de agentes en portatiles o equipos de desarrollo sin GPU de datacenter: el preset `8gb-compact` con 16K de contexto y 646 tok/s de prompt permite iterar sobre prompts y flujos de agente con un modelo de 27B real.
- Evaluacion comparativa de cuantizaciones: las tablas de divergencia KL del repositorio (q8_0 frente a q4_0 KV, PTQ1_0 frente a Q2_0) sirven para decidir el equilibrio calidad/memoria en despliegues productivos con restricciones de VRAM.
- Servidor local multiusuario ligero: `llama-server` expone una API compatible con OpenAI en loopback, apta para herramientas que ya hablan ese protocolo sin cambios de codigo.

## Benchmarks y rendimiento

Rendimiento medido en RTX 4060 de 8 GB sin monitor conectado, fork `prism-b12178-03ec600` con CUDA 13.3, 25 de noviembre de 2026:

| Preset | Fichero | Contexto | KV | ub | VRAM pico (MiB) | Compartida (MiB) | Gen tok/s codigo | Gen tok/s prosa | Gen tok/s al 90% contexto | Prompt tok/s |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `8gb-compact` | PTQ1_0 | 16K | q8_0 | 512 | 6441 | 136 | 37,5 | 37,7 | 35,2 | 646 |
| `8gb-balanced` | PTQ1_0 | 32K | q8_0 | 512 | 7001 | 152 | 37,5 | 37,7 | 33,5 | 609 |
| `8gb-fast-mtp` | PTQ1_0-mtp | 32K | q8_0 | 128 | 7727 | 158 | 89,4 | 56,3 | 81,8 | 592 |
| `8gb-long` | PTQ1_0 | 64K | q8_0 | 64 | 7891 | 148 | 36,9 | 37,3 | 29,7 | 471 |

Divergencia KL frente a la referencia con KV f16 (mismo fichero PTQ1_0):

| Contexto | KV q8_0 | Q2_0 oficial vs PTQ1_0 (fork) | Igual, llama.cpp stock | KV q8_0/q4_0 | KV q4_0 |
|---|---:|---:|---:|---:|---:|
| 512 (media de 4 sets) | 0,00025 | 0,00022 | 0,00024 | 0,0010 | 0,0023 |
| 4K (media de 2 sets) | 0,00037 | 0,00037 | 0,00047 | 0,0013 | 0,0033 |
| 16K (set largo) | 0,0022 | 0,0017 | 0,0027 | 0,0062 | 0,0145 |
| 64K (set largo, completo) | 0,0014 | 0,0015 | no disponible | 0,0049 | 0,0112 |

Otros datos de rendimiento: la configuracion oficial de 32K con KV f16 no cabe en 8 GB con el criterio del autor (7885 MiB dedicados y 208 MiB en memoria compartida con ub 512); con ub 64 si cabe (7811 MiB, 88 MiB compartida, needle 3/3). La velocidad no depende del contexto reservado: ~37 tok/s de 8K a 64K con prompt corto. Con llama.cpp stock y el fichero Q2_0 (7,67 GB) solo caben 16K con KV q8_0 y 32K con KV q4_0 a ~28,7 tok/s.

## Requisitos de hardware

- VRAM estimada: entre 6,4 y 7,9 GiB de VRAM dedicada segun preset, mas 120 MiB de margen que el lanzador exige como VRAM libre (6570 a 8020 MiB).
- GPU recomendadas: RTX 4060 de 8 GB (medida por el autor). El autor indica que otras tarjetas de 8 GB como RTX 3060 Ti, 3070 o 4060 Ti deberian admitir los mismos presets si tienen la misma VRAM libre, pero no se midieron y las velocidades diferiran.
- Cabe en GPU consumer: si, en tarjetas NVIDIA de 8 GB. Con un escritorio activo que consume 0,3-1,5 GB, el lanzador retrocede automaticamente a un preset menor.
- Opciones de despliegue: llama.cpp (fork de Prism `prism-b12178-03ec600` con CUDA 13.3) mediante `llama-server` en `http://127.0.0.1:8080`, API compatible con OpenAI. El lanzador `tools/bonsai-8gb.ps1` es solo para Windows con NVIDIA.
- Latencia y throughput: 37 tok/s de generacion en prosa y 646 tok/s de prompt en `8gb-compact`; 89,4 tok/s en codigo con MTP; 471 tok/s de prompt y 29,7 tok/s de generacion con el contexto al 90% en `8gb-long`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B (PTQ1_0, fork Prism) | 27B | hasta 64K en 8 GB | 37 tok/s prosa, 89,4 tok/s codigo con MTP, VRAM pico 6441-7891 MiB | Apache 2.0 | GGUF en Hugging Face |
| Ternary-Bonsai-2.5-27B (Q2_0 oficial, llama.cpp stock) | 27B | 16K con KV q8_0, 32K con KV q4_0 | ~28,7 tok/s, fichero de 7,67 GB | Apache 2.0 | GGUF en Hugging Face |
| Cuantizacion 4 bits convencional de un modelo de 27B | 27B | limitado por VRAM | no disponible | depende del modelo | no disponible |

El autor no publica comparativas con modelos de otros fabricantes. La comparativa interna mas relevante es la del propio modelo con el fichero Q2_0 en llama.cpp stock: el fork con PTQ1_0 ofrece 2-4x mas contexto y ~30% mas velocidad en la misma tarjeta.

## Limitaciones y advertencias

- El repositorio no contiene pesos: quien lo use depende de la disponibilidad y de la revision `28a7093c` de `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`.
- Solo se han medido los presets en una RTX 4060 de 8 GB sin monitor; en otras tarjetas de 8 GB el ajuste puede fallar si el escritorio consume VRAM y las cifras de velocidad no estan verificadas.
- El lanzador es exclusivamente para Windows con GPU NVIDIA; no hay soporte documentado para Linux, macOS ni ROCm.
- El KV cache q4_0 deriva entre 7 y 9 veces mas que q8_0 en divergencia KL (0,0145 frente a 0,0022 a 16K); el autor recomienda q8_0.
- La evaluacion de BFCL v3 se hizo con prompts cortos (330-610 tokens) en una RTX 5060 Ti de 16 GB, por lo que mide la precision del KV, no el comportamiento con la ventana de 64K llena.
- El modelo solo declara soporte de ingles y turco; no hay datos de rendimiento en castellano.
- La licencia Apache 2.0 del repositorio aplica al material anadido (presets, lanzador, mediciones); la licencia de los pesos del modelo base debe verificarse en el repositorio de Prism ML.
- El autor advierte de que los ficheros descargados de la web estan bloqueados por defecto en Windows y deben desbloquearse con `Unblock-File` antes de ejecutar el script.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento fuera de los benchmarks citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drofn/Ternary-Bonsai-2.5-27B-8GB
- Modelo base (pesos GGUF oficiales): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Ficheros internos citados en la model card: `presets/llama.cpp/8gb.json`, `tools/bonsai-8gb.ps1`, `tools/bfcl_olc.py`, `measurements/bq.csv`, `measurements/tablo-kv-kld.md`, `assets/the-move-en.mp4`, `assets/the-move-tr.mp4` (rutas relativas dentro del repositorio)
- No se han encontrado en la informacion disponible enlaces a papers, blogs ni demos externos.
