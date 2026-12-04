# devileya/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario devileya. Se trata de una copia del modelo base sin censura (uncensored) de la familia Qwen4, convertida a formato FP8 con el mismo layout de ficheros que la release oficial Qwen/Qwen4-35B-A3B-FP8. El repositorio ocupa 60,2 GB frente a los 114 GB de los pesos BF16, lo que reduce aproximadamente a la mitad el espacio necesario para servir el modelo.

El modelo es una variante MoE (mixture of experts) con 56.823.261.843 parametros totales segun los safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token; existe una discrepancia entre el nombre y el recuento real de tensores que conviene tener en cuenta. La cuantizacion no entrena nada: solo reemplaza los 78 tensores modificados por la edicion de "uncensoring" (capas 8 a 33) y conserva intactos el resto de tensores del release FP8 oficial, incluyendo la torre de vision, la tabla de embeddings, la cabeza MTP y el router.

La relevancia de esta ficha es doble: por un lado demuestra una tecnica de cuantizacion reproducible byte a byte respecto al release oficial de Qwen; por otro, permite servir en una unica GPU de 96 GB un modelo sin filtros de seguridad con decodificacion especulativa MTP y soporte de SGLang. Es un artefacto pensado para investigacion y despliegue controlado, no para produccion sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion lineal (linear attention) y torre de vision; nomenclatura qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escala por bloque 128x128; algunos tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con atencion lineal (linear_attn) y atencion estandar (self_attn), ademas de una torre de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La variante "uncensored" modifica 78 tensores distribuidos en las capas 8 a 33 respecto al Qwen4 original, presumiblemente para reducir el comportamiento de rechazo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de este repositorio es el procedimiento de cuantizacion: se re-cuantizan los 6.656 tensores de expertos `down_proj` (26 capas x 256 expertos) desde los pesos BF16 sin censura a FP8 por bloques de 128x128, se copian sin cambios 52 tensores (`shared_expert.down_proj`, `linear_attn.out_proj`, `self_attn.o_proj`) que el release oficial mantiene en BF16, y se conservan los bytes oficiales del resto. El autor verifico que el cuantizador reproduce byte a byte los ficheros FP8 oficiales en capas no editadas (capas 2 y 38, 512 tensores de expertos), lo que da garantias de fidelidad del proceso. El redondeo de escala y pesos a BF16 es critico: con aritmetica float32 pura solo se acierta alrededor del 97% de los bytes.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think); se desactiva mediante `chat_template_kwargs.enable_thinking: false`.
- Capacidades de vision por la torre de vision heredada del modelo base (no medidas en esta copia FP8).
- Tool calling y function calling, con parser `qwen4` en SGLang.
- Soporte de agentes y razonamiento multi-paso (no medido en esta copia).
- Capacidades multilingues: no disponibles en la informacion.
- Decodificacion especulativa MTP (NEXTN) para acelerar la generacion.
- Comportamiento sin censura: rechazo reducido respecto al Qwen4 original (medido en BF16, no re-medido en FP8).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM con filtros reducidos en entornos controlados, comparando sus respuestas con las del Qwen4 original para analizar que tensores concentran el comportamiento de rechazo.
- Redaccion de reglas y documentacion financiera estructurada: el task set del autor incluye escritura de reglas a partir de descripciones y reescritura de formulas, tareas en las que el modelo alcanza entre el 86,8% y el 100% de acierto, adecuado para asistentes internos de contabilidad.
- Calculos financieros y asientos contables verificados por codigo: con 94,0% en calculos de finanzas y 83,8% en partidas contables, puede integrarse en pipelines donde un script valide la salida numerica antes de su uso.
- Servicio de inferencia de alto throughput: con SGLang, MTP y hasta 2.832 tokens/s en 64 peticiones paralelas en una RTX PRO 6000 Blackwell, es viable para backends de generacion con muchas peticiones concurrentes y respuestas cortas.
- Procesamiento de prompts largos: el modelo maneja prompts de 14K tokens en 2,7 s en una sola peticion y 16 prompts paralelos de 14K en 17,1 s, util para resumen y analisis de documentos extensos.
- Asistente de codigo y automatizacion de CI/CD: gracias al tool calling con parser qwen4, puede conectarse a herramientas externas para ejecutar comandos, consultar repositorios o validar builds en pipelines automatizados.
- Despliegue en una unica GPU de 96 GB: el tamano de 60 GB permite servir el modelo en una RTX PRO 6000 Blackwell o A100/H100 de 80-96 GB con `--tp 1`, sin necesidad de sharding multi-GPU.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con SGLang, MTP activo (NEXTN, 3 pasos, 4 tokens de borrador) y thinking desactivado. Cada peticion genera 512 tokens desde un prompt corto.

