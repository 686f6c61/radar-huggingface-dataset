# ecogpt/humanizer-mini-9b-MLX-4bit

## Resumen

EcoHuman Mini 9B (MLX 4-bit) es un modelo de generacion de texto orientado a la reescritura de borradores para que suenen a escritura humana ("humanizer"), desarrollado por Karsten Palmer para EcoGPT. Es un destilado one-shot de EcoHuman-1 (122,6B parametros) sobre el modelo base Qwen3.5-9B, lo que permite ejecutar localmente en Macs con Apple Silicon una tarea que originalmente requiere un modelo de mas de 120.000 millones de parametros.

El modelo usa una plantilla ChatML directa en modo no-thinking (sin etiquetas think), de modo que reescribe inmediatamente sin fase de razonamiento previo, y se distribuye ya cuantizado a 4 bits en formato MLX con safetensors. Segun la model card, en la suite de evaluacion held-out de 64 documentos supera al modelo profesor EcoHuman-1-FP8 en tasa de aprobacion conjunta de detectores (53,1% frente a 48,4%) y en fidelidad mecanica (67,2% frente a 53,1%), con una retencion de numeros del 98,6%.

Es relevante porque ocupa el hueco de los 16 GB de memoria unificada: pesa 5,1 GB (5,06 GB en afin 4-bit) y, junto con la plantilla integrada que aplica automaticamente la instruccion de reescritura, permite flujos de reescritura de documentos largos en local con KV cache cuantizada. El repo tiene 152 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con plantilla ChatML no-thinking; inferencia MLX |
| Parametros totales | No disponible (el alcance del recuento no esta verificado; el nombre indica 9B, pero no se debe inferir de el) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (MLX); KV cache cuantizable a 8 o 4 bits (`--kv-bits`) |
| Idiomas soportados | Ingles (en) |
| Licencia | "other" con nombre mrl (enlace LICENSE en el repo) |
| Formato de pesos | Safetensors para MLX, 4-bit (`mlx` + `safetensors`) |

## Arquitectura y entrenamiento

El modelo es un destilado ("distilled") de EcoHuman-1 (122,6B) sobre Qwen/Qwen3.5-9B, con una segunda referencia de base en ecogpt/humanizer-v195b. La tarea es de reescritura one-shot: recibir un borrador y devolverlo con la misma voz, registro, punto de vista, estructura de parrafos y longitud, preservando cifras y fechas. La plantilla `chat_template.jinja` embebida aplica automaticamente la instruccion de reescritura certificada, asi que el usuario solo tiene que pasar el texto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; unicamente se indica que hubo destilacion y evaluacion sobre 64 documentos de IA no vistos, en pasada unica (K=1).

