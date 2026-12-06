# alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario alesha-pro. Se trata de una variante MoE (mixture of experts) de 35B parametros totales con aproximadamente 3B activos por token, sobre la que se ha aplicado una tecnica de "abliteration" mediante un vector de control que reduce drásticamente la tasa de rechazo del modelo original. La cuantizacion propietaria GSQ-RCO permite comprimir el modelo a 14,03 GB (3,25 bits por peso) manteniendo la ventana de contexto completa de 256K tokens con KV cache en int8 sobre una única RTX 3090.

El modelo se distribuye exclusivamente mediante el motor de inferencia Strata, un fork mantenido por el propio autor (alesha-pro/Strata), que implementa decodificacion especulativa DFlash 2, gestion de expertos residentes en VRAM y batching continuo. La propuesta principal es ofrecer un rendimiento superior al de una cuantizacion UD-Q4_K_XL de 23 GB ocupando solo 14 GB, con los 10.240 expertos del modelo cargados integramente en una GPU de consumo. El repositorio base de la cuantizacion es ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, sobre el que se anade el vector de control de rechazo.

La licencia declarada es Apache 2.0 y el pipeline es text-generation. El modelo base Qwen4-35B-A3B es una arquitectura MoE de la familia Qwen4, aunque la informacion proporcionada no detalla la composicion exacta de la arquitectura mas alla de los parametros totales y activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35B (79.872 en safetensors del repo, segun dato real) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 256K tokens (con KV cache int8) |
| Tipos de cuantizacion | GSQ-RCO-IQ3_XXS (3,25 bpw, 14,03 GB); GSQ-RCO-IQ3_S (15,11 GB); n-gram table IQ4_NL; DFlash 2 drafter q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-parte: 00001-of-00002) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parametros totales y aproximadamente 3B activos por token, distribuidos en 10.240 expertos segun la model card (referencia a "10.240/10.240 experts resident"). La cuantizacion GSQ-RCO es una tecnica propietaria del autor que combina cuantizacion de pesos a 3,25 bits por peso con una tabla n-gram mapeada en RAM de 11 GB y un drafter de decodificacion especulativa DFlash 2 preempaquetado. El motor Strata implementa la geometria q4_lite y una ventana maxima de 64 tokens (STRATA_WINDOW_MAX_T=64) para el calculo.

Sobre el modelo cuantizado se aplica una tecnica de abliteration mediante un vector de control (qwen4-35b-a3b-cvec-nht.gguf) en modo project sobre las capas 1 a 39, con escala 1.0. Este vector se activa por peticion mediante el parametro experimental_speed_projection, permitiendo alternar entre el modelo stock y la version sin censura en el mismo servidor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento configurable mediante reasoning_effort (valores "off" y "xhigh" documentados).
- Razonamiento matematico y cientifico de nivel competitivo (resultados en AIME25 y GPQA-Diamond).
- Generacion de codigo, con evaluacion en LiveCodeBench v6.
- Capacidades de agente y tool calling a traves de la API compatible con OpenAI (/v1/chat/completions).
- Batching continuo con hasta 48 slots concurrentes en configuracion de 2 GPU.
- Modo sin censura conmutable por peticion mediante vector de control (tasa de rechazo del 1,2% en JailbreakBench).
- Contexto largo efectivo de 256K tokens con KV cache int8.
- Decodificacion especulativa DFlash 2 para acelerar la generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia de contexto largo en una sola GPU de consumo: con 256K tokens de contexto y KV cache int8, el modelo permite procesar documentos extensos, bases de codigo completas o historiales de conversacion largos en una unica RTX 3090, algo inviable con cuantizaciones de mayor tamano que requieren dos GPU.
- Servicio de chat con batching en produccion: la configuracion de 2x RTX 3090 con batching continuo alcanza 1.026 tok/s con 48 slots concurrentes, adecuada para desplegar un endpoint de atencion al cliente o asistente interno con multiples usuarios simultaneos.
- Generacion de codigo asistida: el modelo puntua 71,24 en LiveCodeBench v6 y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD o IDE como asistente de completado y refactorizacion con contexto de repositorio completo.
- Razonamiento matematico y cientifico: los resultados de 95,00 en AIME25 y 87,54 en GPQA-Diamond lo hacen util para tutoria automatica, verificacion de demostraciones o generacion de problemas resueltos en entornos educativos.
- Investigacion sobre alineacion y seguridad: la posibilidad de conmutar el vector de control por peticion permite comparar el comportamiento stock frente al abliterado en el mismo servidor, util para estudiar tasas de rechazo, sesgos y robustez frente a jailbreaks.
- Evaluacion de tecnicas de cuantizacion: al publicarse comparativas de perplejidad (8,369 frente a 8,538 de UD-Q4_K_XL) y de rendimiento en benchmarks entre variantes IQ3_XXS e IQ3_S, el modelo sirve como banco de pruebas para estudiar el impacto de la cuantizacion agresiva en modelos MoE.
- Despliegue en entornos con restricciones de VRAM: con 14,03 GB de pesos y expertos residentes al 100%, cabe en GPU de 24 GB junto con el KV cache, lo que permite montar un servidor de inferencia local sin hardware de datacenter.

