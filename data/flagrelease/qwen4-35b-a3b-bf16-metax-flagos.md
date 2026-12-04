# FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo multimodal nativo de tipo Mixture of Experts (MoE) publicado por Alibaba Qwen. Acepta entradas de texto, imagen y video, activa aproximadamente 3.000 millones de parametros por token en cada pasada de inferencia y soporta de forma nativa una ventana de contexto de 1.000.000 de tokens. Emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, disenada para flujos de trabajo de agentes de horizonte largo y tareas especializadas.

El repositorio que nos ocupa, FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS, no es el checkpoint original de Alibaba, sino una adaptacion cross-chip realizada por la comunidad Zhongzhi FlagOS. Mediante su pila de software multi-chip unificada, FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos, cubriendo desde cuantizacion de 16 bits hasta 4 bits. Esta variante concreta es la BF16 para hardware MetaX (dos tarjetas C550) y se distribuye junto a una imagen de contenedor FlagOS-Metax lista para ejecutar.

La relevancia de esta ficha radica en que demuestra la portabilidad del modelo fuera del ecosistema NVIDIA: el mismo checkpoint funciona sobre T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar. La licencia Apache 2.0 y la apertura de pesos lo hacen apto para analisis de documentos largos, bases de conocimiento empresariales y despliegue en el borde. El repo ocupa 113,7 GB en safetensors y registra 56.823.261.843 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | 1.000.000 tokens (nativo); el script de servicio limita a 65.536 por defecto |
| Tipos de cuantizacion | BF16 (esta variante); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidades de entrada | Texto, imagen y video |
| Hardware de referencia | MetaX C550 x2 |
| Version de vLLM en la imagen | 0.32.0 |
| SDK / driver | MACA 3.8.1.3 / 3.8.1 (mx-smi 2.3.1) |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un MoE multimodal nativo con arquitectura hibrida que combina atencion lineal y atencion dispersa. Esta combinacion busca reducir el coste computacional en secuencias muy largas manteniendo la calidad en tareas de recuperacion y razonamiento sobre contexto extenso. El modelo activa unos 3.000 millones de parametros por token sobre un total de 56.823 millones, lo que explica que pueda servirse con un presupuesto de memoria y computo muy inferior al de un modelo denso del mismo tamano.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. Lo que si documenta el repositorio es el trabajo de adaptacion de FlagOS: una pila de software multi-chip unificada que abstrae el backend de computo y permite ejecutar el mismo checkpoint sobre distintos aceleradores. La imagen de contenedor incluye vLLM 0.32.0 con plugins especificos de FlagOS, tokenizer propio (tokenizer-compat con modo fl_qwen4_exp), parser de razonamiento qwen3 y soporte de prefix caching.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M de tokens.
- Comprension de imagenes: la API acepta entradas image_url en base64 dentro de mensajes multimodales.
- Comprension de video como modalidad de entrada declarada por el autor.
- Razonamiento matematico y resolucion de problemas (Math_500, GPQA_Diamond en los benchmarks publicados).
- Capacidades de ingenieria de software (DeepSWE v1.1) y automatizacion de tareas (AutomationBench-AA).
- Soporte de modo de razonamiento mediante parser qwen3 en el servidor vLLM.
- Despliegue en agentes de horizonte largo gracias a la ventana de contexto extendida.
- Compatibilidad con la API OpenAI de chat completions a traves de vLLM.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del repositorio.

## Casos de uso

- Analisis de documentos largos: con 1M de tokens de contexto, el modelo puede ingerir contratos, expedientes o informes completos sin troceado, manteniendo coherencia entre secciones distantes.
- Base de conocimiento empresarial: indexacion y respuesta sobre corpus internos combinando recuperacion con el contexto largo del modelo para reducir perdida de informacion entre fragmentos.
- Automatizacion de tareas de back office: el rendimiento en AutomationBench-AA (57,9) lo hace adecuado para flujos multi-paso sobre APIs y sistemas internos.
- Asistencia en ingenieria de software: con 61,8 en DeepSWE v1.1 puede integrarse en revision de codigo, generacion de parches y triaje de incidencias en pipelines de CI/CD.
- Inspeccion visual de documentos y pantallas: al aceptar imagenes, sirve para extraer informacion de capturas, formularios escaneados o diagramas tecnicos.
- Despliegue en el borde y en centros de datos no NVIDIA: las variantes FlagOS para chips MetaX, Ascend, Hygon y otros permiten reutilizar infraestructura existente sin migrar a GPU NVIDIA.
- Atencion al cliente multimodal: conversaciones multi-turno con soporte de imagenes enviadas por el usuario, apropiado para soporte tecnico con capturas de error.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando la variante MetaX-FlagOS con la variante NVIDIA original:

| Metrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Metax-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 91,78 |
| GPQA_Diamond | 82,65 | 86,91 |
| Mmbench_en | 91,8 | 92,6 |
| MmStar | 78,53 | 80,67 |

La model card indica ademas puntuaciones de 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y por encima de Qwen3.8-27B e Inkling2 Mini en la mayoria de benchmarks evaluados. No se aportan las puntuaciones numericas de esos modelos comparados.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 113,7 GB en disco; en inferencia requiere al menos esa cifra mas overhead de KV cache, por lo que no cabe en una sola GPU de consumo.
- Configuracion de referencia: 2 x MetaX C550 con tensor-parallel-size 2 y gpu-memory-utilization 0.93.
- GPU recomendadas: MetaX C550 (validada), y por extension del ecosistema FlagOS tambien T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Moore Threads e Iluvatar en variantes BF16; Iluvatar MR100 en W4A16, AMD en W8A8 y CPU ARM de Mac en W4A8.
- GPU de consumo: no cabe en BF16; las variantes W4A16 y W4A8 reducen el requisito y son las indicadas para endpoints personales.
- Despliegue: vLLM 0.32.0 con plugins FlagOS dentro de la imagen harbor.baai.ac.cn/flagrelease-public; tambien descarga via ModelScope.
- Parametros de servicio relevantes: max-model-len 65536, max-num-seqs 64, max-num-batched-tokens 8192, prefix caching y engram-config con cpu_offload activado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 56,8B | ~3B | 1M | Apache 2.0 | Multimodal, MoE hibrido |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4 en la mayoria de benchmarks segun la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado en DeepSWE v1.1 y AutomationBench-AA |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado en la mayoria de benchmarks segun la model card |

No se dispone de especificaciones detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion: no se documentan tasas de error ni evaluaciones de fidelidad factual.
- Contexto: aunque el modelo soporta 1M de tokens de forma nativa, el script de servicio de referencia limita max-model-len a 65.536, por lo que en produccion se recorta la ventana real salvo reconfiguracion.
- Rendimiento cross-chip: los benchmarks comparan MetaX frente a NVIDIA original, pero no hay datos de latencia ni throughput en ninguna de las dos pilas.
- Dependencia de la pila FlagOS: el despliegue esta acoplado a la imagen de contenedor y a las variables de entorno especificas (VLLM_PLUGINS=fl, VLLM_USE_V2_MODEL_RUNNER, etc.); cambios de version pueden romper la compatibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos originales de Alibaba Qwen y de los componentes de terceros incluidos en la imagen.
- Madurez: el repositorio registra 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una adaptacion reciente sin validacion comunitaria amplia.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS
- ModelScope (descarga de pesos): disponible via `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS`
- Imagen de contenedor: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-metax001-gems0.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca39-x64-3.8.1:202612032209
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
