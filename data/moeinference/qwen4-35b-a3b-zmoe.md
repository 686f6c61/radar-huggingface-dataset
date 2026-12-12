# moeinference/Qwen4-35B-A3B-zmoe

## Resumen

Qwen4-35B-A3B-zmoe es una conversión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario moeinference bajo el ecosistema ZeroMoE. No se trata de un modelo entrenado desde cero, sino de un empaquetado en formato `.zmoe` (variante `2plus2-bitplane`) construido a partir de la versión MLX 4-bit de lmstudio-community, con pesos NativeMTP injertados desde el modelo original. Su propósito es ofrecer una distribución lista para usar del modelo base en un formato optimizado para inferencia con la herramienta `zeromoe`.

El modelo subyacente es un transformer disperso (MoE) de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention, 256 expertos con activación top-8 y Hyper-Connections de 4 flujos. El repositorio ocupa 33,6 GB y se distribuye bajo licencia Apache 2.0. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; cualquier especificación no documentada se marca como no disponible.

La relevancia de esta publicación es fundamentalmente de empaquetado y despliegue: propone un formato de cuantización propietario con ordenación física de expertos por frecuencia de enrutamiento Zipf y una tabla N-gram PLE mapeada en memoria, orientado a reducir latencia de carga y acceso en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos, top-8, 4-stream Hyper-Connections |
| Parametros totales | 35B (según denominación del modelo base; no se detalla desglose) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según denominación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (origen MLX 4-bit); formato `zmoe-2plus2-v1` con bit-planes progresivos `2+2`; tabla PLE N-gram en `q4_g32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zmoe` (`experts_hi.bin` + `experts_lo.bin` alineados a 4 KB), `mtp_slab/`, `ple_ngram.bin` |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos tipos de capa: 30 capas Gated DeltaNet (mecanismo de atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, distribuidas en 40 capas totales. El componente MoE emplea 256 expertos con enrutamiento top-8, lo que implica que en cada token se activan 8 expertos de 256. Se incluyen además Hyper-Connections de 4 flujos, un esquema de conexiones residuales múltiples, y una tabla N-gram PLE (Probabilistic Lookup Embedding) mapeada en memoria.

El paquete `.zmoe` no aporta información sobre el entrenamiento original: no se documentan número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí describe la model card es el proceso de empaquetado: los pesos provienen de la conversión MLX 4-bit de lmstudio-community, a los que se injertan los pesos NativeMTP (Multi-Token Prediction) del modelo original Qwen4-35B-A3B. La innovación técnica del formato es la ordenación física de los ficheros de expertos (`experts_hi.bin` y `experts_lo.bin`) según la frecuencia de enrutamiento Zipf, de modo que los expertos más usados quedan contiguos y se reduce el coste de acceso; la tabla PLE se sirve mediante mmap de copia cero.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas de forma específica en esta model card.
- Generación de código: no documentada explícitamente en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está poblado.
- Decodificación especulativa: soportada mediante los pesos NativeMTP incluidos en `mtp_slab/`.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Visión y audio: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en hardware de consumo: el formato `.zmoe` de 4 bits y la ordenación Zipf de expertos permiten cargar el modelo con mmap y servir inferencia en estaciones de trabajo con GPU de 24-48 GB, reduciendo el intercambio de páginas en los expertos más frecuentes.
- Servidor compatible con la API de OpenAI: el comando `zmoe run qwen4-35b --serve --port 8080` expone el modelo como endpoint HTTP, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de código.
- Prototipado de asistentes conversacionales: al ser un modelo de chat con pipeline `text-generation`, sirve para construir interfaces de conversación multi-turno en entornos de desarrollo donde se prioriza el coste de hardware sobre la latencia absoluta.
- Investigación sobre cuantización y formatos de pesos: el esquema `2plus2-bitplane` con bit-planes progresivos y la separación en `experts_hi`/`experts_lo` son un caso de estudio útil para medir el impacto del orden físico de expertos en el rendimiento de inferencia MoE.
- Evaluación de decodificación especulativa: los pesos NativeMTP incluidos permiten experimentar con multi-token prediction para acelerar la generación frente a decodificación autoregresiva estándar.
- Pruebas de integración de ecosistemas alternativos: el paquete `zeromoe` (instalable con `pip install zeromoe`) permite validar pipelines de despliegue distintos de vLLM, llama.cpp u Ollama, útil para equipos que comparan runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 33,6 GB, por lo que se requiere al menos ese espacio en disco o memoria mapeada; para inferencia completa en GPU se necesitan aproximadamente 34-40 GB de VRAM, aunque el diseño con mmap permite ejecución parcial en CPU.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para carga completa en GPU. En GPUs de 24 GB (RTX 4090) solo cabría con offloading parcial de expertos a memoria del sistema.
- Cabe en GPU de consumo: parcialmente; el tamaño de 33,6 GB excede los 24 GB de una RTX 4090, pero el formato con mmap y ordenación Zipf está pensado precisamente para mitigar este escenario.
- Opciones de despliegue: exclusivamente el runtime `zeromoe` (`zmoe run qwen4-35b` o modo servidor con `--serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zmoe | 35B | ~3B | no disponible | Apache 2.0 | `.zmoe` / zeromoe |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / transformers, vLLM |
| lmstudio-community/Qwen4-35B-A3B-MLX-4bit | 35B | ~3B | no disponible | Apache 2.0 | MLX 4-bit / MLX |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes. La diferencia principal entre las tres variantes es el formato de pesos y el runtime de ejecución, no la arquitectura ni los pesos subyacentes.

## Limitaciones y advertencias

- Modelo derivado: no es un entrenamiento original; cualquier limitación del Qwen4-35B-A3B base se hereda sin que esta model card las documente.
- Sin datos de evaluación: no hay benchmarks publicados, por lo que no se puede verificar que la cuantización 4-bit y el reempaquetado preserven la calidad del modelo original.
- Runtime único: depende del paquete `zeromoe`, de terceros; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el soporte en producción.
- Idiomas no declarados: el campo de idiomas está vacío, así que no se garantiza un comportamiento multilingüe concreto.
- Contexto desconocido: no se especifica la longitud de contexto soportada, dato crítico para aplicaciones de documentos largos o agentes.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluaciones de seguridad publicadas no se puede acotar.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base y de la conversión MLX intermedia.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/moeinference/Qwen4-35B-A3B-zmoe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión MLX de origen: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
