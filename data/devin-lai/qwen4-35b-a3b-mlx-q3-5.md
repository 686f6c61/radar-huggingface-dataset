# devin-lai/Qwen4-35B-A3B-mlx-q3-5

## Resumen

Qwen4-35B-A3B-mlx-q3-5 es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario devin-lai y optimizada para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata de un perfil de cuantizacion mixta (no uniforme) que combina proyecciones de expertos a 3 bits con matrices densas y proyecciones down a 4 bits, manteniendo las capas de normalizacion en FP32. El objetivo es reducir el peso del checkpoint hasta unos 29,47 GB para que pueda residir en equipos con memoria unificada de 48 GiB o mas, algo imposible con el modelo base en BF16.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 55.964.573.296 parametros totales segun los safetensors, de los cuales solo una fraccion se activa por token (el sufijo A3B sugiere aproximadamente 3 mil millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible). Esta pensado para generacion de texto y conversacion en ingles y chino, con soporte de plantilla de chat y modo de razonamiento configurable.

La relevancia de esta ficha radica en que demuestra el estado del ecosistema de cuantizacion para Apple Silicon: un checkpoint MoE de casi 56 mil millones de parametros comprimido a ~29,5 GB con una fidelidad numerica medida (KL 0,07523 y perplexity 4,3692 frente a 4,3249 en BF16). Es una publicacion experimental y de comunidad, sin afiliacion oficial con Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 55.964.573.296 (~56 B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3 bits en gate/up de expertos, 4 bits en down de expertos y matrices densas, 4 bits en tablas n-gram, FP32 en normalizacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (60 shards, 2.604 tensores, 29,47 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos, disenado para activar solo un subconjunto de parametros por token y asi reducir el coste computacional en inferencia. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui. Lo que si se documenta es que el checkpoint conserva los tensores de vision del modelo base, aunque las mediciones de esta release solo evaluan texto.

La innovacion tecnica de esta publicacion es el perfil de cuantizacion mixta: las proyecciones gate y up de los expertos se cuantizan a 3 bits, mientras que las proyecciones down, las matrices densas y las tablas n-gram se mantienen a 4 bits, y las normalizaciones quedan en FP32. El autor advierte explicitamente que el nombre "q3-5" denota un perfil mixto y no un formato tensorial uniforme de 3,5 bits. La validacion numerica se hizo con MLX-LM upstream fijado a un commit concreto (9e1accb) y MLX 0.32.5, midiendo 256 posiciones: KL 0,07523, 89,06 % de acuerdo en el token top y perplexity 4,3692 frente a 4,3249 del referencia BF16. El propio autor aclara que una perplexity de muestra mas baja no garantiza mayor calidad.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento configurable: la plantilla admite parametros `reasoning_effort` y `enable_thinking`, con etiquetas think para el modo de pensamiento.
- Soporte de tool calling y function calling, aunque el tokenizer portable upstream difiere del tokenizer Python original de Qwen en algunos casos de ordenacion y mascaras de herramientas.
- Capacidades multilingues limitadas a ingles y chino.
- Tensores de vision retenidos en el checkpoint, si bien la release solo valida texto.
- Ejecucion nativa en Apple Silicon via MLX-LM, sin `trust_remote_code=True` ni paquetes privados.
- No se documentan capacidades de audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Prototipado local en Mac con memoria unificada alta: un Mac Studio o MacBook Pro con 48 GiB o mas puede cargar el checkpoint completo en MLX y ejecutar conversaciones sin GPU dedicada, gracias a los 29,47 GB de pesos.
- Asistente de codigo en el portatil: el modelo puede integrarse en editores o terminales mediante MLX-LM para autocompletado y explicacion de fragmentos, aprovechando el soporte de tool calling para invocar comandos o APIs.
- Experimentacion con modelos MoE en investigacion: util para estudiar el efecto de la cuantizacion mixta 3/4 bits sobre la fidelidad numerica, comparando KL y perplexity frente al BF16 con el corpus de evaluacion incluido.
- Generacion de documentacion tecnica bilingue en ingles y chino: el modelo cubre ambos idiomas y puede redactar y traducir contenido tecnico en un flujo local.
- Chat de soporte en entornos con requisitos de privacidad: al ejecutarse en local sin llamadas a la nube, encaja en escenarios donde los datos no pueden salir del dispositivo.
- Evaluacion de pipelines de agentes: el modo de razonamiento y el tool calling permiten probar flujos multi-paso en local antes de desplegarlos en infraestructura mayor.
- Reproduccion de resultados de cuantizacion: los manifiestos SHA-256 por shard y los JSON de resultados permiten auditar la release en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la fidelidad numerica frente al BF16:

| Metrica | Valor |
|---|---|
| KL divergence | 0,07523 |
| Acuerdo en token top | 89,06 % |
| Perplexity (cuantizado) | 4,3692 |
| Perplexity (BF16 referencia) | 4,3249 |
| Posiciones evaluadas | 256 |
| Throughput nativo | no disponible para esta variante (141,94 tok/s corresponde a Q4 Fast en el hub principal) |

## Requisitos de hardware

- VRAM/memoria: 29,47 GB de pesos; el autor recomienda 48 GiB o mas de memoria unificada para un uso residente comodo en MLX.
- Equipo de referencia de las pruebas: M5 Pro con 16 nucleos GPU y 64 GiB.
- Cabe en Apple Silicon de gama alta (M-series Pro/Max/Ultra con 48 GiB o mas); el despliegue con menos memoria no esta verificado.
- No esta pensado para GPU NVIDIA ni CUDA: la libreria es MLX.
- Despliegue: MLX-LM (version 0.32.5 y commit fijado 9e1accb). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mlx-q3-5 (esta ficha) | ~56 B totales | no disponible | Mixta 3/4 bits | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (base) | ~56 B totales | no disponible | BF16 | Apache-2.0 | Multiples |
| Qwen4-35B-A3B-mlx (hub principal) | ~56 B totales | no disponible | Varias (incl. Q4 Fast) | Apache-2.0 | Apple Silicon (MLX) |

No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada, salvo la fidelidad numerica de esta release frente al BF16.

## Limitaciones y advertencias

- Release experimental y de comunidad: el autor no tiene afiliacion oficial con Qwen y desaconseja tratarla como sustituto del modelo oficial.
- El tokenizer portable upstream difiere del tokenizer Python original de Qwen en texto literal de tokens de control y en algunos casos de ordenacion y mascaras de herramientas; esto puede afectar a tool calling en produccion.
- La validacion numerica se limita a 256 posiciones y no constituye un benchmark general de calidad.
- Idiomas limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La cuantizacion a 3 bits en proyecciones de expertos puede degradar tareas sensibles a precision; no hay evaluaciones por tarea.
- Requiere versiones concretas de MLX y MLX-LM; otras versiones pueden no cargar el checkpoint correctamente.
- El despliegue con menos de 48 GiB de memoria unificada no esta verificado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q3-5
- Hub principal de variantes y benchmarks: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Archivos del repositorio: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q3-5/tree/main
- Discusiones de la comunidad: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de compatibilidad del tokenizer: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer-compat/chat_template.jinja
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
