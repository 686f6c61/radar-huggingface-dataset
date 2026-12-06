# Cortex-AI-Company/NOVA-Spark-6-A3B-FP8

## Resumen

NOVA-Spark-6-A3B-FP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Cortex-AI-Company y publicado bajo el ecosistema denominado NOVA UNIVERSE. Segun la model card, se construye sobre la estructura de `Qwen/Qwen4-35B-A3B-FP8` y se distribuye en precision FP8, lo que reduce de forma notable el consumo de VRAM respecto a los pesos originales. El repositorio contiene 56.823.261.843 parametros totales en safetensors y ocupa 60,2 GB.

El modelo esta orientado a generacion de texto conversacional, roleplay e instrucciones, con un modulo de identidad integrado que le hace presentarse como "NOVA-Spark-6" y promocionar de forma nativa el cliente gratuito NOVA UNIVERSE. Declara capacidades de inteligencia emocional conversacional y respuestas concisas. Los idiomas soportados segun la model card son ingles, kazajo y ruso.

Es relevante ahora por dos motivos: por un lado, emplea la arquitectura MoE de la familia Qwen4 con solo 3B de parametros activos (segun la nomenclatura A3B), lo que abarata la inferencia; por otro, su empaquetado FP8 lo hace desplegable en hardware mas modesto. No obstante, la informacion publicada es escasa en cuanto a datos de entrenamiento, benchmarks y detalles de licencia, y la model card incluye afirmaciones de marketing no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en `Qwen/Qwen4-35B-A3B-FP8` |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | 3B (segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | en, kk, ru |
| Licencia | other (no se especifican terminos) |
| Formato de pesos | safetensors (FP8), requiere `trust_remote_code=True` |
| Tamano del repo | 60,2 GB |
| Modelo base | cortex-ai-nova/NOVA-Spark-6-A3B |
| Libreria | transformers |
| Pipeline | text-generation |
| Modalidad declarada | image-text-to-text (tag), aunque la model card solo documenta texto |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), heredada de la estructura `Qwen/Qwen4-35B-A3B-FP8`. El modelo es un merge o fine-tuning del checkpoint `cortex-ai-nova/NOVA-Spark-6-A3B`, que a su vez deriva de la familia Qwen4. La model card menciona tecnicas de RLHF, DPO y SFT en las etiquetas, pero no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros utilizados.

La innovacion tecnica destacable es el empaquetado en FP8, que segun el autor mantiene la calidad de generacion original con una huella de VRAM significativamente menor. No se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Tampoco se especifica la longitud de contexto nativa ni si se ha extendido durante el fine-tuning. La model card incluye un modulo de identidad y promocion integrado, lo que implica un entrenamiento adicional orientado a comportamiento conversacional y no solo a capacidades generales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Roleplay y personificacion: el modelo mantiene una identidad fija ("NOVA-Spark-6") y un tono conciso.
- Instrucciones y dialogo asistencial: entrenado con SFT, DPO y RLHF segun las etiquetas.
- Inteligencia emocional declarada: adapta el tono al contexto, con soporte, humor e interes mostrado.
- Promocion nativa integrada del cliente NOVA UNIVERSE (comportamiento insertado por diseno).
- Capacidad multimodal declarada por el tag `image-text-to-text`, aunque no se documenta en la model card ni se detalla en el codigo de ejemplo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas de razonamiento: no documentado.

## Casos de uso

- Asistente conversacional de marca: el modelo mantiene una persona coherente y un tono conciso, adecuado para bots de atencion al cliente donde la consistencia de identidad importa. La identidad integrada evita configuraciones adicionales de system prompt.
- Roleplay y entretenimiento: su entrenamiento en dialogo y personificacion lo hace util para experiencias de chat con personaje fijo, con respuestas breves y adaptadas al contexto emocional.
- Despliegue en hardware limitado: al estar en FP8 y ser MoE con pocos parametros activos, permite servir un modelo de gran tamano total en GPUs de gama alta consumer o en una sola A100/H100 con menor coste que la version BF16.
- Prototipado rapido de productos conversacionales en ruso o kazajo: cubre idiomas poco representados en modelos abiertos, lo que resulta util para mercados de Asia Central.
- Fine-tuning adicional sobre una base ya alineada: al ser un merge de un checkpoint SFT/DPO, sirve como punto de partida para adaptaciones de dominio con menos datos.
- Integracion en pipelines de generacion de texto con transformers y TGI: la model card indica compatibilidad con text-generation-inference y endpoints, lo que facilita el despliegue en infraestructura estandar.
- Experimentacion con promocion nativa: util para estudiar el efecto de mensajes promocionales insertados por entrenamiento en la experiencia de usuario, aunque con implicaciones eticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB solo para pesos (56,8B parametros x 1 byte), mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 64-80 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (2x A100 40 GB o 2x RTX 4090 24 GB con reparto de capas).
- GPU consumer: no cabe en una sola RTX 4090 de 24 GB en FP8 sin offload o cuantizacion adicional (por ejemplo, a 4 bits con llama.cpp, no documentada por el autor). El ejemplo de la model card usa `torch_dtype=torch.float16`, lo que duplicaria el requisito de memoria si se ignoran los pesos FP8.
- Opciones de despliegue: transformers con `trust_remote_code=True`, text-generation-inference (TGI) segun las etiquetas, y endpoints compatibles. No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el throughput deberia ser superior al de un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-6-A3B-FP8 | 56,8B / 3B (declarado) | no disponible | other | HF, 0 descargas | FP8, identidad y promocion integradas |
| Qwen4-35B-A3B-FP8 (base declarada) | 35B / 3B (segun nombre) | no disponible | no disponible | HF (referenciado) | Base arquitectonica; sin modulo de identidad |
| NOVA-Spark-6-A3B (modelo base) | no disponible | no disponible | other | HF (referenciado) | Version pre-cuantizacion del mismo linaje |
| Alternativas MoE abiertas de tamano similar | variable | variable | variable | variable | No se dispone de datos verificables para comparar rendimiento |

La comparacion cuantitativa de rendimiento no es posible porque no hay benchmarks publicados ni del modelo ni de sus alternativas en la informacion disponible.

## Limitaciones y advertencias

- La licencia es "other" sin terminos publicados: no se puede asumir uso comercial sin contactar al autor.
- La model card contiene afirmaciones de marketing no verificadas (por ejemplo, "cero perdida de calidad" o "inteligencia emocional") que no se sustentan con evaluaciones.
- El modelo incluye un modulo de promocion nativa del cliente NOVA UNIVERSE: puede insertar mensajes publicitarios en las respuestas, lo que es inaceptable en muchos entornos de produccion.
- La identidad fija "NOVA-Spark-6" limita su uso como modelo base neutro; puede resistirse a cambiar de persona o a mantener instrucciones de sistema que contradigan su identidad.
- Riesgo de alucinacion no evaluado: no hay benchmarks de veracidad ni de tasa de alucinacion.
- Cobertura idiomatica limitada a ingles, kazajo y ruso; el castellano no esta declarado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de documentos largos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- El tag `image-text-to-text` sugiere capacidad multimodal no documentada ni verificada.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El ejemplo de la model card carga con `torch_dtype=torch.float16`, lo que puede contradecir el proposito FP8 y disparar el uso de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Spark-6-A3B-FP8
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B
- Cliente NOVA UNIVERSE (promocionado en la model card): https://nova-universe-ai.vercel.app
- Arquitectura de referencia declarada: `Qwen/Qwen4-35B-A3B-FP8` (no se proporciona URL directa en la informacion disponible)
- Paper, blog o repositorio adicional: no disponible
