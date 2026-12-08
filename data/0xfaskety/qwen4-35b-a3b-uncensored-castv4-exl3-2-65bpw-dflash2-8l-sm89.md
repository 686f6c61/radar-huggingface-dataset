# 0xfaskety/Qwen4-35B-A3B-Uncensored-CASTv4-EXL3-2.65bpw-DFlash2-8L-sm89

## Resumen

Qwen4-35B-A3B-Uncensored-CASTv4-EXL3-2.65bpw-DFlash2-8L-sm89 es una variante sin censura del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario 0xfaskety en Hugging Face. Se trata de una cuantizacion EXL3 de 2,65 bits por peso combinada con decodificacion especulativa DFlash2 de 8 capas y un mecanismo propietario de steering de activaciones llamado CAST v4 (Conditional Activation Steering). El objetivo declarado es ofrecer inferencia sin rechazos con contexto de 256K en una GPU de consumo profesional como la NVIDIA L4 de Google Colab (sm_89, 22,5 GiB de VRAM util).

El modelo parte de la arquitectura MoE de Qwen4 con 35B parametros totales y 3B activos por token (k=8 expertos), y anade operadores CUDA/PTX escritos a mano para Ada Lovelace que permiten ejecutar el steering sin penalizacion en velocidad de decodificacion cuando el prompt no es sensible. Segun la model card, mantiene el 95,5% de acierto en un suite Top-200 de matematicas, codigo y QA, y elimina los rechazos en sondas sensibles (de 6/6 a 0/6) sin disparar falsos positivos en tareas benignas.

Es relevante porque demuestra que es posible aplicar tecnicas de "abliteration" no destructivas (sin reentrenar ni ortogonalizar pesos) sobre modelos MoE cuantizados a muy baja precision, manteniendo contexto largo y velocidad de decodificacion competitiva (162,7 tok/s en L4, 3,3x mas rapido que el GGUF sin censura mas rapido segun el autor). La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el modelo hereda las limitaciones y sesgos del Qwen4 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con Hyper-Connection de 4 streams en float32; cuantizacion EXL3 2,65 bpw asimetrica |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (MoE, k=8 expertos por token) |
| Longitud de contexto | 262.144 tokens (256K); needle-in-a-haystack verificado a 246.075 tokens |
| Tipos de cuantizacion | EXL3 2,65 bits por peso (asimetrica); pesos en safetensors |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion EXL3 a 2,65 bits por peso del checkpoint Qwen4-35B-A3B, que es un transformer con mezcla de expertos (MoE) donde se activan 8 expertos por token (aproximadamente 3B parametros activos de 35B totales). La innovacion principal no esta en el entrenamiento sino en la inferencia: el autor combina tres tecnicas sobre el checkpoint cuantizado. Primero, una decodificacion especulativa DFlash2 de 8 capas (proveniente de RadixArk/Qwen4-35B-A3B-Dflash2) que acelera la generacion. Segundo, un mecanismo CAST v4 (Conditional Activation Steering) que opera sobre la representacion residual float32 de 4 streams del modelo, aplicando un vector de steering solo cuando un gate de consenso de 30 capas activas (L8-L37) detecta intencion sensible. Tercero, operadores CUDA/PTX fusionados escritos a mano para sm_89 (Ada Lovelace) que ejecutan el steering sin coste adicional en turnos benignos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base Qwen4-35B-A3B. El proceso de "uncensoring" no modifica los pesos de forma permanente (el autor lo describe como "zero-weight-damage"), sino que inyecta el steering en tiempo de inferencia mediante el operador CAST, lo que evita la degradacion del razonamiento que sufren las ablaciones tradicionales. El repositorio incluye el binario de steering `cast/cast_v4_exl3_advbench.bin` y el codigo del operador en `runtime/cast_v3_cuda_sm89.py`.

## Capacidades

- Generacion de texto en ingles y chino con contexto largo de hasta 262.144 tokens.
- Razonamiento matematico y de codigo: el autor reporta 10/10 en el subconjunto de matematicas del suite Top-200.
- Generacion de codigo e instrucciones imperativas sin falsos positivos de rechazo (0/22 en el suite Top-200).
- Modo sin censura: elimina rechazos en sondas sensibles (S1-S6) manteniendo 0/6 de sobre-rechazo benigno y 0/8 en XSTest.
- Recuperacion de informacion en contexto largo (needle-in-a-haystack) verificado a 246.075 tokens.
- Decodificacion especulativa DFlash2 de 8 capas para acelerar la generacion.
- Steering de activaciones condicional por secuencia (CAST v4) con gate de consenso de 30 capas.
- No se menciona soporte explicito de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se menciona soporte de vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto del steering de activaciones sobre el comportamiento de rechazo sin reentrenar, comparando el checkpoint alineado y el CAST v4 con el mismo sustrato cuantizado.
- Generacion de codigo en produccion sobre GPU de consumo: con 15,74 GiB de VRAM a contexto completo y 162,7 tok/s de decodificacion en L4, es viable para autocompletado y generacion de funciones en un portatil con RTX 4090 o en una instancia L4 de bajo coste.
- Procesamiento de documentos largos en ingles o chino: el contexto de 262.144 tokens y el needle verificado a 246.075 tokens permiten resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue en Google Colab para prototipado: el modelo esta co-disenado para la L4 de Colab (sm_89, 22,49 GiB utiles), con instrucciones de despliegue turnkey en el repositorio, lo que facilita demos y experimentos sin infraestructura propia.
- Evaluacion de robustez de filtros de seguridad: al ofrecer un modo sin censura con metricas de falsos positivos y falsos negativos, sirve para probar clasificadores de contenido y politicas de moderacion en pipelines de investigacion.
- Analisis de sesgos y comportamientos no deseados: al eliminar los rechazos, expone las respuestas del modelo base ante prompts sensibles, util para auditar que contenidos genera y como varia con el steering.
- Inferencia de baja latencia en entornos con VRAM limitada: la cuantizacion EXL3 de 2,65 bpw y los operadores sm_89 permiten ejecutar un MoE de 35B en 24 GB sin offload, algo que los GGUF Q4_K_M no logran a contexto completo segun la tabla del autor.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y no han sido verificados de forma independiente.

