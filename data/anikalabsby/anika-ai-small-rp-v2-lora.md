# anikalabsby/anika-ai-small-rp-v2-lora

## Resumen

Anika AI Small RP v2 es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base `IlyaGusev/gemma-2-2b-it-abliterated`, una variante "abliterated" de Gemma 2 de 2.000 millones de parametros orientada a eliminar rechazos en conversaciones. El desarrollo corre a cargo del usuario `anikalabsby` y el objetivo es especializar el modelo base en generacion de dialogo de rol (roleplay) bilingue en ruso e ingles, mediante un entrenamiento en dos etapas sobre el dataset propio `anikalabsby/anika-ai-small-rp-v2-13k` (13.000 muestras de conversacion).

Tecnicamente se trata de dos adaptadores LoRA secuenciales con rango 32 (`r=32, lora_alpha=32`) que se aplican en cascada: primero el adaptador v1 (`anikalabsby/anika-ai-small-rp-lora`) y despues dos checkpoints de la etapa v2 (50 pasos y 240 pasos finales). El repo pesa 0,4 GB y contiene solo los pesos del adaptador en formato safetensors, no el modelo completo. La relevancia practica es acotada: es un ajuste fino ligero y muy especifico de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para quien quiera reproducir un personaje o estilo conversacional concreto sobre Gemma 2 2B sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 2 (base: `IlyaGusev/gemma-2-2b-it-abliterated`) |
| Parametros totales | No disponible para el adaptador; el modelo base Gemma 2 2B tiene ~2.600 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; Gemma 2 2B soporta hasta 8.192 tokens |
| Tipos de cuantizacion | GGUF `Q3_K_M`, `Q4_K_M`, `Q5_K_M` disponibles en `anikalabsby/anika-ai-small-rp-v2-gguf` |
| Idiomas soportados | Ruso (`ru`) e ingles (`en`) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT); GGUF para version cuantizada |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 32 con `lora_alpha=32` sobre Gemma 2 2B en su variante abliterated, que es una version de Gemma 2 2B instruct con las direcciones de rechazo eliminadas para reducir negativas a peticiones. El entrenamiento se realizo en dos etapas secuenciales: primero se aplico el adaptador v1 (`anikalabsby/anika-ai-small-rp-lora`) y despues la etapa v2 sobre el dataset `anika-ai-small-rp-v2-13k`, con un primer checkpoint a 50 pasos (`v2_stage1_ckpt50`) y un entrenamiento final de 240 pasos adicionales.

Los hiperparametros reportados para la etapa 2 son `max_seq_len=576`, `lr=4.5e-5` con decaimiento coseno. La curva de evaluacion sobre 200 dialogos reservados muestra `eval_loss = 1.3592` en el paso 80, `1.3508` en el paso 160 y `1.3485` en el paso 240, que fue el mejor checkpoint y coincidio con el final del entrenamiento. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, orientada a dialogo de rol (roleplay).
- Estilo y personaje ajustados mediante LoRA secuenciales sobre el modelo base abliterated.
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de contexto de Gemma 2 2B (hasta 8.192 tokens, aunque el entrenamiento se hizo con `max_seq_len=576`).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base Gemma 2 2B, no reforzadas por el ajuste.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no documentado; el ajuste esta orientado a dialogo, no a tareas agenticas.
- Capacidades multilingues: solo ruso e ingles segun los metadatos del repo.
- Capacidad especial: el modelo base es "abliterated", lo que reduce los rechazos a peticiones sensibles; esto es relevante para roleplay pero tambien implica riesgos de seguridad.

## Casos de uso

