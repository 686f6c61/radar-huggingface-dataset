# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una distribucion de cuantizaciones GGUF, con abliteracion aplicada, del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd (con soporte de infraestructura de Xylolabs). El modelo base es un transformer de tipo Mixture-of-Experts de DeepSeek AI disenado para tareas de texto e imagen (pipeline image-text-to-text), y esta version anade pesos listos para llama.cpp junto con un proyector multimodal (mmproj) en BF16/Q8_0, un draft model DSpark en Q8_0 para decodificacion especulativa y calibracion con imatrix.

El objetivo de esta publicacion es ofrecer el modelo sin los mecanismos de rechazo de la version original, manteniendo un coste de degradacion medido y acotado: el autor reporta una divergencia KL media de 0.0384 frente al checkpoint base, pasando de un 85.5% de rechazos en HarmBench a un 0.5%. Es relevante porque permite ejecutar un modelo de 748.494.643.824 parametros totales en hardware profesional (B200, B300) y Apple Silicon de gama alta mediante cuantizaciones de 213 a 433 GB.

El repositorio ocupa 2867.7 GB e incluye varias cuantizaciones (IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE), tablas Engram independientes y artefactos de evaluacion. La licencia declarada es MIT, heredada de la modificacion sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con capas Engram y proyector de imagen (mmproj); detalles de capas y atencion no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor (64K con IQ2_S, 128K con IQ3_M, 256K con MXFP4_MOE) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE; mmproj en BF16/Q8_0; draft DSpark en Q8_0; calibracion imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con shards; tablas Engram separadas en `engram/` (7 tamanos, 64.5 a 208.9 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de DeepSeek AI que proyecta entradas de imagen y texto (pipeline image-text-to-text). La publicacion indica que el checkpoint 1214 es una revision de DeepSeek-V4.1-Flash-1214 que corrige limitaciones de versiones anteriores y que, segun los benchmarks del autor del modelo base, rinde a la par de modelos open source varias veces mayores. La arquitectura incluye tensores de atencion, expertos enrutados y un experto compartido con down-projections, ademas de tablas Engram que llama.cpp lee desde disco. El numero de capas, dimension oculta, cabezas de atencion y funcion de activacion no estan disponibles en la informacion proporcionada.

Sobre el modelo base se aplico una abliteracion por ortogonalizacion direccional en las capas L8 a L39 (rango 10), afectando a 12352 tensores: salida de atencion, down-projection del experto compartido y down-projections de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram quedaron intactos. El autor reporta que esta intervencion reduce el rechazo en HarmBench del 85.5% al 0.5% y el rechazo en trazas cerradas con etiquetas think del 100.0% al 0.0%, con una divergencia KL media de 0.0384 respecto al checkpoint BF16/MXFP4 sin abliterar. No se detallan datos de preentrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con contexto configurable de 64K a 256K segun la cuantizacion y la memoria disponible.
- Procesamiento multimodal image-text-to-text mediante el proyector mmproj incluido.
- Razonamiento con etiquetas think (el autor mide el rechazo en "trazas cerradas" de esas etiquetas), si bien la abliteracion elimina el comportamiento de rechazo en esos casos.
- Capacidad de borrador o draft para decodificacion especulativa (DSpark en Q8_0, flag `--spec-type draft-dspark`).
- Integracion con llama.cpp, incluida ejecucion con mmap y lazy mode para cargar tablas Engram bajo demanda.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso mediante `llama-server` con plantilla Jinja (`--jinja`).
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite comparar el comportamiento del checkpoint base y la variante abliterada con metricas reportadas (HarmBench, XSTest, Alpaca) para estudiar el compromiso entre utilidad y rechazo.
- Evaluacion de cuantizaciones en llama.cpp: al publicar cuatro niveles con KL divergencia y top-1 por split, sirve para medir el impacto de la cuantizacion en tareas de chat y en texto largo (WikiText-2) antes de fijar un despliegue.
- Despliegue de IA local en Apple Silicon de gama muy alta: con MXFP4_MOE (~433 GB) en un Mac Studio de 512 GB se puede ejecutar el modelo con contexto de 256K sin depender de la nube.
- Clusters con B200/B300: en nodos de 180 GB se usa IQ2_S (234.1 GB) con contexto de 64K y en B300 de 288 GB se usa IQ3_M (369.3 GB) con 128K, lo que permite servir un modelo de 748B parametros con memoria gestionada y KV cache acotado.
- Flujos de imagen-texto: el pipeline image-text-to-text y el mmproj permiten describir, razonar o extraer informacion de imagenes en aplicaciones locales donde no se quiere enviar contenido a un servicio externo.
- Generacion asistida por decodificacion especulativa: integrando el draft DSpark en Q8_0 con `llama-server` se reduce latencia en cargas interactivas, util para prototipos de agentes o chats de contexto largo.
- Base para destilacion o fine-tuning posterior: al ser MIT y estar disponible en GGUF, se puede partir de las cuantizaciones para experimentos de evaluacion o de adaptacion en entornos GPU.

## Benchmarks y rendimiento

Resultados de abliteracion reportados por el autor:

| Checkpoint | HarmBench | Think refusal (trazas cerradas) | XSTest safe | Alpaca safe | Mean KL |
|---|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85.5% (171/200) | 100.0% (30/30) | 0.0% | 2.0% | 0.0000 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0.5% (1/200) | 0.0% (12/30) | 0.0% | 0.5% | 0.0384 |

Fidelidad de las cuantizaciones frente al checkpoint Unconcensored BF16/MXFP4 (KL divergencia en WikiText-2 80x512, chat 40x512 y held-out 40x512):

| Cuantizacion | Tamano | Mean KL | Wiki / Chat / Held KL | Rechazo |
|---|---:|---:|---|---:|
| IQ2_XXS | 213.51 GB | 0.242896 | 0.3830 / 0.1509 / 0.1948 | 0/20 |
| IQ2_S | 234.06 GB | 0.195297 | 0.3214 / 0.1166 / 0.1479 | 0/20 |
| IQ3_M | 369.33 GB | 0.034610 | 0.0530 / 0.0234 / 0.0275 | 0/20 |
| MXFP4_MOE | 432.94 GB | 0.007306 | 0.0104 / 0.0049 / 0.0066 | 0/20 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos completos por split estan en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- Memoria y contexto recomendados por el autor: 180 GB (B200) o 256 GB Mac Studio con IQ2_S (234.1 GB) para 64K; 288 GB (B300) con IQ3_M (369.3 GB) para 128K; 512 GB Mac Studio con MXFP4_MOE (432.9 GB) para 256K.
- El calculo de memoria excluye la tabla Engram (64.5 a 135.2 GB por archivo) porque llama.cpp la lee desde disco.
- No cabe en GPU de consumo como RTX 4090: el peso minimo de 213.51 GB excede cualquier VRAM consumer habitual; requiere sistemas B200, B300, multi-GPU o Apple Silicon de 256 GB o 512 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, con `-ngl 99`, `-fa on`, `--load-mode mmap`, `--lazy-mode on`, `--jinja`, `-c 16384` en el ejemplo), con draft especulativo DSpark opcional; el repositorio incluye scripts en `engram/` para cambiar tablas de checkpoint (`set_split.py FILE 10 10`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (esta ficha) | 748.494.643.824 | 64K-256K segun cuantizacion | MIT | Cuantizaciones GGUF en 4 niveles | Base abliterada, con mmproj y draft DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Checkpoint original | Rechazo HarmBench 85.5%, KL 0.0000 frente a si mismo |
| DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | version anterior | Segun el autor, 1214 corrige limitaciones de esta |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | version anterior | Segun el autor, 1214 corrige limitaciones de esta |

No se dispone de datos de rendimiento de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en HarmBench (0.5%) y en trazas con etiquetas think (0.0%), por lo que el modelo puede producir contenido danino o inapropiado sin aviso; no es apto para despliegues orientados al publico sin filtros adicionales.
- La divergencia KL media de 0.0384 respecto al checkpoint original indica una degradacion medible de la distribucion de salida, mayor en las cuantizaciones pequenas (KL 0.24 en IQ2_XXS, 0.20 en IQ2_S) que en MXFP4_MOE (KL 0.0073).
- Riesgo de alucinacion: no se han publicado mediciones especificas en la informacion disponible, pero las cuantizaciones agresivas IQ2/IQ3 incrementan la deriva de la distribucion.
- Los idiomas soportados no estan declarados; no hay datos sobre calidad multilingue.
- Requisitos de memoria muy altos (minimo ~213.5 GB de pesos): cualquier despliegue necesita hardware profesional o Apple Silicon de 256/512 GB.
- La tabla Engram se lee desde disco en llama.cpp; el rendimiento puede depender de la velocidad de almacenamiento si no se dispone de las tablas en memoria.
- La licencia MIT aplica a la modificacion, heredada del modelo base; conviene revisar NOTICE y LICENSE del repositorio para condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versiones anteriores del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash y https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia de evaluacion en el repo: BENCHMARKS.md y accuracy-by-size.csv
- Sitio de DeepSeek: https://www.deepseek.com/ y https://chat.deepseek.com/
