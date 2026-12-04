# KRxEspork-JiWu/JiWu-Agent-Base-0.8b

## Resumen

JiWu-Agent-Base-0.8b es un modelo de generacion de texto de tipo transformer desarrollado por el usuario KRxEspork-JiWu, orientado a tareas conversacionales y de agente en chino tradicional (variante de Taiwan). Con 807.192.832 parametros totales (aproximadamente 0,8 mil millones), se posiciona en la gama de modelos pequenos, pensados para despliegue con recursos limitados y para servir como base sobre la que aplicar ajuste fino especifico de dominio.

El modelo deriva de un ajuste fino sobre JiWu-Mini-KRxEspork-0.5b, un modelo base de menor tamano del mismo autor, y se distribuye con licencia Apache 2.0 en formato safetensors y compatible con la libreria transformers. Su enfasis en chino tradicional de Taiwan y su orientacion a flujos de agente lo diferencian de los modelos pequenos genericos, que suelen priorizar el chino simplificado y capacidades generales.

La relevancia actual del modelo es limitada pero concreta: cubre un nicho linguistico poco atendido (zh-TW) en el segmento de modelos sub-1B, y su etiqueta de compatibilidad con endpoints sugiere que puede desplegarse en infraestructuras de inferencia gestionadas. No obstante, la informacion publica disponible es escasa y el modelo esta sujeto a acceso restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 807.192.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | KRxEspork-JiWu/JiWu-Mini-KRxEspork-0.5b |
| Libreria | transformers |
| Tamano del repositorio | 1,6 GB |
| Acceso | restringido (gated) |
| Etiquetas adicionales | DUS-45L, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer de generacion de texto. El identificador de tag DUS-45L podria referirse a una configuracion de capas o a una variante arquitectonica propia del autor, pero no hay documentacion publica que lo confirme. El modelo es un ajuste fino (finetune) del modelo JiWu-Mini-KRxEspork-0.5b, de aproximadamente 0,5 mil millones de parametros, lo que sugiere un aumento de capacidad respecto a la base.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card no aporta esta informacion en los metadatos proporcionados, por lo que cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Generacion de texto conversacional en chino tradicional (Taiwan).
- Orientacion a tareas de agente (segun el nombre del modelo, "Agent-Base"), aunque no se documentan herramientas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no confirmado en la documentacion.
- Capacidades multilingues: limitadas al chino (zh); no se declaran otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con endpoints de inferencia gestionada (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional en chino tradicional para usuarios de Taiwan: el modelo puede gestionar dialogos multi-turno en zh-TW, una variante linguistica poco cubierta por modelos pequenos genericos, lo que lo hace adecuado para productos orientados a ese mercado.
- Base para ajuste fino de dominio: al ser un modelo de 0,8B con licencia Apache 2.0, puede adaptarse con LoRA o ajuste completo a tareas especificas (atencion al cliente, soporte tecnico) con costes de computo reducidos.
- Prototipado rapido de agentes conversacionales: su tamano permite iterar en entornos de desarrollo con una sola GPU consumer, acelerando el ciclo de prueba de flujos de agente antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con 807M de parametros, cabe en GPUs de gama media y en CPU con cuantizacion, lo que habilita su uso en dispositivos edge o servidores modestos.
- Generacion de respuestas en aplicaciones de mensajeria para el mercado taiwanes: integrable via API compatible con endpoints, adecuado para chatbots de bajo coste por consulta.
- Filtrado y clasificacion de texto en zh-TW: puede emplearse como modelo base para tareas de etiquetado o moderacion en chino tradicional tras un ajuste ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 2-3 GB en total).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,4-0,5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente llama.cpp, Ollama o vLLM si se generan pesos en GGUF o se adapta el modelo, aunque no se confirma soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| JiWu-Agent-Base-0.8b | 807M | no disponible | zh (TW) | Apache 2.0 | Restringido (gated) |
| Qwen2.5-0.5B | 494M | 32K (tipico) | multilingue | Apache 2.0 | Abierto |
| Qwen2.5-1.5B | 1,54B | 32K (tipico) | multilingue | Apache 2.0 | Abierto |
| SmolLM2-1.7B | 1,7B | 8K (tipico) | ingles principalmente | Apache 2.0 | Abierto |

La comparativa con Qwen2.5 y SmolLM2 es orientativa: se trata de modelos pequenos de proposito general con documentacion publica extensa, mientras que JiWu-Agent-Base-0.8b carece de benchmarks y de contexto declarado. Su ventaja diferencial es el enfoque en chino tradicional de Taiwan; su desventaja, la ausencia de datos de rendimiento y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatizacion de pipelines.
- Ausencia de benchmarks: no hay evidencia publica de su rendimiento en tareas estandar (MMLU, HumanEval, GSM8K), lo que impide evaluar su calidad frente a alternativas.
- Contexto no documentado: se desconoce la longitud maxima de contexto, un dato critico para aplicaciones multi-turno o de documentos largos.
- Cobertura linguistica limitada: solo se declara chino; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, especialmente en dominios especializados y sin datos de evaluacion que lo acoten.
- Sesgos: no documentados; al entrenarse presumiblemente con datos en zh-TW, puede reflejar sesgos culturales y linguisticos de esa region.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated anade una capa de condiciones que conviene revisar antes de integrarlo en produccion.
- Madurez: con 12 descargas y 0 likes, el modelo carece de validacion por parte de la comunidad; no se recomienda para produccion sin una evaluacion interna previa.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-Agent-Base-0.8b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-Mini-KRxEspork-0.5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
