# maternion/Hy-MT3-7B-FP8-GGUF

## Resumen

Hy-MT3-7B-FP8-GGUF es la conversión a formato GGUF del checkpoint oficial de traducción multilingüe Hy-MT3-7B-FP8, desarrollado por Tencent Hunyuan como tercera generación de su familia de modelos de traducción Hy. Esta variante concreta, publicada por el usuario independiente maternion, preserva los pesos originales en FP8 (F8_E4M3) sin dequantizar ni recuantizar, empaquetándolos para su uso con llama.cpp. El modelo base es un transformer denso de 7.504.568.768 parámetros (aproximadamente 7,5B) especializado en traducción entre 102 idiomas, una ampliación notable frente a los 38 idiomas de Hy-MT2.

La relevancia de esta ficha radica en que se trata de un empaquetado técnico con requisitos muy específicos: necesita llama.cpp build b12818 o superior (commit a38695013, PR #28898) para interpretar correctamente los tensores de escala externos que acompañan a los pesos FP8. No es una cuantización convencional tipo Q4_K_M o Q8_0, sino una preservación del formato FP8 original con sus escalas por tensor, lo que lo convierte en una referencia de 8 bits por peso (8 bpw) útil para evaluar el comportamiento del modelo sin la pérdida adicional de una recuantización.

El modelo resuelve el problema de la traducción automática de alta calidad en local, con un enfoque explícito en fidelidad a las restricciones del usuario y en escenarios industriales como la localización de videojuegos. Su licencia Apache 2.0 facilita el uso comercial, aunque la conversión es no oficial y no está respaldada por Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hy-MT3, generación 3) |
| Parametros totales | 7.504.568.768 (~7,5B) |
| Parametros activos | No aplica (modelo denso; la variante MoE es Hy-MT3-30B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 F8_E4M3 con escalas por tensor (8 bpw); no recuantizable con llama-quantize |
| Idiomas soportados | 102 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (802 tensores: 224 F8_E4M3, 577 F32, 1 BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 7,5B parámetros perteneciente a la familia Hy-MT3 de Tencent, que incluye tres tamaños: 1.8B, 7B y 30B-A3B (MoE). La model card del modelo base indica que Hy-MT3 se entrenó con datos de escenarios reales y datos de dominio específico de videojuegos (colaboración con el equipo de Honor of Kings), con un sistema de evaluación profesional. Respecto a Hy-MT2, se reporta una reducción del 43% en muestras con errores de traducción, del 74% en omisiones o adiciones y del 40% en errores de seguimiento de instrucciones. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta ficha concreta no está en el modelo sino en el empaquetado: los 224 tensores de proyecciones lineales se mantienen en F8_E4M3 con una escala F32 de pesos y una escala F32 de activación por tensor, aplicadas en inferencia mediante `ggml_mul_mat_ext`. Esto exige un build de llama.cpp con soporte de escalas para FP8 y NVFP4 (b12818 o superior). Los backends CPU, CUDA/HIP (ROCm) y Metal aplican dichas escalas. El token embedding se conserva en BF16 y las 129 normas en F32.

## Capacidades

- Traducción multilingüe entre 102 idiomas, con foco en precisión, completitud y fidelidad a las restricciones del usuario.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Seguimiento de instrucciones de traducción (restricciones de terminología, formato, estilo).
- Localización de videojuegos: datos y evaluación específicos del dominio.
- Capacidad multilingüe amplia (102 idiomas según el modelo base).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode) para esta variante.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre los 102 idiomas soportados manteniendo terminología consistente, aprovechando su entrenamiento en seguimiento de restricciones de traducción.
- Localización de videojuegos: es el escenario para el que el modelo base fue optimizado explícitamente, con datos de dominio y un sistema de evaluación profesional del equipo de Honor of Kings; adecuado para traducir diálogos, interfaces y textos de ambientación.
- Traducción de atención al cliente multilingüe: integrado en un pipeline de soporte, puede traducir tickets y conversaciones entre idiomas con fidelidad a restricciones de tono y formato.
- Despliegue local en estaciones de trabajo: al ser un GGUF de 7,49 GiB con soporte CPU, CUDA/HIP y Metal, permite traducción offline sin depender de APIs externas, útil en entornos con requisitos de privacidad.
- Evaluación de referencia FP8: al preservar los pesos originales sin recuantizar, sirve como baseline de 8 bpw para comparar el impacto de cuantizaciones posteriores (Q4_K_M, Q8_0) sobre la calidad de traducción.
- Traducción por lotes en servidores con GPU de gama media: con 7,49 GiB de pesos FP8, cabe en GPUs consumer de 12-16 GB de VRAM y permite procesar lotes de documentos con llama.cpp.
- Investigación en traducción automática: útil para reproducir resultados del informe Hy-MT3 en un entorno controlado y con pesos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta variante GGUF concreta. La model card del modelo base menciona comparaciones cualitativas (Hy-MT3-30B-A3B supera a Qwen3.8-Max, Kimi-K3.1-Pro y DeepSeek-V4.1-Flash en modo no-thinking, y Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash), pero no se proporcionan cifras numéricas de benchmarks en la información facilitada.

El único dato de rendimiento medido disponible corresponde a la conversión: en ROCm con una AMD Radeon RX 9060 XT, usando `-dev ROCm0 -ngl 99 -c 2048`, se obtuvieron 7,0 t/s de procesamiento de prompt y 17,1 t/s de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB para los pesos FP8, más overhead de contexto y caché KV (no cuantificado en esta conversión).
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM para contexto moderado; A100, H100 o RTX 4090 para mayor throughput y contextos largos.
- Cabe en GPU consumer: sí, en tarjetas de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RX 9060 XT 16 GB) con contextos moderados.
- Opciones de despliegue: llama.cpp build b12818 o superior (obligatorio); backends CPU, CUDA, HIP/ROCm y Metal. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 7,0 t/s de prompt y 17,1 t/s de generación medidos en AMD Radeon RX 9060 XT con ROCm y contexto 2048.
- Nota: los binarios precompilados hasta b12816 fallan al cargar este GGUF; verificar con `llama-cli --version`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-FP8-GGUF (esta ficha) | ~7,5B | No disponible | 102 | Apache 2.0 | GGUF FP8, requiere llama.cpp b12818+ |
| tencent/Hy-MT3-7B-GGUF | ~7,5B | No disponible | 102 | Apache 2.0 | GGUF Q4_K_M y Q8_0 (recuantizado) |
| Hy-MT3-30B-A3B | 30B totales / 3B activos | No disponible | 102 | No disponible en la información | Modelo base MoE de la familia |
| Hy-MT3-1.8B | 1,8B | No disponible | 102 | No disponible en la información | Modelo ligero de la familia |

