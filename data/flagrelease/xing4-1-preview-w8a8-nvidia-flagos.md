# FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales (286.548.019.456 segun los pesos en safetensors) y activa aproximadamente 17.000 millones por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. Soporta de forma nativa una ventana de contexto de 1M de tokens.

La arquitectura emplea MLA (Multi-head Latent Attention) para una representacion KV comprimida y DSA (DeepSeek Sparse Attention) con atencion dispersa, sobre un backbone Transformer de 45 capas, de las cuales 42 son capas MoE. Cada token selecciona 8 expertos de 256 enrutados mas 1 experto compartido. Incorpora conmutacion de modo de razonamiento (thinking mode), tool calling y salida estructurada.

Esta version concreta, publicada por FlagRelease, es una adaptacion W8A8 (cuantizacion de pesos y activaciones a 8 bits) para el stack FlagOS sobre hardware NVIDIA, empaquetada como imagen de contenedor con vLLM 0.24.0. Su relevancia radica en que facilita el despliegue listo para produccion de un modelo de gran escala con contexto extremo, validado contra el stack nativo con resultados practicamente identicos en los benchmarks publicados (Math-500 y GPQA Diamond).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y DSA (sparse attention); 45 capas, 42 MoE |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token |
| Longitud de contexto | 1M tokens nativo; 65.536 configurado en el ejemplo de despliegue |
| Tipos de cuantizacion | W8A8 (8 bits en pesos y activaciones, compressed-tensors) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer de 45 capas con 42 capas MoE. En cada capa MoE se enrutan 8 expertos de un total de 256, mas un experto compartido siempre activo, lo que resulta en aproximadamente 17B parametros activos por token sobre los 285B totales. La representacion KV se comprime mediante MLA, y la atencion emplea DSA (sparse attention) con un parametro `index_topk` de 2048 en la configuracion de despliegue, lo que reduce el coste de atencion en contextos largos y hace viable la ventana de 1M tokens.

La familia Xing 4 fue entrenada sobre plataformas de computo totalmente domesticas (chinas), segun la model card. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card menciona un checkpoint con sufijo "rl" en el nombre de la imagen, lo que sugiere un ajuste por refuerzo, pero no se detalla. La adaptacion FlagOS anade una capa de compatibilidad con el stack FlagGems y plugins especificos de vLLM para el modelo (`xing4_0`). El identificador de tipo de modelo usado en el override es `deepseek_v32`, lo que indica compatibilidad estructural con esa familia de arquitecturas.

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo de razonamiento conmutable mediante `enable_thinking`.
- Razonamiento matematico de alto nivel (Math-500: 94,19).
- Razonamiento cientifico y de dominio (GPQA Diamond: 89,58–89,69).
- Generacion de codigo y tareas de programacion de agentes.
- Tool calling / function calling nativo, con parser dedicado (`xing4_0`) y auto-seleccion de herramientas.
- Salida estructurada.
- Razonamiento multi-paso y flujos de trabajo de agentes de horizonte largo.
- Procesamiento de documentos intensivos y flujos de oficina multi-paso.
- Capacidades multilingues limitadas a chino e ingles.
- Contexto extremo de hasta 1M tokens para tareas de investigacion profunda.

## Casos de uso

- Investigacion profunda automatizada: el modelo puede ingerir corpus documentales de cientos de miles de tokens en una sola pasada gracias a su ventana de 1M, sintetizando hallazgos y citando fuentes dentro de un mismo contexto.
- Programacion de agentes: con tool calling nativo y razonamiento multi-paso, encaja en pipelines donde el modelo planifica, invoca funciones y verifica resultados de forma iterativa.
- Generacion de codigo en produccion: la salida estructurada y el soporte de function calling permiten integrarlo en CI/CD para generar parches, tests o revisiones automatizadas.
- Flujos de oficina multi-paso: automatizacion de tareas administrativas que requieren leer documentos largos, extraer datos y ejecutar acciones encadenadas.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo donde el modelo mantiene el hilo de incidencias extensas y consulta herramientas internas.
- Analisis de documentacion empresarial: contratos, informes o expedientes que superan la ventana de modelos convencionales, procesados sin fragmentacion.
- Asistencia matematica y cientifica: resolucion de problemas cuantitativos con modo de razonamiento activado para tareas de verificacion.

## Benchmarks y rendimiento

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Nvidia-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 94,19 |
| GPQA Diamond | 89,58 | 89,69 |

Los datos comparan el stack nativo con el stack FlagOS; no se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 294,8 GB en W8A8; se recomienda un minimo de 8 GPU H100 para el despliegue de referencia.
- GPU recomendadas: 8x NVIDIA H100 (configuracion validada en la model card, con tensor-parallel-size 8).
- No cabe en GPU de consumo (RTX 4090, etc.) dada la escala del modelo y el tamaño de los pesos.
- Opciones de despliegue: vLLM 0.24.0 con plugins FlagOS y FlagGems, dentro de la imagen de contenedor oficial; requiere `--trust-remote-code` y los parsers `xing4_0` para razonamiento y tool calling.
- Configuracion de referencia: `max-model-len 65536`, `gpu-memory-utilization 0.88`, `max-num-seqs 128`, `max-num-batched-tokens 16384`, CUDA graphs en modo FULL_DECODE_ONLY.
- Entorno validado: Ubuntu 22.04.4, driver 580.105.08, Docker 29.1.3, CUDA 12.9, PyTorch 2.11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.1-Preview (este) | ~285B | ~17B | 1M | Apache-2.0 | Hugging Face / ModelScope |
| Alternativas MoE de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoria, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a modelos de gran escala, especialmente en tareas de investigacion profunda con contexto muy largo.
- La ventana de 1M tokens es nativa, pero el despliegue de referencia limita a 65.536 tokens; ampliarla exige mas VRAM y ajuste de configuracion.
- Requiere hardware de gama alta (8x H100) y el stack FlagOS especifico; no es desplegable en entornos convencionales sin esa infraestructura.
- El uso de `--trust-remote-code` y `custom_code` implica ejecutar codigo del repositorio, con el riesgo de seguridad asociado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la familia Xing y de los pesos originales antes de produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- El checkpoint esta cuantizado a W8A8; puede haber degradacion sutil frente a la version en precision completa en tareas no cubiertas por los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS`
- Imagen de contenedor FlagOS: `harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-rl-1125-w8a8-nvidia003-gems0.0.0-treenone-cxnone-plugin0.0.0-vllm0.24.0-sglangnone-sglangflnone-cp312-pt211-cu129-x64-580.105.08:202612060519`
- AnythingLLM (integracion cliente): https://anythingllm.com/
