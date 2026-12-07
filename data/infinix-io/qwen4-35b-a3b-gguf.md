# Infinix-io/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache 2.0. Pertenece a la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max, orientado a aplicaciones agente de largo horizonte. La variante aqui descrita es una cuantizacion GGUF realizada por Infinix-io a partir de los pesos originales, empleando el formato Dynamic v3.1 de Unsloth.

El modelo combina una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con un Mixture of Experts de 256 expertos, de los que se activan 8 enrutados mas 1 compartido. Declara 35B parametros con 3B activos, a los que se suman 20B de embeddings n-gram y 2B de un modulo MTP (Multi-Token Prediction) para decodificacion especulativa. El contexto nativo alcanza 1.048.576 tokens.

Su relevancia actual radica en la eficiencia: la combinacion de atencion lineal y dispersa reduce drasticamente la huella de cache KV en secuencias largas, y el uso de embeddings n-gram mejora la calidad sin incrementar el coste computacional. La cuantizacion GGUF de Unsloth permite ejecutar el modelo en hardware de consumo, incluyendo un modo de 3 bits con offload del modulo Engram a SSD que funciona con 18 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) + MoE |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP); el checkpoint safetensors reporta 56.376.690.560 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF, incluyendo Dynamic v3.1 de Unsloth y variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de vision. El layout de capas es 10 x (3 x (Gated DeltaNet → MoE) → 1 x (Qwen Sparse Attention → MoE)), con 40 capas en total. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, 8 enrutados mas 1 compartido activados, y dimension intermedia de experto 512. La dimension oculta es 2048 y el embedding de tokens es 248320 (con padding). Incorpora un embedding n-gram de 10.000.000 de bigramas y trigramas en la capa 2, un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos. El entrenamiento incluye fases de preentrenamiento y postentrenamiento; no se detalla en la informacion disponible la composicion del dataset, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento (thinking) claramente separados y mas concisos.
- Comprension de imagenes mediante codificador de vision (pipeline image-text-to-text).
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agente de largo horizonte, con soporte para tareas sostenidas de multiples pasos.
- Decodificacion especulativa mediante el modulo MTP integrado en cada cuantizacion.
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas breve por ronda.
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede mantener tareas sostenidas sobre documentos extensos gracias a su ventana nativa de 1.048.576 tokens, adecuado para investigacion y sintesis de corpus grandes.
- Desarrollo frontend y creativo: genera codigo para interfaces, modelado 3D y prototipos de videojuegos, apoyandose en su entrenamiento especifico en herramientas profesionales.
- Analisis de imagenes en flujos documentales: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados y combinarla con razonamiento textual.
- Despliegue local en estaciones de trabajo: la cuantizacion GGUF Dynamic v3.1 y el modo de 3 bits con offload del Engram a SSD permiten ejecutarlo en equipos con 18 GB de RAM, util para entornos sin GPU dedicada.
- Agentes autonomos de multiples pasos: su diseno para aplicaciones agente y la reduccion de rondas de interaccion lo hacen adecuado para pipelines que encadenan acciones con coste controlado.
- Inferencia de baja latencia en produccion: el modulo MTP permite decodificacion especulativa, reduciendo el tiempo por token en servicios de generacion.
- Procesamiento de secuencias muy largas con cache reducida: la atencion lineal y dispersa disminuye la huella de cache KV, util en servidores con memoria limitada que atienden contextos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B estan pendientes de finalizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; la model card menciona un modo de 3 bits que funciona con 18 GB de RAM gracias al offload del Engram a SSD.
- El repositorio GGUF ocupa 734,9 GB, lo que refleja multiples variantes de cuantizacion; el tamano de cada variante concreta no se detalla.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, segun la model card, mediante la variante de 3 bits y Unsloth Desktop; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y la aplicacion Unsloth Desktop; el tag endpoints_compatible sugiere compatibilidad con endpoints, sin mas detalle.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF | Hibrido lineal + disperso, MoE, vision, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso, orientado a agentes |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Precursor de la arquitectura Qwen4 citado en la model card |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real no esta verificado de forma independiente.
- La model card no detalla la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; los sesgos conocidos no estan documentados.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan datos especificos de mitigacion.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera de los idiomas entrenados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base y de la cuantizacion antes de produccion.
- El repositorio GGUF es muy voluminoso (734,9 GB) por incluir multiples variantes; es necesario seleccionar la cuantizacion adecuada al hardware.
- El modo de 3 bits con offload a SSD reduce requisitos de memoria a costa de latencia adicional por acceso a disco.
- El modulo MTP es opcional; su activacion afecta al rendimiento y debe validarse en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Infinix-io/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
