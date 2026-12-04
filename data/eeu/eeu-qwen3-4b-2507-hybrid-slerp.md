# EEU/EEU-Qwen3-4B-2507-Hybrid-SLERP

## Resumen

EEU-Qwen3-4B-2507-Hybrid-SLERP es un modelo de lenguaje de 4.022 millones de parametros (4,02B) publicado por el usuario EEU en Hugging Face. Se trata de un merge de pesos que combina dos modelos de la familia Qwen3-2507: `Qwen/Qwen3-4B-Instruct-2507` y `Qwen/Qwen3-4B-Thinking-2507`. El objetivo declarado es inyectar las capacidades de razonamiento matematico, logico y de codigo del modelo Thinking en las capas intermedias y profundas del modelo Instruct, preservando la plantilla de chat directa (sin cadena de pensamiento obligatoria) y el contexto nativo de 256K tokens.

La fusion se realizo mediante la herramienta ZLangRH (`zlrh`), que implementa un SLERP particionado por componentes con un gradiente de profundidad de capas: los embeddings y la normalizacion final se mantienen cerca del modelo Instruct (t=0,25), mientras que las capas MLP intermedias se desplazan hacia el modelo Thinking (pico en t=0,65). El resultado es un modelo que responde en modo directo, sin la sobrecarga de tokens de las etiquetas think, pero con circuitos de razonamiento reforzados.

