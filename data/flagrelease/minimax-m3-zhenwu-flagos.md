# FlagRelease/MiniMax-M3-zhenwu-FlagOS

## Resumen

MiniMax-M3-zhenwu-FlagOS es la variante de despliegue del modelo MiniMax-M3 adaptada por la comunidad Zhongzhi FlagOS para su stack de software multi-chip (FlagOS). MiniMax-M3, publicado el 1 de junio de 2026, se presenta como el primer modelo chino que combina capacidades frontier de codigo y agentes, contexto ultra-largo de 1M de tokens y multimodalidad nativa. Su innovacion principal es una arquitectura de atencion dispersa propietaria denominada MSA, que reduce el coste de computo por token a 1/20 respecto a la generacion anterior en ventanas de 1M de tokens, con una aceleracion de 9x en prefilling y 15x en decoding.

El paquete de pesos aloja 434.531.722.752 parametros (aproximadamente 434,5 mil millones) en formato safetensors con codigo personalizado, lo que lo situa en la categoria de modelos de gran escala. La model card reporta resultados destacados en SWE-Bench Pro (59,0%), por encima de GPT-5.5 y Gemini 3.1 Pro, y en OmniDocBench, donde supera tambien a Gemini 3.1 Pro. Esta variante concreta esta orientada a la ejecucion sobre aceleradores PPU-ZW810E de 96 GB mediante contenedores Docker preconfigurados con vLLM.

La relevancia actual radica en que FlagOS ofrece una capa de abstraccion "desarrolla una vez, ejecuta en cualquier sitio" sobre distintos aceleradores de IA, permitiendo desplegar un modelo de frontera sin depender exclusivamente de GPU NVIDIA. La licencia Apache 2.0 facilita su adopcion en entornos comerciales e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion dispersa propietaria MSA (tipo de modelo en el Hub: minimax_m3_vl) |
| Parametros totales | 434.531.722.752 (~434,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (la configuracion de servidor de ejemplo usa max-model-len 100000) |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con custom_code |
| Tamano del repositorio | 869,2 GB |
| Pipeline del Hub | no disponible |
| Descargas / likes | 34 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con atencion dispersa propietaria llamada MSA (MiniMax Sparse Attention). Segun la model card, en contexto de 1M de tokens el computo por token es 1/20 respecto a la generacion anterior, con 9x de aceleracion en prefilling y 15x en decoding. El modelo es nativamente multimodal, con soporte de entrada de texto e imagen, como demuestra el ejemplo de invocacion con `image_url` en base64. El tag `minimax_m3_vl` del Hub confirma la naturaleza vision-language del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el modelo emplea mezcla de expertos (MoE), aunque el elevado numero de parametros totales y la ausencia de datos de parametros activos impiden confirmarlo. La model card menciona pruebas reales de autonomia: ejecucion autonoma de casi 12 horas para reproducir un articulo premiado en ICLR y mejora de la utilizacion de un kernel FP8 GEMM del 7,6% al 71,3% en unas 24 horas (aceleracion de 9,4x).

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y matematicas: la model card reporta Math_500 de 95,8 y GPQA_Diamond de 92,42 en la variante FlagOS.
- Codigo y capacidades agenticas: SWE-Bench Pro del 59,0%, con desempeno superior a GPT-5.5 y Gemini 3.1 Pro segun el autor.
- Multimodalidad nativa: entrada de imagenes junto con texto en la API de chat completions.
- Contexto ultra-largo de hasta 1M de tokens con atencion dispersa MSA.
- Ejecucion autonoma de tareas de larga duracion (reproduccion de papers, optimizacion de kernels).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion y revision de codigo en produccion: con SWE-Bench Pro del 59,0% y contexto de 1M de tokens, el modelo puede analizar repositorios completos y proponer parches coherentes con el codigo circundante.
- Agentes autonomos de larga duracion: la model card documenta ejecuciones autonomas de casi 12 horas, lo que lo hace adecuado para tareas de investigacion reproducibles o pipelines de optimizacion iterativa.
- Procesamiento de documentos extensos con imagenes: la combinacion de multimodalidad y contexto de 1M permite extraer informacion de informes, articulos o contratos con tablas y figuras, con resultados de OmniDocBench superiores a Gemini 3.1 Pro.
- Atencion al cliente multi-turno: el contexto largo permite mantener historiales extensos de conversacion sin truncamiento, aunque el soporte multilingue se limita a chino e ingles.
- Optimizacion de kernels y codigo de bajo nivel: el caso documentado de mejora de utilizacion de FP8 GEMM del 7,6% al 71,3% sugiere utilidad en tareas de ingenieria de rendimiento.
- Despliegue sobre aceleradores no NVIDIA: la variante FlagOS con contenedor Docker y vLLM permite ejecutar el modelo sobre PPU-ZW810E sin reescribir la pila de inferencia.
- Razonamiento matematico y cientifico: con Math_500 de 95,8 y GPQA_Diamond de 92,42, es apto para asistencia en problemas de nivel avanzado.

## Benchmarks y rendimiento

| Metrica | MiniMax-M3-Nvidia-Origin | MiniMax-M3-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | no disponible | 95,8 |
| MMLU | no disponible | 91,66 |
| Mmbench_en | 91,4 | 90 |
| MmStar | 67,33 | 66,83 |
| GPQA_Diamond | no disponible | 92,42 |
| SWE-Bench Pro | 59,0 (dato de la model card) | no disponible |
| OmniDocBench | superior a Gemini 3.1 Pro (dato de la model card) | no disponible |

La linea base NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=4164). Las diferencias entre ambas variantes son pequenas (0,5 a 1,4 puntos en los benchmarks multimodales), lo que sugiere una consistencia razonable del stack FlagOS frente al stack nativo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 434,5 B de parametros en bfloat16, los pesos ocupan aproximadamente 869 GB, lo que exige al menos 16 aceleradores de 96 GB en tensor-parallel (la configuracion de ejemplo usa PPU-ZW810E 96 GB x 16 con tensor-parallel-size 16).
- GPU recomendadas: la model card solo documenta PPU-ZW810E de 96 GB; no se proporcionan recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, el tamano de pesos descarta cualquier GPU consumer.
- Opciones de despliegue: vLLM 0.24.0 dentro del contenedor FlagOS-Zhenwu con FlagTree 0.6.2, FlagGems 5.4.0 y plugin-FL 0.3.0; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica aceleraciones relativas de 9x en prefilling y 15x en decoding respecto a la generacion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3-zhenwu-FlagOS | ~434,5 B | 1M | Si (texto + imagen) | Apache 2.0 | Hugging Face y ModelScope |
| MiniMax-M3-Nvidia-Origin | no disponible | 1M | Si | no disponible | FlagEval (linea base) |
| GPT-5.5 | no disponible | no disponible | no disponible | propietaria | API |
| Gemini 3.1 Pro | no disponible | no disponible | no disponible | propietaria | API |
| Opus 4.7 | no disponible | no disponible | no disponible | propietaria | API |

