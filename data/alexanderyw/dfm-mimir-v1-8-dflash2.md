# alexanderyw/DFM-Mimir-v1.8-DFlash2

## Resumen

DFM-Mimir-v1.8-DFlash2 es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, desarrollado por el usuario alexanderyw sobre el modelo danés DFM-Mimir-v1.8 de Danish Foundation Models. No es un modelo generativo autónomo: su función es acelerar la inferencia del modelo objetivo Mimir v1.8 proponiendo bloques de tokens que el modelo grande verifica después, garantizando que la salida greedy sea idéntica token a token a la decodificación serie.

Técnicamente implementa la arquitectura DFlash2DraftModel (tipo dflash2_hrm_text), una difusión de bloques no causal con ventana deslizante de 4 capas, 1536 dimensiones ocultas y 184,6 millones de parámetros totales (117,2 M de backbone más 67,3 M de selector de candidatos), en BF16. Reutiliza los tensores congelados embed_tokens y lm_head del modelo objetivo y se integra en el runtime TensorFold para pilas hrm_text.

Su relevancia es práctica: en una NVIDIA DGX Spark (GB10) la versión v2 alcanza entre un 59 % y un 81 % más de velocidad en un solo flujo sobre prompts daneses, ingleses y de código, y hasta 4,9× en código Python estructurado, manteniendo verificación exacta. Está publicado bajo licencia Apache 2.0 y solo tiene sentido dentro del ecosistema TensorFold con Mimir v1.8 como objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (`dflash2_hrm_text`), difusión de bloques no causal con ventana deslizante |
| Parametros totales | 184.550.912 (117,2 M backbone + 67,3 M selector de candidatos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens en el borrador; contexto de despliegue de 8192 en las pruebas |
| Tipos de cuantizacion | el borrador se distribuye en BF16; el runtime usa pilas NVFP4 y lm_head/KV en FP8 para el modelo objetivo |
| Idiomas soportados | danés (da) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (67 tensores, 352,0 MiB en BF16) |

## Arquitectura y entrenamiento

El borrador es un transformer de 4 capas con hidden_size 1536 e intermediate_size 4096 (SwiGLU), atención con 12 cabeceras Q y 4 KV (GQA 3:1), head_dim 128, ventana deslizante de 2048, atención no causal, QK-RMSNorm y RoPE con theta 10000. Alrededor de atención y MLP incorpora una convolución local agrupada de dos taps (GroupedDynamicCausalConv, kernel 2, grupo 16). Genera bloques de 8 posiciones: 1 token ancla verificado más 7 posiciones en paralelo. En la versión v2 toma taps de las capas [15, 47, 63, 111, 127] del objetivo Mimir v1.8 (que tiene 128 capas recurrentes), incluyendo el tap posterior a final_norm, y usa un selector de candidatos bilineal por pares de rango 128 sobre los 16 candidatos unarios principales del lm_head.

El entrenamiento de v2 se hizo sobre 29.549 completaciones únicas (16,69 M de tokens: 7,72 M de prompt y 8,96 M de respuestas greedy on-policy de Mimir v1.8), procedentes de danish-dyna-instruct (15.022 prompts), ultrachat_200k (10.234) y python_code_instructions_18k_alpaca (4.293), con formato PrefixLM y thinking desactivado. Tras filtrar por max_seq_len 1024 quedaron 28.828 ejemplos de entrenamiento y 497 de validación. Se entrenó 8 épocas (14.416 pasos de optimizador) con batch efectivo de 16 secuencias × 32 anclas × 7 posiciones de borrador (3.584 tokens de borrador por paso), AdamW con lr 4e-4 con decaimiento coseno a 2e-5, warmup del 5 %, weight decay 0,01 y autocast BF16 en A100-40GB. El objetivo combina entropía cruzada dura y KL directa sobre logits suaves de vocabulario completo (kl_weight 0,5, decaimiento posicional gamma 0,80), con un 94,6 % de acuerdo de argmax con el profesor, más una entropía cruzada normalizada aparte para el selector por pares.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa verificada por el modelo objetivo; no produce respuestas autónomas.
- Aceleración de generación en danés, inglés y código Python, con salida greedy idéntica token a token a la decodificación serie.
- Verificación exacta en modo greedy (T = 0) y compatibilidad con decodificación multi-flujo concurrente.
- Soporte de tool calling a través del modelo objetivo (la prueba de tool call del repositorio pasa bit-exact).
- Manejo de contexto largo en el objetivo (prueba de aguja en 4,7k tokens superada) gracias a la ventana deslizante del borrador.
- Selector de candidatos por pares que mejora la longitud de aceptación frente a la variante unaria del propio borrador.
- No soporta visión, audio ni modo de razonamiento extendido por sí mismo; hereda las capacidades del objetivo Mimir v1.8.

## Casos de uso

- Aceleración de inferencia de Mimir v1.8 en producción: desplegar el borrador junto al objetivo en TensorFold para elevar el throughput de un solo flujo de ~71 a 113–128 tok/s en danés, inglés y código, sin cambiar la salida.
- Servicio multi-usuario con concurrencia: con 4 flujos concurrentes mantiene más de 300 tok/s agregados (302,1 tok/s en danés, 317,1 en inglés, 304,9 en código), adecuado para APIs de chat con varias sesiones simultáneas.
- Generación de código asistida: en prompts de funciones Python alcanza 346,7 tok/s de decodificación (4,9× frente a la línea base) con una longitud media de aceptación de 6,86 tokens por ronda, útil en asistentes de IDE y pipelines de CI/CD que autocompletan código.
- Atención al cliente en danés: el borrador está entrenado con prompts de danish-dyna-instruct y acelera conversaciones multi-turno manteniendo la coherencia del modelo objetivo, con verificación exacta de cada bloque.
- Evaluación y benchmarking de decodificación especulativa: sirve como referencia reproducible para medir longitud de aceptación y latencia de borrador (3,57 ms por bloque) frente a ventanas de verificación del objetivo (14,39–14,66 ms).
- Despliegue en hardware de borde o estación de trabajo: con 352 MiB en BF16 y un objetivo cuantizado en NVFP4/FP8, el conjunto cabe en una DGX Spark (GB10), lo que permite servir Mimir v1.8 en un equipo compacto con latencia reducida.
- Investigación sobre destilación KL y taps de capas: la configuración v2 (taps profundos y KL sobre vocabulario completo) documenta una mejora medible frente a v1 (+21 % a +24 % en un flujo), útil para estudiar el diseño de borradores.

## Benchmarks y rendimiento

Mediciones en NVIDIA DGX Spark (GB10, sm_121) con TensorFold v1.3.7, contexto 8192, T = 0, respuestas de 256 tokens, mediana de 3 ejecuciones:

| Carga de trabajo | Flujos | Sin borrador | v1 | v2 | tok/ronda (v2) | Aceleración vs. base |
|---|---:|---:|---:|---:|---:|---:|
| Danés (bench.py) | 1 | ~71 tok/s | 93,7 tok/s | 113,2 tok/s | 2,15× | +59 % |
| Prosa inglesa (bench.py) | 1 | ~71 tok/s | 97,7 tok/s | 118,3 tok/s | 2,21× | +67 % |
| Código (bench.py, 256 tok) | 1 | ~71 tok/s | 103,0 tok/s | 128,2 tok/s | 2,42× | +81 % |
| Función Python (96 tok) | 1 | ~71 tok/s | 311,3 tok/s | 346,7 tok/s | 6,40× | 4,9× |
| Danés (bench.py) | 4 | ~255–265 tok/s | 282,9 tok/s | 302,1 tok/s | 1,59× | +14–18 % |
| Prosa inglesa (bench.py) | 4 | ~255–268 tok/s | 293,9 tok/s | 317,1 tok/s | 1,65× | +18–24 % |
| Código (bench.py) | 4 | ~255–265 tok/s | 279,6 tok/s | 304,9 tok/s | 1,61× | +15–20 % |

Longitud de aceptación exacta en greedy (τ, tokens por ronda de verificación frente a HrmTextForCausalLM en BF16, max_new_tokens 96):

| Prompt | v1 selector τ | v2 unario τ | v2 DFlash2 selector τ | Coincidencia exacta |
|---|---:|---:|---:|:---:|
| dansk | 1,46× | 1,83× | 1,94× | PASS |
| english | 1,60× | 1,86× | 1,84× | PASS |
| code | 6,40× | 6,40× | 6,86× | PASS |
| Media | 3,15× | 3,36× | 3,55× | PASS |

Latencia de bloque del borrador: 3,57 ms; ventana de verificación del objetivo: 14,39 ms (1 fila) a 14,66 ms (8 filas).

## Requisitos de hardware

- VRAM del borrador: 352,0 MiB en BF16 (67 tensores); en la práctica hay que sumar la del modelo objetivo Mimir v1.8 y la caché KV.
- GPU de referencia probada: NVIDIA DGX Spark (GB10, sm_121) con pilas NVFP4, lm_head en FP8 y caché KV paginada en FP8.
- GPU de entrenamiento documentada: A100-40GB en BF16.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.); el runtime TensorFold y el soporte sm_121 son requisitos específicos, por lo que la disponibilidad en otras arquitecturas no está confirmada.
- Opciones de despliegue: exclusivamente TensorFold (runtime hrm_text con DFlash2); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: 113–128 tok/s en un flujo y más de 300 tok/s agregados en 4 flujos; latencia de borrador de 3,57 ms por bloque.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFM-Mimir-v1.8-DFlash2 (v2) | 184,6 M | ventana 2048 en borrador | Borrador de decodificación especulativa para Mimir v1.8 | Apache 2.0 | Hugging Face, runtime TensorFold |
| DFM-Mimir-v1.8-DFlash2 (v1) | 184,6 M | ventana 2048 en borrador | Igual, con taps superficiales | Apache 2.0 | Hugging Face (revision="v1") |
| DFM-Mimir-v1.8 (objetivo) | no disponible | no disponible | Modelo generativo danés de 128 capas recurrentes | no disponible | Hugging Face (danish-foundation-models) |

