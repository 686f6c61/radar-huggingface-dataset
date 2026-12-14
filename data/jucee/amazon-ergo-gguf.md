# jucee/Amazon-Ergo-GGUF

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la organizacion Amazon-FMR) con 1,1 billones de parametros totales y unos 55 mil millones de parametros activos por token. Este repositorio concreto, `jucee/Amazon-Ergo-GGUF`, es una redistribucion en formato GGUF del modelo base `Amazon-FMR/Ergo`, publicada por el usuario jucee y optimizada para ejecutarse en Apple Silicon mediante la aplicacion Jucee (Metal, macOS 15 o superior), incluyendo despliegue distribuido entre varios Macs.

La relevancia del modelo radica en su escala: es un MoE de clase trillonaria pensado para generacion de texto conversacional, con pesos nativos en MXFP4 que permiten empaquetados compactos sin re-cuantizacion. El repositorio ofrece tres niveles de cuantizacion (Pure, Fresh y Squeezed) que van desde 583 GiB hasta 326 GiB de descarga, ademas de un drafter de decodificacion especulativa (Ergo-DSpark) para acelerar la inferencia.

El modelo es exclusivamente de texto (sin encoder de vision) y su licencia es la Amazon Ergo Open Weights License, que no es una licencia de codigo abierto estandar y debe revisarse antes de cualquier uso comercial. La informacion disponible no detalla la composicion del dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; pesos de expertos enrutados en MXFP4 nativo |
| Parametros totales | 1.105.550.933.760 (aprox. 1,1 billones) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | Hasta 128K evaluado en los benchmarks del repositorio (contexto maximo no confirmado en la model card) |
| Tipos de cuantizacion | MXFP4 (Pure), IQ2_XXS + MXFP4 + Q8_0 denso (Fresh), IQ2_XXS + Q2_K + Q8_0 denso (Squeezed), BF16 denso (build heredado) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (licencia "other", no estandar de codigo abierto) |
| Formato de pesos | GGUF (multi-shard); modelo base en safetensors MXFP4 |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones activos, lo que implica un ratio de activacion de aproximadamente el 5 %. La model card menciona expertos enrutados (routed experts) con pesos nativos en MXFP4, expertos compartidos (shared experts), capas densas iniciales y proyecciones de atencion preservadas en BF16/F32 en los empaquetados de mayor calidad. El repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable en este repositorio no esta en el modelo en si, sino en el empaquetado: el tier Pure repaqueta los pesos MXFP4 de forma sin perdida, y los tiers Fresh y Squeezed combinan cuantizaciones IQ2_XXS y Q2_K en los expertos con proyecciones densas en Q8_0. Ademas, se incluye decodificacion especulativa mediante el drafter Ergo-DSpark (Q8_0, 3,32 GiB), donde el modelo objetivo verifica cada token propuesto, garantizando que la salida sea identica a la decodificacion sin drafter.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: los benchmarks del repositorio miden prefill y decode tanto en prosa como en codigo.
- Procesamiento de contextos largos: evaluado hasta 128K tokens.
- Decodificacion especulativa integrada mediante Ergo-DSpark para acelerar la generacion.
- Despliegue distribuido entre varios Macs con Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no soportado (modelo exclusivamente de texto).

## Casos de uso

- Inferencia local en Apple Silicon de gran escala: un equipo con 256 GB o varios Macs en cluster pueden ejecutar un MoE trillonario sin GPUs de datacenter, usando los tiers Squeezed o Fresh con streaming desde SSD.
- Asistencia conversacional de contexto largo: con ventana de hasta 128K tokens, el modelo puede mantener conversaciones multi-turno con historiales extensos o documentos largos en memoria.
- Generacion de codigo en local: los benchmarks de decode en codigo (hasta 45,4 tok/s con DSpark en el tier Squeezed) lo hacen viable para autocompletado y generacion de funciones en un entorno de desarrollo privado.
- Procesamiento de documentos extensos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo que superan los 64K tokens, aprovechando el prefill de 400-600 tok/s.
- Prototipado e investigacion de MoE a gran escala: el repositorio permite estudiar el comportamiento de un modelo de 1,1T de parametros en hardware de consumo profesional sin acceso a clusters de GPU.
- Despliegue en clúster de estudio pequeño: dos o tres Macs Studio conectados por Thunderbolt 5 permiten servir el modelo con Tensor Parallelism para equipos de investigacion con presupuesto limitado.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres tiers (MXFP4 sin perdida, IQ2_XXS+MXFP4, IQ2_XXS+Q2_K) permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de velocidad de inferencia del propio repositorio (no hay resultados de calidad tipo MMLU, HumanEval o GSM8K). Medido en Mac Studio M5 Ultra (256 GB) + MacBook Pro M5 Max (128 GB) con Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA, KV cache en frio y 128 tokens de salida:

| Contexto | Prefill prosa / codigo (tok/s) | Decode simple (tok/s) | Decode con DSpark Q8 prosa / codigo (tok/s) |
|---|---|---|---|
| 8K | 612 / 592 | 18,6 | 24,3 / 32,7 |
| 32K | 464 / 548 | 18,3 | 45,8 / 35,4 |
| 64K | 465 / 428 | 17,0 | 18,8 / 36,0 |
| 128K | 418 / 351 | 15,2 | 39,0 / 30,3 |

Promedios del build BF16 denso original entre 8K y 128K: 485 tok/s de prefill, 17,3 tok/s de decode simple y 32,8 tok/s con DSpark. El tier Squeezed con dense Q8_0 alcanza 25,6-25,9 tok/s de decode simple (+35 % frente al BF16 denso) y 42,3 tok/s de media con DSpark a 128K. En un unico Mac Studio de 256 GB con streaming desde SSD, el tier Fresh rinde 5,1-5,7 tok/s de decode simple y 65-67 tok/s de prefill a 8K.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: Pure 575 GiB en memoria (768 GB+ entre varios Macs o 128 GB+ con streaming SSD); Fresh 420,92 GiB (512 GB, o 512 GB+ distribuidos, o 128 GB+ con streaming); Squeezed 318,54 GiB (512 GB, o 384 GB+ distribuidos, o 64 GB+ con streaming). Hay que sumar contexto y KV cache.
- GPU recomendadas: el repositorio esta orientado a Apple Silicon (M5 Ultra, M5 Max) con Metal; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere memoria unificada de Apple Silicon de 64 GB o mas solo con streaming desde SSD, y 256-768 GB para ejecucion completamente residente.
- Opciones de despliegue: aplicacion Jucee (macOS 15+, Apple Silicon) con soporte de multiples Macs; el repositorio incluye un joiner de shards (`ds4-gguf-join`) para el checkout de codigo fuente. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; decode de 15-26 tok/s sin drafter y hasta 45 tok/s con DSpark en configuracion de dos Macs; 5-6 tok/s con streaming desde SSD en un solo equipo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de escala trillonaria) ni resultados de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no estandar: la Amazon Ergo Open Weights License no es una licencia de codigo abierto reconocida; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial o redistribucion.
- Modelo exclusivamente de texto: no dispone de encoder de vision ni capacidades multimodales.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se documentan mitigaciones especificas.
- Requisitos de hardware extremos: incluso el tier mas compacto necesita 318 GiB en memoria o streaming desde SSD, lo que limita su uso a equipos Apple de gama alta o clusters.
- Dependencia del ecosistema Jucee: el repositorio esta empaquetado y probado para la aplicacion Jucee; no se documenta compatibilidad con otros runners GGUF.
- Sin datos de calidad publicados: no hay benchmarks de MMLU, HumanEval o similares en la informacion disponible, por lo que el rendimiento real en tareas de razonamiento no esta verificado de forma independiente.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El rendimiento con DSpark depende del drafter y del contexto; los datos muestran variabilidad notable entre contextos (por ejemplo, 18,8 tok/s a 64K frente a 45,8 tok/s a 32K).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Amazon-Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter Ergo-DSpark: https://huggingface.co/jucee/Amazon-Ergo-DSpark
- Drafter original: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Aplicacion Jucee: https://jucee.ai
- Instalador: https://jucee.ai/install.sh
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
- Receta de conversion: https://github.com/bitnautlabs/jucee/blob/main/recipes/ergo-q2-dense-q8.sh
