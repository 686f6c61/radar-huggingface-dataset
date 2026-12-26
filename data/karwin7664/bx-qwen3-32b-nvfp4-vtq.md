# karwin7664/BX-Qwen3-32B-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-NVFP4-VTQ es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parametros desarrollado originalmente por Alibaba Qwen. La publicacion corre a cargo del usuario karwin7664 y se distribuye en formato GGUF con pesos cuantizados en NVFP4 (FP4 E2M1) y una variante hibrida "Win16G" que combina attention y head en NVFP4 con el bloque FFN en cuantizacion vectorial VTQ_T3. El objetivo es ejecutar un modelo de 32X en GPUs Blackwell de consumo (RTX 50, RTX PRO 6000, DGX Spark) con los pesos residiendo integramente en VRAM.

El repositorio incluye ademas dos modelos auxiliares para decodificacion especulativa: un drafter DFlash de 5 capas y batch 16 derivado de AICP-Labs/qwen3-32b-dflash-en-zh (1,35 GiB) y un companion Qwen3-0.6B (326 MiB), ambos tambien en NVFP4. La relevancia practica reside en que el artefacto principal de 17,17 GiB o la variante de 13,14 GiB caben en tarjetas de 32 GB y 16 GB respectivamente, permitiendo inferencia de un modelo denso de 32X en hardware de escritorio con aceleracion nativa de Tensor Cores FP4.

