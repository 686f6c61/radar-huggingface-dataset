# linuxid10t/G9v3-39A5B-GGUF

## Resumen

G9v3-39A5B-GGUF es la conversion no oficial a formato GGUF del modelo G9v3-39A5B de AI9Stars, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) en fase de preview. El pack lo publica el usuario linuxid10t en Hugging Face y esta pensado para ejecutarse en llama.cpp estandar (release b12847 o superior) sin necesidad de ramas especiales, ya que el modelo comparte arquitectura con MiniCPM5-MoE.

El modelo base tiene 38.967.481.920 parametros totales segun los metadatos del Hub y esta orientado a generacion de texto conversacional, contexto largo y tool calling, con soporte para ingles y chino. Los cuantizados cubren desde BF16 (72,63 GiB) hasta Q3_K_M (18,23 GiB), con recetas v2 que mantienen en Q8_0 las capas criticas (atencion, expertos compartidos, embeddings y salida) para reducir la perdida de calidad.

Su relevancia actual radica en que permite desplegar un MoE de casi 39.000 millones de parametros en equipos con 24-48 GiB de RAM o VRAM mediante cuantizacion agresiva, con metricas de divergencia KL publicadas frente a la version BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer; identificador de arquitectura en llama.cpp: `minicpm5_moe`; misma arquitectura que MiniCPM5-MoE |
| Parametros totales | 38.967.481.920 (38,97 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en detalle; etiquetado como `long-context` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (original y v2), IQ4_XS (imatrix original y v2), Q3_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos; origen: ai9stars/G9v3-39A5B) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts compatible con MiniCPM5-MoE, lo que permite su carga en llama.cpp con el identificador `minicpm5_moe`. La cuantizacion mantiene un diseno especifico: las capas de atencion, los expertos compartidos, los embeddings de tokens y la capa de salida permanecen en Q8_0, mientras que los expertos enrutados y la capa feed-forward densa usan el formato especificado (Q4_K_M, IQ4_XS o Q3_K_M). Esta estrategia anade aproximadamente un 3 % de tamano a Q4_K_M y un 4 % a IQ4_XS respecto a los cuantizados originales.

La importancia de las capas se calculo con matrices imatrix propias: la original (`G9v3-39A5B.imatrix.gguf`) cubre unos 338.000 tokens, y la v2 (`G9v3-39A5B.imatrix-v2.gguf`) anade alrededor de 285.000 tokens con formato conversacional, asegurando mas de 2.048 muestras por cada experto enrutado. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, si se aplicaron tecnicas de RLHF/DPO ni el detalle de la atencion lineal o especulativa.

## Capacidades

- Generacion de texto conversacional con soporte para contextos largos.
- Tool calling y function calling, inferido de las etiquetas `tool-calling` del repositorio.
- Razonamiento en varios pasos orientado a agentes y conversaciones multi-turno.
- Capacidad multilingue bidireccional en ingles y chino.
- Cuantizacion con recetas v2 que prioriza capas criticas y divergencias KL documentadas.
- Compatible con endpoints de tipo API estandar (etiqueta `endpoints_compatible`).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto extenso, es util para sistemas de soporte que requieren memoria de interacciones previas y manejo de tool calling para consultar pedidos o bases de conocimiento.
- **Asistentes con function calling**: al estar etiquetado como `tool-calling`, puede integrarse en flujos que invocan APIs externas (busqueda, reservas, calcular precio) desde entornos de agentes.
- **Generacion de codigo en pipelines internos**: para tareas de autocompletado y correccion de fragmentos de codigo dentro de entornos controlados donde se requiera una licencia Apache-2.0 sin restricciones propietarias.
- **Procesamiento de conversaciones bilingues (en/zh)**: util en empresas con clientes o documentacion en ingles y chino que necesiten un unico modelo para resumir, traducir o clasificar.
- **Agentes de razonamiento multi-paso**: para flujos de busqueda iterativa y descomposicion de tareas (planificacion, ejecucion, revision) sobre documentacion tecnica.
- **Despliegue en entornos con memoria limitada**: gracias a las cuantizaciones Q3_K_M (18,23 GiB) o IQ4_XS-v2 (20,18 GiB), puede ejecutarse en estaciones de trabajo con 24-32 GiB de RAM, algo inviable con el BF16 completo.
- **Prototipado en local con llama.cpp**: para desarrolladores que quieran evaluar un MoE de 39B en local antes de migrar a soluciones mas grandes, usando la release b12847 de llama.cpp.
- **Chat de dominio con fine-tuning ligero sobre GGUF**: aunque el repo ofrece pesos cuantizados, la base Apache-2.0 permite derivar adaptaciones sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio publica metricas de fidelidad frente a BF16 (KL menor es mejor y acierto top-token):