## Benchmarks y rendimiento

| Quant | Tamano | PPL (quant_quality.py) | AIME25 / GPQA-D / LCB v6 (Rec.) | 256K en 1x RTX 3090 |
|---|---:|---:|---|---|
| UD-Q4_K_XL (referencia) | 23,00 GB | 8,538 | no disponible | requiere 2x 3090 |
| GSQ-RCO-IQ3_XXS | 14,03 GB | 8,369 | 95,00 / 87,54 / 71,24 (99,6%) | si, int8 KV + DFlash 2 |
| GSQ-RCO-IQ3_S | 15,11 GB | 8,539 | 94,33 / 86,20 / 72,19 (99,1%) | si, int8 KV + DFlash 2 |

Rendimiento de throughput medido en RTX 3090 a reloj de stock (350 W, sin overclock): 265-1.004 tok/s en configuracion de una GPU con flujo unico, y 506-1.026 tok/s con batching continuo en 2x RTX 3090 (967 tok/s con 32 slots, 1.026 tok/s con 48 slots). Los datos de AIME25, GPQA-Diamond y LiveCodeBench v6 proceden de ISTA-DASLab. No se han publicado resultados de benchmarks del modelo base sin cuantizar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,03 GB de pesos (IQ3_XXS) o 15,11 GB (IQ3_S), mas KV cache int8 para 256K tokens y la tabla n-gram de 11 GB mapeada en RAM.
- GPU recomendadas: RTX 3090 (sm86) como plataforma de referencia y validacion; el motor soporta tambien sm89 (RTX 4090) y sm120 (RTX 5090) mediante CMAKE_CUDA_ARCHITECTURES.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con los 10.240 expertos residentes al 100% y sin offload.
- Opciones de despliegue: exclusivamente mediante el motor Strata (fork alesha-pro/Strata), con ramas qwen4-max-sm86 (una GPU, flujo unico) y qwen4-ultimate-sm86 (una o dos GPU, batching continuo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 265-1.004 tok/s en una RTX 3090; 506-1.026 tok/s en 2x RTX 3090 con batching.
- Requisitos de software: Python 3.10 o superior con numpy y regex, CMake, Ninja y CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO Uncensored (este) | 35B totales / ~3B activos | 256K | 8,369 (IQ3_XXS) | Apache 2.0 | GGUF + motor Strata |
| Qwen4-35B-A3B GSQ-RCO (ISTA-DASLab, sin vector) | 35B totales / ~3B activos | 256K | 8,369 (IQ3_XXS) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B UD-Q4_K_XL | 35B totales / ~3B activos | 256K (requiere 2x 3090) | 8,538 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B stock (BF16) | 35B totales / ~3B activos | 256K | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar. La diferencia principal entre este modelo y el de ISTA-DASLab es la presencia del vector de control de rechazo, que reduce la tasa de rechazo del 96,9% al 0,0% en el conjunto harmful-train y del 81,7% al 1,2% en JailbreakBench, sin modificar los pesos.

## Limitaciones y advertencias

- La abliteration elimina las salvaguardas de rechazo del modelo: la tasa de rechazo cae al 0,0-1,2% en conjuntos de prompts daninos, lo que implica un riesgo elevado de generar contenido nocivo si se despliega sin moderacion externa.
- El modelo solo es ejecutable con el motor Strata; no hay soporte documentado para llama.cpp, vLLM, Ollama ni otros runners, lo que limita la portabilidad y anade dependencia de un fork mantenido por un unico autor.
- El proceso de despliegue exige pasos manuales (split del GGUF, empaquetado con iq_pack.py) y compilacion del motor con flags especificos de arquitectura CUDA.
- No se dispone de informacion sobre los idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks publicados se centran en razonamiento y codigo, no en fidelidad factual.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del vector de control y del motor Strata deberia verificarse de forma independiente.
- El rendimiento medido corresponde a RTX 3090 a reloj de stock; en otras GPU los valores de throughput pueden diferir y no estan documentados.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Strata: https://github.com/alesha-pro/Strata
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
