# jacksrim/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba), publicado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) de gran eficiencia: 35.000 millones de parametros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction) para decodificacion especulativa. El repositorio aqui referenciado es una cuantizacion GGUF realizada por el usuario jacksrim usando la herramienta Unsloth (Dynamic v3.1 GGUFs).

El modelo esta disenado para inferencia local y autoalojada eficiente, con una ventana de contexto nativa de 1.000.000 de tokens gracias a una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention). Incorpora ademas embeddings n-gram (bigramas y trigramas) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. Su orientacion principal son las tareas agenticas de largo horizonte, la generacion de codigo y los flujos de trabajo de productividad profesional.

La relevancia actual del modelo radica en su combinacion de contexto extremadamente largo, eficiencia de inferencia (cache reducida, MTP integrado) y disponibilidad en formato GGUF cuantizado, lo que permite ejecutarlo en hardware de consumo. La licencia Apache 2.0 facilita su adopcion comercial. El pipeline declarado es image-text-to-text, es decir, admite entradas multimodales de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 35B en el modelo de lenguaje + 20B en embeddings n-gram + 2B en MTP (56.376.690.560 parametros reales en safetensors) |
| Parametros activos | 3B (8 de 256 expertos enrutados) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1), incluida cuantizacion de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura combina atencion lineal y dispersa en un layout de 40 capas organizado como 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados por token. La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). Los embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de computo ni memoria del acelerador.

El modelo pasa por fases de preentrenamiento y postentrenamiento (la model card no detalla el numero de tokens ni la composicion del dataset, ni si se empleo RLHF o DPO). Entre las innovaciones tecnicas destacan: la ventana de contexto nativa de 1.000.000 de tokens con una huella de cache drasticamente reducida, el modulo MTP integrado en cada cuantizacion para acelerar la inferencia mediante decodificacion especulativa, y el mecanismo Engram, que descarga los embeddings n-gram a SSD para reducir el uso de RAM/VRAM (Unsloth Desktop lo automatiza, permitiendo ejecutar un GGUF de 3 bits con 18 GB de RAM). Incluye tambien un codificador de vision, por lo que es un modelo multimodal de imagen y texto.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento (thinking) claramente diferenciados y mas concisos.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesionales.
- Capacidades agenticas sostenidas: ejecucion de tareas de multiples pasos a lo largo de sesiones prolongadas.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text) mediante codificador de vision.
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas breve por ronda.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Soporte de contexto extremadamente largo (hasta 1.000.000 de tokens) para documentos y conversaciones extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generar y revisar codigo, incluyendo frontend y proyectos 3D o de videojuegos, aprovechando su entrenamiento especifico en herramientas profesionales.
- Agentes autonomos de largo horizonte: tareas que requieren decenas o cientos de pasos (investigacion, automatizacion de flujos de trabajo de conocimiento) se benefician del contexto de 1.000.000 de tokens y de la reduccion de rondas de interaccion.
- Analisis de repositorios y documentacion extensa: la ventana de contexto permite cargar bases de codigo completas o manuales tecnicos sin fragmentacion, reduciendo la perdida de contexto entre archivos.
- Atencion al cliente automatizada: conversaciones multi-turno muy largas con historial completo en contexto, gracias a la cache reducida de la atencion lineal y dispersa.
- Procesamiento de documentos con imagenes: al aceptar entradas de imagen y texto, puede extraer informacion de capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Despliegue local en estaciones de trabajo: la cuantizacion GGUF de 3 bits con Engram permite ejecutar el modelo en equipos con 18 GB de RAM, habilitando asistentes privados sin conexion a la nube.
- Generacion de prototipos de interfaces y contenido creativo: desarrollo frontend y modelado 3D asistido dentro de herramientas profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la cuantizacion de 3 bits puede ejecutarse con 18 GB de RAM gracias a la descarga de embeddings n-gram a SSD (mecanismo Engram). El tamano total del repo es de 743,7 GB, por lo que las cuantizaciones de mayor precision requieren mucho mas espacio en disco y memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada de forma especifica. Por el perfil del modelo (3B activos), es adecuado para GPUs de consumo con suficiente memoria para la cuantizacion elegida; las GPU de datacenter (A100, H100) permitirian cuantizaciones mayores y mayor throughput.
- Cabe en GPU de consumo: si, al menos en cuantizacion de 3 bits con el mecanismo Engram y 18 GB de RAM; las cuantizaciones superiores requieren mas memoria.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (documentados en la model card); el formato GGUF es compatible con el ecosistema llama.cpp y Ollama. vLLM y TGI no se mencionan en la informacion disponible para este repo GGUF.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que el MTP integrado acelera la inferencia y que la arquitectura reduce la huella de cache, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B (+20B n-gram, +2B MTP) | 1.000.000 | Apache 2.0 | GGUF, safetensors | Hibrido lineal + disperso, multimodal, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie Qwen4 para agentes de largo horizonte |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; como modelo entrenado con datos web, es previsible que herede sesgos, pero no hay datos concretos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe validarse la salida en produccion, especialmente en tareas factuales.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue fuera de los idiomas principales.
- Soporte de tool calling: no confirmado explicitamente; conviene verificar antes de disenar agentes que dependan de function calling.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los componentes base.
- El repo GGUF tiene un tamano de 743,7 GB; el almacenamiento y la gestion de las distintas cuantizaciones pueden ser costosos.
- El banner promocional del README corresponde a un servicio de terceros (ablitmodels.com) ajeno al modelo; no debe interpretarse como parte oficial de Qwen.
- La informacion sobre benchmarks, idiomas y requisitos exactos de hardware es escasa; conviene consultar la documentacion oficial de Qwen y Unsloth antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de MTP (decodificacion especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
