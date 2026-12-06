# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino (fine-tune) del modelo zai-org/GLM-4.7-Flash, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko bajo el paraguas del proyecto Tenet. El modelo parte de una arquitectura MoE (mezcla de expertos) con 31.221.488.576 parametros totales y aproximadamente 3.000 millones de parametros activos por token, de ahi la denominacion "30B-A3B". Su proposito principal es ofrecer una variante "desabliterada" y "des-slop" del modelo base: es decir, se ha aplicado una cirugia de subespacios sobre la direccion de rechazo para reducir el comportamiento de denegacion (de-refusal), junto con un proceso de GRPO (Group Relative Policy Optimization) con compuertas para eliminar respuestas de baja calidad o relleno.

La relevancia de este checkpoint reside en su empaquetado listo para produccion: se distribuye como pesos FP8 (E4M3) sin codigo personalizado, sin `trust_remote_code` y sin `auto_map`, lo que permite cargarlo directamente en vLLM, proveedores de OpenRouter, llama.cpp (GGUF) y MLX. Ademas, incluye soporte para decodificacion especulativa mediante MTP (multi-token prediction) y variantes cuantizadas oficiales protegidas con CKA para preservar la ortogonalidad de los subespacios del motor Lancet.

El modelo esta orientado a casos de uso agenticos, tool calling, generacion de codigo y conversacion, con capacidades multilingues declaradas en ingles, chino y ruso. Su licencia Apache 2.0 facilita el uso comercial, aunque su naturaleza "abliterated" y "uncensored" introduce consideraciones importantes sobre sesgos y seguridad que se detallan mas adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (glm4_moe_lite), fine-tune de zai-org/GLM-4.7-Flash |
| Parametros totales | 31.221.488.576 (~31,2 B) |
| Parametros activos | ~3 B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX 4-bit |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura glm4_moe_lite del modelo zai-org/GLM-4.7-Flash, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 31.221 millones. Esta configuracion permite un coste computacional de inferencia relativamente bajo en comparacion con un modelo denso de 31B, manteniendo una capacidad de representacion elevada. El checkpoint final se exporta en FP8 (E4M3) para reducir el espacio en VRAM y facilitar el despliegue en vLLM.

El proceso de ajuste combina varias tecnicas. Por un lado, el motor Lancet realiza una "cirugia de subespacios con preservacion de norma y doble proyeccion" (bi-projected norm-preserving subspace surgery): identifica la direccion de rechazo en el espacio de activaciones y la neutraliza sin destruir la estructura ortogonal del modelo, un enfoque mas quirurgico que la ablacion ingenua (abliteration). Por otro lado, se aplica un GRPO con compuertas ("gated unslop GRPO") para eliminar respuestas de relleno y mejorar la calidad conversacional. Los datasets empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El modelo incorpora MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la generacion en vLLM.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto conversacional.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (etiqueta "coding").
- Tool calling y function calling para integracion en pipelines agenticos.
- Razonamiento multi-paso y comportamiento agentico ("agentic", "tool-use").
- Capacidades multilingues en ingles, chino y ruso.
- Modo "thinking" con etiquetas think (segun la model card, "terse-think").
- Comportamiento "uncensored" / "abliterated": menor tasa de rechazo ante peticiones.
- Soporte de decodificacion especulativa via MTP.
- Compatibilidad con endpoints y proveedores (OpenRouter, vLLM).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono consistente y sin rechazos innecesarios, gracias a su ajuste conversacional y a la reduccion del comportamiento de denegacion. Su naturaleza multilingue (en, zh, ru) permite atender usuarios en esos idiomas.
- Generacion de codigo en produccion: con soporte de tool calling y etiqueta "coding", puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, apoyandose en la decodificacion especulativa MTP para reducir latencia.
- Agentes autonomos con razonamiento multi-paso: la combinacion de tool-use y modo thinking permite construir agentes que planifican, invocan herramientas y verifican resultados en tareas de automatizacion.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para generar consultas SQL y razonar sobre incidentes tecnicos, util en herramientas de observabilidad y soporte de bases de datos.
- Procesamiento de documentacion tecnica multilingue: puede resumir y traducir contenido entre ingles, chino y ruso, aprovechando su ventana de contexto (no disponible) para documentos extensos.
- Despliegue en hardware de consumo: las variantes GGUF (Q4_K_M, Q5_K_M) y MLX 4-bit permiten ejecutar el modelo en GPUs consumer y en Apple Silicon, habilitando prototipos locales de asistentes y agentes sin infraestructura cloud.
- Moderacion y reescritura de contenido: su comportamiento "uncensored" lo hace adecuado para tareas de reescritura o generacion creativa donde los modelos alineados rechazan peticiones, siempre con supervision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8 (E4M3): en torno a 31-33 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 40-48 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB para FP8 nativo; A6000 48 GB como alternativa.
- En consumer GPU: las variantes GGUF Q4_K_M (~18-20 GB) caben en una RTX 4090 (24 GB) o RTX 3090; Q5_K_M y Q6_K requieren 24 GB o mas; Q8_0 necesita ~33 GB, fuera del alcance de consumer.
- Apple Silicon: pesos MLX 4-bit para memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro M3/M4 Max).
- Opciones de despliegue: vLLM (recomendado, con MTP para decodificacion especulativa), llama.cpp, Ollama, LM Studio, MLX, proveedores OpenRouter.
- Latencia y throughput: no disponibles de forma oficial; la decodificacion especulativa MTP deberia mejorar el throughput frente a generacion autoregresiva estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2 B totales / ~3 B activos | no disponible | Apache 2.0 | Fine-tune abliterated de GLM-4.7-Flash, FP8, GGUF, MLX |
| zai-org/GLM-4.7-Flash (base) | similar (MoE) | no disponible | no disponible | Modelo original alineado, sin cirugia de rechazo |
| Alternativas abliterated de la familia Tenet v3 | variable | no disponible | Apache 2.0 | Variantes del mismo autor con distintos niveles de cirugia |
| Modelos MoE de ~30B con ~3B activos (genericos) | ~30 B / ~3 B | variable | variable | Categoria comparable en coste de inferencia |

No se dispone de datos de benchmarks verificados de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": la reduccion del comportamiento de rechazo puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; requiere moderacion externa en produccion.
- Benchmarks no verificados: todos los resultados provienen del autor (Tenet OpenEvals) y no han sido validados de forma independiente.
- GPQA Diamond con 0,313 de accuracy y MMLU-Pro con 0,583 indican un rendimiento limitado en razonamiento cientifico y conocimiento experto, inferior a modelos frontera.
- Idiomas limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o documentos muy largos.
- Las cuantizaciones de terceros pueden degradar la ortogonalidad de los subespacios del motor Lancet; se recomienda usar las GGUF oficiales protegidas con CKA.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo desalineado conlleva riesgos reputacionales y legales que deben evaluarse caso por caso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste GRPO no elimina esta posibilidad.
- Proyecto mantenido por una sola persona: menor garantia de soporte, actualizaciones y correccion de errores a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe tecnico y codigo: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- GGUF oficiales: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Pesos MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
