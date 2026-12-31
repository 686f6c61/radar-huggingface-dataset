# ksxiwd/jiangnan-style-qwen3.5-27b-lora

## Resumen

`ksxiwd/jiangnan-style-qwen3.5-27b-lora` es un adaptador LoRA publicado por el usuario ksxiwd sobre el modelo base `Qwen/Qwen3.5-27B` de Alibaba Qwen, orientado a la reescritura de prosa en chino con el estilo narrativo de "Jiangnan" (ficcion china contemporanea). Su proposito es transformar textos generados por modelos de gran tamano —caracterizados por un tono artificial, explicaciones emocionales redundantes y dialogos acartonados— en frases breves, cinematograficas y dialogos afilados, manteniendo intactos los hechos de la trama.

El adaptador se distribuye en dos variantes (`ep1/` y `ep2/`, unos 415 MB cada una en BF16, con `eval_loss` de 1.2935 y 1.2792 respectivamente) y se aplica sobre el modelo base completo en precision BF16. Segun la model card, incluye muestras de identidad para evitar la deriva estilistica sobre textos que ya estan bien escritos. Es relevante para desarrolladores interesados en transferencia de estilo controlada, reescritura de ficcion y tecnicas de ajuste fino eficiente con PEFT sobre un modelo de 27.000 millones de parametros.

La ficha se publica en una fecha muy reciente (31 de diciembre de 2026), con 0 descargas y 0 likes, por lo que no existe validacion independiente del rendimiento declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-27B con atencion hibrida Gated DeltaNet + GQA Self-Attention y MLP; adaptador LoRA sobre las 10 proyecciones lineales de las capas linguisticas, excluyendo la torre de vision |
| Parametros totales | 27.000 millones (modelo base, no disponible el detalle exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador y modelo base); no se documentan cuantizaciones GGUF o INT8/INT4 |
| Idiomas soportados | Chino (`zh`) exclusivamente en el adaptador; no se documenta soporte multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), subcarpetas `ep1/` y `ep2/` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de rango 32 y alpha 64 aplicado sobre el modelo base `Qwen/Qwen3.5-27B`. Segun la model card, el adaptador cubre las 10 clases de proyecciones lineales de las capas linguisticas: mecanismos Gated DeltaNet, atencion GQA y capas MLP, sin incluir la torre de vision. El adaptador se entrenó en BF16 completo y se usa en modo sin razonamiento (`enable_thinking=False`).

El conjunto de entrenamiento consta de 8.637 pares tematicos de alta calidad y equilibrados, de los cuales un 8 % son muestras de identidad (textosoriginales que deben permanecer sin cambios) para evitar la deriva estilistica. La validacion es estratificada 95/5. La model card declara `eval_loss` de 1.2792 para `ep2/` y 1.2935 para `ep1/`, y presenta pruebas de idempotencia sobre parrafos ya bien escritos (204 caracteres de entrada que permanecen en 204 caracteres en la salida). No se documentan datos de RLHF o DPO.

## Capacidades

- Reescritura de prosa en chino con transferencia de estilo hacia el registro de novela china contemporanea ("estilo Jiangnan").
- Eliminacion de artefactos de generacion: redundancias, explicaciones emocionales, dialogos estereotipados de locutor.
- Compresion de texto: la model card declara reduciones entre 20 y 30 % en longitud en textos sobrecargados, con preservacion de hechos.
- Preservacion de contenido: un 8 % de muestras de identidad mitiga alteraciones en textos que ya son buenos.
- Generacion de texto con el modelo base (`pipeline_tag: text-generation`), que hereda las capacidades del Qwen3.5-27B (razonamiento, codigo, matematicas) mas alla del adaptador.
- Idioma restringido al chino; no se documenta tool calling, function calling ni capacidades multilinguas especificas del adaptador.
- No se documentan capacidades de agente, vision, audio ni pensamiento explicito; la model card indica usar el modo sin razonamiento.

## Casos de uso

