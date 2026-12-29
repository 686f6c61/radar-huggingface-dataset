# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF

## Resumen

Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF es un empaquetado en formato GGUF de los pesos FITQ 2.0 (Fewest-Instruction Trellis Quantisation) del checkpoint de 3,0 bits por peso (bpw) del modelo Gemma 4 31B Heretic, publicado por el usuario abliter8-ai. El modelo parte de Gemma 4 31B de Google (31.270 millones de parametros, entrada de texto e imagen, ventana de contexto de 262.144 tokens) al que se le ha aplicado la edicion de eliminacion de rechazos "Heretic" (ablacion direccional) de pitcany. Esta variante concreta es de solo texto y esta destinada al motor snapFIT sobre maquinas Qualcomm Snapdragon X.

El problema que resuelve es desplegar un modelo de 31.000 millones de parametros en un portatil ARM con 32 GB de memoria unificada: el archivo GGUF ocupa 13,50 GiB (14.494.939.136 bytes) frente a las decenas de GB que exigiria el BF16 original. El autor reporta 11,17 tokens/s con modelo borrador y 4,04 tokens/s sin el en un Snapdragon X X1-26-100, con un pico de memoria de 23,41 GB.

Es relevante por dos motivos: combina una tecnica de cuantizacion trellis por debajo de 4 bpw (mean KLD 0,3694 frente a la referencia BF16, PPL 65,7550 frente a 60,2356) con la retirada de las capas de rechazo del modelo base, lo que convierte a un modelo de gama alta en algo ejecutable localmente y sin las restricciones de negativa habituales del ajuste de instrucciones de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer decoder-only, heredada de Gemma 4 31B de Google) |
| Parametros totales | 32.106.631.740 (~31,27 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 16.384 tokens en la ejecucion registrada |
| Tipos de cuantizacion | FITQ 2.0 a 3,0 bpw (cuantizacion trellis con codificacion mixta de tasas); recupera 4, 8 o 16 pesos por paso con aritmetica entera de 32 bits y salida en enteros de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 en el repo; enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license |
| Formato de pesos | GGUF (1 archivo, 13,50 GiB), arquitectura gemma4, solo texto |
| Tamano del repositorio | 14,5 GB (11 archivos) |
| Libreria / motor | llama.cpp; probado con snapFIT (build12-vk, llama.cpp 1.2.0-dev) |
| Modelo base | abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw, a su vez derivado de pitcany/gemma-4-31B-it-heretic |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Gemma 4 de Google, de tipo transformer decoder-only con 31,27 mil millones de parametros, ventana de contexto de 262.144 tokens y modalidad de entrada de texto e imagen. Sobre ese modelo, pitcany aplico una edicion de rechazos "Heretic" mediante ablacion direccional: se identifica la direccion en el espacio de activaciones que gobierna el comportamiento de negativa y se elimina, de forma que el modelo deja de activar respuestas de rechazo sin reentrenar los pesos completos. El resultado hereda las capacidades del base pero con una capa de seguridad reducida.

La innovacion principal de este empaquetado es la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), desarrollada por Morrowmake: en lugar de redondear cada peso por separado, codifica los pesos en grupos donde cada simbolo almacenado depende de sus vecinos (codigo trellis), lo que permite mayor fidelidad con pocos bits por peso, especialmente por debajo de 4 bpw. A diferencia de formatos trellis anteriores, la decodificacion es barata: recupera 4, 8 o 16 pesos en una sola operacion aritmetica entera de 32 bits sin tablas de busqueda, y entrega enteros de 8 bits listos para las unidades matriciales enteras de NVIDIA, AMD, Apple e Intel. El formato usa codificacion de tasas mixtas. No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno; el pipeline del Hub es text-generation.
- Ventana de contexto de 262.144 tokens en el modelo base, lo que permite manejar documentos largos y conversaciones extensas (en la prueba registrada se uso con 16.384 tokens).
- El modelo base de Google admite entrada de imagen, pero este empaquetado GGUF es explicitamente solo texto; la vision no esta disponible en este archivo.
- Razonamiento y generacion de codigo: no hay informacion verificada en la model card sobre estas capacidades especificas; el modelo base es de uso general y de ajuste de instrucciones ("it").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas figuran como no disponibles.
- Modo "thinking" o capacidades especiales: no disponible en la informacion proporcionada.
- Decodificacion especulativa: el autor reporta un run con modelo borrador (11,17 tok/s) frente a otro sin el (4,04 tok/s), lo que indica que el motor snapFIT soporta decodificacion especulativa.
- Retirada de rechazos: la edicion Heretic elimina las respuestas de negativa del modelo ajustado de Google.

