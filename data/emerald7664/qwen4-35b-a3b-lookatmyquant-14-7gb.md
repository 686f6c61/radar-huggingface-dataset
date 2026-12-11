# Emerald7664/Qwen4-35B-A3B-LookAtMyQuant-14.7GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB es una compilación cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización la publica el usuario Emerald7664 (los artefactos originales de la familia LookAtMyQuant aparecen bajo la cuenta shinmegamiboson) mediante la herramienta LookAtMyQuant, un compilador de cuantización post-entrenamiento que no requiere reentrenamiento ni ajuste fino. El resultado comprime los 69,0 GB de pesos en precisión 16 bits hasta 14,7 GB en memoria (21,69 GB en disco, incluyendo tablas n-gram e de embedding), lo que permite ejecutar un modelo de 35B en equipos con 16-24 GB de VRAM o Macs con memoria unificada de 24 GB.

El interés de esta ficha radica en que demuestra que la cuantización agresiva con planificación guiada por sensibilidad puede preservar la precisión de razonamiento casi intacta: en una suite de 263 ítems de razonamiento largo obtiene un 88,59 % de acierto, frente al 87,07 % del original sin tocar en 16 bits. La arquitectura del modelo base combina capas Gated DeltaNet (atención lineal/SSM híbrida) con capas de atención dispersa, e incluye una tabla n-gram de 160 millones de filas para recuperación factual.

La relevancia actual es doble: por un lado, ofrece una vía práctica de despliegue local de un MoE de 35B en hardware de consumo; por otro, el ecosistema de cuantización (trellis, Lloyd-Max, presupuestos mixtos por capa) representa una alternativa a GGUF/AWQ/GPTQ que merece evaluación por parte de quien quiera reducir costes de inferencia sin degradar el razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet (atención lineal/SSM) + 10 capas de atención dispersa |
| Parámetros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones por token (256 expertos enrutados por capa) |
| Longitud de contexto | no disponible (evaluado hasta 32K en la suite de razonamiento) |
| Tipos de cuantización | Trellis + Lloyd-Max con asignación mixta de bits por capa (rtr1-rtr4, lm4-lm8); 14,7 GB en memoria, 21,69 GB en disco |
| Idiomas soportados | inglés (según model card) |
| Licencia | no disponible |
| Formato de pesos | formato propietario de LookAtMyQuant (runtime `lamq`, librería `trellis`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y 3.000 millones de parámetros activos. Su rasgo arquitectónico más distintivo es la hibridación: 30 de sus 40 capas usan Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, mientras que las 10 restantes emplean atención dispersa. Esta combinación busca reducir el coste cuadrático de la atención en contextos largos manteniendo capacidad de recuperación precisa. Además, el modelo incorpora una tabla n-gram de 160 millones de filas y una tabla de embedding de entrada que, junto con los pesos del transformer, elevan el total original a 111,0 GB.

El proceso de cuantización de esta build no implica entrenamiento adicional: LookAtMyQuant actúa como compilador post-entrenamiento que analiza la sensibilidad de cada tensor y asigna tasas de bits individuales (desde `rtr1` hasta `rtr4` para proyecciones y expertos, y `lm4`-`lm8` para los buckets de embedding y n-gram por frecuencia). El resultado es una divergencia KL de 0,0495 nats por token frente al original en trazas de razonamiento de 0-16K tokens. La model card también menciona una tabla n-gram v2 en disco de 7,07 GB con 100 millones de tokens contados, que no consume RAM adicional y mejora la recuperación factual (PopQA 26,7 %, SimpleQA combinado 29,0 %).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking) configurable hasta 14.336 tokens de presupuesto.
- Razonamiento matemático y simbólico: resuelve problemas de competición (AIME, MATH-500) y ecuaciones lineales con pasos intermedios.
- Razonamiento científico de nivel graduado (GPQA Diamond).
- Auditoría y seguimiento multi-hop sobre contextos largos (evaluado en el rango 8K-32K).
- Recuperación factual mediante tabla n-gram integrada (PopQA, SimpleQA).
- Decodificación especulativa opcional con un drafter de 51,9 MB que acelera la generación en Apple Silicon (1,21×) con salida greedy idéntica.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y multi-step reasoning: no documentadas explícitamente, aunque el modo thinking largo es compatible con flujos de razonamiento extendido.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local de razonamiento matemático en portátiles: con 14,7 GB en memoria, el modelo cabe en una Mac de 24 GB de memoria unificada o en una GPU NVIDIA de 16-24 GB, permitiendo resolver problemas de competición (80 % en AIME 2024+2025) sin conexión a la nube.
- Asistente de análisis científico en estaciones de trabajo: su 75 % en GPQA Diamond lo hace adecuado para responder preguntas de nivel posgrado en física, química y biología, con la ventaja de ejecutarse en hardware asequible.
- Auditoría de documentos largos: la suite de multi-hop 8K-32K con 98,61 % de acierto indica que puede rastrear referencias cruzadas y contradicciones en contratos, informes o expedientes extensos.
- Generación de código asistida: aunque no se documenta tool calling, el modelo base Qwen4-35B-A3B está orientado a generación de texto y razonamiento; puede integrarse en editores como completador local con el runtime `lamq` en CUDA o MLX.
- Prototipado de agentes con razonamiento extendido: el modo thinking con presupuesto de 14.336 tokens permite cadenas de razonamiento largas para planificación, siempre que el orquestador gestione las etiquetas think en la salida.
- Investigación en cuantización: sirve como referencia reproducible para comparar técnicas (trellis/Lloyd-Max frente a GGUF Q2_K_XL de Unsloth) midiendo divergencia KL y precisión en benchmarks estandarizados.
- Recuperación factual en dominios con entidades raras: la tabla n-gram v2 en disco (sin coste de RAM) mejora el recall de PopQA en entidades poco frecuentes, útil en asistentes de dominio especializado.
- Inferencia acelerada en Apple Silicon: con el drafter de 51,9 MB se alcanzan 78,4 tokens/s en un M5 Max, suficiente para chat interactivo local.

