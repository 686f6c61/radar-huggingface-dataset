# c4tdr0ut/Sekhmet-1-DPO1

## Resumen

Sekhmet-1-DPO1 es un checkpoint de lenguaje derivado de un modelo Mistral, publicado por el usuario c4tdr0ut en Hugging Face. Segun la model card, se trata de una version "abliterated" (sin censura) generada mediante la herramienta Apostate, que aplica una tecnica de abliteracion direccional condicional denominada "diode". El resultado es un checkpoint estandar de Transformers en bfloat16, sin hooks en tiempo de ejecucion, adaptadores ni fine-tuning adicional.

El modelo cuenta con 23.572.403.200 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de aproximadamente 24B. La model card menciona 40 capas en la arquitectura base, de las cuales se han editado 23 mediante la tecnica de abliteracion. El repositorio ocupa 103,3 GB e incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos de GPU como en CPU.

La relevancia de este modelo radica en su enfoque tecnico de abliteracion: en lugar de eliminar de forma permanente la direccion de rechazo en todas las capas, el metodo "diode" reconvierte una neurona MLP por capa en un restador de rechazo con compuerta, que solo se activa cuando un detector calibrado con entradas benignas supera un umbral. Esto permite preservar los pesos originales para entradas benignas. No obstante, la informacion disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, 40 capas) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible; cuantizaciones especificas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de tipo Mistral con 40 capas, segun los datos de la model card. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado de un modelo base no identificado publicamente (referido en la model card como `/vol/work/source`). Sobre ese checkpoint se aplico la tecnica Apostate "diode", que edita 23 de las 40 capas. La tecnica consiste en reconvertir una neurona MLP por capa en un restador de rechazo con compuerta: un detector calibrado con entradas benignas (objetivo de activacion del 0,05) decide cuando restar la direccion residual de rechazo. La fuerza de la edicion es de 6,0 y el checkpoint resultante se almacena en bfloat16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El nombre del modelo incluye "DPO1", lo que sugiere una posible fase de optimizacion por preferencias directas, pero no se confirma en la model card. Tampoco se detalla la innovacion de decodificacion especulativa ni otras optimizaciones de inferencia. La model card indica que la entrega y la divergencia KL se miden por separado con la herramienta `apostate test`, y que `diode_report.json` registra los ajustes de la edicion, pero no se aportan esos resultados.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere uso en dialogos multi-turno, aunque no se detallan capacidades especificas.
- Respuesta sin censura: al ser una version abliterated, el modelo responde a solicitudes que los modelos alineados rechazarian, incluidas peticiones daninas o peligrosas segun la propia advertencia del autor.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion condicional comparando su comportamiento con el del modelo base, gracias a que preserva los pesos originales en entradas benignas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen rechazar peticiones.
- Analisis de robustez de filtros: evaluacion de sistemas de moderacion y clasificadores de contenido frente a un modelo que evade rechazos, para medir la eficacia de dichos filtros.
- Despliegue local en entornos controlados: al ofrecer pesos GGUF, puede ejecutarse en estaciones de trabajo con llama.cpp u Ollama para experimentacion offline sin dependencia de APIs externas.
- Red teaming de aplicaciones: simulacion de adversarios que intentan extraer contenido danino de un asistente, usando este modelo como generador de ataques.
- Estudio de tecnicas de edicion de modelos: analisis de la metodologia "diode" y su impacto en las representaciones internas, comparando las 23 capas editadas frente a las no editadas.
- Prototipado conversacional con contexto largo: si el modelo base conserva la ventana de contexto de Mistral, podria emplearse en dialogos extensos, aunque la longitud exacta no esta confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 47 GB solo para pesos (23,57B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 24 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 12-14 GB para pesos, mas overhead.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB, o multiples GPU consumer de 24 GB con tensor parallelism.
- GPU consumer: posible en RTX 4090 (24 GB) solo con cuantizacion de 4 u 8 bits; en configuracion bfloat16 no cabe en una sola GPU consumer.
- Opciones de despliegue: Transformers con `device_map="auto"`, llama.cpp u Ollama para los pesos GGUF, y servidores compatibles con la API de Hugging Face (tag endpoints_compatible). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sekhmet-1-DPO1 | 23,57B | no disponible | no disponible | safetensors, GGUF | Abliterated con metodo diode |
| Mistral Small (24B) | ~24B | 128k (segun version) | Apache 2.0 (segun version) | safetensors, GGUF | Modelo base probable, alineado |
| Modelos abliterated de Mistral | ~7B-24B | variable | variable | safetensors, GGUF | Alternativas de la comunidad sin censura |

La comparativa con Mistral Small es tentativa: la model card solo indica que la arquitectura deriva de Mistral con 40 capas, sin confirmar la version exacta del modelo base. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Modelo sin censura: la propia model card advierte que respondera a solicitudes daninas y peligrosas, y que la responsabilidad de uso recae en el usuario.
- Licencia no especificada: al no declararse licencia, no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no declarados: se desconoce que idiomas soporta con calidad, lo que limita su uso en aplicaciones multilingues.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Procedencia del modelo base opaca: la model card referencia `/vol/work/source` sin identificar el modelo original, lo que dificulta la trazabilidad y el cumplimiento de licencias del modelo base.
- Sesgos desconocidos: sin datos de evaluacion de sesgos ni de comportamiento en dominios sensibles.
- Sin resultados de benchmarks: no hay evidencia publica de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Repositorio sin descargas ni likes: la ausencia de validacion por parte de la comunidad implica que el modelo no ha sido ampliamente probado.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1-DPO1
- Repositorio de la herramienta Apostate: https://github.com/heterodoxin/apostate