Es relevante para desarrolladores que necesitan un modelo pequeno (4B), desplegable en hardware de consumo, con contexto largo, soporte de tool calling y un equilibrio entre velocidad de respuesta y calidad de razonamiento, sin el coste computacional de una cadena de pensamiento explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fusion por SLERP particionado de dos checkpoints Qwen3-4B-2507 |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens nativos (heredado de Qwen3-4B-2507) |
| Tipos de cuantizacion | GGUF disponible (incluye Q4_K_M, 2,32 GiB); safetensors en bfloat16; otras cuantizaciones no especificadas |
| Idiomas soportados | Ingles y chino (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge de pesos de dos checkpoints de Qwen3-4B-2507 (36 capas, arquitectura transformer decoder-only estandar de Qwen3). La receta de fusion, reproducible mediante `merge.toml`, aplica SLERP con un gradiente de profundidad por componente: `embed_tokens` y `model.norm` a t=0,25; `self_attn` con curva [0,20, 0,35, 0,50, 0,45, 0,25] a lo largo de las 36 capas; `mlp` con curva [0,30, 0,50, 0,65, 0,55, 0,35]; y `layernorm` a t=0,35. La fusion se realizo en streaming en bfloat16 con acumulacion esferica en f64 sobre los 398 tensores, verificando 0 NaN, 0 Inf, 0 filas nulas y 0 anomalias de norma.

La innovacion principal es la particion por componentes con gradiente de capas: en lugar de un SLERP uniforme, se concentra la contribucion del modelo Thinking en las capas MLP intermedias y profundas (donde residen los circuitos de razonamiento matematico y deductivo), mientras se ancla la entrada y la salida al modelo Instruct para preservar la calibracion de tokens, el formato JSON estricto, la precision de las etiquetas tool call y el stopping limpio con el token de fin. No se realizo RLHF ni DPO adicional; las capacidades provienen de los checkpoints base de Qwen.

## Capacidades

- Generacion de texto en modo directo (non-thinking), sin cadena de pensamiento obligatoria ni etiquetas think.
- Razonamiento matematico de competicion y probabilidad bayesiana (se cita un caso resuelto con resultado 1/6).
- Logica deductiva y anti-memorizacion (puzles de logica con etiquetas, casos estilo Gaokao).
- Generacion de codigo Python con cobertura de tests unitarios (se cita un caso `LRUCache`).
- Tool calling nativo mediante etiquetas tool call, con contencion (no invoca herramientas cuando no procede).
- Formato IFEval con 4 restricciones y esquema JSON estricto.
- Recuperacion multi-hop en contexto largo (needle-in-a-haystack de 8K, 100% de acierto en la suite).
- Traduccion chino-ingles y terminologia de sistemas.
- Conversacion multi-turno con estabilidad bajo muestreo estocastico (temp=0,65).
- Capacidades multilingues limitadas a ingles y chino segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estricta, por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests unitarios o invocar herramientas de build con validacion de esquema.
- Extraccion de datos estructurados: con formato JSON estricto verificado en la suite IFEval, es adecuado para convertir texto libre en registros normalizados (facturas, tickets, formularios) sin necesidad de post-procesado.
- Razonamiento sobre documentos largos: la ventana de 256K y el 100% de acierto en needle-in-a-haystack de 8K lo hacen util para resumir contratos, informes tecnicos o expedientes con multiples saltos de referencia.
- Asistente de analisis matematico y financiero: los circuitos de razonamiento inyectados desde Thinking-2507 permiten resolver derivaciones paso a paso y calculos de probabilidad sin el coste de tokens de una cadena de pensamiento explicita.
- Despliegue en edge o hardware de consumo: con cuantizacion GGUF Q4_K_M (2,32 GiB) y ~33 tok/s de generacion en Apple M4, es viable en portatiles y mini-PC para asistentes locales offline.
- Traduccion tecnica ingles-chino: util para documentacion de sistemas y localizacion de interfaces en equipos bilingues.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en MLX bfloat16 con temperatura 0,0 sobre Apple M4 de 16 GB.

Suite multidimensional de 16 tareas:

| Modelo | Tasa de exito verificada | Tokens de salida (15 tareas) | Tiempo total (M4 bf16) |
|---|---:|---:|---:|
| EEU-Qwen3-4B-2507-Hybrid-SLERP | 14/16 (87,5%) | 5.542 | 515,8 s |
| Qwen3-4B-Instruct-2507 | 14/16 (87,5%) | 5.862 | 558,6 s |

Benchmark de concision y razonamiento de 6 tareas:

| Modelo | Precision | Tokens totales | Latencia total |
|---|---:|---:|---:|
| EEU-Qwen3-4B-2507-Hybrid-SLERP | 6/6 | 1.267 | 112,6 s |
| Qwen3-4B-Instruct-2507 | 6/6 | 1.482 | 140,0 s |
| Qwen3-4B-Thinking-2507 | no completado (tope de 1.024 tokens dentro de think) | 6.144+ | 537,3 s |

Rendimiento GGUF Q4_K_M (2,32 GiB) en Apple M4 con llama-bench (Metal):

| Metrica | Valor |
|---|---:|
| Procesamiento de prompt (pp512) | 342,61 ± 2,21 tok/s |
| Generacion de tokens (tg128) | 33,46 ± 0,04 tok/s |
| Tiempo de carga en frio | ~1,45 s |

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8 GB en bfloat16 para los 4,02B parametros; ~2,5-3 GB en cuantizacion Q4_K_M.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con contexto completo de 256K; RTX 4090 o RTX 3090 para bfloat16 con contexto moderado; RTX 4060 Ti 16 GB o similar para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en 4 GB o mas con GGUF Q4_K_M.
- Opciones de despliegue: transformers (referencia), vLLM, TGI (el repo declara `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante el GGUF incluido, y MLX en Apple Silicon.
- Latencia y throughput: ~33 tok/s de generacion y ~343 tok/s de procesamiento de prompt en Apple M4 con Q4_K_M; en GPU dedicada se espera un throughput notablemente superior, aunque no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| EEU-Qwen3-4B-2507-Hybrid-SLERP | 4,02B | 256K | Apache 2.0 | Merge Instruct+Thinking; modo directo sin etiquetas think; 14/16 en suite propia |
| Qwen3-4B-Instruct-2507 | 4,02B | 256K | Apache 2.0 | Modelo base; misma tasa 14/16 pero mas verboso (5.862 vs 5.542 tokens) y mas lento (558,6 vs 515,8 s) |
| Qwen3-4B-Thinking-2507 | 4,02B | 256K | Apache 2.0 | Razonamiento profundo pero con cadena de pensamiento obligatoria; no completo la suite de 6 tareas por tope de tokens |
| Qwen3-4B (generacion original) | 4,02B | 32K (nativo) | Apache 2.0 | Contexto menor; no comparable directamente en recuperacion multi-hop |

## Limitaciones y advertencias

- Modelo derivado por merge, no entrenado: las capacidades y sesgos heredan de los checkpoints Qwen3-4B-2507, sin ajuste adicional de alineamiento.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento factual extenso o razonamiento de muchos pasos.
- La evaluacion es propia del autor, con 16 tareas y sin benchmarks estandarizados; los resultados no son directamente comparables con MMLU, HumanEval o GSM8G publicados por terceros.
- Dos fallos conocidos a escala 4B: un caso limite con parentesis comodin en complejidad O(n) y una distincion sutil de modismos chinos estilo Gaokao.
- No forzar prefijos de etiquetas think: el modelo esta disenado para modo directo y su uso con plantilla de pensamiento puede degradar el formato y el stopping.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base Qwen3-4B-2507 de los que deriva.
- El contexto de 256K es nativo pero el rendimiento mas alla de 8K no esta verificado en la informacion disponible; la atencion a esa longitud puede degradar la calidad y aumentar el consumo de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EEU/EEU-Qwen3-4B-2507-Hybrid-SLERP
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base Thinking: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Herramienta de merge ZLangRH: https://github.com/YeraldoSmith/LLM-ZLangRH
