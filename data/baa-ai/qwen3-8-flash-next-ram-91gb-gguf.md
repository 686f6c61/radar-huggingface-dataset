# baa-ai/Qwen3.8-Flash-Next-RAM-91GB-GGUF

## Resumen

Qwen3.8-Flash-Next-RAM-91GB-GGUF es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-Flash-Next, publicada por baa-ai (Black Sheep AI). Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE hibrida: 180.000 millones de parametros totales y aproximadamente 6.000 millones activos por token, combinando capas Gated-DeltaNet con atencion dispersa Qwen Sparse Attention, una tabla de embeddings n-gram de 51.000 millones de parametros y una cabeza MTP (multi-token prediction) de 4.000 millones.

El paquete GGUF ocupa 91,2 GB (9 shards) con una media de 4,12 bits por peso, lo que supone una reduccion de 4x frente a la publicacion BF16 de 360 GB. La asignacion de bits se hace por tensor mediante analisis de sensibilidad y optimizacion con restriccion de presupuesto, calibrada con una importance matrix externa. El autor reporta una perplejidad WikiText-2 de 3,51, inferior a la del build publico comparable de unsloth (`UD-Q3_K_XL`, 90,0 GB, 3,59).

Es relevante porque permite ejecutar un modelo frontera de 180B con capacidades de vision y razonamiento en un Mac de 128 GB de memoria unificada o en un nodo de 2x 80 GB de VRAM, manteniendo el modo thinking activado por defecto y decodificacion especulativa opcional mediante la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated-DeltaNet + Qwen Sparse Attention, 512 expertos enrutados (top-10 + 1 compartido), con tabla de embeddings n-gram y cabeza MTP |
| Parametros totales | 176.943.899.520 (~180B) |
| Parametros activos | ~6B por token |
| Longitud de contexto | No especificada en la model card; el ejemplo de `llama-server` usa `--ctx-size 32768` |
| Tipos de cuantizacion | Mixta por tensor: Q3_K (gate/up de expertos), IQ4_NL (down de expertos y tabla n-gram), Q8_0 (atencion, proyecciones Gated-DeltaNet, expertos compartidos, mixers de residuo gated, cabeza MTP), Q6_K (salida y embeddings de token), F32/F16 (router, normas, convoluciones, indexer) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (llama.cpp, arquitectura `qwen4exp`), 9 shards; incluye `mmproj` F16 para vision y cabeza MTP Q8_0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es una MoE hibrida de 180B totales con unos 6B activos: combina capas Gated-DeltaNet (familia de modelos de estado recurrente con compuertas) con Qwen Sparse Attention, e incorpora 512 expertos enrutados con seleccion top-10 mas un experto compartido. Ademas incluye una tabla de embeddings n-gram de 51B parametros (PLE, probablemente para prediccion de siguiente token asistida) y una cabeza MTP de 4B pensada para decodificacion especulativa. El modelo base es multimodal (image-text-to-text), con un proyector de vision separado en F16.

