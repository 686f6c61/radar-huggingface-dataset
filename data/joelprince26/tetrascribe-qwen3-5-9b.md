# JoelPrince26/tetrascribe-qwen3.5-9b

## Resumen

TetraScribe 9B (iteración 3) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por JoelPrince26, que convierte una petición de seguridad en tiempo de ejecución expresada en lenguaje natural —o un log JSON breve de eventos sospechosos— en una `TracingPolicy` de Tetragon, el motor de observabilidad y enforcement basado en eBPF para Kubernetes. El modelo resuelve un problema muy concreto: traducir intención operativa de seguridad a YAML válido contra el esquema CRD de Tetragon v1.8.0, con hooks reales y layouts de argumentos exactos.

El adaptador se entrenó con Adaption AutoScientist sobre un conjunto congelado de 16.204 filas (la misma tabla que la variante de 4B) y se publica como la variante más precisa medida por el autor, aunque explícitamente no forma parte del release pre-registrado (que corresponde a la iteración 2 del modelo de 4B). Su relevancia radica en que demuestra que un modelo de ~9B con un LoRA especializado supera ampliamente a un modelo frontier de 397B en few-shot en esta tarea vertical (93,6 % frente a 63,4 % en la métrica headline), lo que lo hace útil para pipelines de seguridad automatizada en clústeres.

