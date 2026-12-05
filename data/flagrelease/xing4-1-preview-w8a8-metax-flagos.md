# FlagRelease/Xing4.1-Preview-W8A8-metax-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo de Xingchen (familia Xingchen Semantic Large Model) y orientado a programación de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales, de los cuales se activan aproximadamente 17.000 millones por token, y soporta de forma nativa una ventana de contexto de 1 millon de tokens. La version aqui descrita es una adaptacion cuantizada a 8 bits (W8A8) realizada por FlagRelease sobre el stack FlagOS, empaquetada especificamente para aceleradores MetaX C550.

El interes de esta ficha reside en que no es el checkpoint original del modelo, sino una distribucion lista para produccion sobre hardware no NVIDIA. FlagRelease utiliza el stack FlagOS (FlagGems, FlagTree, FlagCX, FlagScale y vllm-plugin-fl) para portar y validar el modelo sobre chips domesticos, con una imagen Docker preconfigurada que permite el despliegue en minutos. El repositorio ocupa 294,8 GB y contiene pesos en formato safetensors cuantizados con compressed-tensors.

La relevancia actual es doble: por un lado, un modelo MoE de 285B con contexto de 1M tokens y modo de razonamiento conmutables; por otro, una demostracion de portabilidad de inferencia a aceleradores alternativos con validacion de consistencia frente al stack nativo NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (compressed KV) y DSA (sparse attention); 45 capas, 42 de ellas MoE |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1M tokens nativo (el ejemplo de despliegue limita `--max-model-len` a 65536) |
| Tipos de cuantizacion | W8A8 (8-bit pesos y activaciones) via compressed-tensors |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, compressed-tensors) |

## Arquitectura y entrenamiento

Xing4.1-Preview emplea un backbone Transformer de 45 capas, de las cuales 42 son capas MoE. Cada token activa 8 expertos enrutados de un total de 256, ademas de un experto compartido, lo que resulta en aproximadamente 17B parametros activos sobre 285B totales. Para la atencion utiliza MLA (Multi-head Latent Attention) con representacion KV comprimida, lo que reduce el coste de memoria del cache KV, y DSA (sparse attention) para manejar eficientemente el contexto de 1M tokens.

El modelo fue entrenado sobre plataformas de computo totalmente domesticas, segun la model card. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, mas alla de que el checkpoint referenciado en el ejemplo de despliegue lleva el sufijo "RL", lo que sugiere una etapa de refuerzo. La version de este repositorio aplica cuantizacion W8A8 mediante compressed-tensors, preservando el grafo custom_code del modelo original.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento con modo de pensamiento conmutable (thinking mode), activable via `enable_thinking` en el chat template.
- Tool calling y function calling para integracion con herramientas externas.
- Salida estructurada (structured output).
- Razonamiento multi-paso y flujos de agente de horizonte largo.
- Generacion de codigo.
- Procesamiento de tareas intensivas en documentos gracias al contexto de 1M tokens.
- Tareas matematicas y de razonamiento cientifico (segun benchmarks reportados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M tokens nativos), lo que permite adjuntar historiales completos o bases de conocimiento extensas sin truncamiento.
- Investigacion profunda (deep research): con 1M tokens de contexto y razonamiento multi-paso, puede ingerir corpus documentales amplios y sintetizar respuestas con trazabilidad de fuentes.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, lo que facilita su integracion en pipelines de CI/CD y asistentes de codigo que invocan compiladores, linters o APIs.
- Flujos de oficina multi-paso: agentes que encadenan lectura de documentos, extraccion de datos, redaccion y envio, apoyados en el modo de pensamiento y en el contexto largo.
- Analisis de documentacion empresarial: procesamiento de contratos, informes o expedientes extensos en una sola pasada de contexto.
- Despliegue sobre aceleradores MetaX: la imagen FlagOS-Metax permite servir el modelo en infraestructura no NVIDIA, util para entornos con requisitos de soberania tecnologica o coste.
- Backend de agentes con AnythingLLM: la model card documenta la integracion con AnythingLLM para construir asistentes sobre documentos.

## Benchmarks y rendimiento

La model card reporta dos benchmarks comparando el stack nativo NVIDIA con la adaptacion MetaX-FlagOS:

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Metax-FlagOS |
|---|---|---|
| Math-500 | 94.19 | 95.40 |
| GPQA_Diamond | 89.58 | 86.87 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: con pesos W8A8, el modelo ocupa aproximadamente 286,5 GB en memoria solo para pesos, mas cache KV y overhead del runtime. El repo completo pesa 294,8 GB.
- GPU recomendadas: el ejemplo oficial usa 8 x MetaX C550 con tensor-parallel-size 4 y data-parallel-size 2. En NVIDIA, un modelo de este tamano requiere multiples aceleradores de alta gama (A100/H100 80GB en configuracion multi-GPU).
- No cabe en GPU de consumo (RTX 4090, etc.) ni en una unica GPU profesional de 80 GB.
- Opciones de despliegue: vLLM (0.32.0 en la imagen FlagOS) con expert-parallel, all2all backend allgather_reducescatter, prefix caching y CUDA graphs en modo FULL_DECODE_ONLY. La imagen Docker `harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-metax001-...` incluye el stack completo (MACA 3.8.1.3, driver 3.8.1, Ubuntu 22.04.5).
- La configuracion de referencia limita `--max-model-len` a 65536 y `--max-num-seqs` a 64, con `--gpu-memory-utilization 0.90`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xing4.1-Preview (esta ficha) | ~285B / ~17B | 1M | Apache-2.0 | MoE con MLA + DSA, adaptado a MetaX |
| DeepSeek-V3 (referencia de categoria MoE) | 671B / 37B | 128K | MIT (modelo base) | MoE con MLA; datos no verificados en esta busqueda |
| Qwen2.5-72B | 72B denso | 128K | Apache-2.0 | Denso, sin MoE; datos no verificados en esta busqueda |

No se dispone en la informacion proporcionada de comparativas directas de rendimiento frente a estos modelos; los datos de la tabla de benchmarks solo comparan el stack NVIDIA original con la adaptacion MetaX.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo de pensamiento no elimina este riesgo.
- El contexto nativo es de 1M tokens, pero la configuracion de despliegue de referencia lo limita a 65536; ampliarlo exige mas memoria para cache KV.
- La cuantizacion W8A8 puede introducir degradacion frente al checkpoint en bfloat16; los benchmarks reportados muestran diferencias de hasta ~2,7 puntos en GPQA_Diamond respecto al stack NVIDIA.
- Esta distribucion esta empaquetada especificamente para MetaX C550 con el stack FlagOS; no es un checkpoint generico para cualquier acelerador.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia y terminos del modelo base Xing4.1-Preview.
- No se documentan sesgos conocidos en la informacion disponible.
- El repo tiene pocas descargas (117) y 0 likes en el momento de la consulta; madurez de la comunidad limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-metax-FlagOS
- AnythingLLM: https://anythingllm.com/
- Triton (base de FlagGems): https://github.com/openai/triton
- Imagen Docker FlagOS-Metax: `harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-metax001-gems5.5.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca39-x64-3.8.1:202611260907`
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
