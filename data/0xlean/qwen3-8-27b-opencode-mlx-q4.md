# 0xlean/Qwen3.8-27B-OpenCode-MLX-Q4

## Resumen

Qwen3.8-27B-OpenCode-MLX-Q4 es una conversión independiente a formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario 0xlean. Sobre el checkpoint base se ha fusionado un LoRA orientado a tareas de programación con OpenCode, entrenado por harness-hub (modelo harness-hub/Qwen3.8-27B-opencode-adapted), y el resultado se ha cuantizado a 4 bits en formato affine con tamaño de grupo 64 para su ejecución en Apple Silicon. El modelo resuelve el problema de disponer de un asistente de código local, sin conexión y ejecutable en un Mac con memoria unificada, integrable como proveedor compatible con la API de OpenAI dentro de OpenCode.

Se trata de un transformer denso de 27.356.728.560 parámetros (unos 27,36 mil millones), con pesos en safetensors y licencia Apache 2.0. El repositorio ocupa 16,1 GB y el checkpoint cargado consume aproximadamente 15 GiB en memoria unificada. La longitud de contexto nativa del modelo base no se detalla en la información disponible; la configuración de ejemplo de OpenCode limita el contexto a 8192 tokens y la salida a 1024.

La relevancia actual del modelo es doble: por un lado, demuestra un flujo reproducible de fusión de LoRA y conversión a MLX con verificación de checksums; por otro, ofrece una validación empírica honesta y acotada (pilotos sintéticos de cinco tareas) en la que el modelo fusionado no supera al base cuantizado, lo que conviene tener en cuenta antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); incluye tensores MTP en el checkpoint base, no exportados en esta release |
| Parametros totales | 27.356.728.560 (unos 27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la configuracion de ejemplo de OpenCode usa 8192 tokens de contexto y 1024 de salida |
| Tipos de cuantizacion | MLX affine 4-bit con group size 64 (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con unos 27,36 mil millones de parámetros. Sobre él se aplicó un LoRA entrenado por harness-hub para tareas de programación con OpenCode. El script de fusión procesó un shard cada vez, calculó la actualización LoRA en float64 sobre CPU y almacenó los pesos fusionados en BF16, aplicando la actualización a 256 proyecciones de texto. El checkpoint base contiene tensores MTP (multi-token prediction) con nombres de capa solapados, por lo que el script empareja el prefijo completo del modelo de lenguaje para evitar fusiones incorrectas.

Tras la fusión, el checkpoint BF16 se convirtió en una sola pasada a MLX affine 4-bit con group size 64, usando MLX 0.32.4 y mlx-vlm 0.7.11 sobre un M2 Max con 32 GB de memoria unificada. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el pipeline reproducible de fusión y cuantización para Apple Silicon, con verificación de checksums de los ficheros de origen y revisiones fijadas (pinned revisions) de ambos modelos de partida. El MTP nativo no se exportó en esta release.

## Capacidades

- Generación de texto conversacional y asistencia a la programación (pipeline `text-generation`).
- Edición de código y generación de parches (patches) en el contexto de OpenCode, según los pilotos de validación.
- Integración como proveedor compatible con la API de OpenAI mediante `mlx_lm.server` (endpoint `/v1`).
- Ejecución local en Apple Silicon con cuantización 4-bit y caché KV también cuantizada a 4 bits.
- Modo thinking desactivable mediante argumentos de plantilla de chat (`enable_thinking`); en la validación se usó desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision: no evaluada en esta release.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes multi-paso: no documentado explícitamente; el uso previsto es como backend de un agente de código externo (OpenCode).

## Casos de uso

- Asistencia de código local en OpenCode: el modelo se configura como proveedor local en `opencode.json` apuntando a `http://127.0.0.1:18765/v1`, de modo que el agente de código envía peticiones al servidor MLX y recibe parches y ediciones sin salir del equipo.
- Desarrollo sin conexión en entornos restringidos: al ejecutarse íntegramente en local sobre Apple Silicon, permite trabajar en máquinas sin acceso a internet o con requisitos de confidencialidad estrictos.
- Prototipado rápido de parches sobre repositorios pequeños: con contexto configurado a 8192 tokens y salida de 1024, encaja en tareas acotadas de corrección de bugs y generación de diffs.
- Evaluación de modelos cuantizados en MLX: sirve como referencia práctica para comparar el efecto de la fusión de LoRA y la cuantización 4-bit frente al modelo base cuantizado.
- Integración en LM Studio: el checkpoint se coloca en `<models-directory>/local/qwen3.8-27b-opencode-mlx-q4/` y se usa desde la interfaz de LM Studio en Macs con memoria unificada suficiente.
- Reproducción de pipelines de cuantización: los scripts de fusión, conversión y verificación de checksums documentados permiten replicar el proceso para otros LoRA sobre la misma familia base.
- Backend de pruebas para herramientas compatibles con la API de OpenAI: cualquier cliente que acepte `baseURL` y `apiKey` ficticia puede apuntar al servidor local para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son pilotos sintéticos internos:

| Evaluación | Resultado |
|---|---|
| Prueba de humo (2 + 2) | Correcta (`4`) con thinking desactivado; 15,435 GB de memoria pico reportada por MLX |
| Piloto OpenCode, 5 tareas sintéticas: modelo fusionado Q4 | 4/5 tareas superadas |
| Piloto OpenCode, 5 tareas sintéticas: base Q4 emparejado | 5/5 tareas superadas |
| Piloto oMLX: este build frente al Q4 fusionado de NetProjects | Ambos 4/5; parches idénticos en 4 fixtures y mismo fallo en el caso de intervalo vacío; una sola intentona por tarea |

## Requisitos de hardware

- Memoria unificada: el checkpoint cargado ocupa aproximadamente 15 GiB; el autor reporta 15,435 GB de memoria pico en MLX con un prompt corto. Se recomienda un Mac con 32 GB de memoria unificada como mínimo para trabajar con holgura.
- Hardware validado: Apple M2 Max con 32 GB de memoria unificada, tanto para el build como para la validación local.
- GPU NVIDIA: no aplicable; el formato MLX está pensado para Apple Silicon. Para CUDA habría que recurrir a otras conversiones del modelo base.
- Opciones de despliegue: `mlx_lm.server` (versión 0.32.2 en la validación), LM Studio y cualquier cliente compatible con la API de OpenAI apuntando al servidor local.
- Ajustes recomendados por el autor: `--temp 0`, `--kv-bits 4`, `--quantized-kv-start 0`, `--prefill-step-size 128`, `--prompt-cache-bytes 536870912` y plantilla de chat con thinking desactivado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OpenCode-MLX-Q4 (este) | 27,36 mil millones | No disponible (ejemplo a 8192) | MLX 4-bit, group size 64 | Apache 2.0 | Hugging Face, 183 descargas |
| Qwen/Qwen3.8-27B (base) | 27,36 mil millones | No disponible | BF16 original | Apache 2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27,36 mil millones | No disponible | No disponible | No disponible | Hugging Face |
| Q4 fusionado de NetProjects (citado en la model card) | 27,36 mil millones | No disponible | MLX 4-bit | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- En el piloto sintético de cinco tareas, el modelo fusionado Q4 obtuvo 4/5 frente a 5/5 del base Q4 emparejado; la fusión del LoRA no garantiza mejora y puede degradar ligeramente el rendimiento.
- El piloto oMLX usó una sola intentona por tarea y cinco fixtures, por lo que la evidencia estadística es muy limitada.
- El MTP nativo no se exportó en esta release; no se puede aprovechar la decodificación multi-token del modelo base.
- La visión no ha sido evaluada; no debe asumirse soporte multimodal funcional.
- El contexto práctico documentado en la configuración de ejemplo es de 8192 tokens, con salida de 1024; prompts largos pueden degradar la calidad o exceder la ventana.
- No se detallan los idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, sin evaluación específica publicada para esta conversión.
- La conversión es independiente y no se ha comparado tensor a tensor con otras conversiones publicadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE para atribuciones y cambios respecto al modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [LoRA adaptado harness-hub/Qwen3.8-27B-opencode-adapted](https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted)
- [Instrucciones de reproducción (REPRODUCE.md)](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4/blob/main/REPRODUCE.md)
- [Checksums (SHA256SUMS)](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4/blob/main/SHA256SUMS)
- [Evaluación (EVALUATION.md)](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4/blob/main/EVALUATION.md)
- [Licencia (LICENSE)](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4/blob/main/LICENSE)
- [Aviso de atribución (NOTICE)](https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4/blob/main/NOTICE)
- [Esquema de configuración de OpenCode](https://opencode.ai/config.json)
