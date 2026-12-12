# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6 es una variante experimental del modelo Qwen3.8-27B-Omnimerge-v6 (27.781 millones de parámetros) publicada por el desarrollador independiente ManniX-ITA. La modificación consiste en un adaptador de bucle de profundidad recurrente (recurrent-depth loop adapter) de 62,8 millones de parámetros que hace que las capas 24 a 39 se ejecuten T veces (por defecto T=3, lo que equivale a 96 capas efectivas), mientras los pesos base permanecen congelados e inalterados. Con T=1 el modelo es exactamente Omnimerge-v6.

La arquitectura del adaptador sigue el diseño loopedqwen (gated-workspace, con mezcladores de rango 128, LoRA r16 para enrutamiento y salida, y una coda LoRA sobre 12 capas), complementado con LoopCD-Hidden. La versión del 11 de diciembre de 2026 reintrena el adaptador desde cero sobre el propio tráfico on-policy de Omnimerge-v6, corrigiendo el problema de la primera release, cuyo adaptador (entrenado sobre Qwen3.8-27B estándar) degradaba la verosimilitud de las respuestas del modelo.

El interés de esta ficha reside en que documenta un caso de estudio de aumento de profundidad efectiva mediante bucles recurrentes sobre un modelo denso de 27B, con métricas de validación held-out (NLL en nats/token) y soporte para GGUF, MTP y despliegue en consumer GPU. La licencia del modelo base es Apache 2.0; el adaptador de bucle se distribuye bajo licencia MIT del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 con adaptador de bucle de profundidad recurrente (looped-transformer, gated-workspace) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso); adaptador de bucle: 62,8M |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 16k en validacion) |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible; otros niveles en el repo GGUF); bf16 en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (modelo base); MIT (adaptador de bucle) |
| Formato de pesos | safetensors (bf16), GGUF, adaptador en safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,78B parámetros derivado de Qwen3.8-27B-Omnimerge-v6, que a su vez es un merge del linaje Qwen3.5. Sobre ese modelo congelado se aplica un adaptador de bucle que repite el bloque de capas 24 a 39 un número configurable de veces (T de 1 a 8, por defecto 3). El adaptador tiene 62,8M parámetros e implementa un espacio de trabajo con compuertas (gated_workspace), mezcladores y entrada de rango 128, LoRA r16 para enrutamiento y salida, y una coda LoRA sobre 12 capas. Incluye LoopCD-Hidden con omega 0,15 por defecto para T≥3 y referencia `prev` o `first`.

El entrenamiento del adaptador reintrenado se hizo con inicialización a cero en dos fases (primero las compuertas del bucle con el LoRA congelado, después el LoRA activo), 360 pasos a contexto de 16k sobre un corpus on-policy generado por el propio Omnimerge-v6, en una RTX PRO 6000 durante aproximadamente 4,3 horas. La validación se realizó sobre 154 ventanas de evaluación a 16k, con 607.880 tokens puntuados del propio output del modelo (nunca vistos en entrenamiento). El adaptador anterior (v3.1 `ckpt_200`) se entrenó sobre Qwen3.8-27B estándar y se distribuye como referencia zero-shot. El motor de inferencia con soporte de bucle es opencoti-llamafile (c14 r23 o superior), y el entrenador es el port a PyTorch de omk-model-optimizer.

## Capacidades

- Generacion de texto y razonamiento con profundidad efectiva ampliada: el bucle sobre las capas 24-39 añade capacidad de computo recurrente sin aumentar los pesos base.
- Generacion de codigo en sesiones agénticas largas, validado manualmente por el autor en sesiones de coding agéntico.
- Soporte de tool calling y function calling heredado del modelo base Qwen3.8-27B-Omnimerge-v6.
- Razonamiento multi-paso y flujos agénticos de contexto largo, con mejora de NLL sostenida hasta 8k+ tokens.
- Decodificacion especulativa mediante la cabeza NextN (MTP) del modelo base, con aceptacion de borrador de aproximadamente el 60 % a T=3.
- Capacidades multimodales (vision) disponibles en las etiquetas xOllama `vision-Q4_K_M`, que incluyen proyector de imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, sin detallar).
- Modo de bucle configurable en tiempo de inferencia (`--loop-passes` de 1 a 8), permitiendo degradar a Omnimerge-v6 puro con T=1 de forma bit-identica.

## Casos de uso

- Sesiones de programacion agentica prolongadas: el adaptador reintrenado mejora la NLL en todas las profundidades de contexto (ganancia de +0,0131 en 0-4k y +0,0071 en 8k+ a T=2), lo que se traduce en respuestas mas coherentes en conversaciones de decenas de turnos con tool calling.
- Asistentes de codigo con contexto largo: el modelo mantiene la calidad hasta mas de 8k tokens, adecuado para refactorizaciones sobre repositorios medianos con ventanas de contexto extendidas.
- Despliegue en consumer GPU: la cuantizacion Q4_K_M del repo GGUF permite ejecutar el modelo en GPUs de consumo con el motor opencoti-llamafile y `-ngl 99`, manteniendo el bucle activo.
- Prototipado de investigacion sobre profundidad recurrente: el adaptador es un fichero separado de 251 MB que se puede activar o desactivar, lo que facilita experimentos A/B sobre el mismo modelo base sin recargar pesos.
- Pipelines de generacion con decodificacion especulativa: la cabeza MTP integrada permite auto-borrador con aproximadamente 60 % de aceptacion a T=3, reduciendo latencia en entornos con vLLM o el motor llamafile.
- Evaluacion comparativa de tecnicas de bucle: el repositorio de assets incluye scripts, checkpoints, logs y evaluaciones, util para reproducir el entrenamiento del adaptador en una sola GPU profesional (RTX PRO 6000, ~4,3 h).
- Integracion en entornos Ollama modificados: las etiquetas xollama (0.40.21-xollama.3 o superior) permiten lanzar el modelo con el adaptador ya empaquetado, tanto en variante texto como vision.

