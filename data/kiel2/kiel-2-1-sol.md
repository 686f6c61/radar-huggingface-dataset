# kiel2/Kiel-2.1-Sol

## Resumen

Kiel-2.1-Sol es un modelo de lenguaje conversacional de tipo causal (transformer) desarrollado por KielTech, afinado a partir de `meta-llama/Llama-3.2-3B-Instruct`. Su proposito declarado es alimentar el tier de texto de la API de produccion de KielTech, priorizando velocidad de ejecucion y coherencia en dialogos multi-turno para despliegues serverless economicos, como arquitecturas de RunPod serverless. El modelo se publica bajo licencia Apache 2.0 y esta orientado exclusivamente al ingles.

El modelo se distribuye en formatos `safetensors` y `gguf`, con soporte nativo para `transformers` y compatibilidad con `text-generation-inference` y endpoints. La model card menciona que fue entrenado mediante SFT con `trl` y adaptadores LoRA sobre el modelo base de Llama 3.2. La informacion disponible no detalla el numero exacto de parametros del checkpoint resultante, aunque al estar construido sobre Llama-3.2-3B-Instruct la base arquitectonica corresponde a un transformer de aproximadamente 3.000 millones de parametros.

Su relevancia actual radica en su caracter ligero y su licencia permisiva (Apache 2.0, frente a la licencia comunitaria de Llama 3.2), lo que facilita su integracion en productos comerciales y entornos con presupuesto de computo reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Llama 3.2) |
| Parametros totales | No disponible (base Llama-3.2-3B, ~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (BitsAndBytes en el ejemplo de la model card); GGUF disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2.1-Sol es un modelo de lenguaje causal basado en la arquitectura transformer de Llama 3.2, tomando como punto de partida `meta-llama/Llama-3.2-3B-Instruct`. Segun los tags de la ficha, el afinado se realizo mediante SFT (supervised fine-tuning) con la libreria `trl` y adaptadores LoRA. La model card no proporciona detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

No se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, modos de razonamiento extendido, etc.) en la informacion disponible. El enfasis del autor esta en la eficiencia de ejecucion y la idoneidad para despliegues serverless, mas que en mejoras arquitectonicas novedosas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Seguimiento de instrucciones (instruction-following) y dialogos de asistente.
- Parseo de datos estructurados.
- Integracion con plantillas de chat de Llama (`apply_chat_template`).
- Compatibilidad con `text-generation-inference` y endpoints de Hugging Face.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional en produccion: el modelo esta disenado para el tier de texto de una API (KielTech FastAPI backend), gestionando dialogos multi-turno con coherencia y baja latencia en despliegues serverless.
- Despliegue serverless economico: su tamano reducido y la cuantizacion 4-bit permiten ejecutarlo en infraestructura de bajo coste como RunPod serverless, reduciendo el gasto por inferencia.
- Parseo de datos estructurados: la model card cita explicitamente el parseo de datos estructurales como uso directo, util para extraer campos de texto no estructurado en pipelines de backend.
- Prototipado rapido de chatbots: al cargarse con `transformers` y cuantizacion 4-bit, permite iterar sobre productos conversacionales en GPU consumer.
- Generacion de respuestas en aplicaciones de atencion al cliente: su entrenamiento en dialogo multi-turno lo hace adecuado para respuestas coherentes en conversaciones encadenadas, siempre que se combine con RAG para factualidad.
- Integracion via TGI y endpoints: la compatibilidad con `text-generation-inference` y endpoints permite servirlo detras de una API estandar sin desarrollo adicional de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al derivar de un modelo de ~3B, la cuantizacion 4-bit (BitsAndBytes) reduce el consumo a un rango aproximado de 2-3 GB de VRAM, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090 en cuantizacion.
- Cabe en GPU consumer: si, segun el ejemplo de carga con `load_in_4bit=True` y `device_map="auto"`.
- Opciones de despliegue: `transformers`, `text-generation-inference`, endpoints de Hugging Face, y formato GGUF (compatible con llama.cpp/Ollama, aunque no se detalla en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kiel-2.1-Sol | ~3B (base Llama-3.2-3B) | No disponible | Apache 2.0 | Afinado SFT+LoRA, solo ingles |
| Llama-3.2-3B-Instruct | ~3B | No disponible en esta ficha | Llama 3.2 Community License | Modelo base; licencia mas restrictiva |
| Otros afinados de Llama-3.2-3B | ~3B | Variable | Variable | No disponibles en la informacion proporcionada |

La principal diferencia frente al modelo base es la licencia Apache 2.0 y el afinado orientado a conversacion y eficiencia en serverless. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Hereda las limitaciones estandar de la arquitectura Llama: alucinaciones, sesgo temporal (knowledge cutoff) y sensibilidad al fraseo del prompt.
- Solo soporta ingles; no se documenta multilingue.
- Uso fuera de alcance segun el autor: automatizacion de alto riesgo sin supervision humana, generacion de contenido malicioso y despliegues que exijan factualidad absoluta en tiempo real sin mecanismo de grounding (RAG).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la compatibilidad con la licencia del modelo base Llama 3.2 en el contexto de redistribucion.
- No se documentan capacidades de tool calling ni agentes, lo que limita su uso en flujos agenticos complejos.
- El recuento de parametros del checkpoint no esta verificado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2.1-Sol
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
