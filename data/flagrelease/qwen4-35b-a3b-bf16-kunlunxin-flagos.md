# FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y video, activa aproximadamente 3.000 millones de parametros por inferencia y soporta de forma nativa una ventana de contexto de 1 millon de tokens. Su arquitectura hibrida combina atencion lineal con atencion dispersa, disenada especificamente para flujos de trabajo de agentes de largo horizonte.

La entrada `FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS` no es el modelo original, sino una adaptacion del mismo realizada por la comunidad Zhongzhi FlagOS. Se trata de una build en BF16 optimizada para el acelerador Kunlunxin P800 mediante la pila de software FlagOS, que unifica el despliegue sobre multiples chips. El repositorio incluye scripts de inferencia listos para usar y una imagen Docker de FlagOS-Kunlunxin, lo que permite poner el modelo en produccion en cuestion de minutos sobre hardware de Kunlunxin.

La relevancia de esta publicacion radica en que extiende la cobertura de despliegue del modelo desde centros de datos hasta endpoints personales y hardware no-NVIDIA, algo critico para socios industriales que necesitan integrar el modelo en su infraestructura existente. La licencia Apache 2.0 y los pesos abiertos lo hacen apto para analisis de documentos largos, bases de conocimiento empresariales y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | ~3B por inferencia |
| Longitud de contexto | 1.000.000 tokens (nativa); en esta build de despliegue se configura a 32.768 tokens |
| Tipos de cuantizacion | BF16 (esta build); la familia FlagOS incluye variantes W4A16, W8A8 y W4A8 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina mecanismos de atencion lineal con atencion dispersa. Esta combinacion busca reducir el coste computacional en secuencias largas manteniendo la calidad de recuperacion de informacion, lo que habilita la ventana de contexto de 1 millon de tokens. El modelo es nativamente multimodal: procesa texto, imagen y video dentro del mismo espacio de representacion. Con 56.800 millones de parametros totales y solo 3.000 millones activos por token, el coste de inferencia se mantiene bajo en relacion con la capacidad total del modelo.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO). La model card menciona que la build de FlagOS ha sido validada comparando el rendimiento de la pila FlagOS contra las pilas nativas en varios benchmarks publicos, aunque los resultados de esa validacion figuran como "Evaluating" (pendientes) en el momento de la publicacion. La build de despliegue documentada emplea vLLM 0.32.0 con un plugin especifico de FlagOS (`VLLM_PLUGINS=fl`, `USE_FLAGGEMS=1`), parser de razonamiento `qwen3`, soporte de cache SSM en float32 y configuracion de offload de CPU para el modulo "engram".

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto, imagen y video como entrada.
- Razonamiento matematico y cientifico de nivel alto (Math_500: 93.8; GPQA_Diamond: 84.85 en la build NVIDIA original).
- Comprension visual: MMBench-en 93.2 y MMStar 79.93 en la build NVIDIA original.
- Ingenieria de software: puntuacion de 61.8 en DeepSWE v1.1.
- Automatizacion de tareas y agentes: 57.9 en AutomationBench-AA.
- Modo de razonamiento (thinking mode) controlable mediante `enable_thinking` en la plantilla de chat.
- Contexto largo de hasta 1M tokens, apto para documentos extensos y flujos multi-paso.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de tool calling / function calling a traves del servidor compatible con la API de OpenAI (vLLM).

## Casos de uso

- Analisis de documentos largos: con una ventana nativa de 1M tokens, el modelo puede ingerir contratos, expedientes o informes completos sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Bases de conocimiento empresariales: combinado con un pipeline RAG, procesa consultas sobre corpus extensos en chino e ingles y puede citar pasajes concretos gracias a su contexto amplio.
- Automatizacion de tareas de agente: sus resultados en AutomationBench-AA (57.9) lo hacen adecuado para orquestar flujos multi-paso con tool calling en entornos de back-office.
- Asistencia en ingenieria de software: con 61.8 en DeepSWE v1.1, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y explicacion de errores.
- Despliegue en el borde y hardware no-NVIDIA: esta build esta optimizada para Kunlunxin P800, lo que permite servir el modelo en infraestructura alternativa a NVIDIA sin reescribir la pila de inferencia.
- Atencion al cliente multimodal: puede procesar capturas de pantalla o videos cortos enviados por el usuario junto con texto, gestionando conversaciones multi-turno con contexto largo.
- Analisis de video para monitorizacion: aunque la configuracion de referencia limita el video a 0 por prompt, el modelo soporta entrada de video y puede habilitarse para tareas de inspeccion visual.

