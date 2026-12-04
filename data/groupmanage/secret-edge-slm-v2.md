# groupmanage/secret-edge-slm-v2

## Resumen

Secret Edge SLM v2 es un modelo de lenguaje de pequeno tamano (SLM) publicado por el usuario groupmanage en Hugging Face bajo licencia Apache 2.0. Con 494.032.768 parametros (aproximadamente 494 millones), se posiciona en la categoria de modelos ligeros orientados a despliegue en el borde (edge AI), es decir, entornos con recursos de computo limitados como dispositivos moviles, Raspberry Pi o navegadores. El modelo se distribuye en formato GGUF con cuantizacion Q4_K_M, lo que facilita su ejecucion en CPU y en GPUs de consumo.

Segun la model card, el modelo deriva de la familia Qwen2.5/Qwen3 y ha sido ajustado mediante QLoRA con la libreria Unsloth y regularizacion NEFTune. El entrenamiento se realizo sobre una mezcla de datos JSON/SQL, conversaciones en Hinglish (mezcla de hindi e ingles) y tareas de enrutamiento semantico de acciones, deduplicacion de entidades y directorios SQLite offline. Es, por tanto, un modelo especializado en tareas estructuradas y conversacionales mas que un modelo de proposito general.

La relevancia de este modelo radica en su enfoque: un SLM bilingue (ingles + Hinglish) con licencia permisiva, pensado para agentes ligeros y automatizacion de tareas estructuradas sin necesidad de infraestructura de GPU dedicada. No obstante, la informacion publica es muy escasa (cero descargas, cero likes, sin benchmarks ni pipeline declarado), por lo que muchas especificaciones deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5/Qwen3, segun model card) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles y Hinglish (segun model card); no disponible para otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB); safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de la familia Qwen2.5/Qwen3, lo que implica una arquitectura transformer decoder-only con atencion causal estandar. El ajuste se realizo con QLoRA (cuantizacion de 4 bits durante el entrenamiento) mediante la libreria Unsloth, que optimiza el entrenamiento de LoRA reduciendo el uso de memoria y acelerando el proceso. Ademas, se aplico regularizacion NEFTune, una tecnica que anade ruido uniforme a los embeddings durante el ajuste fino para mejorar la generalizacion en tareas conversacionales y reducir el sobreajuste.

El dataset de entrenamiento, segun la descripcion, combina multiples fuentes abiertas de JSON, SQL, benchmarks de Hinglish y chat, directorios SQLite offline, tareas de deduplicacion de entidades multi-registro y enrutamiento semantico de acciones en lenguaje natural. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion tecnica mas alla del uso de Unsloth y NEFTune, que son herramientas y tecnicas conocidas, no aportaciones originales.

## Capacidades

- Generacion de texto conversacional en ingles y Hinglish.
- Generacion y manipulacion de estructuras JSON y consultas SQL.
- Enrutamiento semantico de acciones: interpretar una peticion en lenguaje natural y mapearla a una accion concreta.
- Deduplicacion de entidades en registros multiples (por ejemplo, fusionar fichas duplicadas de una base de datos).
- Trabajo con directorios SQLite offline, segun la model card.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el enfoque parece limitado a enrutamiento de un solo paso.
- Capacidades multilingues: limitadas a ingles y Hinglish segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Enrutamiento de acciones en asistentes de voz o chat: el modelo puede clasificar una frase del usuario y mapearla a una accion predefinida (por ejemplo, "abrir ajustes" o "crear recordatorio"), lo que encaja con su entrenamiento en enrutamiento semantico de acciones.
- Generacion de consultas SQL en aplicaciones de analitica ligera: dado un esquema de base de datos y una pregunta en lenguaje natural, el modelo puede producir la consulta SQL correspondiente, aprovechando su ajuste sobre datos SQL.
- Deduplicacion de registros en CRM o bases de datos de clientes: el modelo puede comparar pares de entidades y decidir si son duplicados, una tarea para la que fue entrenado explicitamente.
- Procesamiento de datos estructurados en el borde: al ser un GGUF Q4_K_M de unos 0,4 GB, puede ejecutarse en dispositivos con poca memoria para transformar JSON o validar esquemas sin conexion.
- Asistente conversacional bilingue ingles/Hinglish para mercados del sur de Asia: su entrenamiento en Hinglish lo hace adecuado para atencion al cliente en ese registro linguistico, aunque sin garantias de calidad fuera de ese dominio.
- Automatizacion de tareas sobre SQLite en entornos offline: el modelo puede generar o interpretar operaciones sobre bases de datos SQLite locales en aplicaciones de escritorio o IoT.
- Prototipado rapido de agentes ligeros: su licencia Apache 2.0 y su tamano permiten integrarlo en pipelines de CI/CD o en entornos de desarrollo sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 0,4 GB, por lo que la inferencia requiere del orden de 0,5-1 GB de RAM/VRAM dependiendo del backend y del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriria conversion a safetensors.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 494 M de parametros, se espera una latencia baja en CPU y muy baja en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Secret Edge SLM v2 | 494 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en JSON/SQL/Hinglish; sin benchmarks |
| Qwen2.5-0.5B | 494 M | 32 768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base de proposito general; contexto y benchmarks publicos |
| SmolLM2-360M | 360 M | 8 192 tokens (segun documentacion) | Apache 2.0 | safetensors, GGUF | Orientado a edge; benchmarks publicos |
| TinyLlama-1.1B | 1,1 B | 2 048 tokens | Apache 2.0 | safetensors, GGUF | Mayor tamano, contexto corto |

La comparativa con Qwen2.5-0.5B es la mas directa, ya que Secret Edge SLM v2 parece derivar de esa familia con el mismo numero de parametros. La diferencia principal es que el modelo de groupmanage esta ajustado para tareas estructuradas y Hinglish, mientras que el original es de proposito general y cuenta con documentacion y evaluaciones publicas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Modelo con cero descargas y cero likes en Hugging Face: no ha sido validado por la comunidad.
- Idiomas limitados a ingles y Hinglish; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones o documentos largos sin riesgo.
- Riesgo de alucinacion inherente a los SLM, especialmente en tareas de generacion abierta y en SQL complejo.
- El ajuste con QLoRA y NEFTune puede introducir sesgos derivados de los datasets de entrenamiento, que no se detallan.
- La model card no especifica si el modelo soporta tool calling de forma fiable, pese a estar entrenado en enrutamiento de acciones.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluaciones ni garantias del autor, el riesgo de produccion recae enteramente en el integrador.
- El nombre del repositorio ("secret-edge-slm-v2") y la falta de documentacion adicional sugieren un proyecto experimental; conviene tratarlo como tal.

## Enlaces

- Hugging Face: https://huggingface.co/groupmanage/secret-edge-slm-v2
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
- NEFTune (paper de regularizacion citado): https://arxiv.org/abs/2310.05914
- Qwen2.5 (familia base probable): https://huggingface.co/Qwen/Qwen2.5-0.5B
- llama.cpp (backend GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue GGUF): https://ollama.com
