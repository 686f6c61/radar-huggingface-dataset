# Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Smart-16GB-GGUF es un paquete de despliegue publicado por el usuario Jfish123 en Hugging Face que permite ejecutar el modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba, en una unica GPU de 16 GB con una ventana de contexto de 128k tokens. No se trata de un modelo nuevo ni de pesos modificados: son las cuantizaciones dinamicas UD-IQ2_XXS de Unsloth del modelo original, acompanadas de los ajustes medidos de llama.cpp que hacen viable su ejecucion en tarjetas consumer.

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 35B parametros nominales y aproximadamente 3B parametros activos por token, lo que explica su eficiencia computacional. El repositorio incluye ademas una tabla de embeddings n-gram (denominada "engram" en la model card) de 11,5 GB en cuantizacion IQ4_NL que se carga mediante el parametro `--ple` de llama.cpp y que puede mantenerse en disco o en RAM en lugar de en VRAM.

La relevancia de este paquete es practica: demuestra que un MoE de 35B puede caber completo en una RTX 5080 de 16 GB con 131.072 tokens de contexto, alcanzando unos 120 tokens por segundo en generacion. Esta pensado para desarrolladores que quieren evaluar el modelo sin acceso a GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 20.480.458.752 (segun safetensors del modelo base); 35B segun nomenclatura comercial |
| Parametros activos | aproximadamente 3B (por el sufijo A3B) |
| Longitud de contexto | 131.072 tokens (128k); existe variante de 256k en otro repositorio |
| Tipos de cuantizacion | UD-IQ2_XXS (pesos del modelo) + IQ4_NL (tabla de embeddings n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo en 2 shards y tabla engram separada) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia respecto a un denso del mismo tamano. La model card del repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia al repositorio original de Qwen, que no se incluye en la informacion disponible.

La innovacion tecnica destacable de este repositorio es el uso de una tabla de embeddings n-gram separada (fichero engram de 11,5 GB en IQ4_NL) que se carga con `--ple` y se mantiene fuera de la VRAM mediante `--lazy-mode auto`, leyendose de disco bajo demanda. Combinado con `-ot per_layer_token_embd=CPU`, esto permite que los pesos del transformer quepan en 12,8 GB de VRAM. La model card menciona tambien MTP (multi-token prediction) y vision (mmproj) como componentes no incluidos en este paquete.

## Capacidades

- Generacion de texto conversacional y de formato largo con contexto de hasta 131.072 tokens.
- Razonamiento multi-paso y tareas de codigo y matematicas, heredadas del modelo base Qwen4-35B-A3B.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Capacidad de vision disponible en el modelo base, pero no incluida en este paquete (requiere mmproj del repositorio de Unsloth).
- MTP (multi-token prediction) disponible en el modelo base, no incluido aqui.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion local de un MoE de 35B en hardware consumer: un desarrollador con una RTX 5080 puede cargar el modelo completo y medir calidad y latencia antes de decidir un despliegue en produccion sobre GPUs de datacenter.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada sin trocear.
- Asistente de codigo en estacion de trabajo: la generacion a unos 120 tok/s permite autocompletado y refactorizacion interactivos en local, sin enviar codigo a servicios externos.
- Prototipado de agentes con contexto largo: el contexto de 128k facilita mantener historiales de conversacion y resultados de herramientas en memoria durante sesiones prolongadas.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible para estudiar el impacto de IQ2_XXS en la calidad de un MoE con parametros activos reducidos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache-2.0, es apto para prototipos en sectores con datos sensibles.
- Banco de pruebas de llama.cpp: util para validar el soporte de `--ple`, `-ot` y `--lazy-mode auto` en versiones recientes del motor.

## Benchmarks y rendimiento

La model card solo reporta metricas de rendimiento de inferencia medidas en una RTX 5080 de 16 GB con llama.cpp b12973:

| Metrica | Valor |
|---|---|
| VRAM por proceso tras un prompt | 12,8 GB |
| Velocidad de generacion | aproximadamente 120 tok/s |
| Contexto configurado | 131.072 tokens |
| VRAM estimada a 256k | 13,2 GB (con UD-IQ1_M en el repo de 256k) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,8 GB por proceso tras procesar un prompt, con contexto de 128k y cache KV en q8_0.
- GPU recomendada segun la model card: RTX 5080 de 16 GB (probada). Cualquier GPU con 16 GB o mas deberia ser suficiente; no se han publicado pruebas en otras tarjetas.
- Cabe en GPU consumer de 16 GB (RTX 4080, 4090, 5080, 5070 Ti y similares). Por debajo de 16 GB no hay datos.
- Almacenamiento: se recomienda SSD, ya que la tabla engram de 11,5 GB se lee de disco bajo demanda con `--lazy-mode auto`.
- Motor de inferencia: llama.cpp version b12969 o superior, con los flags `--ple`, `-ngl 999`, `-fit off`, `-ot per_layer_token_embd=CPU`, `-ctk q8_0`, `-ctv q8_0`, `--jinja` y `-fa on`.
- Ollama no esta soportado todavia (requiere soporte de Qwen4 y de la tabla `--ple` separada).
- Throughput medido: aproximadamente 120 tok/s en RTX 5080. No se reporta latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Smart-16GB (este repo) | 35B totales, ~3B activos | 131.072 | Apache-2.0 | GGUF, llama.cpp |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales, ~3B activos | no disponible | Apache-2.0 | GGUF, multiples cuantizaciones |
| Qwen4-35B-A3B-256K-16GB (mismo autor) | 35B totales, ~3B activos | 262.144 | Apache-2.0 | GGUF con UD-IQ1_M |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion UD-IQ2_XXS es muy agresiva; es previsible cierta perdida de calidad respecto a los pesos originales, aunque no se han publicado mediciones en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado con un minuto de diferencia: no hay validacion independiente de los ajustes reportados.
- La tabla engram debe residir en SSD; si se coloca en un disco lento, la latencia de lectura bajo demanda puede degradar la experiencia.
- Vision y MTP no estan incluidos; quien los necesite debe obtenerlos del repositorio de Unsloth y disponer de VRAM adicional.
- No hay soporte en Ollama, lo que limita su uso a usuarios comodos con llama.cpp y sus flags.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Smart-16GB-GGUF
- Variante de 256k del mismo autor: https://huggingface.co/Jfish123/Qwen4-35B-A3B-256K-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
