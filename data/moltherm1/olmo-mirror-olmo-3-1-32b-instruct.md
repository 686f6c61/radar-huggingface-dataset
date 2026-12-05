# moltherm1/olmo-mirror-olmo-3.1-32b-instruct

## Resumen

Olmo-3.1-32B-Instruct es un modelo de lenguaje autoregresivo de tipo transformer desarrollado por el Allen Institute for AI (Ai2) dentro de la familia Olmo 3, una serie de modelos abiertos ("Open language models") cuyo objetivo es habilitar la investigación reproducible sobre modelos de lenguaje. Esta ficha corresponde a un espejo publicado por el usuario moltherm1 del checkpoint final de la variante Instruct de 32B, afinada sobre `allenai/Olmo-3.1-32B-Instruct-DPO`. El modelo cuenta con 32.233.522.176 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

La relevancia de Olmo 3 radica en su carácter completamente abierto: Ai2 publica pesos, código de entrenamiento (OLMo-core para preentrenamiento y SFT, Open-Instruct para DPO y RLVR), datasets (Dolma 3 para preentrenamiento, Dolci para postentrenamiento) y logs. La variante Instruct está optimizada para conversación y seguimiento de instrucciones, mientras que la variante Think incorpora cadenas de razonamiento largas orientadas a matemáticas y código.

Este espejo concreto tiene un uso muy limitado (184 descargas, 0 likes) y no añade modificaciones documentadas respecto al modelo original de Ai2; se trata de una réplica del checkpoint base. Para uso en producción se recomienda acudir al repositorio oficial `allenai/Olmo-3.1-32B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (estilo decoder-only) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit via bitsandbytes (documentado en la model card); fp16 recomendado para inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 64,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de tipo decoder-only, entrenado en varias fases según la convención de la familia Olmo 3: preentrenamiento sobre el dataset Dolma 3, seguido de SFT (supervised fine-tuning), DPO (Direct Preference Optimization) y finalmente RLVR (Reinforcement Learning with Verifiable Rewards). El checkpoint que replica este espejo es el resultado de la etapa DPO sobre el modelo base Olmo-3-32B, esto es, `allenai/Olmo-3.1-32B-Instruct-DPO`.

Los datos de postentrenamiento provienen de los datasets Dolci, y el tag del repositorio referencia `allenai/Dolci-Instruct-RL`. La model card indica que la fecha de corte de conocimiento es diciembre de 2024. Ai2 publica recetas de ajuste fino mediante OLMo-core (`torchrun --nproc-per-node=8`) y conserva checkpoints intermedios con la convención `step_XXXX`, aunque para este modelo solo se liberaron los últimos checkpoints por un problema de checkpointing. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni detalles de atención (ventana, mecanismos lineales o decodificación especulativa).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Seguimiento de instrucciones (variante Instruct, postentrenada con SFT y DPO).
- Razonamiento y matemáticas: la familia Olmo 3 incluye variantes Think con cadena de pensamiento larga; esta variante Instruct no documenta modo thinking explícito.
- Generación de código: la model card menciona que las variantes Think mejoran tareas de matemáticas y programación, sin detallar métricas para la variante Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo puede mantener diálogos multi-turno y seguir instrucciones de sistema, adecuado para prototipos y entornos de investigación donde se prioriza la transparencia del entrenamiento sobre el rendimiento absoluto.
- Generación y revisión de código en pipelines internos: al ser un modelo de 32B con licencia Apache 2.0, puede desplegarse en infraestructura propia para autocompletado o revisión de código sin dependencias de API externas.
- Investigación sobre alineación y postentrenamiento: al publicarse las etapas SFT, DPO y RLVR junto con los datasets Dolci, sirve como base reproducible para estudiar el efecto de cada fase.
- Ajuste fino específico de dominio: la model card documenta recetas de fine-tuning con OLMo-core y checkpoints intermedios, lo que permite adaptar el modelo a vocabularios o tareas concretas.
- Evaluación comparativa de modelos abiertos: útil como referencia en estudios que comparan modelos de 32B con licencia permisiva frente a alternativas cerradas.
- Despliegue en clústeres con GPU de 80 GB: con cuantización de 8 bits o fp16, el modelo cabe en una o dos GPU de gama alta para inferencia por lotes en entornos de investigación.
- Generación de documentación técnica en inglés: adecuado para tareas de redacción asistida donde se requiera control total sobre los pesos y el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 64 GB de pesos, más overhead de activaciones y KV cache; en la práctica requiere una GPU de 80 GB (A100, H100) o dos GPU de 40-48 GB con paralelismo de tensor.
- VRAM estimada con cuantización de 8 bits: alrededor de 32 GB de pesos, lo que permite ejecución en una RTX 4090 (24 GB no es suficiente) o en una A6000 de 48 GB; una RTX 4090 de 24 GB no cabe sin cuantización de 4 bits, no documentada oficialmente.
- GPU recomendadas: A100 80 GB, H100 80 GB, A6000 48 GB para 8 bits.
- Cabe en GPU de consumo: solo con cuantizaciones agresivas no documentadas (4 bits); no se garantiza estabilidad.
- Opciones de despliegue: transformers >= 4.57.0 (soporte oficial), bitsandbytes para 8 bits; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Olmo-3.1-32B-Instruct (este espejo) | 32,2B | no disponible | Apache 2.0 | Hugging Face (espejo de terceros) |
| Olmo-3-32B-Instruct (Ai2) | 32B (familia) | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Olmo-3-7B-Instruct (Ai2) | 7B (familia) | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Olmo-3.1-32B-Think (Ai2) | 32B (familia) | no disponible | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente con datos en inglés, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Limitaciones de contexto e idioma: solo se declara soporte de inglés; la longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Ai2 remite a sus Responsible Use Guidelines para uso ético y responsable.
- Es un espejo de terceros (moltherm1): no hay garantía de que los pesos coincidan bit a bit con el checkpoint oficial; para producción conviene usar `allenai/Olmo-3.1-32B-Instruct`.
- Fecha de corte de conocimiento: diciembre de 2024, por lo que no conoce eventos posteriores.
- Solo se liberaron los últimos checkpoints de RL por un problema de checkpointing, lo que limita la reproducibilidad de etapas intermedias.

## Enlaces

- Repositorio del espejo: https://huggingface.co/moltherm1/olmo-mirror-olmo-3.1-32b-instruct
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Instruct-DPO
- Modelo oficial final: https://huggingface.co/allenai/Olmo-3.1-32B-Instruct
- Página del proyecto Olmo: https://allenai.org/olmo
- Guías de uso responsable: https://allenai.org/responsible-use
- Repositorio OLMo-core: https://github.com/allenai/OLMo-core
- Repositorio Open-Instruct: https://github.com/allenai/open-instruct
- Paper de referencia (arXiv): https://arxiv.org/abs/2512.13961
- Contacto técnico: olmo@allenai.org
