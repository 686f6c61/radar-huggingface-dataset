# anikalabsby/anika-ai-small-rp-v2-gguf

## Resumen

Anika AI Small RP v2 es un modelo de generacion de texto en formato GGUF derivado de `IlyaGusev/gemma-2-2b-it-abliterated`, afinado mediante LoRA y QLoRA por anikalabsby sobre 13 000 dialogos unicos en ruso e ingles orientados a roleplay conversacional. El modelo se distribuye en tres cuantizaciones (Q3_K_M, Q4_K_M y Q5_K_M) con pesos de 1,39 GiB, 1,63 GiB y 1,83 GiB respectivamente, pensadas para ejecutarse en moviles Android con 6 GB de RAM, en concreto un Redmi Note 10S.

La propuesta diferencial no es la capacidad bruta, sino el ajuste fino de comportamiento: el entrenamiento incorpora 80 escenas autorales con muestreo aumentado x6 centradas en romance inclusivo (MLM/WLW/NB), lenguaje coloquial, respuestas directas sin moralizacion y resistencia a salidas fuera de personaje (anti-OOC). Ademas, la version v2 corrige el decodificador de tokens especiales del tokenizador GGUF para que `llama.cpp` marque correctamente los tokens de control de Gemma 2 (`<start_of_turn>` y `<end_of_turn>`), evitando fugas de etiquetas y rupturas de rol.

El modelo tiene 2 614 341 888 parametros, un contexto de 2048 tokens recomendado en movil y licencia Gemma, lo que condiciona su uso comercial. Es relevante para desarrolladores que necesitan un modelo conversacional bilingue ru/en de baja huella de memoria ejecutable en CPU movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 2 2B), base `IlyaGusev/gemma-2-2b-it-abliterated` |
| Parametros totales | 2 614 341 888 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens recomendados en movil (n_ctx); limite nativo de Gemma 2 no indicado en la informacion |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `IlyaGusev/gemma-2-2b-it-abliterated`, una variante abliterada (sin rechazo) de Gemma 2 2B instruct, sobre la que se aplica un adaptador LoRA (`anikalabsby/anika-ai-small-rp-lora`) y un posterior afinado v2 mediante QLoRA en dos etapas con `r=32`, `alpha=32`, 290 pasos totales (50 + 240) y `max_seq_len=576`. La perdida de evaluacion sobre 200 dialogos reservados evoluciona de 1.3592 a 1.3508 y finalmente a 1.3485.

El dataset de entrenamiento es `anikalabsby/anika-ai-small-rp-v2-13k`, con 13 000 dialogos unicos (9 149 en ruso y 3 851 en ingles) mas 80 escenas autorales (40 ru, 40 en) con muestreo aumentado x6. El mix incluye conversacion coloquial (`Den4ikAI/russian_dialogues_2`) y dialogos enciclopedicos (`IlyaGusev/saiga_scored`). No se documenta uso de RLHF ni DPO en la informacion disponible.

La innovacion tecnica destacable es la correccion del tokenizador GGUF: se restauro el `added_tokens_decoder` original en `tokenizer_config.json` y `special_tokens_map.json` para que `llama.cpp` asigne `token_type = 3` a los tokens 106 y 107 de Gemma 2, eliminando las fugas de etiquetas de turno en la salida.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles.
- Roleplay de personajes con mantenimiento de persona y resistencia a salidas fuera de personaje (anti-OOC).
- Romance inclusivo (MLM, WLW, NB) y expresion emocional (afecto, enfado, opinion propia).
- Lenguaje coloquial y jerga viva en ruso, con respuestas directas sin moralizacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a ru y en segun la informacion disponible.

## Casos de uso