## Benchmarks y rendimiento

Evaluación sobre la suite de 263 ítems de razonamiento largo (reasoning_effort="high", presupuesto de 14.336 tokens, mismos IDs de prompt y corrección simbólica):

| Benchmark | Esta build (14,7 GB) | Unsloth UD-Q2_K_XL (16,16 GB) | Original 16-bit (69,0 GB) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas) | 80,00 % | 78,33 % | 78,33 % |
| MATH-500 Level 5 (67 problemas) | 98,51 % | 100,00 % | 97,01 % |
| GPQA Diamond (64 problemas) | 75,00 % | 70,31 % | 71,88 % |
| Multi-Hop Audit 8K-32K (72 ítems) | 98,61 % | 98,61 % | 98,61 % |
| Puntuación combinada (263 ítems) | 88,59 % | 87,45 % | 87,07 % |

Otras métricas reportadas:

| Métrica | Valor |
|---|---|
| Divergencia KL next-token (0-16K) | 0,0495 nats/token |
| PopQA rare-entity (300 ítems held-out) | 26,7 % (16-bit: 26,7 %) |
| PopQA + SimpleQA combinado | 29,0 % (16-bit: 29,7 %) |
| Decode H100 80 GB (sin/con drafter) | 162,7 / 145,1 tok/s |
| Decode Apple M5 Max (sin/con drafter) | 64,7 / 78,4 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 14,7 GB en memoria para inferencia; 21,69 GB de almacenamiento en disco (incluye tablas n-gram y embedding).
- GPU recomendadas: NVIDIA H100 80 GB (162,7 tok/s medidos), GPUs de 16-24 GB (RTX 4090, RTX 4080, A5000) según la propia model card; Apple Silicon con memoria unificada de 24 GB o superior (M5 Max medido a 64,7 tok/s).
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB y en Macs de 24 GB. No cabe en GPUs de 8-12 GB en esta build (existen variantes de 11,4 GB y splits de 3,5-13,5 GB en la familia).
- Opciones de despliegue: runtime propietario LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`) con backend MLX (Apple Silicon) y CUDA (NVIDIA). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio (trellis), no GGUF ni safetensors.
- Latencia y throughput: 162,7 tok/s en H100 80 GB y 64,7 tok/s en M5 Max en decodificación single-stream (bs=1, suma de kernels por capa, no throughput de servidor). El drafter de 51,9 MB sube a 78,4 tok/s en M5 Max y baja a 145,1 tok/s en H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación combinada (263 ítems) | Memoria | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Esta build (14,7 GB) | 35B totales / 3B activos | no disponible | 88,59 % | 14,7 GB | no disponible | trellis (LookAtMyQuant) |
| LookAtMyQuant 19,1 GB | 35B / 3B | no disponible | 90,11 % | 19,1 GB | no disponible | trellis |
| Unsloth UD-Q2_K_XL | 35B / 3B | no disponible | 87,45 % | 16,16 GB | no disponible | GGUF |
| Original 16-bit | 35B / 3B | no disponible | 87,07 % | 69,0 GB | no disponible | safetensors (presumiblemente) |

La comparación se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos competidores de otros fabricantes. Destaca que esta build supera al original en la puntuación combinada (88,59 % frente a 87,07 %), probablemente por variación estadística en una suite de 263 ítems, y que el GGUF de Unsloth requiere 1,46 GB más de memoria y 5,98 GB más de disco para un rendimiento inferior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en producción.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Formato propietario: requiere el runtime LookAtMyQuant, lo que limita la portabilidad frente a GGUF/safetensors y excluye el uso con vLLM, TGI, Ollama o llama.cpp.
- Riesgo de alucinación: la recuperación factual es moderada (29,0 % combinado en PopQA+SimpleQA), por lo que no es fiable como fuente de verdad en dominios factuales sin verificación externa.
- Contexto máximo no documentado: aunque se evalúa hasta 32K, no se especifica la ventana nativa ni el comportamiento más allá.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.
- Los benchmarks son autoinformados por el autor de la cuantización; no se han replicado de forma independiente.
- El drafter reduce la velocidad en H100 (145,1 frente a 162,7 tok/s), por lo que solo conviene en Apple Silicon.
- La cuenta que publica esta build (Emerald7664) difiere de la cuenta original de la familia (shinmegamiboson); conviene verificar la integridad de los pesos antes de usarlos.
- El modelo base es de diciembre de 2026 según la fecha de creación del repositorio; la información pública disponible es escasa y puede cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emerald7664/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Variante 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Split 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Split móvil 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo 4-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
