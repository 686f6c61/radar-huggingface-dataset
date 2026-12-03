# gendomantelett/Xing4.1-Preview-NVFP4

## Resumen

Xing4.1-Preview es un modelo de lenguaje de gran escala desarrollado por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., sucesor de la serie Xing (antes TeleChat). Se trata de un modelo de arquitectura Sparse Mixture-of-Experts (MoE) con 285.000 millones de parámetros totales y 17.000 millones activados por token, disenado especificamente para cargas de trabajo agenticas, generacion de codigo y tareas de agente de horizonte largo con contexto nativo de 1 millon de tokens.

Su rasgo diferencial es el co-diseno hardware-software: fue entrenado sobre 8.192 chips Ascend 910C con el framework MindSpore, y su arquitectura (atencion MLA combinada con DeepSeek Sparse Attention, estructura wide-and-shallow de 45 capas) se optimizo para las caracteristicas de computo matricial (Cube) de dichos aceleradores. Esto lo convierte en una referencia relevante para quienes evaluan el ecosistema de inferencia y entrenamiento no dependiente de CUDA.

Esta ficha corresponde a la variante NVFP4 publicada por el usuario gendomantelett, que redistribuye los pesos convertidos a formato PyTorch (safetensors) y cuantizados en NVFP4, lo que facilita su despliegue en infraestructura con Transformers, SGLang o vLLM sin depender del entorno original de MindSpore.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (MoE) con Multi-head Latent Attention (MLA) + DeepSeek Sparse Attention (DSA); 45 capas, hidden size 4096, FFN denso intermedio 18432 |
| Parametros totales | 285.000 millones |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (variante publicada); pesos nativos en BF16/FP8 no confirmado; formato MindSpore original disponible por separado |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards, formato PyTorch/Transformers); formato nativo MindSpore en repositorio aparte |

## Arquitectura y entrenamiento

Xing4.1-Preview emplea una arquitectura transformer dispersa de tipo MoE con 285.000 millones de parametros totales y 17.000 millones activos por token. La atencion combina Multi-head Latent Attention (MLA), que comprime las representaciones de clave-valor para reducir el coste de memoria del KV cache, con DeepSeek Sparse Attention (DSA), que disminuye la complejidad del calculo de atencion en secuencias largas. El diseno es deliberadamente "wide-and-shallow": 45 capas con hidden size de 4096 y FFN denso de 18432, priorizando el ancho sobre la profundidad para maximizar la intensidad aritmetica de las operaciones matriciales y la utilizacion de las unidades Cube del Ascend 910C.

