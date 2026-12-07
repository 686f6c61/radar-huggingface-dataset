# JohnMikron/Olala-v1.0-mini-7A1B-Opinel-N8-GGUF

## Resumen

Olala-v1.0-mini-7A1B-Opinel-N8-GGUF es una distribucion en formato GGUF del checkpoint Olala-v1.0-mini-7A1B, un modelo de lenguaje de arquitectura hibrida MoE desarrollado originalmente por OVHcloud / OVHai LLM bajo licencia Apache 2.0. Esta version concreta ha sido convertida y cuantizada por el usuario JohnMikron a partir del checkpoint Opinel-N8 de maurienne-ai, que a su vez es una edicion quirurgica de pesos del modelo base que elimina bucles de repeticion, reduce sobrerrechazos y mejora la recuperacion en contexto largo.

El modelo resuelve un problema practico de disponibilidad: el release upstream Opinel-N8 se publico unicamente en formato NVIDIA ModelOpt MIXED_PRECISION (W8A16, INT8 weight-only) para un fork de vLLM sobre Linux/CUDA 13, lo que impedia ejecutarlo en llama.cpp o en Windows. Esta ficha proporciona GGUFs reconstruidos a BF16 y cuantizados con reglas NaN-safe de OVHcloud, listos para ejecutarse en hardware de consumo.

