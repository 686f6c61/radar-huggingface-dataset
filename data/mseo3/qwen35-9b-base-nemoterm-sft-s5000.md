# mseo3/qwen35-9b-base-nemoterm-sft-s5000

## Resumen

qwen35-9b-base-nemoterm-sft-s5000 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. Se trata del checkpoint correspondiente al paso 5.000 de un entrenamiento planificado a 10 epocas (28.580 pasos), orientado especificamente a tareas de terminal y linea de comandos mediante el corpus nvidia/Nemotron-Terminal-Corpus. El modelo conserva la licencia Apache 2.0 del modelo original.

El interés de esta ficha radica en que ejemplifica el patron de especializacion de un modelo generalista de 9.400 millones de parametros hacia un dominio concreto (operacion de terminal, comandos de shell y flujos multi-turno), manteniendo intacta la arquitectura del base. El entrenamiento uso ventanas de hasta 65.536 tokens y preservo el contenido de razonamiento (etiquetas think) en cada turno del asistente, lo que lo hace relevante para evaluar como el SFT de dominio afecta a las capacidades del modelo original.

Al ser un checkpoint intermedio (paso 5.000 de 28.580) y no un modelo final, debe tratarse como material de investigacion y evaluacion, no como un modelo listo para produccion. No se han publicado resultados de benchmarks ni una model card extendida con evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion completa y 24 capas Gated DeltaNet (atencion lineal); config qwen3_5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y conserva su arquitectura hibrida: capas de atencion completa con FlashAttention-3 combinadas con 24 capas Gated DeltaNet de atencion lineal, que almacenan sus parametros `linear_attn.A_log` y `linear_attn.norm.weight` en F32. El ajuste se realizo sobre el dataset nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0), preprocesado como mseo3/nemotron-terminal-sft-qwen35-le64k (@ac877ee2), que contiene 365.856 filas multi-turno y 6.450 millones de tokens con secuencias de hasta 65.536 tokens, manteniendo las etiquetas think en todos los turnos del asistente.

La receta de entrenamiento empleo verl sft_trainer_ray (receta mopdRL nemoterm-q35 @cb5ee536) con 10 epocas planificadas (28.580 pasos), batch de 128, learning rate 2e-5 con decaimiento coseno (ratio minimo 0,1), warmup de 100 pasos, weight decay 0,01, clipping de 1,0 y batch dinamico de 65.536 tokens por GPU. El hardware fueron 4 GPU H200 con FSDP (DP4), gradient checkpointing, Liger RMSNorm/SwiGLU, FlashAttention-3 en las capas de atencion completa y linear-CE fusionado en Triton. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo los 48 tensores que el base ya guardaba en F32. La cabeza MTP no se incluye (`mtp_num_hidden_layers = 0`) y la config no fija `attn_implementation`, aunque el entrenamiento uso `flash_attention_3`.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-9B-Base.
- Especializacion en tareas de terminal: generacion y ejecucion de comandos de shell, secuencias multi-paso y resolucion de problemas en linea de comandos.
- Razonamiento multi-turno con preservacion de etiquetas think en cada turno del asistente.
- Manejo de contextos largos de hasta 65.536 tokens, adecuado para sesiones de terminal extensas o ficheros de gran tamano.
- Capacidades de codigo y matematicas propias del base (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de vision o audio: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal autonomos: el modelo puede generar secuencias de comandos de shell multi-paso para tareas de administracion de sistemas, aprovechando su entrenamiento especifico en el corpus Nemotron-Terminal y su ventana de 65.536 tokens para mantener el estado de la sesion.
- Asistentes de DevOps en CI/CD: generacion de scripts de despliegue, diagnostico de fallos en pipelines y sugerencias de correccion a partir de logs largos que caben en el contexto.
- Automatizacion de tareas de shell en entornos de investigacion: ejecucion de comandos de analisis de datos, gestion de ficheros y procesamiento por lotes, con el modelo como planificador de la secuencia.
- Generacion de comandos para herramientas de linea de comandos (git, docker, kubectl, ffmpeg) a partir de descripciones en lenguaje natural, con razonamiento explicito en etiquetas think.
- Evaluacion comparativa de SFT de dominio: al ser un checkpoint intermedio, sirve para estudiar como evoluciona la especializacion en terminal a lo largo del entrenamiento y su impacto en las capacidades generales.
- Base para posteriores ajustes (RLHF, DPO o destilacion) en dominios de sistemas y operaciones, partiendo de un modelo ya alineado con el formato de terminal.
- Analisis de trazas largas: interpretacion de sesiones de terminal completas o ficheros de configuracion extensos gracias al contexto de 65.536 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 10-11 GB; en 4 bits: aproximadamente 6-7 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: H200 (usadas en entrenamiento), H100, A100 80 GB para inferencia en bf16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado, y en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para cuantizaciones GGUF; el checkpoint no incluye la cabeza MTP, por lo que la decodificacion especulativa nativa del base no esta disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s5000 | 9,41 B | 65.536 | Terminal / shell (SFT paso 5.000) | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen3.5-9B-Base | 9,41 B | no disponible | Generalista | Apache 2.0 | Hugging Face |
| nvidia/Nemotron-Terminal-Corpus (dataset) | no aplica | no aplica | Corpus de entrenamiento | CC-BY-4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 5.000 de 28.580 planificados, por lo que no representa el resultado final del entrenamiento y su calidad puede ser inferior a la de un modelo completamente entrenado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas de terminal ni en capacidades generales.
- Riesgo de olvido catastrofico: el SFT intensivo (10 epocas planificadas) sobre un corpus de dominio puede degradar capacidades generales del base, como conversacion abierta o conocimiento factual.
- Riesgo de alucinacion en comandos: como todo modelo generativo, puede producir comandos de shell incorrectos o peligrosos; se recomienda sandboxing y revision humana antes de ejecutar en produccion.
- Idiomas no declarados: la model card no especifica idiomas soportados; el corpus de entrenamiento es predominantemente en ingles.
- Sesgos: no documentados en la informacion disponible.
- La cabeza MTP no esta incluida, lo que elimina la decodificacion especulativa multi-token del base y reduce el throughput potencial.
- La config no fija `attn_implementation`; es necesario configurar manualmente FlashAttention-3 o un backend equivalente para un rendimiento optimo.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias del autor y con la advertencia de que es un artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s5000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset preprocesado: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Receta de entrenamiento (verl): no disponible como enlace publico en la informacion proporcionada.