## Casos de uso

- Inferencia local en portatiles ARM: el archivo de 13,50 GiB cabe en un Snapdragon X con 32 GB de memoria unificada con un pico de 23,41 GB. Permitiria ejecutar un modelo de 31B en un portatil Copilot+ sin GPU discreta, con 4,04 tokens/s sin borrador y 11,17 tokens/s con borrador.
- Resumen y analisis de documentos largos: la ventana de 262.144 tokens del modelo base permite procesar informes extensos, libros o expedientes completos en una sola pasada, siempre que la memoria del sistema permita la cache KV correspondiente al contexto deseado (el run registrado uso 16.384 tokens).
- Asistentes conversacionales sin filtros de rechazo: la ablacion Heretic elimina las respuestas de negativa, lo que lo hace adecuado para casos donde se necesita que el asistente no evite temas sensibles, como analisis de seguridad ofensiva, investigacion de contenido sensible o redaccion de ficcion con tematicas duras.
- Evaluacion de cuantizacion en redes de investigacion: los datos publicados (PPL 65,7550 frente a 60,2356 en BF16, mean KLD 0,3694, mediana 0,0577, p90 0,7598) permiten usarlo como referencia para estudiar el compromiso entre tasa de bits y calidad en cuantizacion trellis de modelos de 31B.
- Prototipado en entornos con memoria escasa: frente a un BF16 de 31B (mas de 60 GB), este archivo de 14,49 GB permite montar un entorno de desarrollo en un portatil y sorprender con la calidad de un modelo de este tamano.
- Integracion en pipelines llama.cpp: al ser un GGUF estandar de arquitectura gemma4, se puede cargar con llama.cpp (version 1.2.0-dev en las pruebas) y servir mediante la API conversacional del motor, lo que facilita disponer de un endpoint compatible en local.
- Demostraciones de despliegue en ARM con motores especificos: permite reproducir la configuracion del autor (snapfit-build12-vk sobre Ubuntu 26.04.1 LTS, kernels optimizados para Oryon y repack de CPU filtrado por prioridad) y validar el rendimiento en hardware Qualcomm.

## Benchmarks y rendimiento

| Metrica | FITQ 2.0 3,0 bpw | Referencia BF16 |
|---|---|---|
| Perplejidad (PPL) | 65,7550 | 60,2356 |
| Mean KLD | 0,3694 | 0 (referencia) |
| Median KLD | 0,0577 | 0 (referencia) |
| P90 KLD | 0,7598 | 0 (referencia) |

| Ejecucion | Dispositivo | Contexto | Velocidad |
|---|---|---|---|
| Con modelo borrador | Snapdragon X X1-26-100 Oryon, 32 GB, snapfit-build12-vk | 16.384 | 11,17 tok/s |
| Sin modelo borrador | Snapdragon X X1-26-100 Oryon, 32 GB, snapfit-build12-vk | 16.384 | 4,04 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo hay una ejecucion registrada en un dispositivo y un motor.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo pesa 13,50 GiB (14,49 GB); el pico de memoria registrado fue de 23,41 GB con contexto de 16.384 tokens sobre Snapdragon X X1-26-100 con 32 GB de memoria unificada. La cache KV y los buffers del motor se suman al tamano del archivo.
- GPU recomendadas: no consta ningun run con GPU discreta (NVIDIA, AMD o Apple); el unico hardware probado es la CPU/NPU unificada de Qualcomm Snapdragon X con Vulkan para el KV gate.
- Cabe en GPU de consumo: es probable que quepa en GPUs con 24 GB o mas de VRAM (por ejemplo RTX 4090 o RTX 3090) si el motor implementa los kernels FITQ 2.0, pero no hay pruebas publicadas; en GPUs con 16 GB no cabria el archivo completo mas el contexto. No disponible como dato verificado.
- Opciones de despliegue: llama.cpp (versiones 1.2.0-dev probadas), motor snapFIT de abliter8-ai (build12-vk), y cualquier runtime que implemente la decodificacion FITQ 2.0. No se menciona compatibilidad con vLLM, Ollama o TGI, pues dependen de que soporten el formato FITQ 2.0 en GGUF.
- Latencia y throughput estimados: 11,17 tokens/s con borrador y 4,04 tokens/s sin el en Snapdragon X X1-26-100 con 16.384 tokens de contexto. Latencia no desglosada.
- Hardware no probado: el autor indica explicitamente que el hardware ausente en la tabla esta no probado, no no soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF (este) | 31,27B (32.106.631.740) | 262.144 (16.384 en run) | FITQ 2.0 3,0 bpw, GGUF, 13,50 GiB | apache-2.0 (con enlace a licencia Gemma 4) | Hugging Face, llama.cpp / snapFIT |
| pitcany/gemma-4-31B-it-heretic | 31,27B | 262.144 | Pesos BF16 sin cuantizar (tamano no disponible) | no disponible en la info | Hugging Face |
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw | 31,27B | 262.144 | FITQ 2.0 3,0 bpw (formato nativo, no GGUF) | apache-2.0 | Hugging Face |
| Gemma 4 31B de Google (original) | 31,27B | 262.144 | BF16 | Licencia Gemma 4 | Google / Hugging Face |