- **Reescritura editorial de novelas chinas**: pasar borradores generados por un LLM por `ep2/` para reducir el "tono IA" manteniendo la trama, con un coste de aproximadamente 415 MB de adaptador adicional sobre el modelo base.
- **Postprocesado de ficcion generada por IA**: en pipelines de generacion literaria, usar `ep1/` o `ep2/` como etapa de pulido que comprime frases largas y reescribe dialogos.
- **Validacion de idempotencia en produccion**: usar las muestras de identidad del adaptador para filtrar textos que no deben modificarse, evitando drift estilistico sobre contenido original.
- **Asistencia a guionistas y escritores**: panel interactivo de comparacion en Jupyter (notebook Colab incluido) para evaluar automaticamente el antes y el despues de un parrafo.
- **Investigacion en transferencia de estilo**: base para replicar la receta LoRA de rango 32/alpha 64 sobre Qwen3.5-27B en otros estilos o idiomas.
- **Traduccion estilistica de dialogos**: convertir dialogos genericos en dialogos concisos con carga dramatica para guiones, novelas ligeras o comics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta `eval_loss` de validacion (1.2792 para `ep2/`, 1.2935 para `ep1/`) y sencillos ejemplos cualitativos de reescritura e idempotencia.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la model card, el modelo base completo en BF16 requiere ≥ 65 GB de VRAM; el adaptador solo ocupa 415 MB adicionales.
- GPU recomendadas: A100 80GB, H100 80GB o G4 96GB para ejecutar el modelo a precision BF16 (el notebook de Colab recomienda formalmente estas GPUs).
- Consumidor: no cabe en GPUs de consumo en BF16; para tarjetas como RTX 4090 (24GB) seria necesario cuantizar el modelo base, opcion no documentada por el autor.
- Opciones de despliegue: PEFT + Transformers (script de inferencia incluido en la model card), con `merge_and_unload()` para generar pesos fusionados; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ksxiwd/jiangnan-style-qwen3.5-27b-lora` | 27B (base) | no disponible | LoRA PEFT safetensors (BF16) | Apache-2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-27B` (base) | 27B | no disponible | safetensors (BF16) | Apache-2.0 | Hugging Face (oficial) |
| Otros LoRA de estilo chino sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros adaptadores de transferencia de estilo de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado solo para chino (`zh`); su comportamiento en otros idiomas no esta documentado.
- Su uso en modo de razonamiento (`enable_thinking=True`) no esta validado; la model card recomienda explicitamente `enable_thinking=False`.
- La model card declara pruebas cualitativas pero no hay evaluacion independiente, benchmarks estandar ni mediciones de sesgo.
- Riesgo de alucinacion inherente al modelo base Qwen3.5-27B, no cuantificado en el adaptador.
- La model card no especifica longitud de contexto; el diseno de muestras de identidad no garantiza preservacion exacta de hechos en textos largos.
- El proyecto no indica versiones de dependencias (`transformers`, `peft`) probadas, lo que puede complicar la reproducion.
- El repositorio es nuevo, con 0 descargas y 0 likes, y actualizaciones el mismo dia de creacion: no hay validacion externa.
- Licencia Apache-2.0 del adaptador, pero el uso comercial del modelo base y de los datos de entrenamiento debe verificarse con el autor.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, GGML) para despliegue en GPUs de consumo.

## Enlaces

- [Hugging Face: ksxiwd/jiangnan-style-qwen3.5-27b-lora](https://huggingface.co/ksxiwd/jiangnan-style-qwen3.5-27b-lora)
- [Notebook Colab de demostracion](https://colab.research.google.com/gist/lzcmian/8ad2e53a3075491dba526c5aa12b407b/jiangnan_v3_demo_colab.ipynb)
- [Notebook en el repositorio](https://huggingface.co/ksxiwd/jiangnan-style-qwen3.5-27b-lora/resolve/main/jiangnan_v3_demo_colab.ipynb)
- Modelo base: `Qwen/Qwen3.5-27B` (no disponible URL exacto en la informacion proporcionada)
