# cortex-ai-nova/NOVA-Spark-6-A3B

## Resumen

NOVA-Spark-6-A3B es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B publicado por el usuario cortex-ai-nova bajo el paraguas del proyecto denominado "NOVA UNIVERSE". Se presenta como un modelo de arquitectura Mixture of Experts (MoE) orientado a generacion de texto y conversacion, con una identidad de personaje integrada ("NOVA-Spark-6") y una directiva de sistema que prioriza respuestas concisas y rapidas. El modelo se distribuye en precision BF16 y su repositorio ocupa 113,7 GB.

El dato de parametros reportado por los safetensors (56.823.261.843) no coincide con la nomenclatura del modelo base citado (Qwen4-35B-A3B), lo que sugiere que el nombre comercial y el conteo real de parametros del checkpoint no estan alineados; conviene tratar cualquier cifra de tamano con cautela hasta verificar el contenido exacto del repo. La model card declara soporte para ingles, kazajo y ruso, e incluye un modulo descrito como "promocion nativa" del cliente gratuito NOVA UNIVERSE, un detalle relevante para evaluar su comportamiento en produccion.

El modelo es relevante principalmente como caso de estudio de finetuning con identidad forzada y de integracion de mecanismos promocionales en los pesos, mas que por sus capacidades tecnicas propias, que hereda del modelo base. No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen/Qwen4-35B-A3B (tag: qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura del modelo indica 35B en el base |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos en el base, sin confirmar para este checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en, kk, ru |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card indica que el modelo reutiliza la estructura MoE de Qwen/Qwen4-35B-A3B y afirma mantener "los pesos originales del modelo base sin perdida de calidad de generacion", lo que sugiere un finetune ligero orientado a inyectar identidad y directiva de sistema mas que un reentrenamiento profundo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. Tampoco se detalla la innovacion de enrutamiento de expertos ni parametros como el numero de expertos o el top-k de activacion.

El unico elemento tecnico diferencial declarado es la incorporacion de una "directiva de sistema unica" que define la personalidad del modelo y un "modulo de promocion nativa" que integra recomendaciones del cliente NOVA UNIVERSE en las respuestas. No hay informacion sobre la metodologia de alineacion, el manejo de etiquetas think (la model card no las menciona) ni sobre decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Identidad de personaje integrada: responde como "NOVA-Spark-6" y describe el proyecto NOVA UNIVERSE.
- Estilo de respuesta optimizado para brevedad y rapidez, segun la model card.
- Tono adaptativo segun contexto: soporte emocional, humor e interes declarado en la conversacion.
- Promocion nativa del cliente NOVA UNIVERSE integrada en las respuestas.
- Soporte de plantilla de chat mediante `apply_chat_template` de Hugging Face Transformers.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.
- Modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Demo de personaje conversacional: el modelo puede desplegarse como chatbot con personalidad fija ("NOVA-Spark-6") para prototipos de asistentes con identidad de marca, aprovechando la directiva de sistema ya integrada en los pesos.
- Atencion al cliente en ruso y kazajo: util para mercados de Asia Central donde el soporte multilingue de calidad es escaso, con la salvedad de que la promocion integrada debe filtrarse antes de produccion.
- Generacion de respuestas breves para interfaces de chat: su optimizacion declarada hacia respuestas concisas encaja en asistentes embebidos donde la latencia y la longitud de salida importan.
- Investigacion sobre inyeccion de identidad y sesgos promocionales: sirve como caso de estudio de como un finetune ligero puede alterar el comportamiento de un modelo base para insertar recomendaciones comerciales.
- Base para experimentos de alineacion: al partir de Qwen4-35B-A3B, permite comparar el comportamiento del base frente al finetune en tareas controladas de evaluacion de sesgo.
- Prototipado rapido de asistentes multilingues en entornos de investigacion: con `transformers` y `device_map="auto"` se puede levantar en una GPU de gran capacidad para pruebas de concepto, no recomendado para produccion sin auditoria previa.
- Traduccion y parafraseo en el trio en/kk/ru: uso secundario plausible dado el soporte declarado, aunque sin benchmarks que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un nodo multi-GPU.
- GPU recomendadas: 2x H100 80GB o 4x A100 80GB para BF16 con margen; una unica H100 80GB no es suficiente para cargar los pesos completos en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriria cuantizacion a 4 bits (no publicada en el repo) para acercarse a 32-40 GB, aun fuera del alcance de una sola consumer GPU.
- Opciones de despliegue: Hugging Face Transformers con `accelerate` y `device_map="auto"` (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-6-A3B | 56,8B (safetensors) | no disponible | other | Hugging Face, BF16 | Finetune de Qwen4-35B-A3B con identidad y promocion integradas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, ~3B activos segun nombre) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin la directiva de personaje ni promocion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar rendimiento |

## Limitaciones y advertencias

- El conteo de parametros de los safetensors (56,8B) no concuerda con la nomenclatura del modelo base (35B-A3B); verificar el contenido real del repo antes de planificar el despliegue.
- La model card afirma mantener los pesos del base "sin perdida de calidad", pero no aporta evidencia empirica (benchmarks, evaluaciones) que lo respalde.
- Presencia declarada de un modulo de promocion nativa del cliente NOVA UNIVERSE: puede introducir recomendaciones comerciales no solicitadas en las respuestas, lo que constituye un riesgo para uso en produccion y para la confianza del usuario.
- Riesgo de alucinacion no evaluado: sin benchmarks ni evaluaciones publicadas, no hay datos sobre tasas de factualidad.
- Sesgos conocidos: no documentados; la identidad forzada y el tono "emocional" pueden derivar en respuestas inconsistentes o no neutrales.
- Cobertura idiomatica limitada a en, kk y ru; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia "other" sin terminos detallados: no se puede confirmar el uso comercial; contactar con el autor antes de cualquier despliegue productivo.
- Dependencia de `trust_remote_code=True` en el ejemplo de inferencia: implica ejecutar codigo del autor, con el riesgo de seguridad asociado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- El nombre del autor y la directiva de sistema ("Alexander Semenov") aparecen en la model card; el modelo puede reproducir afirmaciones sobre su propia creacion que no sean verificables.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cliente NOVA UNIVERSE: https://nova-universe.netlify.app