Como innovaciones operativas, la model card destaca el modo no-thinking para latencia minima, la renovacion recomendada de MLX (>= 0.33.0) y mlx-lm (>= 0.32.2), que agrega un kernel de atencion con ventana deslizante con reduccion de memoria de hasta 21,3x (PR ml-explore/mlx#5214) y menor sobrecarga de file-cache en Apple Silicon M1-M5. Tambien se recomienda cuantizar la KV cache desde el token 0 (`--quantized-kv-start 0`) porque el valor por defecto de mlx-lm es 5000, demasiado alto para ensayos y memorandos.

## Capacidades

- Reescritura one-shot de borradores (memos, correos, ensayos, prosa academica, explicaciones tecnicas) en ingles, manteniendo estructura de parrafos y voz.
- Salida inmediata sin modo thinking: la plantilla no incluye etiquetas think.
- Conservacion de fidelidad mecanica: la model card reporta retencion de numeros del 0,986 y ratio de longitud mediana de 0,998x.
- Aplicacion automatica de la instruccion de reescritura mediante `chat_template.jinja`, con compatibilidad hacia atras si el prompt ya incluye "Rewrite the following draft...".
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de servidor local compatible con OpenAI (`python -m mlx_lm server`) para conectarlo a Open WebUI, Cursor y otras apps.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, vision o audio: no disponible en la informacion proporcionada.
- Multilenguaje: no disponible; solo se declara ingles.

## Casos de uso

- Reescritura de memorandos y correos internos en Mac: el modelo pesa 5,1 GB y cabe en 16 GB de memoria unificada, por lo que un equipo individual puede pasar un memo y obtener una version con voz humana sin salir a la nube.
- Prosa academica estudiantil: la suite de evaluacion incluye ensayos academicos y explicaciones tecnicas, y la retencion de numeros del 0,986 reduce el riesgo de alterar citas o cifras al reescribir.
- Revision editorial local con LM Studio: el repo se busca por su ID en LM Studio con backend MLX y se pega el borrador directamente, sin system prompt, gracias a la plantilla integrada.
- Servidor compatible con OpenAI en red local: `mlx_lm server` expone el modelo en el puerto 8080 para conectar Open WebUI o Cursor y reescribir en lotes desde un cliente existente.
- Reescritura de documentos largos con poca memoria: activando `--kv-bits 8` o `--kv-bits 4` con `--quantized-kv-start 0` se reduce el uso de RAM de la KV cache entre 2 y 4x, suficiente para ensayos y memorandos en Macs de 16 o 24 GB.
- Filtro previo a publicacion: el modelo puede usarse en un paso de revision que humanice textos antes de pasar por un detector; la model card explica que el detector de referencia es un sustituto calibrado, no una API en vivo.
- Comparacion contra el modelo profesor: sirve para validar en local si el destilado de 9B es suficiente frente a EcoHuman-1-FP8 de 122,6B antes de alojar el grande.

## Benchmarks y rendimiento

Suite de evaluacion held-out de 64 documentos de borrador de IA, pasada unica (K=1), puntuada con `ecogpt/dualdet-v3-9b` (sustituto calibrado para GPTZero 5.0b y Pangram 4.1, no puntuaciones de API externas en vivo) y controles mecanicos automaticos:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (MLX 4-bit) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales de razonamiento.

En rendimiento de inferencia, la model card declara 48,8 tok/s en M5 Pro con 5,5 GB de pico para el MLX 4-bit de 9B.

## Requisitos de hardware

- VRAM o memoria unificada: 5,1 GB de pesos (5,06 GB, 4-bit affine); pico de 5,5 GB citado en M5 Pro. La model card lo recomienda para Macs de 16 GB o superior.
- GPU recomendadas: Apple Silicon M1-M5 (via MLX >= 0.33.0 y mlx-lm >= 0.32.2). No se menciona soporte CUDA en la informacion disponible.
- Cabe en consumer GPU: no se confirma en la informacion; el formato es MLX, orientado a memoria unificada de Mac. En la guia de memoria de la model card, el modelo de 9B aparece en la fila de Mac de 16 GB junto a `14b-MLX-4bit` (5,1-8,3 GB).
- Opciones de despliegue: MLX (`mlx_lm generate`, `mlx_lm server`, API Python de `mlx_lm`), LM Studio con backend MLX en macOS. La model card menciona que la salida tambien puede ir a vLLM, llama.cpp, Ollama y LM Studio, pero el artefacto distribuido en este repo es MLX 4-bit.
- Latencia y throughput: 48,8 tok/s en M5 Pro, segun la model card. No se proporciona latencia.
- Parametros de decodificacion certificados: `--temp 0.95 --top-p 0.96 --min-p 0.020 --max-tokens 1600 --kv-bits 8 --quantized-kv-start 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado (Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B MLX 4-bit | No disponible (repo de 5,1 GB, nombre 9B no verificado) | No disponible | 32,8% (Joint + Mech, suite de 64 docs) | other / mrl | HF, formato MLX 4-bit |
| EcoHuman-1-FP8 (profesor) | 122,6B | No disponible | 20,3% (Joint + Mech) | No disponible en la informacion | Referenciado como ecogpt/humanizer-v195b |
| EcoHuman Mini 14B MLX 4-bit | No disponible (nombre 14B) | No disponible | No disponible | No disponible | HF, `ecogpt/humanizer-mini-14b-MLX-4bit` |
| EcoHuman Mini 27B MLX 4-bit | No disponible (nombre 27B) | No disponible | No disponible | No disponible | HF, `ecogpt/humanizer-mini-27b-MLX-4bit` |

No se dispone de modelos comparables de humanizacion de texto en la informacion proporcionada fuera de la propia familia EcoHuman. Los datos de parametros tomados de los nombres de repositorio son indicativos y no verificados.

## Limitaciones y advertencias

- Solo ingles declarado como idioma soportado; la instruccion pide mantener el idioma del borrador, pero no hay evidencia de calidad en castellano.
- Las metricas de evaluacion provienen de un sustituto calibrado (`ecogpt/dualdet-v3-9b`), no de las APIs en vivo de GPTZero 5.0b ni Pangram 4.1; no equivalen a tasas de evasio en produccion.
- La licencia es "other" con licencia denotada "mrl"; es necesario leer el LICENSE del repo antes de cualquier uso comercial, ya que las condiciones exactas no figuran en la informacion.
- Artefacto en formato MLX 4-bit: la ejecucion fuera de Apple Silicon requiere reconvertir o re-derivar pesos; el soporte vLLM, llama.cpp u Ollama para estos pesos no esta verificado.
- Longitud de contexto no disponible: el uso con documentos muy largos depende de la cuantizacion de la KV cache y del token limit que fije el cliente (`--max-tokens 1600` en los ejemplos).
- La cuantizacion a 4 bits y los ajustes de decodificacion recomendados (temperatura 0,95) introducen variabilidad de salida; la fidelity mecanica reportada (67,2%) implica que alrededor de un tercio de las salidas no supera los controles automaticos.
- Modelo de destilacion especializada en reescritura: no se documenta tool calling, capacidades de vision, agentes ni utilidades generales de razonamiento o codigo.
- Riesgo de sesgo y alucinacion general de modelos base Qwen: no se aportan datos especificos, pero la retencion de numeros no es perfecta (0,986), por lo que conviene validar cifras y fechas en documentos criticos.
- La plantilla embebida aplica una instruccion de reescritura automaticamente; si se usa con prompts que no son borradores a reescribir, el modelo puede reescribir en lugar de responder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector sustituto: https://huggingface.co/ecogpt/dualdet-v3-9b
- Version 14B: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Version 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Version 14B 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Version 27B 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Version EcoHuman-1 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Detector 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Detector 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Autor del destilado: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (version francesa): https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- ecogpt.co (about): https://www.ecogpt.co/about
- PR de MLX sobre atencion con ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Ficha en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