Con 6.775.272.608 parametros totales y un peso en disco de entre 4,94 y 6,40 GiB segun cuantizacion, el modelo esta disenado para inferencia local en GPU de gama media, con soporte de razonamiento configurable (disabled, medium, high) y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE (Mamba + MoE, segun tags del autor) |
| Parametros totales | 6.775.272.608 (6,78 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64k (referenciado en la model card); el ejemplo de llama-server usa -c 32768 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como hibrido con componentes Mamba y MoE, e incluye tensores especificos de mezcla de expertos (ffn_up_exps, ffn_down_exps, ffn_down_shexp) y routers MoE, lo que confirma una arquitectura de mezcla de expertos con capas tipo state-space. El checkpoint Opinel-N8 aplica una edicion quirurgica de pesos sobre el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B sin alterar la arquitectura ni la plantilla de chat: segun la model card, reduce bucles de repeticion del 23-67 % a 0,0 %, disminuye los sobrerrechazos y mejora la recuperacion needle-in-a-haystack en 64k de 20/30 a 27/30.

El proceso de conversion de esta ficha reconstruyo los 374 tensores lineales INT8 y sus escalas F32 a BF16 (int8_weight * weight_scale), manteniendo intactos embeddings, routers MoE, normas, sesgos y escalares geodesicos. Se verifico paridad de parametros y formas (6.773.124.360 parametros en 945 tensores durante la conversion) y ausencia de valores NaN/Inf. La cuantizacion empleo overrides outlier-safe de OVHai-LLM/llama.cpp que preservan en BF16 tensores sensibles (ffn_latent_up, attn_output, ffn_down_shexp) y cuantizan los expertos con q8_0 o q6_k. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento configurable en tres niveles (disabled, medium, high) mediante reasoning_effort en la plantilla de chat.
- Tool calling / function calling (segun tags del autor).
- Razonamiento multi-paso orientado a agentes.
- Recuperacion en contexto largo: needle-in-a-haystack a 64k con 27/30 aciertos tras la edicion Opinel.
- Ejecucion local en llama.cpp con backend CUDA y soporte de llama-server compatible con API OpenAI.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 5,3-6,4 GiB de pesos en Q4_K_M a Q8_0, cabe en una RTX 3060 12 GB y permite desplegar un chatbot privado sin dependencia de la nube, usando llama-server como API compatible con OpenAI.
- Automatizacion de agentes con tool calling: el soporte de function calling y de razonamiento multi-paso permite construir pipelines donde el modelo decide que herramienta invocar (busqueda, calculo, acceso a ficheros) y encadena pasos con el nivel de razonamiento adecuado.
- Analisis de documentos largos: la ventana de 64k y la mejora en needle-in-a-haystack (27/30) lo hacen util para resumir o extraer datos de contratos, informes o logs extensos en una sola pasada.
- Generacion de codigo asistida en IDE local: con 125-149 t/s de decodificacion en RTX 3060 y tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests o revision de parches sin enviar codigo a terceros.
- Prototipado de investigación en arquitecturas hibridas: al ser un MoE hibrido con Mamba, sirve para experimentar con tecnicas de cuantizacion NaN-safe, comparar rutas rapidas de MoE en llama.cpp o estudiar el comportamiento de razonamiento configurable.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y de origen europeo (OVHcloud), encaja en organizaciones que necesitan inferencia on-premise con trazabilidad de licencia y cumplimiento del EU AI Act.
- Educacion y demos offline: el tamano reducido (desde 4,94 GiB en Q3_K_M) permite distribuirlo en portatiles con GPU consumer para talleres o demos sin conectividad.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Windows 11 con NVIDIA GeForce RTX 3060 12 GB (sm_86), llama-bench con -p 32,128,512 -n 128 -ngl 99 -r 5:

| Fichero | Cuantizacion | Tamano | pp32 (t/s) | pp128 (t/s) | pp512 (t/s) | tg128 (t/s) |
|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 (safe2) | 6,40 GiB | 641,02 | 877,84 | 1069,57 | 125,88 |
| Q6_K | Q6_K | 5,87 GiB | 552,47 | 855,89 | 1066,53 | 149,21 |
| Q5_K_M | Q5_K_M | 5,57 GiB | 523,42 | 846,87 | 996,38 | 146,50 |
| Q4_K_M | Q4_K_M | 5,30 GiB | 500,02 | 849,88 | 998,38 | 148,69 |
| Q3_K_M | Q3_K_M | 4,94 GiB | 603,57 | 355,17 | 508,23 | 109,15 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 5 y 7 GiB para los pesos en Q4_K_M a Q8_0, mas overhead de contexto KV; con contexto de 32k conviene reservar 8-10 GiB.
- GPU recomendadas: RTX 3060 12 GB (medida por el autor), RTX 4060 Ti 16 GB, RTX 4070/4080, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM; Q3_K_M (4,94 GiB) podria caber en 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con binarios CUDA precompilados para Windows RTX 30xx/40xx (CUDA 12.8) publicados por JohnMikron; requiere el fork OVHai-LLM/llama.cpp con PR #8 para la ruta rapida de MoE.
- Latencia y throughput: aproximadamente 125-149 t/s de decodificacion y 500-1070 t/s de prefill en RTX 3060 12 GB segun cuantizacion; Q3_K_M queda fuera de la ruta rapida MoE y rinde notablemente peor (109 t/s decode, 508 t/s pp512).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks de calidad que permitan una comparacion rigurosa con alternativas de tamano o tarea similar.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos generativos; la edicion Opinel reduce sobrerrechazos y bucles, pero no elimina errores factuales.
- Idiomas soportados no documentados; no se garantiza calidad fuera del ingles sin evaluacion previa.
- El formato GGUF generado usa tensores del fork OVHai-LLM/llama.cpp; puede no cargar correctamente en builds estandar de llama.cpp sin los parches correspondientes.
- Q3_K_M queda fuera de la ruta rapida de MoE y presenta peor rendimiento; para produccion se recomienda Q5_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a OVHcloud ni a OVHai LLM; "Opinel" es marca de Opinel SAS y solo referencia el checkpoint upstream.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.
- El contexto de 64k se cita en la model card, pero el ejemplo de servidor usa 32k; verificar el limite real con la build concreta.

## Enlaces

- Hugging Face: https://huggingface.co/JohnMikron/Olala-v1.0-mini-7A1B-Opinel-N8-GGUF
- Modelo base upstream: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Checkpoint Opinel-N8: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8
- Fork llama.cpp: https://github.com/OVHai-LLM/llama.cpp
- PR #8 (fast CUDA): https://github.com/OVHai-LLM/llama.cpp/pull/8
- Binarios Windows CUDA 12.8: https://github.com/JohnMikron/llama.cpp/releases/tag/olala-fast-cuda-v1
- GitHub del autor: https://github.com/JohnMikron