| Modelo | KL WikiText-2 | Top token WikiText-2 | KL chat | Top token chat |
|---|---:|---:|---:|---:|
| Q8_0 | 0,006 | 96,4 % | no medido | no medido |
| Q6_K (v2) | 0,007 | 96,0 % | 0,020 | 96,7 % |
| Q5_K_M (v2) | 0,011 | 95,4 % | 0,023 | 96,1 % |
| Q4_K_M-v2 | 0,022 | 93,3 % | 0,033 | 94,7 % |
| IQ4_XS-v2 | 0,029 | 92,3 % | 0,039 | 94,1 % |
| Q3_K_M (v2) | 0,062 | 89,0 % | 0,062 | 91,9 % |
| IQ4_XS (original) | 0,074 | 87,6 % | 0,085 | 90,3 % |
| Q4_K_M (original) | 0,101 | 85,7 % | no medido | no medido |

WikiText-2 emplea 60 fragmentos de 512 tokens del split de test; "chat" corresponde a unos 35.000 tokens de conversaciones retenidas generadas por una version cuantizada del propio modelo (general, codigo, matematicas, chino y uso de herramientas). El autor advierte que son muestras pequenas y no sustituyen a benchmarks de tarea.

## Requisitos de hardware

- **BF16**: 72,63 GiB en disco; recomendado 96 GiB de RAM o mas.
- **Q8_0**: 38,63 GiB; recomendado 48 GiB de RAM o mas (opcion casi sin perdida practica).
- **Q6_K (v2)**: 30,22 GiB; recomendado 40 GiB de RAM o mas.
- **Q5_K_M (v2)**: 26,31 GiB; recomendado para GPUs con unos 32 GiB de VRAM y 36 GiB de RAM o mas.
- **Q4_K_M-v2**: 22,64 GiB; recomendado 32 GiB de RAM o mas. Se prefiere al Q4_K_M original.
- **IQ4_XS-v2**: 20,18 GiB; recomendado 32 GiB de RAM o mas.
- **Q3_K_M (v2)**: 18,23 GiB; recomendado 24 GiB de RAM o mas.
- **Cabe en GPU de consumo**: si, en tarjetas con 24 GiB (RTX 4090, RTX 3090) usando Q3_K_M o IQ4_XS-v2, siempre que el contexto no sea muy grande; en A100 40GB, H100 80GB y RTX 6000 con 48 GiB encaja con margen para Q4_K_M-v2, Q5_K_M o Q8_0.
- **Opciones de despliegue**: llama.cpp release b12847 o superior, con soporte estandar para `minicpm5_moe`. Ollama y vLLM no estan confirmados en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato / disponibilidad | Rendimiento |
|---|---:|---|---|---|---|
| G9v3-39A5B (GGUF de linuxid10t) | 38,97 B (MoE) | no disponible (long-context) | Apache-2.0 | GGUF para llama.cpp b12847+ | Metricas KL frente a BF16; sin benchmarks de tarea |
| MiniCPM5-MoE | no disponible | no disponible | no disponible | Arquitectura base compatible | Referencia de arquitectura |
| ai9stars/G9v3-39A5B (original) | 38,97 B | no disponible | Apache-2.0 | Pesos completos (base) | Referencia BF16 |

No se dispone de benchmarks comparativos directos contra otros MoE equivalentes (Qwen MoE, DeepSeek, etc.), por lo que la comparativa queda limitada a la propia familia G9v3 y a MiniCPM5-MoE como arquitectura relacionada.

## Limitaciones y advertencias

- **Modelo en preview**: el README describe G9v3 como "preview"; puede cambiar sin aviso.
- **Idiomas**: solo ingles y chino; el rendimiento en otros idiomas (incluido el castellano) no esta documentado.
- **Cambio de arquitectura en llama.cpp**: los archivos descargados antes del 2026-12-25 usan el identificador `g9v3` y requieren la rama `feature/g9v3-support`; con llama.cpp estandar debe descargarse la version nueva (solo cambia metadatos, no los tensores).
- **Parametros activos no publicados**: no se puede estimar el coste de computo por token en tiempo de inferencia.
- **Benchmarks ausentes**: no hay MMLU, HumanEval ni otros estandarizados; solo metricas de divergencia KL.
- **Riesgo de alucinacion**: no hay evaluacion de factibilidad ni de adherencia a instrucciones; conviene validar en produccion.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero los cuantizados son conversiones no oficiales del autor linuxid10t; verificar terminos y origen del modelo base.
- **Registro de calidad**: los cuantizados Q4_K_M e IQ4_XS originales tienen KL significativamente peor que los v2; se recomienda usar los v2.
- **Consumo de memoria**: las recomendaciones de RAM incluyen margen para el runtime, contexto y sistema operativo; los requisitos reales crecen con la longitud del contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linuxid10t/G9v3-39A5B-GGUF
- Modelo base: https://huggingface.co/ai9stars/G9v3-39A5B
- Release de llama.cpp recomendada (b12847): https://github.com/ggml-org/llama.cpp/releases/tag/b12847
- Rama heredada feature/g9v3-support: https://github.com/linuxid10t/llama.cpp/tree/feature/g9v3-support
- Revision anterior con archivos antiguos: https://huggingface.co/linuxid10t/G9v3-39A5B-GGUF/tree/aa7f614cd645d48ff16143c41d844cdcedf04a43
