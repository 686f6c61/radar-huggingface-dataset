# alphaedge-ai/mmBERT-base-ces-32768

## Resumen

mmBERT-base-ces-32768 es una version podada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada especificamente para checo (cs). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, lo que recorta el numero de parametros de 306.939.648 a 135.497.472 (un 55,86% menos) y disminuye el tamano del repositorio hasta unos 0,5 GB. El modelo conserva la arquitectura ModernBERT del original y se distribuye como modelo de extraccion de caracteristicas y fill-mask bajo licencia MIT.

La relevancia de esta ficha radica en que muestra una tecnica practica de optimizacion de encoders para un idioma concreto: en lugar de reentrenar, se eliminan del vocabulario los tokens poco frecuentes en checo, manteniendo el rendimiento esperado en ese idioma a cambio de perder cobertura en el resto. Es un modelo pequeno, pensado para tareas de embeddings, clasificacion y relleno de mascaras en checo, con un coste de memoria muy inferior al del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). Sobre ese base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en checo y se recorta el vocabulario de 256.000 a 32.768 entradas, lo que reduce el tamano del modelo en un 55,86%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el proceso de trimming no reentrena los pesos, sino que elimina filas de la matriz de embeddings y de la cabeza de salida asociadas a tokens descartados. La innovacion tecnica destacable es precisamente esa reduccion de vocabulario, que disminuye el uso de memoria y el coste de inferencia manteniendo el comportamiento esperado en el idioma objetivo.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de texto en checo.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Clasificacion de texto y tareas de comprension mediante fine-tuning sobre el encoder.
- Procesamiento de texto en checo con un vocabulario reducido y especializado.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en checo: usar los embeddings del modelo para indexar y recuperar documentos checos en un motor vectorial, aprovechando su tamano reducido para desplegar en CPU.
- Clasificacion de tickets o resenas en checo: fine-tuning de la cabeza de clasificacion sobre el encoder para categorizar texto de soporte o opiniones.
- Relleno de mascaras en edicion asistida: emplear la pipeline fill-mask para sugerir palabras en herramientas de correccion o autocompletado en checo.
- Deduplicacion y agrupamiento de documentos: generar embeddings y aplicar clustering para agrupar noticias o registros similares en checo.
- Filtrado de contenido en pipelines de datos: usar el modelo como encoder ligero para puntuar y filtrar textos checos antes de alimentar modelos generativos mayores.
- Prototipado en entornos con poca memoria: al ocupar unos 0,5 GB en safetensors, permite experimentar con embeddings en maquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (135,5 M de parametros en safetensors de 0,5 GB); menos aun con cuantizacion a 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja o en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), y en principio cualquier runtime compatible con safetensors; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ces-32768 | 135,5 M | no disponible | checo | MIT | Version podada del base, vocabulario de 32.768 tokens |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible | multilingue | no disponible en la informacion | Modelo original, vocabulario de 256.000 tokens |
| Modelos encoder checos tipo RobeCzech o Similar | no disponible | no disponible | checo | no disponible | Alternativas de encoder en checo no incluidas en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en checo, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder de extraccion de caracteristicas y fill-mask, no es un modelo generativo conversacional; no debe usarse para generacion libre de texto.
- Riesgo de alucinacion limitado por su naturaleza de encoder, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no figura en la informacion disponible.
- No se documentan datos de sesgos, evaluaciones de seguridad ni benchmarks; para produccion conviene validar el modelo en el dominio concreto.
- El contexto maximo no esta especificado en la informacion disponible, lo que limita la planificacion de tareas con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ces-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