## Benchmarks y rendimiento

Validacion held-out a 16k de contexto, 154 ventanas, 607.880 tokens on-policy. NLL en nats/token; ganancia = T=1 menos T=k (positivo es mejor).

| Adaptador | T=1 (v6 plano) | T=2 (ganancia) | T=3 (ganancia) | 0-4k T=2 | 4-8k T=2 | 8k+ T=2 |
|---|---|---|---|---|---|---|
| Upstream v3.1 `ckpt_200` zero-shot (primera release) | 0,45352 | 0,46340 (-0,00988) | 0,46292 (-0,00940) | -0,00797 | -0,00968 | -0,01039 |
| Reentrenado sobre Omnimerge-v6 (esta release) | 0,45352 | 0,44485 (+0,00867) | 0,44462 (+0,00890) | +0,01310 | +0,01050 | +0,00711 |

El adaptador zero-shot degradaba el modelo en su propio output, especialmente mas alla de 4k tokens; el reintrenado mejora en todas las profundidades, con mayor ganancia al inicio del contexto y menor en 8k+. T=3 es marginalmente mejor que T=2. La tabla de benchmarks del modelo base con el adaptador zero-shot no se ha vuelto a ejecutar con el adaptador reintrenado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 56,1 GB en bf16. En Q4_K_M se reduce aproximadamente a 16-18 GB, mas el KV cache (que a T=3 es aproximadamente 1,5x el del modelo base).
- GPU recomendadas: RTX PRO 6000 (usada para el entrenamiento del adaptador); para inferencia en bf16 se requiere A100 80GB, H100 o similar.
- Consumer GPU: si, con cuantizacion Q4_K_M y suficiente VRAM (orientativamente 24 GB en adelante, segun contexto y T); el motor soporta `-ngl 99` para descarga completa en GPU.
- Opciones de despliegue: opencoti-llamafile (c14 r23 o superior; r29 o superior para cache KVarN cuantizada con bucle), xOllama 0.40.21-xollama.3 o superior, y plugins vLLM/mlx-serve en formato upstream (no probados con estos pesos). Ollama estandar no puede ejecutar el adaptador.
- Latencia y throughput: no disponibles; se documenta aceptacion de borrador MTP de aproximadamente 60 % a T=3 y KV cache de aproximadamente 1,5x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bucle / profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 | 27,78B (+62,8M adaptador) | No disponible (evaluado a 16k) | Si, T configurable 1-8 | Apache 2.0 (base) / MIT (adaptador) | Hugging Face, GGUF, xOllama |
| Qwen3.8-27B-Omnimerge-v6 | 27,78B | No disponible | No | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (stock) | 27,78B (aproximado) | No disponible | No | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada. La comparacion principal es frente a su modelo base: con T=1 el resultado es bit-identico a Omnimerge-v6, y con T=2/T=3 la NLL mejora en 0,0087-0,0089 nats/token de media.

## Limitaciones y advertencias

- Modelo experimental de un autor independiente, con 53 descargas y 0 likes en el momento de la consulta; no cuenta con validacion de la comunidad.
- Los plugins vLLM y mlx-serve en formato upstream no se han probado con estos pesos; el soporte real esta limitado al motor opencoti-llamafile y a xOllama.
- El adaptador de bucle aumenta el KV cache en aproximadamente 1,5x a T=3, lo que encarece el despliegue en contextos largos.
- La tabla de benchmarks del modelo base se midio con el adaptador zero-shot y no se ha reejecutado con el reintrenado; los datos disponibles son solo de NLL, no de tareas estandar (MMLU, HumanEval, GSM8K).
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; se heredan del modelo base Qwen3.8-27B-Omnimerge-v6, no documentados aqui.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el adaptador se acoge a MIT del proyecto upstream; conviene revisar ambas antes de produccion.
- El adaptador zero-shot anterior degrada el modelo en sesiones agenticas largas mas alla de 4k tokens; no debe usarse en produccion.
- La configuracion del bucle (T, omega, referencia LoopCD) afecta al comportamiento y requiere ajuste; T=1 es la unica configuracion bit-identica al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base Omnimerge-v6: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Repositorio GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Dataset de assets (scripts, checkpoints, logs, evaluaciones): https://huggingface.co/datasets/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-assets
- Motor opencoti-llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Etiquetas xOllama: https://ollama.com/mannix/omnimergeloop-v6
- Arquitectura loopedqwen (upstream): https://github.com/jasontitus/loopedqwen
- Entrenador omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
