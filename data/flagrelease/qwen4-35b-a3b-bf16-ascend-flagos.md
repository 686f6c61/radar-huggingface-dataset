# FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa aproximadamente 3.000 millones de parametros por inferencia y soporta una ventana de contexto nativa de 1M de tokens. La arquitectura es hibrida, combinando atencion lineal con atencion dispersa, disenada para flujos de trabajo de agentes de horizonte largo. Este repositorio concreto, publicado por la comunidad FlagRelease, es una adaptacion del checkpoint BF16 oficial (`Qwen4-35B-A3B-1202`) para su despliegue sobre hardware Huawei Ascend 910C mediante la pila de software FlagOS.

La relevancia de esta variante radica en la portabilidad: FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar), con cuantizaciones desde 16 bits hasta 4 bits. Esta build concreta ejecuta el modelo en un host con dos NPUs logicas Ascend 910C de 64 GiB cada una, usando tensor parallelism TP2 y una API compatible con OpenAI limitada a 81.920 tokens de contexto.

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0 y esta orientado a casos de analisis de documentos largos, bases de conocimiento empresariales y despliegue en el borde. Segun los resultados oficiales de Qwen citados en la model card, obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y atencion dispersa (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por inferencia |
| Longitud de contexto | 1M tokens nativo; 81.920 tokens en esta build FlagOS (entrada + salida) |
| Tipos de cuantizacion | BF16 en este repo; la familia FlagOS incluye W4A16 (Iluvatar MR100), W8A8 (AMD) y W4A8 (Mac ARM) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards; repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con atencion hibrida: combina mecanismos de atencion lineal con atencion dispersa para reducir el coste computacional en secuencias largas y habilitar ventanas de contexto de hasta 1M de tokens. Solo se activan unos 3.000 millones de parametros por token generado, lo que rebaja el coste de inferencia respecto a un modelo denso del mismo tamano total. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica destacable en esta build es la integracion con FlagOS: el runtime usa TP2 con offload en CPU fijado para los embeddings n-gram PLE, ejecuta el prefill en modo eager y reproduce grafos NPU durante la decodificacion. La configuracion desactiva el prefix caching y la prediccion multi-token (MTP). Incluye el plugin `sglang-plugin-FL` (Qwen4 R4) y habilita FlagGems para el operador `ones`, sobre SGLang, CANN 9.1.0 y torch-npu 2.10.0.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto, imagen y video como entrada.
- Razonamiento matematico y cientifico de nivel avanzado (Math_500: 92,4; GPQA_Diamond: 85,35 en esta build).
- Comprension visual: evaluado en MMBench-en (92,7) y MMStar (81,0).
- Ingenieria de software y automatizacion de tareas: DeepSWE v1.1 (61,8) y AutomationBench-AA (57,9) segun datos oficiales de Qwen.
- Soporte de flujos de agentes de horizonte largo gracias a la ventana de contexto extendida.
- Capacidades multilingues limitadas a chino e ingles.
- API compatible con OpenAI para peticiones de texto e imagen.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: la ventana nativa de 1M tokens permite procesar informes completos, expedientes o libros en una sola pasada sin fragmentacion, adecuado para resumenes y extraccion de entidades sobre corpus extensos.
- Bases de conocimiento empresariales: el modelo puede responder consultas sobre repositorios documentales internos combinando recuperacion con contexto largo, reduciendo la perdida de informacion entre fragmentos.
- Automatizacion de tareas de software: con 61,8 en DeepSWE v1.1, es apto para agentes que resuelven issues, generan parches y navegan repositorios, integrándose en pipelines de CI/CD como revisor o generador de codigo.
- Agentes multi-paso: la ventana de contexto y el rendimiento en AutomationBench-AA lo hacen util para orquestar flujos con muchas llamadas a herramientas y estado acumulado.
- Analisis de video y documentos escaneados: la entrada multimodal permite inspeccionar grabaciones o imagenes junto a texto, por ejemplo en verificacion documental o moderacion de contenido.
- Despliegue en el borde y centros de datos no NVIDIA: esta build corre sobre Ascend 910C y la familia FlagOS cubre otros aceleradores, lo que facilita integrar el modelo en infraestructura existente sin migrar a GPU NVIDIA.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con capturas o imagenes adjuntas dentro de los 81.920 tokens de contexto de esta build.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Ascend-FlagOS |
|---|---|---|
| Math_500 | 93,8 | 92,4 |
| GPQA_Diamond | 84,85 | 85,35 |
| MMBench_en | 93,2 | 92,7 |
| MMStar | 79,93 | 81,0 |

Segun la model card, el modelo obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y batiendo a Qwen3.8-27B e Inkling2 Mini en la mayoria de benchmarks evaluados. Los resultados de la tabla corresponden a la validacion de consistencia entre la build original de NVIDIA y esta adaptacion para Ascend.

## Requisitos de hardware

- VRAM/NPU: esta build requiere dos NPUs logicas Ascend 910C de 64 GiB cada una (128 GiB en total) para el checkpoint BF16 con TP2.
- El repo pesa 113,7 GB en BF16; se necesita almacenamiento equivalente mas margen para cache y estado.
- GPU recomendadas: la build esta pensada para Ascend 910C con CANN 9.1.0 y driver 25.5.0. Para GPU NVIDIA, la model card remite a la variante `Qwen4-35B-A3B-Nvidia-Origin`.
- No cabe en GPU de consumo en BF16; las variantes W4A16, W8A8 y W4A8 de FlagOS estan orientadas a otros aceleradores (Iluvatar MR100, AMD, Mac ARM) y reducen los requisitos.
- Opciones de despliegue: SGLang con `sglang-fl` 0.1.0, FlagGems y FlagTree sobre Ascend; imagen Docker publicada en `harbor.baai.ac.cn/flagrelease-public/`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Entorno validado: openEuler 22.03 LTS-SP4 (aarch64), CPython 3.12.13, PyTorch 2.10.0+cpu, torch-npu 2.10.0.post6, HCCL para tensor parallelism.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta build) | ~56,8B totales, ~3B activos | 1M nativo; 81.920 en FlagOS | Math_500 92,4; GPQA 85,35; DeepSWE 61,8 | Apache 2.0 | Hugging Face, ModelScope, imagen Docker FlagOS |
| Qwen3.8-Flash-Next | no disponible | no disponible | Inferior en DeepSWE v1.1 y AutomationBench-AA segun la model card | no disponible | no disponible |
| Qwen3.8-27B | 27B (segun nombre) | no disponible | Superado en la mayoria de benchmarks segun la model card | no disponible | no disponible |
| Inkling2 Mini | no disponible | no disponible | Superado en la mayoria de benchmarks segun la model card | no disponible | no disponible |

Los datos de los modelos comparables provienen unicamente de las afirmaciones de la model card; no se dispone de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto efectivo reducido en esta build: 81.920 tokens frente al 1M nativo, por lo que casos de uso que dependan de ventanas muy largas no son viables en esta configuracion concreta.
- Prefix caching y prediccion multi-token (MTP) estan desactivados, lo que puede penalizar el throughput en cargas con prompts repetidos.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se desconoce su comportamiento en dominios sensibles.
- Requiere hardware Ascend 910C y la pila CANN/FlagOS; no es portable directamente a GPU NVIDIA sin usar la variante correspondiente.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria escasa.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones de los pesos originales de Qwen y de los componentes FlagOS antes de producción.
- El pipeline no esta declarado en Hugging Face; la integracion debe hacerse mediante la API compatible con OpenAI que expone el contenedor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS
- ModelScope (descarga del checkpoint): `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-ascend001-gems0.0-tree0.7.1-cxnone-pluginnone-vllmnone-sglang0.0.0-sglangfl0.1.0-cp312-ptnpu210-cann91-a64-25.5.0:202612030944`
- Paper, blog oficial o demo de Qwen4-35B-A3B: no disponibles en la informacion proporcionada.