La diferencia clave frente a `tencent/Hy-MT3-7B-GGUF` es que esta conversión conserva los pesos FP8 originales con sus escalas, mientras que la de Tencent recuantiza a Q4_K_M y Q8_0. No se dispone de datos de benchmarks para comparar la calidad de traducción entre ambas variantes.

## Limitaciones y advertencias

- Conversión no oficial: realizada por un tercero (maternion), no afiliada ni respaldada por Tencent; posibles incidencias no cubiertas por el autor original.
- Requisito estricto de versión: necesita llama.cpp b12818 o superior; versiones anteriores rechazan los tipos o cargan sin aplicar las escalas, produciendo resultados incorrectos.
- No recuantizable: `llama-quantize` no puede procesar este archivo porque los tensores FP8 son tipos de almacenamiento con escalas externas; debe tratarse como referencia de 8 bpw.
- Riesgo de alucinación y errores de traducción: aunque el modelo base reduce errores respecto a Hy-MT2, no se han publicado métricas específicas para esta variante.
- Sesgos: no documentados en la información disponible; al ser un modelo de traducción entrenado con datos de dominio (incluido videojuegos), puede presentar sesgos de dominio y de idioma.
- Cobertura de idiomas: se declaran 102 idiomas, pero no se detalla la calidad por idioma ni el soporte real de cada par.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia del checkpoint base antes de producción.
- Sin datos de benchmarks ni de tool calling/agentes para esta variante.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/maternion/Hy-MT3-7B-FP8-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B-FP8
- GGUF oficial de Tencent (Q4_K_M y Q8_0): https://huggingface.co/tencent/Hy-MT3-7B-GGUF
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe Hy-MT3 (arXiv): https://arxiv.org/pdf/2611.27673
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- Sitio oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/a38695013
- PR de soporte FP8/NVFP4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/28898