El entrenamiento se realizo sobre 8.192 chips Ascend 910C con el framework MindSpore, aplicando una estrategia de paralelismo hibrido ("shard within super-pods, replicate across super-pods") que sustituye el paralelismo de pipeline para eliminar burbujas y solapa comunicacion AllGather/ReduceScatter/AllReduce con el computo backward. El vocabulario se personalizo mediante estadisticas de subpalabras, frecuencias y PMI sobre corpus de dominios objetivo (trayectorias de agente, llamadas a herramientas, repositorios de codigo), logrando reducir el numero de tokens un 16% en escenarios de agente y un 23% en escenarios de codigo con el mismo tamano de vocabulario. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 1 millon de tokens.
- Razonamiento complejo y tareas de agente de horizonte largo (long-horizon agent tasks).
- Generacion de codigo y tareas de coding agenticas, con evaluacion en harnesses como Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Analisis de datos y comprension de documentos largos.
- Generacion de frontend.
- Soporte de tool calling / function calling orientado a flujos de agente (el vocabulario se optimizo explicitamente sobre trayectorias de agente y llamadas a herramientas).
- Capacidades multilingues limitadas a chino e ingles.
- Compatibilidad de despliegue con Transformers, SGLang y vLLM.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar dentro de harnesses tipo Claude Code o Codex para resolver tareas de refactorizacion y generacion multi-archivo, apoyandose en su contexto de 1M tokens para mantener visibilidad del repositorio completo y en su vocabulario optimizado para codigo (23% menos tokens).
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin chunking ni recuperacion externa, gracias al contexto nativo de 1M.
- Pipelines de CI/CD con generacion de codigo: su soporte de tool calling permite integrarlo en flujos automatizados que invocan linters, ejecutores de tests y APIs de gestion de repositorios.
- Atencion al cliente automatizada en chino e ingles: conversaciones multi-turno con historial largo y acceso a herramientas de backend (consultas de pedidos, estado de cuentas) mediante function calling.
- Generacion de frontend asistida: produccion de componentes y maquetacion a partir de descripciones, un escenario explicitamente evaluado por el autor.
- Procesamiento de trayectorias de agente para evaluacion y sintesis de datos: el modelo esta entrenado sobre este tipo de corpus, lo que lo hace adecuado para generar o validar trazas de agente.
- Despliegue en infraestructura no CUDA: al estar entrenado y disponible en MindSpore, es candidato para entornos basados en Ascend 910C donde el ecosistema CUDA no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones cualitativas en harnesses de agente (Codex, OpenCode, Pi, Claude Code, WorkBuddy) y afirma rendimiento competitivo en cargas agenticas, analisis de datos, generacion de frontend y comprension de documentos largos, pero no proporciona cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 285.000 millones de parametros totales, en NVFP4 (4 bits) los pesos ocupan aproximadamente 143 GB; en FP8 serian unos 285 GB y en BF16 unos 570 GB. El KV cache es reducido gracias a MLA, pero el contexto de 1M tokens sigue requiriendo planificacion de memoria cuidadosa.
- GPU recomendadas: el modelo no cabe en una sola GPU consumer. Para NVFP4 se necesitan al menos dos aceleradores de 80 GB (H100/H200/A100 80GB) o una configuracion multi-GPU equivalente; para FP8/BF16 se requieren nodos de 4-8 GPUs de 80 GB.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual, ni siquiera en NVFP4.
- Aceleradores alternativos: Ascend 910C es la plataforma de referencia original (entrenamiento y pesos nativos en MindSpore).
- Opciones de despliegue: Transformers, SGLang y vLLM (soporte declarado por el autor); el repositorio original en MindSpore esta disponible por separado en ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada. La activacion de solo 17.000 millones de parametros por token y el uso de DSA deberian reducir el coste computacional frente a un modelo denso de 285B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xing4.1-Preview | 285B / 17B | 1M | Apache 2.0 | Entrenado en Ascend 910C + MindSpore; MLA + DSA |
| DeepSeek V3.2 | no disponible en la informacion | no disponible | no disponible | Fuente declarada de las tecnicas MLA y DSA; referencia arquitectonica directa |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La model card cita explicitamente DeepSeek V3.2 como origen de las tecnicas de atencion empleadas, pero no se aportan parametros, contexto ni resultados comparativos de ese modelo en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan tasas ni mitigaciones especificas.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Contexto de 1M: aunque es nativo, el rendimiento efectivo en ventanas extremas no esta cuantificado con benchmarks publicos.
- Variante NVFP4: es una redistribucion de terceros (usuario gendomantelett, 220 descargas, 1 like), no el repositorio oficial; la cuantizacion NVFP4 puede degradar la calidad frente a los pesos originales y su soporte depende de la version de vLLM/SGLang y del hardware (NVFP4 requiere GPUs Blackwell o equivalentes para maximo rendimiento).
- Dependencia de `custom_code` y `trust_remote_code`: la carga en Transformers exige ejecutar codigo del repositorio, lo que implica un riesgo de seguridad a evaluar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del repositorio oficial y de los pesos nativos en MindSpore, que pueden diferir.
- Madurez del ecosistema: el soporte en SGLang y vLLM se declara, pero al ser un modelo reciente con pocas descargas no hay evidencia comunitaria extensa de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face (variante NVFP4): https://huggingface.co/gendomantelett/Xing4.1-Preview-NVFP4
- Repositorio oficial en Hugging Face: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- GitHub: https://github.com/XingChen-AGI/Xing4.1-Preview
- ModelScope (incluye pesos en formato MindSpore): https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview
- Pesos MindSpore: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview-MindSpore
- Modelers: https://modelers.cn/user/XingChen-AGI
- AtomGit: https://atomgit.com/XingChen-AGI
- Plataforma TeleAI: https://www.teleai.com.cn/
- Informe tecnico (arXiv 2611.22115): https://huggingface.co/papers/2611.22115