Esta publicacion concreta no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si detalla es el proceso de cuantizacion: asignacion de bits por tensor mediante analisis de sensibilidad y optimizacion con restriccion de presupuesto, calibracion de los tensores de expertos con la importance matrix de AesSedai/Qwen3.8-Flash-Next-GGUF, y eleccion del punto de eficiencia (mejor calidad por GB). El autor documenta tres variantes medidas: 89,6 GB sin imatrix (PPL 3,85), 89,6 GB con imatrix e IQ4_NL (PPL 3,69) y la publicada de 91,2 GB con suelo Q8_0 en atencion, expertos compartidos y mixers (PPL 3,51).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja embebida.
- Razonamiento con modo thinking activado por defecto, desactivable por peticion mediante `chat_template_kwargs`.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector `mmproj` en F16.
- Generacion de codigo y resolucion de problemas aritmeticos, verificados por el autor en pruebas con M2 Ultra.
- Decodificacion especulativa opcional con la cabeza MTP Q8_0 incluida.
- Servido como API compatible con OpenAI mediante `llama-server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la model card.

## Casos de uso

- Asistente de razonamiento en local para equipos con Mac Studio o MacBook de 128 GB: el modelo cabe en memoria unificada y permite ejecutar un 180B con thinking sin salir del dispositivo.
- Analisis de documentos con imagenes: usando `--mmproj` se pueden procesar capturas, diagramas o formularios junto con texto en una misma conversacion.
- Generacion de codigo asistida en estaciones de trabajo: el modelo responde correctamente a prompts de codigo segun las pruebas del autor, y `llama-server` expone una API compatible con OpenAI para integrarlo en editores o pipelines internos.
- Despliegue en nodos de 2x 80 GB (A100/H100): permite servir el modelo con contexto de 32K y decodificacion especulativa en infraestructura propia sin depender de APIs externas.
- Escenarios con requisitos de privacidad estrictos: al ejecutarse integramente en hardware controlado, encaja en entornos donde los datos no pueden salir de la instalacion (el propio autor lo orienta a despliegues air-gapped).
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la cabeza MTP facilitan cadenas de razonamiento largas con latencia reducida por decodificacion especulativa.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion mixta frente a BF16 o a builds de terceros con la misma prueba de perplejidad.

## Benchmarks y rendimiento

| Metrica | Este build | unsloth UD-Q3_K_XL (90,0 GB) |
|---|---|---|
| Tamano | 91,2 GB | 90,0 GB |
| Bits medios por peso | 4,12 | No disponible |
| Perplejidad WikiText-2 (40 x 2048 tokens) | 3,51 (± 0,04) | 3,59 (± 0,04) |

Variantes intermedias medidas por el autor durante la construccion:

| Variante | Tamano | PPL |
|---|---|---|
| Asignacion por sensibilidad, tablas Q4_0, sin imatrix | 89,6 GB | 3,85 |
| + imatrix, tablas IQ4_NL | 89,6 GB | 3,69 |
| + suelo Q8_0 en atencion/compartidos/mixers (esta publicacion) | 91,2 GB | 3,51 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 91,2 GB para los pesos de texto, mas 0,9 GB del proyector de vision y 4,1 GB opcionales de la cabeza MTP; en total, en torno a 96 GB si se usan todos los componentes.
- Cabe en un Mac de 128 GB de memoria unificada (verificado por el autor en un M2 Ultra de 192 GB con Metal y `-ngl 99`).
- Cabe en un nodo de 2x 80 GB de GPU (A100, H100) segun la model card.
- No cabe en GPUs de consumo de 24 GB ni de 48 GB en esta cuantizacion; haria falta una cuantizacion mucho mas agresiva, no publicada en este repo.
- Despliegue: llama.cpp build >= b11671 (octubre de 2026), compilado desde fuente o en una release reciente; `llama-cli` y `llama-server` (API compatible con OpenAI). No hay soporte confirmado en vLLM, TGI ni Ollama en la informacion disponible.
- Contexto de ejemplo: `--ctx-size 32768` con `-fa on` (flash attention).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| baa-ai/Qwen3.8-Flash-Next-RAM-91GB-GGUF (este) | 180B totales / 6B activos | No especificado (ejemplo 32K) | GGUF mixto, 91,2 GB | Qwen Community 1.0 | PPL WikiText-2 3,51 |
| unsloth UD-Q3_K_XL de Qwen3.8-Flash-Next | 180B totales / 6B activos | No disponible | GGUF, 90,0 GB | Qwen Community 1.0 | PPL WikiText-2 3,59 |
| baa-ai/Qwen3.8-Flash-Next-RAM-91GB-MLX | 180B totales / 6B activos | No disponible | MLX para Apple Silicon | Qwen Community 1.0 | Misma receta de cuantizacion, otro runtime |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B totales / 6B activos | No disponible | Safetensors BF16, ~360 GB | Qwen Community 1.0 | Referencia de maxima calidad |

## Limitaciones y advertencias

- La cuantizacion mixta a 4,12 bits medios introduce perdida de calidad respecto a BF16; la unica metrica publicada es perplejidad WikiText-2, no hay evaluaciones en tareas (razonamiento, codigo, vision).
- Requiere llama.cpp >= b11671; versiones anteriores, incluidas las de Homebrew, no soportan la arquitectura `qwen4exp`.
- El autor indica que otros runtimes (vLLM, TGI, Ollama) pueden no estar actualizados; la compatibilidad no esta garantizada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Soporte de tool calling no confirmado.
- La licencia Qwen Community License 1.0 impone condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- El uso de la cabeza MTP para decodificacion especulativa es opcional y anade 4,1 GB de memoria.
- El modo thinking esta activado por defecto y aumenta el consumo de tokens; hay que desactivarlo explicitamente cuando no se necesite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baa-ai/Qwen3.8-Flash-Next-RAM-91GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build MLX del mismo autor: https://huggingface.co/baa-ai/Qwen3.8-Flash-Next-RAM-91GB-MLX
- Importance matrix utilizada: https://huggingface.co/AesSedai/Qwen3.8-Flash-Next-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- baa.ai (compresion Ram): https://baa.ai/compression.html
- baa.ai (Paddock): https://baa.ai/paddock.html
- baa.ai (Watchman): https://baa.ai/watchman.html
- baa.ai (Shepherd): https://baa.ai/shepherd.html
- baa.ai (sitio principal): https://baa.ai
