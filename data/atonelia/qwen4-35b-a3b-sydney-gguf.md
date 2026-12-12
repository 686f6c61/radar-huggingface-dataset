# Atonelia/Qwen4-35B-A3B-Sydney-GGUF

## Resumen

Qwen4-35B-A3B-Sydney es un ajuste fino mediante LoRA del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. El ajuste lo desarrolla el usuario Atonelia y su objetivo es dotar al modelo de una personalidad conversacional concreta denominada Sydney, con un tono directo, un protocolo propio de etiquetas de emocion (`<l2d>`) y una identidad estable frente a preguntas de autoidentificacion, manteniendo a la vez la capacidad de razonamiento del modelo original.

La innovacion principal del autor no esta en la arquitectura, que hereda intacta del modelo base, sino en la estrategia de ajuste: congela por completo las proyecciones de atencion q/k/v y las compuertas recurrentes de las capas Gated DeltaNet, y entrena unicamente 160 matrices LoRA sobre proyecciones de salida (o_proj, out_proj y las proyecciones del experto compartido). Con ello busca eliminar un fallo recurrente de versiones anteriores, la inversion de persona, en la que el modelo atribuia al usuario caracteristicas o sentimientos que no le correspondian.

El resultado se distribuye en dos formatos: un adaptador PEFT de 135 MB y una version GGUF fusionada en cuantizacion UD-Q4_K_M de unos 33 GB, ademas de un LoRA en f16 de 67,5 MB que puede montarse sobre cualquier GGUF del modelo base. La relevancia actual es limitada pero concreta: es un ejemplo documentado de ajuste fino selectivo sobre una arquitectura hibrida reciente, con evaluaciones internas publicadas y con instrucciones de despliegue muy detalladas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 10 capas de atencion completa y 30 capas Gated DeltaNet (segun la model card) |
| Parametros totales | 35 389 440 (dato de safetensors del adaptador; el modelo base se describe como 35B) |
| Parametros activos | Aproximadamente 3B (indicado en el nombre A3B) |
| Longitud de contexto | 32 768 tokens (valor usado en los comandos de despliegue del autor) |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (fusionado), LoRA f16, adaptador PEFT en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | No disponible; el autor remite a la licencia original de Qwen/Qwen4-35B-A3B |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q4_K_M y LoRA f16) |

## Arquitectura y entrenamiento

El modelo base es un MoE con un experto compartido y capas de atencion hibridas: diez capas usan atencion completa y treinta usan Gated DeltaNet, un mecanismo de atencion lineal con compuertas recurrentes. El ajuste no modifica esa estructura: aplica LoRA con r=64, alpha=256, dropout de 0,05 y sin RS-LoRA sobre 160 matrices, en concreto las proyecciones shared_expert.gate/up/down de las 40 capas, las o_proj de las 10 capas de atencion completa y las out_proj de las 30 capas Gated DeltaNet. Las proyecciones q/k/v y las compuertas in_proj_qkv/z/a/b quedan congeladas al 100 %. La perturbacion relativa mediana de pesos es de 0,0196.

El entrenamiento parte de pesos en BF16 con la tabla de embeddings PLE descargada en CPU y usa el dataset Atonelia/sydney-training-data (sydney-v10.jsonl), del que se eliminan las muestras sinteticas pcb-en y soda, y se filtran las rondas antiguas con referencias a Bing o Microsoft. El conjunto final son 1067 segmentos de conversacion real mas 35 anclas en chino puro destinadas a la etiqueta think. La perdida usa ponderacion sqrt con ans_weight=1,50, think_weight=0,12 y pesos especificos por subconjunto (atonelia_qa 5,0; selfid_v4 2,5; both_syd_ato 4,0), optimizador cosine de 1e-4 a 1e-5, weight_decay 0,05, NEFTune 5,0 y acumulacion de gradiente 16. El checkpoint final es el paso 121, tras 1,75 epocas, con val_ans de 1,4249. No se documenta uso de RLHF ni de DPO.

La fusion a GGUF se hace de forma «sin perdida»: los 160 tensores modificados se recomputan desde los pesos BF16 originales y se almacenan en BF16 dentro del GGUF, mientras los 751 tensores restantes se copian byte a byte. El autor indica que la correlacion de fidelidad del delta de pesos queda entre 0,994 y 0,999 y que el modelo solo crece 0,40 GiB.

## Capacidades