El proyecto esta ligado a un ecosistema propio de motores de inferencia (CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense) y a la herramienta de cuantizacion VTQ 1.0. Se trata, por tanto, de un checkpoint de nicho dependiente de ese toolchain, no de un GGUF generico compatible con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-32B) |
| Parametros totales | 32.000 millones (segun modelo base; recuento de parametros no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en la linea de comandos de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativa; hibrida Win16G: NVFP4 en attention/head + VTQ_T3 en FFN |
| Idiomas soportados | no disponible (la model card cita pruebas de generacion coherente en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, segun la herramienta VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso con attention causal estandar; el checkpoint aqui publicado no modifica la arquitectura, solo la precision de los pesos. La cuantizacion se realiza con VTQ 1.0, descrito por el autor como un cuantizador vectorial/de reticulado GGUF v3 sin calibracion (calibration-free). La variante Win16G reduce el tamano del bloque FFN mediante cuantizacion vectorial VTQ_T3 mientras mantiene attention y head en NVFP4, lo que explica el salto de 17,17 GiB a 13,14 GiB.

El sistema de decodificacion especulativa usa un drafter DFlash de 5 capas con batch 16 (1,35 GiB) y, opcionalmente, un companion Qwen3-0.6B (326 MiB). El autor declara que todos los artefactos pasaron verificacion end-to-end en GPU fisica con generacion coherente en ingles y coreano y verificacion sin perdida de la decodificacion especulativa, con sumas de comprobacion en `SHA256SUMS.txt`. No se aportan datos sobre el dataset de entrenamiento del modelo base, fases de RLHF/DPO ni composicion del corpus, mas alla de lo ya publicado por Qwen para Qwen3-32B.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3-32B (capacidades heredadas del original; la model card no las detalla de forma individual).
- Decodificacion especulativa verificada sin perdida con drafter DFlash NVFP4 y companion Qwen3-0.6B.
- Ejecucion nativa en Tensor Cores FP4 sobre GPUs Blackwell (sm_120a/121a) y puente NVFP4 a FP8 (QMMA) en Ada Lovelace (sm_89).
- Idiomas: el autor cita generacion coherente en ingles y coreano; el conjunto completo de idiomas de Qwen3-32B no se detalla en el repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- No se documentan tool calling, function calling, uso de agentes ni modo thinking en esta ficha de cuantizacion; dependerian del modelo base y del motor de inferencia.

## Casos de uso

- Despliegue local en workstation Blackwell con 16 GB o 32 GB de VRAM: la variante Win16G (13,14 GiB) permite cargar el modelo completo en una RTX 5070 Ti o RTX 5080 con el drafter DFlash, sin offload a CPU. Es el escenario principal para el que fue empaquetado.
- Asistencia de codigo de baja latencia en desarrollo local: el autor reporta E[tau] de 7,08 en pruebas orientadas a codigo, lo que se traduce en varias tokens aceptadas por paso de verifica­cion y reduce la latencia percibida frente a decodificacion autorregresiva estandar.
- Generacion estructurada (JSON, plantillas, salidas tabulares): el autor reporta E[tau] de 11,59 en pruebas de estructura, el mejor valor de sus mediciones; util para pipelines que emiten salida formateada repetitiva donde el drafter acepta muchos tokens.
- Inferencia en servidor de desarrollo con API HTTP: el comando `bxd serve --ctx 32768 --port 8080` expone el modelo como servidor con 32.768 tokens de contexto, adecuado para prototipos internos y pruebas de integracion.
- Evaluacion de cuantizacion NVFP4 en investigacion: el repositorio incluye dos variantes del mismo modelo base (NVFP4 nativa y hibrida Win16G) que permiten comparar perdida de calidad frente a ahorro de VRAM en el mismo entorno.
- Validacion de pipelines de decodificacion especulativa: al incluir drafter DFlash y companion 0.6B con checksums, sirve como caso de prueba reproducible para medir tasas de aceptacion en Blackwell.
- Escenarios multilingues limitados a ingles/coreano: el autor declara verificacion E2E en ambos idiomas con vocabulario de prueba propio (`sparkDash` EN y `sparkDash-KO`).

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | `sparkDash` EN + `sparkDash-KO`, best-of-3 | 0,0 / 0,7 | no cuantificado en tok/s en la ficha | E[tau] = 7,08 (codigo) / 11,59 (estructura), verificado en V100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El throughput en tok/s figura en la model card como columna pero sin cifra numerica en el texto extractado; solo se aportan valores de E[tau] de aceptacion del drafter. Cualquier comparacion numerica con otros modelos cuantizados no esta respaldada por datos del repositorio.

## Requisitos de hardware

- VRAM para modelo principal: 17,17 GiB (NVFP4 nativa) o 13,14 GiB (hibrida Win16G NVFP4-VTQ).
- Drafter DFlash NVFP4: 1,35 GiB adicionales. Companion Qwen3-0.6B NVFP4: 326 MiB.
- Total con DFlash: aproximadamente 14,5 GiB (variante Win16G) o 18,5 GiB (variante NVFP4 nativa), sin contar margen para KV cache a 32.768 tokens.
- GPUs objetivo Blackwell: RTX 5090 32 GB (recomendada por el autor para NVFP4 nativa), RTX 5070 Ti 16 GB y RTX 5080 16 GB (recomendadas para la variante Win16G), RTX PRO 6000, DGX Spark.
- GPUs Ada compatibles via puente NVFP4 a FP8: RTX 40, L40S, RTX 6000 Ada (sm_89), segun los forks AdaXceed-Dense y AdaXceed.
- Funcionamiento en consumer GPU: si, en RTX 50 con 16 GB o 32 GB; en Ada con la ruta de conversion a FP8.
- Motores de despliegue: `bxd` (BlackwellXceed-Dense), CUDAXceed como hub unificado, forks AdaXceed-Dense y BlackwellXceed. No hay soporte declarado para llama.cpp, vLLM, TGI ni Ollama: el formato GGUF aqui es v3 con cuantizacion vectorial VTQ especifica de la herramienta del autor.
- Latencia y throughput: no disponibles en tok/s; solo se publica E[tau] del drafter (7,08 en codigo, 11,59 en estructura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| BX-Qwen3-32B-NVFP4-VTQ | 32X | 32.768 | NVFP4 nativa y hibrida VTQ_T3 en GGUF | Apache 2.0 | Requiere motores CUDAXceed/BlackwellXceed; incluye drafter |
| Qwen/Qwen3-32B (original) | 32X | no disponible en esta ficha | BF16 safetensors | Apache 2.0 | Referencia sin cuantizar; necesita ~64 GB en BF16 |
| Cuantizaciones GGUF genericas de Qwen3-32B (Q4_K_M, Q5_K_M) | 32X | depende del runtime | GGUF estandar | Apache 2.0 | Compatibles con llama.cpp/Ollama; no usan NVFP4 ni decodificacion especulativa NVFP4 |
| AICP-Labs/qwen3-32b-dflash-en-zh | no disponible | no disponible | Drafter especulativo | no disponible | Solo drafter; se incluye aquí empaquetado en NVFP4 |

No se dispone de datos numericos de rendimiento en esta ficha para comparar throughput ni calidad frente a cuantizaciones GGUF convencionales del mismo modelo base. Los datos de Qwen3-32B original se limitan a la referencia de parametros y licencia.

## Limitaciones y advertencias

- Dependencia de toolchain propietario del autor: el GGUF v3 con VTQ y NVFP4 nativa no es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible; la ejecucion requiere bxd, CUDAXceed o los forks AdaXceed/BlackwellXceed.
- Relevancia acotada al hardware: las cifras de rendimiento estan verificadas en GPUs Blackwell; en otras arquitecturas se aplican rutas de compatibilidad (puente NVFP4->FP8 en Ada) sin datos de rendimiento publicados.
- Documentacion escasa: no se especifican tasas de perdida de calidad tras cuantizacion FP4 ni comparacion numerica con el modelo base en BF16.
- Idiomas declarados limitados a pruebas en ingles y coreano; el resto del soporte multilingue de Qwen3-32B no esta verificado en este checkpoint.
- No se aportan datos de sesgos, tasas de alucinacion, benchmarks de seguridad ni evaluaciones de robustez.
- Repositorio de autor individual con 0 likes y 1915 descargas; sin proceso de revision independiente documentado. Los checksums SHA256SUMS.txt son el unico control de integridad aportado.
- Licencia Apache 2.0 heredada del modelo base; conviene verificar tambien las condiciones del drafter AICP-Labs, cuya licencia no figura en la informacion disponible.
- La ficha no confirma soporte de tool calling, agentes ni modo thinking; cualquier uso en produccion con esas capacidades debe validarse contra el motor de inferencia y el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-NVFP4-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
