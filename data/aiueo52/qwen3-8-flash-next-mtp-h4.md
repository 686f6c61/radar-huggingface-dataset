# aiueo52/Qwen3.8-Flash-Next-MTP-H4

## Resumen

Qwen3.8-Flash-Next-MTP-H4 es una cabeza de predicción multi-token (MTP, multi-token prediction) para el modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario aiueo52. No se trata de un modelo autónomo: es un componente que se acopla al modelo base y actúa exclusivamente como modelo borrador (draft model) dentro de un esquema de decodificación especulativa. El modelo base sigue verificando cada token generado, de modo que la cabeza altera la velocidad de inferencia, no el contenido de las respuestas.

El artefacto consiste en un único fichero `h4-mtp.safetensors` en BF16 con 31 tensores nombrados `mtp.*` y 2.607.150.848 parámetros. La cabeza reutiliza el embedding de tokens y el `lm_head` del modelo base, por lo que requiere descargar y cargar Qwen3.8-Flash-Next para funcionar. Es compatible tanto con el checkpoint oficial en BF16 como con la conversión NVFP4 de RadixArk, que mantiene la cabeza MTP en BF16.

La relevancia de esta publicación es práctica: ofrece una alternativa entrenada sobre datos públicos que reemplaza la cabeza MTP original del modelo, con el objetivo de mejorar la tasa de aceptación en decodificación especulativa y, por tanto, el throughput de inferencia. El entrenamiento se hizo por autodestilación sobre aproximadamente 8.000 documentos y unos 17 millones de tokens, y todas las mediciones se realizaron sobre una GPU RTX PRO 6000 con el modelo base en NVFP4 y una compilación modificada de SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de predicción multi-token (MTP) acoplada a un transformer; no es un modelo independiente |
| Parametros totales | 2.607.150.848 (solo la cabeza MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | BF16 (único formato publicado para la cabeza); el modelo base admite NVFP4 |
| Idiomas soportados | en, ja |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (`h4-mtp.safetensors`, 31 tensores `mtp.*`) |

## Arquitectura y entrenamiento

La cabeza MTP es un módulo de predicción multi-token que se entrena para anticipar varios tokens futuros a la vez, lo que permite usarla como borrador en decodificación especulativa. El modelo base verifica después cada token propuesto, garantizando que la salida final sea la del modelo original. El fichero publicado contiene únicamente los 31 tensores `mtp.*` en BF16; el embedding de tokens y el `lm_head` provienen del modelo base y no están incluidos.

El entrenamiento siguió un esquema de autodestilación: los prompts se extrajeron de nueve conjuntos de datos públicos (UltraChat 200k, oasst2-33k-ja, OpenThoughts-114k, hermes-function-calling-v1, SWE-agent-trajectories, commitpackft, ToolACE, glaive-function-calling-v2 y llm-jp-instructions) más fragmentos de código de CPython, Go, React, Vue, Tokio y curl. Las respuestas fueron regeneradas por el propio modelo base (conversión NVFP4, pesos originales) hasta 3.072 tokens, con temperatura 0,6, top-p 0,95 y top-k 20 en los dos primeros conjuntos y decodificación greedy en los posteriores. Para cada posición se almacenaron los estados ocultos del modelo base y su distribución top-8 del siguiente token, y la cabeza se entrenó sobre esas etiquetas suaves. El punto de partida fue la cabeza MTP original del modelo; se ejecutaron 1.000 actualizaciones en dos tandas (400 y luego 600 sobre un conjunto mayor) y solo se entrenaron los tensores `mtp.*`, permaneciendo el resto del modelo byte a byte idéntico al base. La selección del checkpoint se hizo con un conjunto público de calibración de 100 prompts y la evaluación con prompts retenidos que nunca entraron en entrenamiento.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: actúa como modelo borrador que propone varios tokens por paso de verificación.
- Predicción multi-token: genera propuestas de hasta 15 tokens por paso según el presupuesto de borrador evaluado.
- Compatibilidad con el checkpoint oficial BF16 de Qwen3.8-Flash-Next y con la conversión NVFP4 de RadixArk (mismos 31 nombres, dtypes y formas).
- Soporte de prompts de chat, razonamiento, tool calling y edición de código en el entrenamiento, lo que orienta su comportamiento como borrador en esos dominios.
- Idiomas de entrenamiento: inglés y japonés (el japonés es la fracción más pequeña del segundo lote).
- No es un modelo generativo autónomo: no produce respuestas por sí mismo ni puede desplegarse sin el modelo base.

## Casos de uso

- Aceleración de un endpoint de chat con Qwen3.8-Flash-Next: sustituir la cabeza MTP original por esta versión para aumentar los tokens aceptados por paso de verificación y reducir la latencia percibida en conversaciones multi-turno.
- Servicio de razonamiento con modo thinking: al entrenarse con prompts de OpenThoughts-114k y el ajuste de thinking por defecto del modelo base, la cabeza propone tokens coherentes en cadenas de razonamiento largas.
- Asistentes con tool calling: los prompts de Hermes, ToolACE y Glaive orientan el borrador hacia la generación de llamadas a funciones, útil en agentes que emiten JSON de herramientas con frecuencia.
- Edición de código en pipelines de CI/CD: los prompts de commitpackft y de repositorios como CPython, Go o React permiten acelerar tareas de parcheo y revisión automática de código.
- Agentes de resolución de incidencias: el entrenamiento con SWE-agent-trajectories (texto de issues y cinco herramientas de fichero genéricas) hace que el borrador sea adecuado para bucles de agente multi-paso sobre repositorios.
- Despliegue en infraestructura con NVFP4: al mantener compatibilidad con la conversión NVFP4 y conservar la cabeza en BF16, encaja en servidores con SGLang modificado sobre GPU Blackwell.
- Evaluación comparativa de cabezas MTP: sirve como referencia reproducible para medir tasas de aceptación frente a la cabeza original en un mismo hardware.

## Benchmarks y rendimiento

Los resultados publicados cubren la aceptación offline (tokens aceptados por paso de verificación con presupuesto de borrador de 3, 7 o 15) sobre documentos públicos retenidos. La información disponible solo incluye la primera fila de la tabla; el resto de comparaciones no está disponible.

| Cabeza | @3 | @7 | @15 | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| Tras 400 actualizaciones | 2,715 | 3,348 | no disponible | no disponible |
| Cabeza original / tras 600 actualizaciones | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza del artefacto: no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para la cabeza: aproximadamente 5,2 GB en BF16 (tamaño del repositorio), adicionales a la del modelo base.
- El modelo base Qwen3.8-Flash-Next debe cargarse completo; la VRAM total depende de su tamaño y de la cuantización elegida (BF16 oficial o NVFP4).
- GPU de referencia en las mediciones: RTX PRO 6000 (Blackwell), con el base en NVFP4 y una compilación modificada de SGLang.
- No se dispone de datos de despliegue en GPU de consumo para esta cabeza; la viabilidad depende del modelo base, no de la cabeza.
- Opciones de despliegue: SGLang (compilación modificada, la usada en las evaluaciones). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles más allá de las tasas de aceptación por paso de verificación indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTP-H4 | Cabeza MTP (borrador) | 2,61 mil M | no disponible | qwen-community-license-1.0 | Hugging Face, 28 descargas |
| Cabeza MTP original de Qwen3.8-Flash-Next | Cabeza MTP (borrador) | no disponible | no disponible | qwen-community-license-1.0 | Incluida en el checkpoint oficial |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | Conversión cuantizada del base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas más allá de la fila parcial de aceptación offline. Otras cabezas MTP de terceros para la misma familia: no disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen3.8-Flash-Next no puede ejecutarse; el fichero carece de embedding y `lm_head`.
- Solo modifica la velocidad, no la calidad de las respuestas: el modelo base verifica cada token.
- Compatibilidad limitada a los 31 nombres, dtypes y formas del checkpoint oficial BF16 y de la conversión NVFP4 de RadixArk; otras conversiones pueden no encajar.
- Idiomas de entrenamiento restringidos a inglés y japonés, con el japonés como fracción menor; el comportamiento como borrador en otros idiomas no está evaluado.
- Entrenamiento con solo unas 1.000 actualizaciones y unos 17 millones de tokens, un volumen reducido que puede limitar la generalización a dominios alejados de los prompts usados.
- Varios conjuntos de prompts fueron escritos parcialmente por otros modelos de lenguaje; aunque solo se usaron los prompts, introduce un sesgo de estilo en el borrador.
- Licencia qwen-community-license-1.0: conviene revisar sus términos antes de uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva.
- Riesgo de alucinación: no aplica a la salida final (la controla el modelo base), pero una baja tasa de aceptación degrada la aceleración esperada.
- Datos de benchmarks, contexto y latencia no disponibles; no deben inferirse a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiueo52/Qwen3.8-Flash-Next-MTP-H4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Conversión NVFP4: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset SWE-agent-trajectories: https://huggingface.co/datasets/nebius/SWE-agent-trajectories
- Dataset commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset llm-jp-instructions: https://huggingface.co/datasets/llm-jp/llm-jp-instructions
