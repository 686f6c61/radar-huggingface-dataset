# Indexnusrefather/Carissime-30B

## Resumen

Carissime-30B es un ajuste fino (finetune) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, desarrollado por el usuario de Hugging Face Indexnusrefather. Se trata de un modelo de generacion de texto orientado a roleplay (RP), escritura creativa y conversacion, entrenado sobre 170 millones de tokens de un dataset propio identificado como Indexnusrefather/DSV-4.1-1017-RP-COT.

El modelo pertenece a la familia muse_glimmer y se distribuye con pesos en formato safetensors bajo licencia Apache 2.0, con una pipeline declarada de image-text-to-text, lo que indica que hereda soporte multimodal del modelo base. Con 29.776.626.688 parametros (aproximadamente 29,8 mil millones), se situa en la categoria de modelos de ~30B, un tamano que ofrece buena calidad generativa a costa de requisitos de VRAM considerables.

Su relevancia actual es limitada pero especifica: es un lanzamiento muy reciente (creado el 31 de diciembre de 2026) con cero descargas registradas y dos likes, pensado para la comunidad de roleplay que busca modelos sin censura conversacional. No hay informacion publica sobre benchmarks, longitud de contexto ni detalles de la arquitectura mas alla de lo inferible del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia muse_glimmer, transformers) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (se menciona el tag unsloth, que suele indicar disponibilidad de versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos indican que pertenece a la familia muse_glimmer, que se carga con la libreria transformers y que la pipeline es image-text-to-text, lo que sugiere una arquitectura multimodal (texto e imagen) heredada del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El numero de parametros (~29,8B) es coherente con un transformer denso de tamano 30B, aunque no se confirma si emplea mezcla de expertos.

El entrenamiento consistio en un finetune para roleplay sobre 170 millones de tokens de datos de alta calidad, segun la model card, usando el dataset Indexnusrefather/DSV-4.1-1017-RP-COT (el sufijo COT sugiere datos con cadenas de razonamiento). No se especifica si se aplicaron tecnicas de RLHF, DPO u otras, ni la composicion exacta del dataset. El modelo base es una variante "uncensored", lo que implica que el ajuste probablemente elimina o reduce las capas de rechazo conversacional.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay (RP) y narrativa interactiva.
- Soporte multimodal de entrada imagen-texto heredado del modelo base (pipeline image-text-to-text), aunque no hay ejemplos ni confirmacion en la model card.
- Generacion en ingles; no se declaran otros idiomas.
- Modo conversacional multi-turno orientado a personajes y escenas de roleplay.
- El dataset de entrenamiento con sufijo COT sugiere capacidad de razonamiento encadenado, aunque no se documenta explicitamente.
- No se menciona soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Roleplay conversacional en produccion: el modelo esta ajustado especificamente sobre 170M de tokens de datos de roleplay, lo que lo hace adecuado para chatbots de personajes y plataformas de ficcion interactiva donde se requiere mantener un personaje coherente a lo largo de la conversacion.
- Escritura creativa asistida: generacion de relatos, dialogos y continuaciones narrativas en ingles, aprovechando el ajuste sobre datos creativos y conversacionales.
- Prototipado de aplicaciones de chat sin filtros: al derivar de un modelo base "uncensored", puede usarse en entornos controlados donde se necesita menor tasa de rechazos conversacionales, con las salvaguardas pertinentes a nivel de aplicacion.
- Investigacion sobre alineacion y censura: como ejemplo de finetune sobre un base uncensored, sirve para estudiar el efecto del ajuste en la tasa de rechazos y en la calidad conversacional.
- Generacion de datos sinteticos de dialogo: puede generar conversaciones de roleplay en ingles para aumentar datasets de entrenamiento de otros modelos conversacionales.
- Evaluacion comparativa de finetunes de RP: util como punto de comparacion frente a otros finetunes de la familia Muse-Glimmer para medir el impacto de 170M de tokens de datos especificos de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o configuracion multi-GPU.
- Con cuantizacion a 8 bits: ~30 GB de VRAM, viable en una A100 40GB o en dos GPU consumer de 24 GB.
- Con cuantizacion a 4 bits: ~15-16 GB de VRAM, viable en una RTX 4090 (24 GB) o RTX 3090; en una GPU de 16 GB seria muy ajustado con poca ventana de contexto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles; los tags unsloth y safetensors sugieren que existen o existiran versiones cuantizadas compatibles con llama.cpp/Ollama, aunque no se confirma en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-30B | ~29,8B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 2 likes) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (modelo base) | ~30B (no confirmado) | No disponible | No disponible | No disponible | Hugging Face |
| Otros finetunes de roleplay ~30B | No disponible | No disponible | No disponible | Variable | Hugging Face |

La comparativa con otras alternativas de la misma categoria no puede completarse con los datos disponibles: no hay benchmarks publicados ni datos de contexto que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Al derivar de un modelo base "uncensored", es probable que presente menor tasa de rechazos ante contenido sensible; es responsabilidad del despliegador implementar salvaguardas y cumplir la normativa aplicable.
- Riesgo de alucinacion inherente a modelos de ~30B sin benchmarks publicados que lo acoten.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Sin resultados de benchmarks, no es posible garantizar su calidad frente a alternativas establecidas.
- Modelo muy reciente y con una adopcion practicamente nula (0 descargas), por lo que carece de validacion de la comunidad y de problemas conocidos documentados.
- La pipeline image-text-to-text sugiere multimodalidad, pero no hay documentacion ni ejemplos que confirmen el estado del soporte de vision tras el finetune.
- No se documentan tecnicas de alineacion (RLHF/DPO) aplicadas tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-30B
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