| Peticiones paralelas | Tokens/s totales | Tokens/s por peticion | TTFT mediana |
|---|---|---|---|
| 1 | 217 | 229 | 0,12 s |
| 4 | 602 | 165 | 0,23 s |
| 8 | 1.149 | 156 | 0,24 s |
| 16 | 1.931 | 130 | 0,26 s |
| 32 | 2.773 | 94 | 0,37 s |
| 64 | 2.832 | 86 | 0,38 s |

Comparativa de latencia con prompts largos frente al release FP8 oficial:

| Carga | FP8 oficial | Este repositorio |
|---|---|---|
| Un prompt de 14K tokens | 2,7 s | 2,7 s |
| 16 prompts paralelos de 3,6K | 7,7 s | 6,4 s |
| 16 prompts paralelos de 14K | 18,1 s | 17,1 s |

Precision en tareas privadas de finanzas y contabilidad (temperatura 0, verificacion por codigo):

| Tarea | Items | FP8 oficial | Este repositorio |
|---|---|---|---|
| Escritura de reglas, prompt completo | 151 | 140 (92,7%) | 139 (92,1%) |
| Escritura de reglas, solo ficha de referencia | 151 | 95 (62,9%) | 99 (65,6%) |
| Regla a descripcion simple | 151 | 135 (89,4%) | 131 (86,8%) |
| Calculos financieros | 134 | 123 (91,8%) | 126 (94,0%) |
| Partidas contables y de estados | 278 | 241 (86,7%) | 233 (83,8%) |
| Reescritura de formulas en chat | 53 | 51 (96,2%) | 53 (100%) |

No se midieron en esta copia FP8: comportamiento de rechazo (los numeros del autor del modelo base son en BF16), vision, tool calling, contexto largo ni modo thinking. La tasa de aceptacion de MTP no se reporta como numero.

## Requisitos de hardware

- VRAM estimada: unos 60 GB para los pesos en FP8; con overhead de KV cache y memoria de trabajo, SGLang usa `--mem-fraction-static 0.85`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. Cabe en una sola GPU con `--tp 1`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) al tamano completo; requeriria cuantizaciones adicionales no publicadas en este repositorio.
- Despliegue: SGLang con soporte Qwen4 (build que incluya el pull request de soporte). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas para este formato.
- Flags de referencia: `--trust-remote-code --tp 1 --mem-fraction-static 0.85 --qsa-indexer-dtype fp8_e4m3 --linear-attn-prefill-backend flashinfer --linear-attn-decode-backend flashinfer --mamba-ssm-dtype bfloat16 --speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4 --reasoning-parser qwen4 --tool-call-parser qwen4`.
- Throughput: hasta 2.832 tokens/s totales con 64 peticiones paralelas; el rendimiento se estabiliza a partir de 32 peticiones en este setup.
- Latencia: TTFT mediana de 0,12 s con una peticion y 0,38 s con 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| devileya/Qwen4-35B-A3B-Uncensored-FP8 | 56,8B (3B activos) | no disponible | apache-2.0 | FP8 safetensors | Copia sin censura en FP8, 60 GB |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B (3B activos) | no disponible | no disponible | FP8 safetensors | Release oficial con filtros de seguridad; misma clase de precision y velocidad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | no disponible | BF16 safetensors | Modelo base sin censura en BF16, 114 GB |

La comparativa se limita a los tres modelos citados en la informacion disponible; no se dispone de datos de benchmarks publicos de MMLU, HumanEval o GSM8K para ninguno de ellos.

## Limitaciones y advertencias

- Comportamiento de seguridad reducido: el modelo es "uncensored" y el autor declara explicitamente que el usuario es responsable de su uso. No es apto para produccion orientada al publico sin filtros externos.
- No se re-midieron en esta copia FP8 el comportamiento de rechazo ni las capacidades de vision, tool calling, contexto largo y modo thinking; los numeros del modelo base son en BF16.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks privados del autor no sustituyen a evaluaciones publicas.
- Discrepancia entre el nombre (35B) y el recuento real de safetensors (56,8B); conviene verificar el numero de parametros activos antes de dimensionar infraestructura.
- Longitud de contexto e idiomas soportados no documentados.
- Dependencia de un build especifico de SGLang con soporte Qwen4; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Licencia apache-2.0, que permite uso comercial, pero la responsabilidad legal sobre el contenido generado por un modelo sin censura recae en el desplegador.
- Los benchmarks del autor son un conjunto privado de finanzas y contabilidad, con una sola ejecucion por brazo; diferencias de pocos items estan dentro del ruido y no son comparables con puntuaciones publicas.
- Hereda los sesgos y limitaciones del Qwen4-35B-A3B original y de la edicion sin censura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devileya/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Scripts de construccion: https://github.com/Catlyn-Lab/qwen4-uncensored-fp8
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