## Benchmarks y rendimiento

Resultados publicados en la model card (build NVIDIA original frente a build Kunlunxin-FlagOS):

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Kunlunxin-FlagOS |
|---|---|---|
| Math_500 | 93.8 | Pendiente (Evaluating) |
| GPQA_Diamond | 84.85 | Pendiente (Evaluating) |
| MMBench-en | 93.2 | Pendiente (Evaluating) |
| MMStar | 79.93 | Pendiente (Evaluating) |
| DeepSWE v1.1 | 61.8 | No disponible |
| AutomationBench-AA | 57.9 | No disponible |

La model card indica que el modelo supera a Qwen3.8-Flash-Next, Qwen3.8-27B e Inkling2 Mini en la mayoria de benchmarks evaluados, pero no se aportan las cifras concretas de esos competidores. Los resultados de la build Kunlunxin-FlagOS no estaban publicados en el momento de la ficha.

## Requisitos de hardware

- VRAM estimada para BF16: los pesos completos (56.800 millones de parametros) ocupan aproximadamente 113.7 GB en BF16, por lo que se requiere al menos una GPU con esa capacidad o tensor parallelism.
- GPU de referencia documentada: Kunlunxin P800 (una tarjeta en la configuracion de ejemplo, con `--tensor-parallel-size 1`).
- GPU NVIDIA: la build original esta pensada para A100/H100; no se documentan requisitos concretos para consumer GPU en esta entrada.
- Cabe en consumer GPU: no en BF16. Las variantes W4A16, W8A8 y W4A8 de la familia FlagOS reducen el footprint y podrian habilitar hardware mas modesto, pero no se detallan requisitos en esta ficha.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (documentado), contenedor Docker `harbor.baai.ac.cn/flagrelease-public/...`; la familia FlagOS incluye builds para T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar.
- Latencia y throughput: no disponibles. La configuracion de referencia usa `--max-num-seqs 8`, `--max-num-batched-tokens 2048` y `--gpu-memory-utilization 0.85`, con `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=7200`.
- La configuracion de referencia limita `max-model-len` a 32.768 tokens pese a la ventana nativa de 1M, y restringe a 1 imagen y 0 videos por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta entrada) | 56.8B totales / ~3B activos | 1M tokens | Apache 2.0 | MoE multimodal, build Kunlunxin |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Superado por Qwen4 en benchmarks segun la model card |
| Qwen3.8-27B | 27B (aprox.) | No disponible | No disponible | Superado por Qwen4 en la mayoria de benchmarks |
| Inkling2 Mini | No disponible | No disponible | No disponible | Superado por Qwen4 en la mayoria de benchmarks |

No se dispone de cifras detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Resultados de la build Kunlunxin pendientes: los benchmarks de esta variante figuran como "Evaluating", por lo que no hay validacion publicada de su calidad frente a la build NVIDIA.
- Limite de contexto en produccion: la configuracion de referencia recorta la ventana a 32.768 tokens, muy por debajo de los 1M nativos.
- Restricciones multimodales en la configuracion de ejemplo: 1 imagen y 0 videos por prompt, lo que limita casos de uso de video sin reconfiguracion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad.
- Sesgos: no se aporta informacion sobre sesgos conocidos ni sobre el proceso de alineacion.
- Dependencia de hardware especifico: la build esta acoplada a Kunlunxin P800 y a la pila FlagOS; migrar a otro hardware requiere usar otra variante de la familia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos originales de Qwen y de las dependencias del contenedor.
- Madurez: el repositorio tiene muy pocas descargas (50) y ningun "like", lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS
- AnythingLLM (integracion cliente): https://anythingllm.com/
- Repositorio de imagenes FlagOS: harbor.baai.ac.cn/flagrelease-public/ (referenciado en la model card)
- ModelScope: no disponible como URL directa en la informacion proporcionada (se menciona el comando `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS`)
