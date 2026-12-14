# changliu8541/Qwen4-35B-A3B-Uncensored-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-mlx es una cuantizacion de 4 bits en formato MLX del modelo AtomicChat/Qwen4-35B-A3B-Uncensored, un ajuste fino sin censura del Qwen4-35B-A3B de Alibaba. El modelo original emplea una arquitectura Mixture of Experts (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, segun la denominacion A3B del nombre. Esta version la publica el usuario changliu8541 y esta pensada especificamente para ejecucion en Apple Silicon mediante el framework MLX.

El checkpoint contiene unicamente los pesos de texto en cuantizacion afin de 4 bits con tamano de grupo 64 (4,505 bits por peso de media), lo que resulta en un repositorio de 31,26 GB. No se han modificado los pesos mas alla de la cuantizacion. Esta orientado a generacion de texto conversacional y, por su origen "uncensored", a usos donde se busca menor filtrado de contenido respecto al modelo base original.

Su relevancia practica es doble: por un lado, permite ejecutar un MoE de 35B en un Mac de gama alta (se reportan unos 67 tokens/s en un M3 Max con 128 GB); por otro, ejemplifica el flujo de cuantizacion MLX para arquitecturas MoE recientes. La principal advertencia es que la version estable de mlx-lm no soporta aun la arquitectura `qwen4_moe`, por lo que requiere una rama especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (segun denominacion; alcance del recuento sin verificar) |
| Parametros activos | ~3B (segun denominacion A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin, group size 64 (4,505 bits/peso de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, identificado en el repositorio con la arquitectura `qwen4_moe`. La variante A3B implica activacion de aproximadamente 3 000 millones de parametros por token sobre un total de 35 000 millones, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Esta version concreta es una cuantizacion: se convirtio desde el checkpoint bf16 en safetensors del modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF mediante `mlx_lm.convert` con 4 bits y grupo 64, usando MLX 0.32.5 y mlx-lm en el commit `7b35ab5` de la rama `qwen4-moe`. No se alteraron los pesos mas alla de la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste fino "uncensored" empleo RLHF o DPO; la model card remite a la del modelo original para esos detalles. La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion MLX aplicado a una arquitectura MoE reciente, junto con la inclusion de tokenizer de compatibilidad, `chat_template.jinja` y `preprocessor_config.json` para su uso en oMLX.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat incluida (`chat_template.jinja`).
- Soporte de modo thinking configurable mediante `--chat-template-config '{"enable_thinking":false}'` en mlx-lm.
- Comportamiento "uncensored": menor filtrado de contenido respecto al modelo base original (ver limitaciones).
- Arquitectura MoE que activa ~3B parametros por token, con mayor eficiencia de inferencia que un denso de 35B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (checkpoint de solo texto).

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de 35B en un Mac con memoria unificada suficiente (probado en M3 Max de 128 GB a ~67 tokens/s), sin GPU dedicada.
- Prototipado de asistentes conversacionales en escritorio: usar el modelo con oMLX u mlx-lm para chats multi-turno en local, aprovechando la plantilla de chat incluida.
- Investigacion sobre cuantizacion MoE: servir como referencia reproducible del flujo `mlx_lm.convert` con 4 bits y grupo 64 sobre una arquitectura `qwen4_moe`.
- Generacion de texto sin filtrado para estudios de seguridad y alineamiento: analizar el comportamiento de una variante "uncensored" frente al modelo base en tareas de red teaming controlado.
- Evaluacion de pipelines MLX en produccion interna: medir throughput y memoria pico (31 GB reportados) para dimensionar despliegues en hardware Apple.
- Desarrollo y pruebas de integracion con mlx-lm: validar la rama `qwen4-moe` (PR #2140) y la compatibilidad de tokenizer y plantillas antes de adoptar la version estable.
- Experimentacion con modo thinking activado/desactivado: comparar calidad y latencia segun `enable_thinking` en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados son de inferencia en hardware concreto:

| Metrica | Valor |
|---|---|
| Hardware de prueba | Apple M3 Max, 128 GB |
| Velocidad de generacion | ~67 tokens/s |
| Memoria pico | 31 GB |
| Tamano del checkpoint | 31,26 GB (29,11 GiB) |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 31,26 GB; se reporta un pico de 31 GB de memoria en inferencia. En Apple Silicon se usa memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (probado en M3 Max de 128 GB). Para GPUs NVIDIA no se proporcionan datos; el formato MLX esta orientado a Apple Silicon.
- Cabe en consumer GPU: no hay datos para GPUs de consumo NVIDIA; en Apple Silicon requiere equipos con memoria unificada suficiente (referencia: M3 Max 128 GB).
- Opciones de despliegue: oMLX 0.8.5 (con loader Qwen4, Trust Remote Code desactivado) y mlx-lm (requiere la rama del PR #2140 con el commit `7b35ab5`; la version estable 0.32.2 y anteriores no soportan `qwen4_moe`).
- Latencia y throughput: ~67 tokens/s de generacion en M3 Max 128 GB; sin datos de latencia de prefill ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-mlx (este) | 35B totales / ~3B activos | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, formato MLX |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | GGUF (upstream) | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | bf16 (original) | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La version estable de mlx-lm (0.32.2 y anteriores) no soporta la arquitectura `qwen4_moe`; es necesario instalar la rama del PR #2140 en el commit indicado.
- El modelo es "uncensored": presenta menor filtrado de contenido, lo que implica riesgo de generar material inapropiado, ofensivo o danino; requiere evaluacion y salvaguardas propias en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos de evaluacion al respecto.
- Solo texto: no procesa imagenes ni audio.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento multilingue antes de desplegar.
- Longitud de contexto no disponible; no debe asumirse una ventana concreta sin consultar la model card del modelo original.
- Formato MLX orientado a Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp sin conversion.
- El recuento de parametros figura como no verificado en los metadatos; el tamano y los requisitos de memoria deben tomarse del checkpoint real (31,26 GB), no de la etiqueta 35B.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede implicar obligaciones adicionales de moderacion segun el contexto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-mlx
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Pull request de soporte Qwen4 MoE en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada en la conversion: https://github.com/jundot/mlx-lm (commit `7b35ab57159442082a64f0a8282ea61b4940cd17`)