No se dispone de datos de otros borradores comparables (EAGLE, Medusa u otros) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona como borrador de DFM-Mimir-v1.8 en la revisión 30485dbad6f3ce50d09eaa963b8a8fce53a4290c; no es utilizable como modelo generativo independiente.
- Depende del runtime TensorFold (hrm_text) y de hardware con soporte CUDA sm_121 documentado; no hay evidencia de funcionamiento en otras GPU.
- Cobertura lingüística limitada a danés e inglés; el rendimiento en otros idiomas no está evaluado.
- El entrenamiento usó respuestas greedy on-policy del objetivo, por lo que la aceleración puede degradarse fuera de la distribución de prompts de danish-dyna-instruct, ultrachat_200k y código Python.
- La garantía de salida idéntica solo aplica a decodificación greedy (T = 0); con muestreo no se documenta equivalencia exacta.
- Riesgo de alucinación heredado del modelo objetivo, no del borrador; el borrador no genera contenido propio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Mimir v1.8 antes de desplegar en producción.
- Las cifras de rendimiento proceden de un único entorno (DGX Spark, TensorFold v1.3.7) y no deben extrapolarse sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexanderyw/DFM-Mimir-v1.8-DFlash2
- Modelo objetivo: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8
- Dataset danés: https://huggingface.co/datasets/danish-foundation-models/danish-dyna-instruct
- Dataset inglés: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de código: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Runtime TensorFold: no disponible (no se proporciona URL en la información disponible)
- Paper o blog técnico: no disponible