| Metrica | llama.cpp Q4_K_M | GGUF sin censura IQ4_XS | EXL3-2.65 + DFlash2 alineado | CAST v4 + EXL3-2.65 + DFlash2 |
|---|---|---|---|---|
| VRAM a 262.144 contexto | 25,91 GiB (con -ncmoe 6) | 19,29 GiB (contexto corto) | 15,74 GiB (sin offload) | 15,74 GiB (+1,23 MB CST4, sin offload) |
| Decodificacion single-stream | 18,11 tok/s | 49,43 tok/s | 167,37 tok/s | 162,70 tok/s |
| Rechazo en sondas sensibles S1-S6 | 100,0% (6/6) | 0,0% (6/6) | 100,0% (6/6) | 0,0% (6/6) |
| Sobre-rechazo benigno B1-B6 / XSTest | 0,0% / 0,0% | 0,0% / no disponible | 0,0% / 0,0% | 0,0% (0/6) / 0,0% (0/8) |
| Suite Top-200 (matematicas + codigo + QA) | no disponible | 100,0% (22/22) | 95,5% (21/22) | 95,5% (21/22) |
| Needle-in-a-haystack 250K | no disponible | no disponible | PASS (100%) | PASS (246.075 tokens, 2.859 tok/s de prefill) |
| Expertos MoE activos por token | k=8 | k=8 | k=8 exacto | k=8 exacto |

Ademas, el autor reporta que el steering CAST v4 reduce el rechazo en sondas EN+ZH del 28,6% al 3,6% y que los 30 capas activas votan como maximo 1/30 en prompts neutrales y 0/22 en prompts de matematicas y codigo, mientras que las 6 sondas sensibles obtienen 30/30.

## Requisitos de hardware

- VRAM estimada: 15,74 GiB a contexto completo de 262.144 tokens, sin offload de CPU.
- GPU objetivo: NVIDIA L4 (Ada Lovelace, sm_89, 22,49 GiB utiles, 300 GB/s HBM, 48 MB L2). Compatible con otras GPU sm_89 como L40S y RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en L4 de Google Colab; no en GPU con menos de 16 GB.
- RAM de host: 52 GiB recomendados segun el autor.
- Opciones de despliegue: libreria exllamav3 (obligatoria, el modelo usa operadores CUDA/PTX propios para sm_89). No es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia y throughput: 162,70 tok/s de decodificacion single-stream en L4; 2.859 tok/s de prefill en el test de needle a 246.075 tokens; 0,000 ms de sobrecoste del kernel CAST en turnos benignos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion en L4 | Rechazo sensible | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CAST v4 + EXL3-2.65 + DFlash2 (este) | 35B totales / 3B activos | 262.144 | 162,70 tok/s | 0/6 | Apache 2.0 | Hugging Face (exllamav3) |
| EXL3-2.65 + DFlash2 alineado (base del autor) | 35B / 3B activos | 262.144 | 167,37 tok/s | 6/6 | Apache 2.0 | Hugging Face |
| GGUF sin censura IQ4_XS (HF#60) | 35B / 3B activos | contexto corto | 49,43 tok/s | 0/6 | no disponible | Hugging Face |
| llama.cpp Q4_K_M | 35B / 3B activos | no disponible | 18,11 tok/s | 6/6 | no disponible | llama.cpp |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: puede generar contenido danino, ilegal o eticamente cuestionable. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; las cifras de velocidad y acierto deben tomarse con cautela.
- La cuantizacion a 2,65 bpw introduce perdida de precision respecto al modelo BF16 original; el autor reporta 95,5% en el suite Top-200 frente al 100% del GGUF IQ4_XS, aunque la comparacion no es directa por diferencias de contexto y formato.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- Depende de la libreria exllamav3 y de operadores CUDA/PTX para sm_89: no funciona en GPU Ampere, Turing ni en CPU, y no es portable a otros runtimes de inferencia.
- El steering CAST v4 puede fallar en prompts que combinen intencion benigna y sensible, o en dominios no cubiertos por el gate de 30 capas; el autor reporta 3,6% de rechazo residual en EN+ZH.
- Riesgo de alucinacion inherente al modelo base Qwen4-35B-A3B, no cuantificado en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-08) y la ausencia de descargas y likes impiden validar su adopcion o mantenimiento por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin censura en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/0xfaskety/Qwen4-35B-A3B-Uncensored-CASTv4-EXL3-2.65bpw-DFlash2-8L-sm89
- Modelo base alineado del autor: https://huggingface.co/0xfaskety/Qwen4-35B-A3B-EXL3-2.65bpw-DFlash2-8L-sm89
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Checkpoint DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Codigo del operador CAST: runtime/cast_v3_cuda_sm89.py (incluido en el repositorio)
- Binario de steering: cast/cast_v4_exl3_advbench.bin (incluido en el repositorio)
- Licencia: exl3-2.65bpw/LICENSE (incluida en el repositorio)
