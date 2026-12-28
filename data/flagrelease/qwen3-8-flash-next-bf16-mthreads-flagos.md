# FlagRelease/Qwen3.8-Flash-Next-BF16-mthreads-FlagOS

## Resumen

Qwen3.8-Flash-Next es un modelo multimodal de tipo Mixture of Experts (MoE) publicado por Alibaba el 26 de agosto de 2026. Esta ficha cubre la variante distribuida por la comunidad FlagOS, un port en precisión BF16 adaptado para el chip Moore Threads y publicado por FlagRelease bajo el identificador FlagRelease/Qwen3.8-Flash-Next-BF16-mthreads-FlagOS.

El modelo resuelve generación de texto y comprensión de imágenes con un único punto de entrada compatible con la API de chat completions de SGLang. Su relevancia inmediata no está en la arquitectura en sí, sino en el trabajo de portabilidad: FlagOS completó una adaptación sincronizada en el día cero para ocho aceleradores distintos (T-Head, NVIDIA, Moore Threads, Ascend, MetaX, Kunlunxin, Hygon e Iluvatar CoreX), lo que permite ejecutar el mismo modelo sin reescribir la pila de software.

Los metadatos del Hub indican 179.999.981.459 parámetros totales y un repositorio de 360 GB en safetensors, coherente con almacenamiento BF16 (2 bytes por parámetro). El tag qwen4_exp y el uso de configuraciones de superposición denominadas qwen4 sugieren una arquitectura experimental derivada de la familia Qwen4. La información disponible sobre entrenamiento es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, arquitectura base tipo transformer; etiqueta de configuración qwen4_exp (experimental) |
| Parametros totales | 179.999.981.459 (aproximadamente 180.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.000 tokens en la configuración de despliegue publicada (--context-length 40000); el máximo nativo no está documentado |
| Tipos de cuantizacion | BF16 (único formato publicado en esta variante); no disponible sobre otros formatos |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 360,0 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal con cerca de 180.000 millones de parámetros totales en BF16. Los detalles finos de la arquitectura (número de capas, número de expertos, ruta de enrutamiento, dimensión de la proyección) no están documentados en la información disponible. El identificador de tag qwen4_exp indica que se trata de una variante experimental dentro de la línea Qwen, y el despliegue publicado usa un receptor de análisis de razonamiento compatible con --reasoning-parser qwen3, lo que apunta a la presencia de etiquetas think para el modo de razonamiento.

La contribución específica de esta publicación no es el entrenamiento del modelo sino su portabilidad. FlagOS ejecuta el modelo sobre una pila unificada compuesta por FlagTree 0.7.0+mthreads3.6, FlagGems 5.4.0, FlagCX como backend de comunicación colectiva y el plugin sglang_fl 0.1.0 sobre SGLang 0.5.12. El despliegue de referencia usa ocho aceleradores Moore Threads MTT S5000 con paralelismo tensorial de grado 8, tamaño de página 64, atención FA3, backend de muestreo FlashInfer y gráficos CUDA completos en decodificación con lotes de 1 a 16. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés con ventana de contexto configurada en 40.000 tokens.
- Comprensión de imágenes: la API de chat completions acepta contenido de tipo image_url con datos base64 junto a texto, tal como muestra el script de invocación de la model card.
- Modo de razonamiento: el servidor se lanza con --reasoning-parser qwen3, lo que indica soporte de etiquetas think para separar el razonamiento interno de la respuesta final.
- Conversación multi-turno por la interfaz OpenAI-compatible /v1/chat/completions.
- Integración con clientes de terceros; la model card incluye una guía paso a paso para AnythingLLM.
- Enrutamiento y tensores distribuidos en múltiples GPUs mediante SGLang con --tp-size 8.
- Cuantización no disponible: esta variante solo se publica en BF16, sin versiones GGUF ni cuantizaciones de menor precisión.
- Soporte de tool calling, agentes y multi-paso: no disponible en la información documentada.

## Casos de uso

- Servicio de respuesta visual para catálogo de producto: subir la fotografía de un artículo y obtener descripción y etiquetas en inglés o chino. La ruta de image_url con base64 permite integrarlo directamente en un pipeline existente de OpenAI-compatible sin adaptadores adicionales.
- Atención al cliente multilingüe chino-inglés: el modelo cubre ambos idiomas de forma nativa y admite conversaciones multi-turno; con la ventana de 40.000 tokens y hasta 16 peticiones concurrentes configuradas en el servidor, un despliegue de ocho MTT S5000 puede sostener varias sesiones activas por instancia.
- Extracción de información de documentos escaneados: el modelo recibe la imagen y devuelve texto estructurado, útil en flujos de digitalización de facturas o formularios donde no hace falta construir un pipeline OCR separado.
- Asistente de búsqueda interna con marcado de razonabilidad: el modo de razonamiento con etiquetas think permite auditar la cadena de pensamiento antes de mostrar la respuesta, algo útil en aplicaciones de análisis donde interesa revisar el motivo del resultado.
- Investigación en LPU diferente de NVIDIA: el port a ocho chips es directamente aplicable a estudios de portabilidad, comparación de precisión frente a la pila nativa y medición de rendimiento en hardware alternativo sin reescribir el modelo.
- Integración en AnythingLLM para búsqueda de conocimientos: la model card documenta el procedimiento paso a paso para conectar el endpoint SGLang como motor de LLM de AnythingLLM, lo que permite desplegar un asistente sobre documentos internos en minutos.
- Servicio de chat generalista en producción: la licencia Apache-2.0 y la API compatible con OpenAI facilitan sustituir a otros proveedores en backends de automatización de tareas.

## Benchmarks y rendimiento

Los resultados publicados comparan el port de FlagOS sobre Moore Threads con la pila nativa de NVIDIA sobre FlagEval. Son datos de la propia model card, sin información sobre la metodología ni sobre los modelos de comparación.

| Métrica | Qwen3.8-Flash-Next NVIDIA Origin | Qwen3.8-Flash-Next MThreads FlagOS |
|---|---:|---:|
| MMBench EN | 91,6 | 92,2 |
| MMStar | 73,67 | 73,5 |
| GPQA Diamond | no disponible | 91,66 |
| MuSR | no disponible | 75,93 |

La diferencia entre ambos portes es inferior a un punto en MMBench EN (cercana al ruido de evaluación) y de 0,17 puntos en MMStar. No se han publicado resultados para las métricas GPQA Diamond y MuSR en la pila nativa de NVIDIA ni datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en BF16: son 180.000 millones de parámetros a 2 bytes cada uno, unos 360 GB de pesos. Con los buffers de activación y de comunicación colectiva, el despliegue de referencia usa paralelismo tensorial de grado 8 sobre tarjetas de 64 a 80 GB.
- Hardware de referencia del port: 8x Moore Threads MTT S5000 con SGLang 0.5.12 y --mem-fraction-static 0.75.
- GPU recomendadas: juegos de 8 tarjetas de 80 GB o más (H100, H200, A100 80 GB) para ejecución en BF16 si no se cuantiza; la pila nativa de NVIDIA es la referencia de rendimiento. No cabe en tarjetas de consumo: ni una RTX 4090 de 24 GB ni varias en paralelo llegan a los 360 GB en BF16.
- Cuantización: no hay pesos GGUF ni AWQ publicados en esta variante; no es posible usar llama.cpp ni Ollama tal cual sobre este repositorio. Despliegue viable con SGLang (plugin sglang_fl) o vLLM con su plugin Flag.
- Parámetros de servicio publicados: --max-total-tokens 650000, --max-running-requests 16, --watchdog-timeout 3600, --page-size 64. Estos valores implican un compromiso claro entre memoria ocupada y concurrencia.
- Latencia y throughput medidos: no disponibles en la model card; solo hay resultados de precisión comparativa entre pilas.
- Recomendación práctica: usar la imagen docker harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:qwen3.8-flash-next-mthreads-20261220, que ya incorpora los parámetros de entorno (MCCL_SOCKET_IFNAME, SGLANG_FL_DIST_BACKEND=flagcx, FLAGCX_PATH=/opt/FlagCX) para arrancar en minutos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros de modelos comparables en la información proporcionada; únicamente se compara esta variante con su propia versión nativa de NVIDIA.

| Modelo | Parametros totales | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (NVIDIA Origin) | no disponible | no disponible | MMBench EN 91,6; MMStar 73,67 | no disponible | FlagEval id 3928 |
| Qwen3.8-Flash-Next (MThreads FlagOS) | 180.000 millones | 40.000 (config. desplegada) | MMBench EN 92,2; MMStar 73,5; GPQA Diamond 91,66; MuSR 75,93 | Apache-2.0 | Hugging Face FlagRelease |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana de contexto publicada es de 40.000 tokens, muy por debajo de lo habitual en modelos de su tamaño; no se indica cuál es el máximo nativo de la arquitectura. No asumir más capacidad de la configurada.
- Idiomas: solo se declaran chino e inglés. El uso en castellano queda fuera del alcance declarado y puede degradar calidad considerablemente.
- Arquitectura experimental: el tag qwen4_exp y los nombres de las overlay qwen4 apuntan a una variante en fase experimental; los formatos de configuración pueden cambiar sin aviso.
- Riesgo de alucinación inherente a un modelo de 180.000 millones de parámetros sin datos de ajuste de alineamiento públicos; las cifras de GPQA y MuSR, tomadas de la propia model card, deben validarse de forma independiente.
- No hay cuantizaciones publicadas: la inferencia exige BF16 completo, con lo que el coste de hardware es alto y no se puede desplegar en infraestructura de consumo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar si el modelo base original de Alibaba impone condiciones adicionales; la model card de esta variante no las detalla.
- Riesgo de sesgos por género, idioma y dominio: no hay evaluación de sesgos disponible.
- El despliegue depende de una pila dockerizada y de plugins específicos (FlagTree, FlagGems, FlagCX, sglang_fl); cualquier actualización de SGLang o de los controladores de Moore Threads puede romper la compatibilidad.
- La documentación no indica el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta estimar el sesgo en dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-Flash-Next-BF16-mthreads-FlagOS
- Benchmark de referencia FlagEval (NVIDIA Origin): https://flageval.baai.ac.cn/#/eval/detail?id=3928
- Imagen de contenedor FlagOS-MThreads: harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:qwen3.8-flash-next-mthreads-20261220
- Descarga desde ModelScope: modelscope download --model FlagRelease/Qwen3.8-Flash-Next-BF16-mthreads-FlagOS
- Sitio del cliente AnythingLLM: https://anythingllm.com/
- Repositorio de FlagOS (FlagScale, vllm-plugin-fl, FlagTree, FlagGems, FlagCX): no disponible en los datos proporcionados.
