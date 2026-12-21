# bojrodev/BojroPromptMaster_uncensored_v3-8B

## Resumen

BojroPromptMaster Uncensored v3 (8B) es un ajuste fino (fine-tune) del modelo Dolphin3.0-Llama3.1-8B de dphn, desarrollado por el usuario bojrodev y publicado en Hugging Face. Su proposito es especializarse en ingenieria de prompts para generadores de imagenes: convierte ideas breves del usuario en prompts positivos detallados y adaptados a SDXL/Pony, Flux.1 y Z-Image Turbo (Qwen). El modelo se distribuye en formato GGUF (desde Q2_K hasta F16/BF16) y esta pensado para ejecutarse en local junto a un cliente Android llamado Bojro Resolver.

El modelo cuenta con 8.030.277.696 parametros (aproximadamente 8B) y esta basado en la arquitectura Llama 3.1, con una longitud de contexto que no se especifica en la informacion disponible. Su entrenamiento se realizo con Unsloth usando rsLoRA (r=32, alpha=64) sobre aproximadamente 12.000 pares equilibrados SFW/NSFW y Anime/Realismo, durante 2 epocas, con perdida solo en el asistente (assistant-only loss). La licencia es la Meta Llama 3.1 Community License y el unico idioma declarado es ingles.

La relevancia de este modelo radica en su enfoque vertical: no es un asistente generalista, sino una herramienta especializada en transformar conceptos vagos en prompts tecnicos para modelos de difusion. Al estar cuantizado en GGUF y soportar ChatML, puede desplegarse en GPUs de consumo (8-12 GB) junto a un generador de imagenes, lo que lo hace practico para flujos de trabajo locales de generacion de imagenes asistida por LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, fine-tune de Dolphin3.0-Llama3.1-8B) |
| Parametros totales | 8.030.277.696 (~8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q4_K_M (~4.9 GB), Q6_K (~6.6 GB), Q8_0 (~8.5 GB), F16/BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Meta Llama 3.1 Community License |
| Formato de pesos | GGUF (repo de 77.6 GB con lineup completo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Dolphin3.0-Llama3.1-8B, que a su vez deriva de Llama 3.1 8B. Se trata de un transformer denso de 8B parametros con atencion estandar, sin innovaciones arquitectonicas propias mas alla de las del modelo base. El ajuste se realizo con la libreria Unsloth mediante rsLoRA con rango 32 y alpha 64, aplicando perdida unicamente sobre los tokens del asistente (assistant-only loss) para optimizar la generacion de respuestas.

El conjunto de entrenamiento consistio en aproximadamente 12.000 pares equilibrados entre contenido SFW y NSFW, y entre estilos Anime y Realismo, durante 2 epocas. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La plantilla de chat utilizada es ChatML (etiquetas im_start/im_end), y el modelo esta disenado para producir exclusivamente prompts positivos, sin preambulos ni prompts negativos.

## Capacidades

- Generacion de prompts positivos detallados para generadores de imagenes (SDXL/Pony, Flux.1, Z-Image Turbo/Qwen).
- Adaptacion del formato segun el generador objetivo: etiquetas y estilo para SDXL/Pony, prosa natural para Flux.1, narrativa densa para Z-Image Turbo.
- Soporte de system prompts especificos que definen el rol del modelo (ingeniero de prompts SDXL, director fotografico Flux, motor narrativo Z-Image).
- Generacion en ingles exclusivamente.
- Modo "uncensored": el modelo no aplica filtros de contenido, lo que permite generar prompts para contenido NSFW.
- Conversacion multi-turno mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de prompts para SDXL/Pony desde la app Bojro Resolver: el modelo recibe una idea breve del usuario y devuelve un prompt positivo con etiquetas y estilo adaptados a la categoria (Anime, Pony o Realista), listo para enviar al generador.
- Direccion fotografica para Flux.1: con el system prompt de "Flux Photographic Director", el modelo transforma conceptos en prosa natural con conciencia espacial, detalles tecnicos de camara e iluminacion, adecuada para el encoder T5-XXL de Flux.
- Generacion narrativa para Z-Image Turbo: con el system prompt de "Z-Image Narrative Engine", produce prompts densos centrados en texturas, efectos atmosfericos y detalles sensoriales para el encoder Qwen.
- Despliegue local en GPU de consumo: al usar la cuantizacion Q4_K_M (~4.9 GB), puede ejecutarse en GPUs de 8-12 GB junto a un generador de imagenes, mediante LM Studio, Ollama o llama.cpp con servidor compatible con OpenAI.
- Integracion en pipelines de generacion de imagenes por lotes: el modelo puede procesar listas de conceptos breves y expandirlos automaticamente en prompts tecnicos, reduciendo el trabajo manual de ingenieria de prompts.
- Creacion de contenido artistico sin restricciones: el caracter uncensored permite generar prompts para contenido NSFW o estilos que otros modelos rechazarian, util para artistas y creadores que trabajan con tematicas adultas.
- Prototipado de interfaces conversacionales para clientes de difusion: al exponer una API compatible con OpenAI, puede conectarse a clientes Android o web que necesiten un asistente de prompts local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4.9 GB con Q4_K_M, ~6.6 GB con Q6_K, ~8.5 GB con Q8_0, y aproximadamente 16 GB para F16/BF16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (cualquier GPU con al menos 8 GB para Q4_K_M).
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB con cuantizacion Q4_K_M o Q6_K, lo que permite co-ejecutar con un generador de imagenes en la misma maquina.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp, y servidor local compatible con OpenAI (http://<PC-IP>:<PORT>/v1). El repo incluye GGUF completo desde Q2_K hasta F16/BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BojroPromptMaster Uncensored v3 (8B) | ~8B | No disponible | Llama 3.1 Community | Prompts para SDXL/Flux/Z-Image, uncensored |
| Dolphin3.0-Llama3.1-8B (modelo base) | ~8B | No disponible | Llama 3.1 Community | Asistente general uncensored |
| Llama 3.1 8B Instruct | ~8B | No disponible | Llama 3.1 Community | Asistente general con instrucciones |

El modelo se diferencia de su base y de Llama 3.1 Instruct por su especializacion en ingenieria de prompts para difusion y por su caracter uncensored, aunque hereda la misma arquitectura y licencia. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas.
- El caracter uncensored implica que puede generar contenido NSFW; debe evaluarse su idoneidad para entornos de produccion con requisitos de moderacion.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en prompts muy ambiguos.
- La licencia Meta Llama 3.1 Community impone restricciones de uso comercial y requiere aceptar sus terminos.
- El modelo esta optimizado para prompts positivos unicamente; no genera prompts negativos ni preambulos, lo que limita su uso fuera de ese proposito.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para tareas generales de asistencia.

## Enlaces

- Hugging Face: https://huggingface.co/bojrodev/BojroPromptMaster_uncensored_v3-8B
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- App Bojro Resolver (Android): https://github.com/bojrodev/Resolver-Stable-Diffusion-Client-for-android
- Soporte: https://bojrodev.github.io
- Unsloth: https://github.com/unslothai/unsloth
