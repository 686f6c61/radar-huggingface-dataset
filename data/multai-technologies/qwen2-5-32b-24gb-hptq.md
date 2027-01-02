# MultAI-Technologies/Qwen2.5-32B-24GB-HPTQ

## Resumen

MultAI-Technologies/Qwen2.5-32B-24GB-HPTQ es una version cuantizada del modelo denso Qwen/Qwen2.5-32B (32.760 millones de parametros, 64 capas), publicada por MultAI-Technologies con su herramienta propia MultAI NEXUS Edge mediante el esquema de cuantizacion HPTQ-RT32, con embeddings en host (`--host-embed`) y KV cache asimetrico `AsymK4V2`. El objetivo declarado es reducir el consumo de VRAM hasta que el modelo completo, con 32.768 tokens de contexto, quepa en una GPU de 24 GB (RTX 4090), algo que la cuantizacion Q4_K_M de llama.cpp con KV en FP16 no consigue (27,9 GiB, OOM en 24 GB).

El modelo resuelve el cuello de botella de memoria en inferencia local y en nodos edge: el autor reporta 14.276,3 MiB de VRAM a 32.768 tokens de contexto, con 12,62 tok/s de decodificacion y 0,0637 tok/J. Se distribuye con licencia Apache 2.0 y etiquetas de formato GGUF, compatible con el stack de la libreria `multai-nexus-edge`.

La relevancia actual es practica: permite ejecutar un modelo de 32B de la familia Qwen2.5 con contexto largo en hardware de consumo, sin recurrir a GPU de datacenter. La ficha se basa unicamente en los metadatos del Hub y la model card; no se dispone de resultados de benchmarks ni de detalles del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2.5 (64 capas), cuantizado con HPTQ-RT32 y KV asimetrico AsymK4V2 |
| Parametros totales | 32.760 millones (modelo base Qwen2.5-32B); 13.929.842.256 parametros segun metadatos del Hub para los pesos publicados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun la model card) |
| Tipos de cuantizacion | HPTQ-RT32 con embeddings en host (`--host-embed`) y KV `AsymK4V2`; etiquetado como GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `multai-nexus-edge`); tamano del repo 14,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B, un transformer decoder-only denso de 64 capas y 32.760 millones de parametros. Sobre ese checkpoint, MultAI-Technologies aplica su pipeline NEXUS Edge con el esquema HPTQ-RT32, embeddings alojados en memoria host y una cache KV asimetrica con 4 bits en claves y 2 bits en valores (`AsymK4V2`). La combinacion de estos tres mecanismos es lo que permite mantener las 64 capas activas con 32.768 tokens de contexto dentro de 14.276,3 MiB de VRAM.

No se ha publicado informacion sobre el dataset de entrenamiento original de Qwen2.5-32B en los materiales proporcionados, ni sobre si la cuantizacion incluye calibracion con datos especificos, ajuste fino posterior (RLHF/DPO) o tecnicas de decodificacion especulativa. Tampoco se detalla el algoritmo exacto de HPTQ-RT32 ni sus hiperparametros de calibracion.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Qwen2.5-32B (capacidades reportadas por el autor del modelo base, no verificadas en esta ficha).
- Razonamiento, codigo y matematicas heredados del checkpoint Qwen2.5-32B.
- Contexto largo de hasta 32.768 tokens, lo que habilita tareas de resumen, recuperacion y analisis sobre documentos extensos.
- Inferencia local en GPU de 24 GB con el runtime `multai-nexus-edge`.
- Soporte de tool calling, agentes, modo thinking o multimodalidad: no disponible en la informacion proporcionada para esta cuantizacion concreta.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con 32.768 tokens de contexto y 14,3 GiB de VRAM, el modelo puede mantener repositorios medianos y conversaciones largas en una RTX 4090, sin depender de API externa.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes de decenas de miles de tokens caben en una sola pasada, con KV asimetrico que reduce el coste de memoria frente a FP16.
- Despliegue en nodos edge con GPU de 24 GB: el perfil de 12,62 tok/s y 0,0637 tok/J permite servir un 32B en entornos con restricciones de potencia y memoria.
- Prototipado de agentes con contexto largo: la ventana de 32K facilita mantener el historial de herramientas y observaciones sin truncar.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia frente a Q4_K_M (27,9 GiB con 32K FP16 KV) para medir el impacto en calidad y velocidad.
- Inferencia por lotes en una unica GPU: al liberar memoria frente a configuraciones FP16, queda margen para batching y para el propio runtime.
- Generacion aumentada por recuperacion (RAG) local: contexto de 32K y pesos en disco de 14,7 GB permiten indexar y consultar corpus privados sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados por el autor son de inferencia, no de calidad:

| Metrica | Valor reportado |
|---|---|
| VRAM a 32.768 tokens de contexto | 14.276,3 MiB (RTX 4090) |
| Velocidad de decodificacion | 12,62 tok/s |
| Eficiencia energetica | 0,0637 tok/J |
| Comparativa Q4_K_M + KV FP16 a 32K | 27,9 GiB (OOM en 24 GB) |

## Requisitos de hardware

- VRAM estimada: 14.276,3 MiB para contexto completo de 32.768 tokens segun el autor; el tamano del repo es de 14,7 GB.
- GPU recomendada: NVIDIA RTX 4090 (24 GB) es el objetivo declarado; cabe en cualquier GPU con al menos 16 GB si se reduce el contexto.
- Cabe en GPU de consumo: si, en RTX 4090 y, presumiblemente, en RTX 3090/4080 de 24 GB y 16 GB; no cabe en GPUs de 12 GB con contexto completo.
- Opciones de despliegue: runtime `multai-nexus-edge` (libreria declarada en el Hub); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 12,62 tok/s de decodificacion y 0,0637 tok/J reportados por el autor; no se publican metricas de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM a 32K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultAI Qwen2.5-32B-24GB-HPTQ | 32,76B (denso) | 32.768 | 14.276,3 MiB | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-32B (base, FP16) | 32,76B (denso) | 32.768 | No disponible (requiere >64 GB) | Apache 2.0 | Hugging Face |
| Qwen2.5-32B en Q4_K_M + KV FP16 | 32,76B (denso) | 32.768 | 27,9 GiB (OOM en 24 GB) | Apache 2.0 | Via llama.cpp |

No se dispone de datos de calidad (MMLU, HumanEval, GSM8K) para comparar el impacto de HPTQ-RT32 frente a Q4_K_M o FP16.

## Limitaciones y advertencias

- No hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo base Qwen2.5-32B en FP16.
- La cuantizacion con KV a 4/2 bits puede degradar tareas de recuperacion exacta en contextos muy largos; no se aportan mediciones.
- El repositorio registra 0 descargas y 0 likes, y se creo el 2 de enero de 2027: no hay validacion independiente de la comunidad.
- La libreria `multai-nexus-edge` es propietaria del autor; el despliegue fuera de ese runtime no esta documentado.
- No se especifican idiomas soportados; el rendimiento en castellano no esta verificado.
- El modelo base puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; no hay informacion de mitigaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-32B.
- Los numeros de VRAM y throughput son declaraciones del autor, no reproducidos de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI-Technologies/Qwen2.5-32B-24GB-HPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Paper, blog, repositorio o demo adicionales: no disponible