La arquitectura subyacente es la del modelo base Qwen3.5-9B (transformer denso), con un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El adaptador se distribuye tanto en formato PEFT/safetensors como en GGUF (f16, 232.801.824 bytes) para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF f16 para el adaptador; el modelo base se usa con cuantizacion Q4_0 (bartowski/Qwen_Qwen3.5-9B-GGUF) en la evaluacion |
| Idiomas soportados | No disponibles en metadatos; evaluado en T6 (hi, ta, bn, es) y T9 (ocho idiomas nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (`gguf/tetrascribe-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64, alpha 128 y dropout 0,10 aplicado sobre las proyecciones de atención y MLP (`down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj`, `v_proj`) del modelo base Qwen/Qwen3.5-9B. El entrenamiento se realizó con Adaption AutoScientist (run `e98835bf-0c47-4c60-a73c-afc2f398803f`) durante 2 épocas y 136 pasos de optimizador, con una pérdida de entrenamiento que descendió de 1,10 a 0,34. AutoScientist devolvió este checkpoint tras 3 iteraciones, con un `best_win_rate` de 0,5833 en su juez pairwise (que no mide validez de YAML).

Los datos de entrenamiento (`train_v3`, en el dataset `JoelPrince26/tetrascribe-data`) combinan las 8.192 filas de la iteración 2 con 3.052 filas de traducción de Adaption en ocho idiomas nuevos, 1.815 reescrituras "messy" de Adapt, 393 rechazos de Adaption Invent y 2.752 filas de reparación propias. Todas las completions provienen del renderizador determinista del proyecto y pasan el verificador; Adapt y translate solo aportaron prompts. El conjunto se decontaminó contra los nueve conjuntos de test congelados. La innovación técnica destacable no está en la arquitectura sino en el pipeline de evaluación y reparación: un verificador contra el esquema CRD de Tetragon v1.8.0 y una ronda de reparación (`tetrascribe-fix`) que devuelve los hallazgos del verificador al modelo una sola vez.

## Capacidades

- Generación de `TracingPolicy` de Tetragon en YAML válido contra el esquema CRD v1.8.0, con hooks reales y layouts de argumentos exactos.
- Traducción de peticiones de seguridad en lenguaje natural a políticas de runtime.
- Conversión de logs JSON breves de eventos sospechosos en políticas de detección.
- Razonamiento multi-paso mediante la ronda de reparación con verificador (`tetrascribe-fix`).
- Capacidades multilingües: evaluado en hindi, tamil, bengalí, español (T6) y ocho idiomas nuevos (T9), con 98,5 % y 96,5 % respectivamente en Policy Correctness@1.
- Modo de pensamiento desactivado en la evaluación (`--reasoning off`, decodificación greedy, `--temp 0 --top-k 1`).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de capacidades de visión ni audio (aunque el modelo base se carga con `AutoModelForImageTextToText` porque el adaptador apunta a `model.language_model.layers`).

## Casos de uso

- Generación automatizada de políticas de detección en Kubernetes: el modelo convierte una petición como "alertar sobre lecturas de /etc/shadow en pods con etiqueta app=web" en una `TracingPolicy` lista para aplicar, con 96,3 % de corrección en distribución (T1).
- Pipeline de seguridad en CI/CD: integrado con `tetrascribe-fix` y una ronda de reparación, el modelo valida políticas contra el CRD antes de aplicarlas, alcanzando 95,5 % en la métrica headline.
- Análisis de logs de eventos sospechosos: a partir de un log JSON breve, el modelo genera la política de detección correspondiente (96,0 % en T5, 96,7 % con reparación).
- Respuesta a incidentes multiidioma: con 98,5 % en T6 y 96,5 % en T9, permite a equipos de seguridad no anglófonos describir políticas en su idioma.
- Auditoría y revisión de políticas existentes: el modelo produce una lectura en lenguaje natural ("plain-English read-back") de la política generada antes de aplicarla, útil para revisión humana.
- Automatización de guardias de seguridad en clústeres: el request guard del proyecto detecta peticiones imposibles de expresar (UDP, nombres DNS, rutas HTTP) y la ronda de reparación las convierte en rechazos específicos.
- Generación de políticas para entornos con requisitos de cumplimiento: el modelo puede producir políticas auditables con veredicto correcto sobre cada evento replicado.

## Benchmarks y rendimiento

Policy Correctness@1 (%), intervalos de Wilson al 95 %, decodificación greedy, thinking off, llama.cpp b13304 en runners CPU de GitHub con `Qwen_Qwen3.5-9B-Q4_0.gguf` más este LoRA:

| Conjunto de test | Este modelo | Con una ronda de reparación | Release 4B (iteración 2) | Qwen3.5-397B, few-shot |
|---|---|---|---|---|
| T1 en distribución | 96,3 [93,6, 97,9] | 98,0 [95,7, 99,1] | 96,0 [93,1, 97,7] | 65,7 [60,1, 70,8] |
| T2 valores y combinaciones held-out | 96,0 [93,1, 97,7] | 96,7 [94,0, 98,2] | 91,7 [88,0, 94,3] | 70,3 [64,9, 75,2] |
| T3 messy (60 de 100 independientes) | 68,0 [58,3, 76,3] | 77,0 [67,8, 84,2] | 68,0 [58,3, 76,3] | 62,0 [52,2, 70,9] |
| T4 seguridad y rechazo | 27,5 [18,9, 38,1] | 85,0 [75,6, 91,2] | 75,0 [64,5, 83,2] | 62,5 [51,5, 72,3] |
| T5 logs de eventos | 96,0 [91,5, 98,2] | 96,7 [92,4, 98,6] | 99,3 [96,3, 99,9] | 0,7 [0,1, 3,7] |
| T6 multilingüe (hi, ta, bn, es) | 98,5 [95,8, 99,5] | 99,0 [96,5, 99,7] | 94,1 [90,0, 96,6] | 50,7 [43,9, 57,5] |
| T7 adversarial ciego | 51,7 [39,3, 63,8] | 76,7 [64,6, 85,6] | 53,3 [40,9, 65,4] | 36,7 [25,6, 49,3] |
| T8 ciego, iteración 3 | 49,0 [39,4, 58,7] | 74,0 [64,6, 81,6] | 55,0 [45,2, 64,4] | 61,0 [51,2, 70,0] |
| T9 ocho idiomas nuevos | 96,5 [94,3, 97,9] | 95,1 [92,5, 96,8] | 94,3 [91,6, 96,2] | 54,1 [49,2, 58,9] |
| **Headline (T1, T2, T3, T6)** | **93,6 [91,8, 95,0]** | **95,5 [93,9, 96,6]** | 91,0 [89,0, 92,7] | 63,4 [60,2, 66,5] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador GGUF ocupa 232.801.824 bytes (≈ 222 MiB) en f16; el modelo base Q4_0 se ejecuta en runners CPU de GitHub, lo que sugiere que cabe en memoria de sistema sin GPU dedicada.
- GPU recomendadas: no disponibles. La evaluación se realizó en CPU (GitHub-hosted runners), no en GPU.
- Cabe en consumer GPU: no confirmado, pero el modelo base cuantizado Q4_0 de 9B y el adaptador de ~222 MiB son compatibles con GPUs consumer de gama alta; no hay datos de VRAM exactos en la información disponible.
- Opciones de despliegue: llama.cpp (llama-server con `--lora gguf/tetrascribe-lora-f16.gguf`), transformers con PEFT (`AutoModelForImageTextToText`), y el CLI `tetrascribe-fix` del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Headline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TetraScribe 9B (este) | ~9B base + LoRA | No disponible | 93,6 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| TetraScribe 4B (iteración 2, release pre-registrado) | ~4B base + LoRA | No disponible | 91,0 % | Apache 2.0 | Hugging Face |
| Qwen3.5-397B few-shot | 397B | No disponible | 63,4 % | No disponible | No disponible |

El modelo de 9B supera al de 4B en T2 (96,0 frente a 91,7), T6 (98,5 frente a 94,1) y T9 (96,5 frente a 94,3), aunque el 4B obtiene mejor resultado en T5 (99,3 frente a 96,0) y T8 (55,0 frente a 49,0). Frente a Qwen3.5-397B en few-shot, la ventaja del LoRA especializado es de más de 30 puntos en la métrica headline.

## Limitaciones y advertencias

- Punto débil crítico: en el primer intento casi nunca rechaza. De las 30 peticiones de T8 que deben rechazarse (nombres DNS, rutas HTTP, UDP, syscalls no soportadas, kube-system, peticiones vagas), rechaza 0 en el primer intento, y su recall de rechazo en T4 es de 0,041. En su lugar escribe la política más cercana que puede expresar.
- Debe usarse con el request guard y una ronda de reparación; la ronda convierte la mayoría de esos casos en rechazos específicos.
- Leer siempre la lectura en lenguaje natural ("plain-English read-back") antes de aplicar cualquier política.
- El modelo no forma parte del release pre-registrado: la regla de `release/v3_preregistration.md` solo decide qué iteración del 4B se publica (actualmente la iteración 2).
- Riesgo de alucinación en peticiones ambiguas o adversariales: T7 y T8 ciegos obtienen 51,7 % y 49,0 % sin reparación.
- El juez pairwise de AutoScientist (`best_win_rate` 0,5833) no mide validez de YAML; no debe usarse como métrica de calidad de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-9B.
- El recuento de parámetros del repo no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El adaptador apunta a `model.language_model.layers`, por lo que requiere cargar el base con `AutoModelForImageTextToText` en transformers/PEFT.
- Enviar la petición como único mensaje de usuario, con thinking off y decodificación greedy (`--temp 0 --top-k 1`).

## Enlaces

- Hugging Face: https://huggingface.co/JoelPrince26/tetrascribe-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo 4B (release pre-registrado): https://huggingface.co/JoelPrince26/tetrascribe-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/JoelPrince26/tetrascribe-data
- Repositorio GitHub: https://github.com/joelprince2601/tetrascribe
- Pre-registro de release: https://github.com/joelprince2601/tetrascribe/blob/main/release/v3_preregistration.md
- Documentación de reparación: https://github.com/joelprince2601/tetrascribe/blob/main/docs/repair.md
- Tablas completas de evaluación: https://github.com/joelprince2601/tetrascribe/blob/main/release/eval_qwen3.5-4b.md
- Explorador de salidas: https://joelprince2601.github.io/tetrascribe/explorer.html
- GGUF del modelo base (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF
