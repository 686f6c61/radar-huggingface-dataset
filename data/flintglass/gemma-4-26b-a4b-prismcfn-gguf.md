# flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCFN-GGUF es la cuantización en formato GGUF (Q4_K_M) del modelo ajustado flintglass/Gemma-4-26B-A4B-PrismCFN, un derivado de la familia Gemma 4 de Google especializado en la generación y validación de plantillas de AWS CloudFormation. El autor, flintglass, parte de una arquitectura Mixture-of-Experts (MoE) de 26B parámetros totales con 4B activos por token y la afina sobre el corpus PrismCFN-Hard-Corpus para tareas de infraestructura como código (IaC), DevOps, SRE y seguridad.

El modelo resuelve un problema muy concreto: los LLM generalistas producen plantillas de CloudFormation sintácticamente plausibles pero con errores de validación (cfn-lint), cableado incorrecto de recursos o vulnerabilidades de seguridad. Según la model card, el ajuste eleva el All-Pass@1 en el conjunto hard_test (n=500) del 7,00 % de la base al 100,00 %, con mejoras simultáneas en validación cfn-lint, seguridad y wiring.

La relevancia de esta publicación radica en que empaqueta el modelo en un único archivo GGUF Q4_K_M (repo de 16,8 GB), permitiendo inferencia local inmediata en Ollama, llama.cpp o LM Studio sin necesidad de infraestructura GPU de datacenter. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Gemma 4 (26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (indicado como "26B-A4B MoE (4B active)") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 en su variante 26B-A4B: 25,2 mil millones de parámetros totales con aproximadamente 4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Sobre esa base, flintglass aplica un ajuste supervisado (fine-tuning) utilizando el dataset flintglass/PrismCFN-Hard-Corpus, orientado a plantillas de AWS CloudFormation endurecidas y verificadas por ejecución.

La model card indica que la evaluación se realizó con el modelo fusionado en BF16 antes de cuantizarlo a Q4_K_M, y que los resultados reportados corresponden a esa versión cuantizada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de plantillas de AWS CloudFormation válidas y endurecidas (validación cfn-lint, seguridad, wiring de recursos).
- Razonamiento sobre infraestructura como código (IaC) con foco en DevOps y SRE.
- Aplicación de buenas prácticas de seguridad en recursos AWS (S3, SQS, DLQ, Lambda, etc.).
- Generación de texto conversacional en inglés (tag "conversational").
- Verificación de ejecución ("execution-verified") según los tags del autor.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: limitadas al inglés según el campo language.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Generación de stacks de CloudFormation en pipelines de CI/CD: el modelo produce plantillas que pasan cfn-lint en el 100 % de los casos del conjunto de evaluación, lo que permite integrarlo como paso de generación previo a la validación automática en el pipeline.
- Revisión y endurecimiento de infraestructura existente: dado su rendimiento en la dimensión de seguridad (100 % en hard_test), es adecuado para auditar plantillas y proponer versiones con permisos mínimos, cifrado y DLQ configurados.
- Asistencia a equipos SRE en la definición de recursos serverless: por ejemplo, generar un stack S3 + SQS DLQ + Lambda con políticas IAM correctamente cableadas, reduciendo el ciclo de prueba y error manual.
- Autogeneración de infraestructura para entornos de desarrollo y staging: al ejecutarse localmente vía Ollama o llama.cpp, permite a desarrolladores generar plantillas sin enviar datos a servicios externos.
- Formación y documentación interna: el modelo puede explicar patrones de CloudFormation y justificar decisiones de diseño (por qué una DLQ, por qué una política concreta) en inglés.
- Prototipado rápido de arquitecturas AWS: con 4B parámetros activos, la latencia es manejable en hardware consumer, lo que facilita iterar sobre diseños de infraestructura antes de llevarlos a producción.
- Integración en asistentes de código locales (LM Studio, Ollama): el formato GGUF Q4_K_M permite desplegarlo como backend de un asistente de IaC en el portátil del ingeniero.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto PrismCFN hard_test (n=500), con el modelo fusionado en BF16 antes de la cuantización Q4_K_M:

| Modelo | All-Pass@1 | cfn-lint válido | Seguridad | Wiring | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismCFN (26B-A4B MoE, 4B activos) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 1152,3 |
| DeepSeek-V3.2 (Frontier) | 49,60 % | 49,60 % | 92,40 % | 93,40 % | 1471,7 |
| Qwen3.6-35B-A3B (Frontier) | 33,40 % | 34,20 % | 77,80 % | 97,00 % | 1317,9 |
| Qwen3.8-27B (Frontier) | 26,20 % | 26,80 % | 91,40 % | 93,80 % | 1348,2 |
| Gemma-4-31B-IT (Frontier) | 21,20 % | 23,00 % | 81,40 % | 96,60 % | 1143,4 |
| GPT-OSS-120B (Frontier) | 11,60 % | 22,00 % | 57,20 % | 47,60 % | 1971,0 |
| google/gemma-4-26b-a4b-it (Base) | 7,00 % | 8,60 % | 20,80 % | 27,60 % | 1602,4 |

La mejora reportada frente a la base es de +93,00 puntos en All-Pass@1 (de 7,00 % a 100,00 %). Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 16,8 GB en Q4_K_M; se necesita aproximadamente esa cifra de VRAM (o memoria unificada) más overhead de contexto KV. Con 24 GB de VRAM se dispone de margen amplio.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100. Con GPUs de 16 GB puede requerirse offload parcial a CPU.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantización Q4_K_M; en GPUs de 12-16 GB es probable necesitar offload de capas a CPU, con penalización de latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCFN-GGUF | 25,2B totales / ~4B activos | no disponible | 100,00 % | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it (base) | 26B-A4B | no disponible | 7,00 % | no disponible en la info | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 49,60 % | no disponible en la info | HF |
| Qwen3.6-35B-A3B | 35B / 3B activos | no disponible | 33,40 % | no disponible en la info | HF |
| Qwen3.8-27B | 27B | no disponible | 26,20 % | no disponible en la info | HF |

La comparativa se limita al benchmark específico de CloudFormation del autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible para estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar ajustado exclusivamente sobre un corpus de CloudFormation, su comportamiento fuera de ese dominio puede degradarse respecto a la base.
- Riesgo de alucinación: los benchmarks reportados son del propio autor sobre su propio corpus; no hay validación independiente. Fuera del dominio IaC, el riesgo de alucinación es comparable al de la base Gemma 4.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está especificada. El ajuste está orientado a AWS CloudFormation, no a otros proveedores cloud ni a Terraform.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia de la base Gemma 4 de Google, que puede imponer términos adicionales.
- Caveats para producción: el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria. La cuantización Q4_K_M introduce pérdida de precisión frente al BF16 evaluado; los resultados del 100 % corresponden a la versión cuantizada según el autor, pero no se detalla la metodología de evaluación.
- El tag "execution-verified" es una afirmación del autor no verificada de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCFN
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo base original (Gemma 4): https://huggingface.co/google/gemma-4-26b-a4b-it