Segun la model card, MiniMax-M3 supera a GPT-5.5 y Gemini 3.1 Pro en SWE-Bench Pro y se aproxima a Opus 4.7; en OmniDocBench supera a Gemini 3.1 Pro. No se dispone de datos suficientes para comparar parametros, contexto o licencia de los modelos propietarios.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como todo LLM de gran escala, existe riesgo en tareas factuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incluye `custom_code`, por lo que conviene revisar las condiciones del codigo personalizado antes de redistribuir.
- Hardware: la variante FlagOS esta validada exclusivamente sobre PPU-ZW810E; el despliegue en otras plataformas no esta documentado en esta ficha.
- Contexto: aunque el modelo soporta 1M de tokens, la configuracion de servidor de ejemplo limita `max-model-len` a 100000, lo que puede requerir ajuste manual para aprovechar la ventana completa.
- Repositorio: 34 descargas y 0 likes indican una adopcion muy baja y poca validacion comunitaria; el tamano de 869,2 GB complica la descarga y el almacenamiento.
- Fecha de creacion (2026-06-05) y actualizacion (2026-12-24): verificar la vigencia de los contenedores y versiones de software citadas.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniMax-M3-zhenwu-FlagOS
- FlagEval (linea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4164
- AnythingLLM: https://anythingllm.com/
- Contenedor FlagOS-Zhenwu: harbor.baai.ac.cn/flagrelease-public/minimaxm3-pp001-gems5.4.0-tree0.6.2-cxnone-plugin0.3.0-vllm0.24.0-cp312-pt210-hggc130-x64-2.1.1-rbd225:202610151646
- ModelScope: entrada FlagRelease/MiniMax-M3-zhenwu-FlagOS (descarga via `modelscope download`)