Comparativa cualitativa: frente al modelo original de Google, esta variante sacrifica calidad (PPL de 65,76 frente a 60,24 en BF16) a cambio de un tamano 4-5 veces menor y de la retirada de los rechazos. Frente al checkpoint Heretic sin cuantizar, gana la ejecucion en hardware modesto. No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la cuantizacion a 3,0 bpw eleva la perplejidad de 60,2356 a 65,7550 y produce un mean KLD de 0,3694 con p90 de 0,7598; las tareas sensibles a errores de formato o de codigo pueden degradarse respecto al BF16.
- Retirada de rechazos: la ablacion Heretic elimina las respuestas de negativa del ajuste de instrucciones de Gemma. Esto aumenta el riesgo de que genere contenido inapropiado o peligroso; los sistemas que lo integren deben implementar sus propias capas de seguridad si las necesitan.
- Riesgo de alucinacion propio de modelos de lenguajes cuantizados: el aumento de PPL y la cuantizacion indican una mayor probabilidad de errores factuales, no cuantificada en la model card.
- Licencia: el repo declara apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google (https://ai.google.dev/gemma/docs/gemma_4_license), lo que puede imponer restricciones adicionales al uso comercial; conviene revisar ambas antes de produccion.
- Hardware y motor: solo hay un run registrado en un dispositivo concreto (Snapdragon X X1-26-100, Ubuntu 26.04.1 LTS, kernel 7.2.2-jg1-memlat, snapfit-build12-vk). No hay validacion en GPU discreta ni en otros motores; la portabilidad a vLLM, Ollama, TGI o llama.cpp estandar depende de que implementen FITQ 2.0.
- Solo texto: aunque el modelo base acepta imagenes, este GGUF no soporta entrada de vision.
- Idiomas: desconocidos; no hay informacion sobre el soporte multilingue del modelo.
- Contexto en ejecucion: la ventana del modelo es de 262.144 tokens, pero el unico run registrado uso 16.384; ejecutar con contexto mucho mayor multiplicara el uso de memoria KV, y no hay datos de estabilidad.
- Sin soporte confirmado de tool calling ni de agentes; no disponible en la informacion.
- Revision y archivo: el archivo citado corresponde a la revision 439301394819; si se actualiza el repo, puede cambiar el tamano o los resultados.
- Restriccion de arquitectura de ejecucion: los kernels FITQ 2.0 estan compilados especificamente para ARMv8.6-A+oryon-1 con extensiones i8mm, dotprod; otras arquitecturas requeriran kernels propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF
- Archivo GGUF (revision 439301394819): https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF/blob/43930139481906562d7edd2637c7d90c65b3d54d/gemma-4-31b-it-heretic-fitq2-3.0bpw-snap.gguf
- Arbol de archivos: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-SNAP-GGUF/tree/439301394819
- Modelo base intermedio: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Modelo de partida (Heretic): https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Revision del modelo de partida: https://huggingface.co/pitcany/gemma-4-31B-it-heretic/tree/5d0f13cde1
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Miniatura de la model card: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