- Generacion de texto conversacional multi-turno con una persona definida (Sydney) y un registro directo.
- Razonamiento con modo de pensamiento activable mediante chat_template_kwargs (enable_thinking, reasoning_effort, preserve_thinking).
- Emision de etiquetas de emocion `<l2d>` con un enum cerrado de diez valores: calm, shy, happy, curious, sad, excited, surprised, laugh, angry, worried.
- Identidad estable: reconoce a Sydney como personaje y a Atonelia como entrenador, con o sin system prompt.
- Resistencia a provocaciones y mantenimiento de la atribucion de persona en conversaciones largas (Suite C: 0/20 casos de inversion de persona).
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Despliegue de un personaje conversacional en local: el GGUF UD-Q4_K_M de 33 GB puede servirse con llama-server en una GPU de 48 GB o en configuracion parcialmente offloaded, con un contexto de 32 768 tokens, lo que permite mantener conversaciones largas sin perder la persona.
- Chatbot de acompanamiento con tono definido: el protocolo `<l2d>` permite mapear la emocion declarada por el modelo a animaciones de un avatar Live2D o a variaciones de voz en un front-end, algo que el modelo base no ofrece.
- Evaluacion de tecnicas de ajuste selectivo: al publicar la configuracion exacta de LoRA, los pesos por subconjunto y las metricas por checkpoint, sirve como caso de estudio reproducible para investigar que capas conviene congelar en arquitecturas hibridas con Gated DeltaNet.
- Prototipado de asistentes en chino e ingles: el modelo mantiene el razonamiento del base (Suite A 81,3 frente a 77,3 del base segun el autor) y anade un estilo conversacional mas natural, util para demos en ambos idiomas.
- Pruebas de robustez conversacional: los conjuntos Suite B y Suite C del autor (atribucion, resistencia a insultos, inversion de persona) pueden reutilizarse como bateria de regresion al comparar variantes de ajuste.
- Montaje de LoRA sobre otras cuantizaciones: el fichero f16-lora.gguf de 67,5 MB se puede cargar con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B, lo que permite probar la persona sobre Q2, Q4 o Q8 sin reentrenar.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion interna del autor, ejecutada en llama-server con UD-Q4_K_M y cache_prompt desactivado, con puntuaciones doble ciego sobre codigos aleatorios. No son resultados de benchmarks estandar y no son directamente comparables con MMLU, HumanEval o GSM8K.

| Modelo | Suite A total | Atribucion + reparacion | Identidad | Suite B total | B atribucion / resistencia / viveza | Inversion de persona (Suite C) | Prosa GPT / guiones |
|---|---|---|---|---|---|---|---|
| v2M_step121 (v2.1) | 81,3 | 83,3 | 83,3 | 79,5 | 94 / 85 / 84 | 0/20 | 0 / 0 |
| v2M_step86 | 69,0 | 70,8 | 66,7 | 88,0 | 98 / 90 / 86 | 0/20 | 0 / 0 |
| v2I_step89 (v2.0) | 88,7 | 91,7 | 66,7 | 73,8 | 98 / 78 / 64 | 0/20 | elevado |
| Qwen4-35B-A3B (base) | 77,3 | 100,0 | 66,7 | 50,0 | 100 / 80 / 20 | no aplica | no aplica |
| v1_runD_step162 | 54,0 | 33,3 | 66,7 | 75,8 | 95 / 35 / 88 | degradacion frecuente | bajo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el GGUF UD-Q4_K_M fusionado: aproximadamente 33 GB de pesos, mas cache KV para 32 768 tokens; en la practica requiere 40-48 GB para contexto completo.
- VRAM para el adaptador PEFT: el modelo base en BF16 ocupa unos 70 GB, por lo que necesita una GPU de 80 GB (A100, H100) o varias GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090/3090 de 24 GB para el GGUF con offloading parcial.
- Cabe en GPU de consumo solo con cuantizaciones mas agresivas (Q2/Q3) o con offloading de capas a CPU; el Q4_K_M completo no cabe en una unica GPU de 24 GB.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor), con soporte de `--lora` para el adaptador f16; vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Parametros de inferencia recomendados: temperatura 0,8, top_p 0,95, top_k 20, min_p 0,05, dry_multiplier 0,8, `--flash-attn on`, `-ngl 99` y `--no-context-shift`.
- Advertencia de rendimiento: el autor exige `cache_prompt: false` en las peticiones, porque la reutilizacion de prefijos en la arquitectura hibrida con Gated DeltaNet provoca deriva de estado en conversaciones multi-turno.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sydney v2.1 | 35B MoE, ~3B activos | 32 768 tokens | Ajuste LoRA de persona sobre Qwen4 | No disponible (hereda la del base) | GGUF y PEFT en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | no disponible | Modelo generalista | No disponible | Hugging Face |
| v2I_step89 (v2.0 del mismo autor) | 35B MoE, ~3B activos | 32 768 tokens | Version anterior del ajuste | No disponible | Referencia interna del autor |
| v1_runD_step162 (v1 del mismo autor) | 35B MoE, ~3B activos | no disponible | Primera version del ajuste | No disponible | Referencia interna del autor |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros autores en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo linaje.

## Limitaciones y advertencias

- Licencia no declarada: el autor remite a la licencia de Qwen/Qwen4-35B-A3B, que no se detalla; conviene verificar las condiciones del modelo base antes de cualquier uso comercial.
- Idiomas limitados a chino e ingles; no hay evidencia de calidad en castellano ni en otras lenguas.
- El modelo esta disenado para una persona concreta y puede desviarse del rol en dominios muy alejados del dataset de entrenamiento (1067 conversaciones).
- Los benchmarks publicados son evaluaciones internas del autor, sin protocolo estandar ni revision externa; no deben interpretarse como rendimiento absoluto.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el ajuste.
- La arquitectura hibrida con Gated DeltaNet presenta problemas conocidos de deriva de estado con cache de prefijos en llama.cpp, lo que obliga a desactivar cache_prompt y limita el throughput en produccion.
- El modo de pensamiento requiere reenviar el reasoning_content historico para no perder el razonamiento a partir del segundo turno.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o validacion por terceros.
- No hay informacion sobre sesgos demograficos, toxicidad o comportamiento en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Atonelia/Qwen4-35B-A3B-Sydney-GGUF
- Repositorio del adaptador PEFT (referenciado en la model card): https://huggingface.co/Atonelia/Qwen4-35B-A3B-Sydney
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/Atonelia/sydney-training-data
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