- Personajes conversacionales para entretenimiento y roleplay en ruso e ingles: el ajuste LoRA esta entrenado especificamente sobre 13.000 muestras de dialogo, por lo que el modelo mantiene estilo y coherencia de personaje dentro de conversaciones multi-turno acotadas a la ventana de 576 tokens usada en entrenamiento.
- Prototipado rapido de chatbots de nicho: al ser un adaptador LoRA de 0,4 GB sobre un modelo de 2B, se puede cargar y descargar en minutos para probar estilos conversacionales sin reentrenar el modelo completo.
- Investigacion sobre ajuste fino eficiente (PEFT): sirve como ejemplo reproducible de entrenamiento LoRA en dos etapas con curvas de `eval_loss` documentadas y dataset publico asociado.
- Generacion de dialogo sintetico en ruso para aumentacion de datos: el modelo puede producir turnos de conversacion con un estilo controlado, util para construir datasets de roleplay.
- Despliegue en hardware modesto: al combinarse con la version GGUF cuantizada (`Q3_K_M`, `Q4_K_M`, `Q5_K_M`), puede ejecutarse en GPUs de consumo o incluso en CPU mediante llama.cpp para demos locales.
- Evaluacion de seguridad de modelos abliterated: permite estudiar como un ajuste LoRA sobre una base sin rechazos se comporta en dominios sensibles, util para auditorias de alineamiento.
- Fine-tuning adicional sobre el adaptador: al ser PEFT, se puede continuar el entrenamiento con nuevos datos de roleplay sin tocar los pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de evaluacion sobre 200 dialogos reservados:

| Metrica | Valor |
|---|---|
| `eval_loss` (step 80) | 1.3592 |
| `eval_loss` (step 160) | 1.3508 |
| `eval_loss` (step 240, final) | 1.3485 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,4 GB y se suma al modelo base Gemma 2 2B. En precision bf16 el modelo base ocupa aproximadamente 5-6 GB de VRAM; con cuantizacion GGUF `Q4_K_M` se reduce a unos 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Con cuantizacion GGUF puede ejecutarse en GPUs de 4 GB o en CPU.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores con cuantizacion; en bf16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp y Ollama para la version GGUF (`anikalabsby/anika-ai-small-rp-v2-gguf`); vLLM y TGI para la version PEFT con el modelo base, aunque para un modelo de 2B el despliegue con llama.cpp es mas sencillo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anika AI Small RP v2 LoRA | ~2,6B (base) + LoRA r=32 | 8.192 (base) | Gemma | Hugging Face, 0 descargas | Ajuste de roleplay ru/en sobre Gemma 2 2B abliterated |
| `IlyaGusev/gemma-2-2b-it-abliterated` | ~2,6B | 8.192 | Gemma | Hugging Face | Modelo base sin rechazos, sin ajuste de roleplay |
| Gemma 2 2B IT (Google) | ~2,6B | 8.192 | Gemma | Hugging Face, ampliamente usado | Modelo instruct oficial, con rechazos y sin especializacion de roleplay |
| Modelos de roleplay de 2-3B (p. ej. variantes de Llama 3.2 1B/3B) | 1-3B | 8.192-128K | Llama | Hugging Face | Alternativas de nicho; no se dispone de comparativa directa en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de un modelo "abliterated", el modelo puede generar contenido sensible o inapropiado con mayor facilidad; no se documentan filtros de seguridad en la model card.
- Riesgo de alucinacion: heredado de Gemma 2 2B, un modelo pequeno con capacidad limitada de razonamiento y factualidad; el ajuste de roleplay no mitiga este riesgo.
- Limitaciones de contexto o idioma: solo ruso e ingles; el entrenamiento se realizo con `max_seq_len=576`, por lo que la calidad puede degradarse en conversaciones mas largas aunque el modelo base soporte hasta 8.192 tokens.
- Restricciones de licencia: licencia Gemma, con terminos de uso que deben revisarse antes de uso comercial; el modelo base abliterated puede tener implicaciones adicionales de responsabilidad.
- Caveat importante para produccion: al exportar a GGUF es necesario usar el `tokenizer_config.json` y `special_tokens_map.json` originales de `IlyaGusev/gemma-2-2b-it-abliterated` para que llama.cpp marque correctamente los tokens de turno (`<start_of_turn>` y `<end_of_turn>` con `token_type = 3`); de lo contrario el formato de dialogo se rompe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documentan evaluaciones de calidad conversacional ni benchmarks estandar, por lo que el rendimiento real en produccion es incierto.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/anikalabsby/anika-ai-small-rp-v2-lora
- Modelo base: https://huggingface.co/IlyaGusev/gemma-2-2b-it-abliterated
- Adaptador v1: https://huggingface.co/anikalabsby/anika-ai-small-rp-lora
- Version GGUF cuantizada: https://huggingface.co/anikalabsby/anika-ai-small-rp-v2-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/anikalabsby/anika-ai-small-rp-v2-13k
