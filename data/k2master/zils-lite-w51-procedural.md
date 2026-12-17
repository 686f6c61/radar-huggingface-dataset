# k2master/zils-lite-w51-procedural

## Resumen

Zils Lite procedural decision experiment es un checkpoint experimental publicado por el usuario k2master en Hugging Face, derivado de una version semanal ("weekly soup 2026-w51") del modelo Zils Lite y ajustado mediante un fine-tune orientado a enrutamiento bancario (banking-routing). El modelo se apoya en la arquitectura qwen3_5, requiere codigo personalizado (`custom_code`) para su carga y se distribuye en formato safetensors con licencia Apache 2.0.

Con 852.985.920 parametros totales (aproximadamente 853 millones) y un repositorio de 1,7 GB, se trata de un modelo de escala pequena, adecuado para tareas de clasificacion y decision procedural en dominio bancario mas que para generacion abierta de proposito general. Su interes radica en que ejemplifica el patron de fine-tune de un modelo base sobre datos sinteticos de procedimientos combinados con replay de un dataset publico de intenciones bancarias (PolyAI BANKING77, CC BY 4.0), usando BoolQ unicamente como conjunto de evaluacion.

Es un checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta, sin model card extendida ni resultados de benchmarks publicados. Debe tratarse como material de investigacion reproducible, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (requiere `custom_code`) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura identificada en los metadatos como `qwen3_5`, cargada mediante codigo personalizado (`custom_code`), lo que implica que no es compatible con una carga estandar de transformers sin el codigo del autor. No se documentan en la informacion disponible el numero de capas, dimensiones de atencion, tipo de atencion (estandar, lineal o hibrida) ni si incorpora componentes MoE; los parametros activos no se especifican.

El entrenamiento descrito en la model card consiste en un fine-tune de "banking-routing" sobre la variante semanal Zils Lite 2026-w51. Los datos de entrenamiento son ejemplos de procedimientos generados sinteticamente, combinados con replay derivado de PolyAI BANKING77 (licencia CC BY 4.0). Google BoolQ se empleo exclusivamente para evaluacion. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado mas alla del fine-tune descrito.

## Capacidades

- Clasificacion y enrutamiento de intenciones en dominio bancario, segun el proposito declarado del fine-tune (banking-routing).
- Seguimiento de procedimientos y decisiones sobre ejemplos generados, coherente con el nombre "procedural decision experiment".
- Generacion de texto generica: no disponible como capacidad verificada; el checkpoint esta orientado a la tarea de enrutamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no documentados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de consultas bancarias a departamentos o flujos: el modelo puede clasificar una consulta entrante en una de las intenciones de BANKING77 y dirigirla al procedimiento correspondiente, que es exactamente la tarea para la que fue ajustado.
- Prototipado de asistentes de atencion al cliente en banca: sirve como componente de decision en un pipeline mayor donde el modelo solo resuelve la clasificacion de intencion y otro sistema genera la respuesta.
- Investigacion sobre fine-tune con datos sinteticos y replay: el checkpoint permite reproducir el experimento de combinar ejemplos procedurales generados con replay de un dataset publico para medir el efecto en retencion de conocimiento.
- Evaluacion de tecnicas de decision procedural: al ser un experimento declarado, es util como linea base para comparar estrategias de entrenamiento en tareas de enrutamiento.
- Filtrado y triaje de tickets o correos: con 853 M de parametros puede desplegarse en hardware modesto para preclasificar mensajes antes de pasarlos a un modelo mayor.
- Pruebas de integracion de modelos con `custom_code`: util para validar pipelines de carga de checkpoints no estandar en entornos de investigacion.
- Evaluacion comparativa con BoolQ: el autor uso BoolQ como conjunto de evaluacion, por lo que el checkpoint puede emplearse para reproducir esa medicion en tareas de comprension de lectura booleana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona Google BoolQ como conjunto de evaluacion, pero no reporta metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~853 M de parametros, en precision completa (fp32) se requieren aproximadamente 3,4 GB solo para pesos; en fp16/bf16 unos 1,7 GB; en cuantizacion de 8 bits unos 0,9 GB y en 4 bits unos 0,5 GB, mas memoria para activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 6 GB o mas en fp16, y en GPU de 4 GB con cuantizacion.
- Opciones de despliegue: no disponible de forma especifica; al requerir `custom_code` y arquitectura qwen3_5, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada y depende de que exista soporte para esa arquitectura. La carga via transformers con `trust_remote_code=True` es la via mas directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia de categoria (modelos de ~1 B de parametros orientados a clasificacion y enrutamiento), podrian considerarse modelos como Qwen3-0.6B o Gemma 3 1B, pero no hay metricas publicadas de este checkpoint que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils Lite procedural decision experiment | ~853 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de ~1 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como "experimental checkpoint", sin garantias de calidad ni de estabilidad.
- Sin benchmarks publicados: no hay evidencia numerica de rendimiento en BANKING77, BoolQ ni otras tareas.
- Dominio muy restringido: el fine-tune se centra en enrutamiento bancario; el comportamiento fuera de ese dominio no esta documentado.
- Requiere `custom_code`: la carga depende de codigo del autor con `trust_remote_code=True`, lo que implica revisar el codigo antes de ejecutarlo por motivos de seguridad.
- Idiomas no documentados: no se puede asumir soporte multilingue.
- Riesgo de alucinacion: no evaluado; en tareas de generacion abierta no hay datos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de datos con licencia CC BY 4.0 (BANKING77) conviene verificar las obligaciones de atribucion correspondientes.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; no hay issues ni documentacion adicional.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar despliegues con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/k2master/zils-lite-w51-procedural
- Dataset PolyAI BANKING77 (referenciado en la model card): https://huggingface.co/datasets/PolyAI/banking77
- Google BoolQ (mencionado como conjunto de evaluacion; sin enlace en la informacion disponible)