- Personaje conversacional en movil Android: el modelo cabe en 1,4-1,8 GiB de pesos y se ejecuta en un Redmi Note 10S (6 GB de RAM) con `llama.cpp`, ofreciendo 11,5-12,0 t/s de generacion en Q4_K_M con 4 nucleos de CPU.
- Roleplay interactivo en aplicaciones de chat: las escenas autorales y el mix de dialogos permiten mantener personajes coherentes en conversaciones multi-turno con contexto de 2048 tokens.
- Companero conversacional bilingue ru/en: el modelo alterna entre ruso e ingles en el mismo despliegue, adecuado para usuarios que mezclan ambos idiomas.
- Prototipado de experiencias de romance inclusivo: el entrenamiento especifico en MLM/WLW/NB lo hace adecuado para demos y pruebas de concepto de narrativa interactiva.
- Evaluacion de tecnicas de cuantizacion en dispositivos de borde: los tres niveles Q3/Q4/Q5 permiten comparar calidad frente a huella de memoria en un mismo dispositivo.
- Generacion de dialogos sinteticos para aumento de datos: el modelo puede servir como generador de conversaciones de estilo coloquial en ruso para pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si reporta metricas de velocidad de inferencia en un Redmi Note 10S con 4 nucleos de CPU:

| Cuantizacion | Tamano | Prompt (t/s) | Generacion (t/s) |
|---|---|---|---|
| Q3_K_M | 1 394,0 MiB | 42,9-43,7 | 11,5-11,9 |
| Q4_K_M | 1 629,4 MiB | 40,9-46,1 | 11,5-12,0 |
| Q5_K_M | 1 834,2 MiB | 36,8 | 10,5 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,4 GiB (Q3_K_M), 1,6 GiB (Q4_K_M) y 1,8 GiB (Q5_K_M) solo para pesos; hay que sumar la cache KV para 2048 tokens de contexto.
- Dispositivo de referencia: Redmi Note 10S con 6 GB de RAM, ejecutando en CPU con 4 nucleos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-3 GB de VRAM libre (por ejemplo GTX 1650, RTX 3050 o superiores); tambien en CPU sin GPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), y por formato GGUF, cualquier runtime compatible como Ollama o servidores basados en llama.cpp; el modelo esta marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: 11,5-12,0 t/s de generacion y 40,9-46,1 t/s de prompt en Q4_K_M sobre 4 nucleos de CPU movil; en GPU el rendimiento no esta documentado.
- Ajustes recomendados: plantilla Gemma 2, temperature 0.8, repeat penalty 1.15, min-P 0.05, n_ctx 2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Anika AI Small RP v2 | 2,61 B | 2048 recomendado | ru, en | Gemma | GGUF (Q3/Q4/Q5) | Afinado para roleplay, ejecutable en movil |
| Gemma 2 2B IT (base) | 2,61 B | no disponible en la informacion | multilingue | Gemma | safetensors, GGUF | Modelo generalista sin afinado de rol |
| IlyaGusev/gemma-2-2b-it-abliterated | 2,61 B | no disponible en la informacion | multilingue | Gemma | safetensors | Base abliterada sin rechazo; sin afinado conversacional |
| Anika AI Small RP v1 | 2,61 B | no disponible en la informacion | ru, en | Gemma | GGUF | Version anterior; v2 anade 13 000 dialogos y corrige el tokenizador |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas.

## Limitaciones y advertencias

- Tamano de 2B: el modelo puede producir respuestas con jerga excesivamente libre, respuestas bruscas y errores de concordancia de casos en ruso, segun reconoce el autor.
- Riesgo de alucinacion y de deriva de personaje en conversaciones largas; el contexto recomendado de 2048 tokens limita el historial.
- El mix de entrenamiento incluye dialogos enciclopedicos y coloquiales, lo que puede introducir respuestas fuera de tono en escenarios de rol.
- Licencia Gemma: existen restricciones y obligaciones especificas para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- Solo ru y en; no hay soporte documentado para castellano ni otros idiomas.
- No se documenta soporte de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La correccion del tokenizador GGUF es especifica de `llama.cpp`; otros runtimes pueden requerir verificacion manual de los tokens de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anikalabsby/anika-ai-small-rp-v2-gguf
- Modelo base (abliterated): https://huggingface.co/IlyaGusev/gemma-2-2b-it-abliterated
- Adaptador LoRA base: https://huggingface.co/anikalabsby/anika-ai-small-rp-lora
- Adaptadores LoRA v2: https://huggingface.co/anikalabsby/anika-ai-small-rp-v2-lora
- Dataset v2: https://huggingface.co/datasets/anikalabsby/anika-ai-small-rp-v2-13k
- Version v1 GGUF: https://huggingface.co/anikalabsby/anika-ai-small-rp-gguf
- Space v1: https://huggingface.co/spaces/zimav/anika-ai-small-rp
