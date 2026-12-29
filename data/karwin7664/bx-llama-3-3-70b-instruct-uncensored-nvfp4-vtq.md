# karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ es una conversion cuantizada a GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) de Llama-3.3-70B-Instruct de Meta. La publica el usuario karwin7664 y esta pensada para ejecutarse con BlackwellXceed-Dense (bxd), el motor de inferencia nativo para GPUs Blackwell del ecosistema CUDAXceed, con soporte de decodificacion especulativa mediante un drafter empaquetado basado en Llama-3.2-1B-Instruct en NVFP4.

El modelo resuelve el problema de desplegar un transformer denso de 70B en precision FP4 nativa (formato NVFP4, E2M1) sobre hardware Blackwell (sm_100a/103a/120a/121a), y ofrece ademas una variante hibrida "Win32G" que combina atencion y cabeza en NVFP4 con las capas FFN en VTQ_T3 para caber en una unica RTX 5090 de 32 GB. La relevancia actual reside en que demuestra un flujo completo de cuantizacion sin calibracion (VTQ 1.0 GGUF v3) con verificacion en silicio real y checksums.

La arquitectura subyacente es la de Llama-3.3-70B-Instruct (transformer denso), pero en esta ficha los datos de arquitectura, contexto e idiomas deben considerarse no disponibles salvo los que aparecen en la model card y las etiquetas; no se infieren pesos ni VRAM a partir del recuento de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Llama-3.3-70B-Instruct); etiqueta de libreria: blackwellxceed-dense |
| Parametros totales | No disponible (etiqueta "70B" en el ID; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso indica `--ctx 16384` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; hibrido Win32G (NVFP4 en atencion/cabeza + VTQ_T3 en FFN); companion en NVFP4 |
| Idiomas soportados | No disponible (verificacion mencionada: EN + KO) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF v3 (artefactos con SHA256SUMS.txt) |

Detalle de artefactos incluidos:

| Archivo | Formato / precision | Tamano | GPU recomendada |
|---|---|---:|---|
| `llama3_3_70b_instruct_uncensored_nvfp4.gguf` | NVFP4 nativo Blackwell (FP4 E2M1) | 36,97 GiB | RTX PRO 6000 96 GB / B200 / hibrido PCIe 32 GB |
| `llama3_3_70b_instruct_uncensored_win32g_nvfp4_vtq.gguf` | Hibrido Win32G: NVFP4 en atencion/cabeza + VTQ_T3 en FFN | 27,95 GiB | 1x RTX 5090 32 GB (100 % en VRAM) + companion |
| `llama3_2_1b_instruct_nvfp4.gguf` | Companion Llama-3.2-1B-Instruct NVFP4 nativo | 671 MiB | Drafter empaquetado para decodificacion especulativa |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base ni del proceso de abliteration; unicamente indica que los pesos derivan de huihui-ai/Llama-3.3-70B-Instruct-abliterated, es decir, un Llama-3.3-70B-Instruct al que se ha aplicado abliteration para eliminar direcciones de rechazo. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion y ejecucion: conversion directa a GGUF v3 con NVFP4 (FP4 E2M1) para aprovechar los Tensor Cores de Blackwell, uso de VTQ 1.0 (cuantizador vectorial/lattice sin calibracion) para las capas FFN en la variante Win32G, y decodificacion especulativa con un drafter Llama-3.2-1B-Instruct en NVFP4 empaquetado. La integridad se verifica con checksums y pruebas de generacion coherente en EN y KO mas verificacion especulativa sin perdida sobre hardware fisico. Existen forks compatibles para Ada Lovelace (puente NVFP4 a FP8 QMMA) y Hopper (WGMMA W4A8-FP8).

## Capacidades

- Generacion de texto y seguimiento de instrucciones (herencia Instruct de Llama-3.3-70B-Instruct).
- Modo "uncensored": la abliteration reduce los rechazos del modelo base; no se garantiza una politica de contenido concreta.
- Decodificacion especulativa soportada mediante drafter companion Llama-3.2-1B-Instruct en NVFP4.
- Ejecucion nativa en FP4 sobre Blackwell (sm_100a/103a/120a/121a) con el motor `bxd`; ejecucion compatible en Ada y Hopper mediante forks del ecosistema CUDAXceed.
- Capacidades multilingues: no disponibles como lista; la verificacion descrita menciona generacion coherente en ingles y coreano.
- Tool calling, function calling y uso en agentes: no documentados en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia de 70B en una unica RTX 5090: la variante Win32G ocupa 27,95 GiB y cabe en los 32 GB de la tarjeta, lo que permite servir un modelo de clase 70B en un PC de trabajo sin recurrir a offload a CPU.
- Servidor local con contexto amplio: el ejemplo de arranque indica `--ctx 16384`, adecuado para resumenes de documentos y conversaciones multi-turno en entornos on-premise.
- Aceleracion de generacion con decodificacion especulativa: el companion de 1B (671 MiB) actua como drafter y el autor reporta E[tau] de 5,61 en codigo y 6,89 en estructurados como objetivo de verificacion.
- Despliegue en Blackwell de centro de datos: con la variante NVFP4 completa (36,97 GiB) sobre B200, RTX PRO 6000 96 GB o configuracion hibrida PCIe de 32 GB, para cargas batch de generacion.
- Evaluacion de modelos sin censura: el modelo resulta util en investigacion de sesgos y seguridad, donde se necesita medir el comportamiento de un modelo abliterated frente al Instruct original.
- Integracion en pipelines CUDA personalizados: el ecosistema CUDAXceed permite compilar para distintas arquitecturas (Blackwell, Hopper, Ada) y reutilizar los mismos pesos cuantizados cambiando el fork de ejecucion.
- Generacion de codigo y tareas tecnicas asistidas: el perfil Instruct y la decodificacion especulativa orientada a codigo (E[tau] reportado en el conjunto de pruebas de codigo) permiten uso interactivo en IDE, aunque sin garantias de benchmarks publicados.

## Benchmarks y rendimiento

La model card solo publica datos de rendimiento de la configuracion de ejecucion y del drafter; no hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Configuracion | Conjunto de pruebas | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (Win32G NVFP4-VTQ + Companion) sobre 1x RTX 5090 32 GB | sparkDash EN + sparkDash-KO | 0.0 / 0.7 | No disponible (se indica "Full-VRAM Native FP4 + VTQ") | E[tau] objetivo: 5,61 (codigo) / 6,89 (estructurado), verificado sobre V100 32 GB |

No se han publicado resultados de benchmarks de calidad del modelo en la informacion disponible.

## Requisitos de hardware

- Variante completa NVFP4: 36,97 GiB de pesos; requiere RTX PRO 6000 de 96 GB, B200 o configuracion hibrida PCIe de 32 GB.
- Variante Win32G NVFP4-VTQ: 27,95 GiB de pesos; cabe en una RTX 5090 de 32 GB con el modelo completo en VRAM, mas el companion de 671 MiB.
- Drafter companion: 671 MiB adicionales en NVFP4.
- GPU soportadas por arquitectura: Blackwell nativo (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/103a/120a/121a); Hopper (H100 SXM5/PCIe/NVL, H200, GH200, sm_90a) con puente W4A8-FP8; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89) con puente NVFP4 a FP8 QMMA; el hub CUDAXceed cubre sm_61..sm_121a.
- Opciones de despliegue: motor `bxd` de BlackwellXceed-Dense, forks CUDAXceed, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed y herramientas VTQ. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles mas alla de las cifras de E[tau] indicadas; no se publican tok/s concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ | 70B (no verificado) | No disponible (ejemplo: 16k) | Solo E[tau] de decodificacion especulativa | llama3.3 | Hugging Face, 1691 descargas, 0 likes |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | No disponible | No disponible | llama3.3 | Hugging Face (modelo base) |
| Llama-3.3-70B-Instruct (Meta) | 70B | No disponible | No disponible en esta ficha | llama3.3 | Hugging Face |
| Llama-3.2-1B-Instruct (unsloth, drafter) | 1B | No disponible | No disponible | licencia Llama 3.2 (no verificada aqui) | Hugging Face |

La comparativa de rendimiento entre alternativas no esta disponible porque la model card no incluye resultados de benchmarks de calidad.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: se han eliminado los mecanismos de rechazo, por lo que puede producir contenido que el Llama-3.3-70B-Instruct original rechazaria; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o alucinacion; la abliteration puede degradar la adherencia a instrucciones de seguridad y coherencia en temas sensibles.
- Licencia llama3.3: impone restricciones de uso (politica de uso aceptable de Llama 3.3); revisar antes de uso comercial.
- Idiomas: no se publica lista oficial; la verificacion se limita a EN y KO.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el; los tamanos reales son los de los ficheros GGUF listados.
- Dependencia fuerte del ecosistema CUDAXceed/bxd: no se documenta compatibilidad con motores estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Los datos de E[tau] corresponden a verificaciones sobre V100 32 GB y al objetivo de la configuracion; no hay throughput en tok/s publicado para la RTX 5090.
- Repositorio con 0 likes y 1691 descargas: proyecto de autor individual sin validacion de la comunidad; los checksums SHA256SUMS.txt deben verificarse antes de uso en produccion.
- Las etiquetas de razonamiento no se mencionan en la model card; si el modelo base las usa, no hay documentacion al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
