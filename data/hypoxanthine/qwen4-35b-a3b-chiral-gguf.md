# Hypoxanthine/Qwen4-35B-A3B-Chiral-GGUF

## Resumen

Qwen4-35B-A3B-Chiral-GGUF es una colección de pesos cuantizados en formato GGUF del modelo Qwen/Qwen4-35B-A3B (35.896 millones de parámetros totales), publicada por el usuario Hypoxanthine. Se trata de una cuantización de precisión ultra baja (3,5 y 4,5 bits por peso) basada en "Chiral", un formato de coset reflejado de máxima entropía con una microarquitectura específica para kernels CUDA, descrita en el paper arXiv:2612.42837. El objetivo es hacer viable la inferencia de un modelo multimodal de 35B en tarjetas gráficas de consumo de una sola unidad (24 GB y 32 GB) manteniendo contextos de hasta 1M de tokens.

La relevancia radica en que, según los datos verificados del autor, el archivo Chiral-3.5 (15,22 GiB) permite ejecutar el modelo completo con 1.048.576 tokens de contexto, decodificación especulativa MTP y una tasa de acierto de "needle" 4/4 en una RTX 4090 de 24 GB, con un pico neto de VRAM de 22,30 GiB y 0 reasignaciones de grafo. El pipeline declarado es image-text-to-text, por lo que mantiene capacidad multimodal además de generación de texto, razonamiento y codificación (modo razonamiento activado mediante etiquetas think).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño total es de 16,3 GB. Requiere un fork específico de llama.cpp, ya que el repositorio upstream no incluye los kernels CHIRAL_35, CHIRAL_45 ni chiral_35 de KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MTP (multi-token prediction) y tabla Per-Layer Embedding / Engram separada; detalles de atención no disponibles |
| Parametros totales | 35.896.231.808 |
| Parametros activos | A3B (3B activos, segun el identificador del modelo base; dato no detallado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) verificado con KV chiral_35 en 24 GB; 262.144 tokens con KV q8_0 en 32 GB |
| Tipos de cuantizacion | Chiral-3.5 (CHIRAL_35, ~3,5 bpw, 15,22 GiB) y Chiral-4.5 M (CHIRAL_45, ~4,5 bpw, 20,42 GiB); KV cache chiral_35 y q8_0 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp-chiral); imatrix multidominio de 100 chunks (371,2 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal de tipo MoE (identificador A3B) con predicción multi-token (MTP) integrada, que el autor explota como draft especulativo (`--spec-type draft-mtp`) con profundidad `d=2`. Una particularidad relevante es que almacena su tabla Per-Layer Embedding / Engram de forma separada para permitir carga perezosa por mmap desde CPU, de modo que los pesos del transformer caben en VRAM de 24 GB o 32 GB sin incluir la tabla de embeddings completa. El repositorio contiene únicamente los pesos cuantizados con Chiral y la imatrix; el archivo complementario `Qwen4-35B-A3B-engram-Q8_0.gguf` debe descargarse por separado (disponible en unsloth/Qwen4-35B-A3B-GGUF o dividido desde los pesos base).

La innovación técnica de esta ficha es la cuantización Chiral: un formato de coset reflejado de máxima entropía con microarquitectura propia, implementado en el fork `llama.cpp-chiral`. Los pesos `Chiral-3.5` usan refinamiento híbrido Gram + pow2 sin sobrecoste en tiempo de ejecución (variante release) y una variante fair con imatrix estándar de 100 chunks. La variante `Chiral-4.5 M` aplica una política Q6_K de 21 capas con imatrix de 100 chunks. La imatrix multidominio usada para reproducir las cuantizaciones está incluida en el repositorio (`c=2048`, 371,2 MiB). No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline tag conversacional).
- Entrada multimodal image-text-to-text declarada en el pipeline tag (capacidad visión).
- Modo de razonamiento activable mediante `--reasoning on --reasoning-format deepseek`, que emplea etiquetas think para separar el razonamiento de la respuesta.
- Generación de código y tareas de revisión de código, medidas con un suite de 8 tareas y 4 revisiones de código en los benchmarks del autor.
- Predicción multi-token (MTP) nativa compatible con decodificación especulativa vía draft MTP (`d=2`).
- Contexto extremo: recuperación verificada tipo needle-in-a-haystack hasta 1.048.576 tokens en 24 GB.
- Formato de chat mediante plantilla Jinja (`--jinja`).
- Soporte de cuantización específica de KV cache (chiral_35 y q8_0) para escalar el contexto.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, audio ni otros idiomas distintos de los no especificados.

## Casos de uso

- Análisis de repositorios completos en local: con 1M de contexto y 22,30 GiB de VRAM pico en una RTX 4090, el modelo puede ingerir un codebase entero y responder preguntas sobre él sin fragmentación, manteniendo 58,9 tok/s de decodificación en el extremo de 1M.
- Revisión de código automatizada: el autor reporta 195,7/400 en 4 revisiones de código con Chiral-4.5 M en RTX 5090, lo que lo hace apto para pipelines de revisión con presupuesto de VRAM de 32 GB y contexto de 256K en KV q8_0.
- Asistente de programación de escritorio con baja latencia: en contexto corto (2K) alcanza 192,6 tok/s de decodificación con MTP d=2 en RTX 4090, suficiente para completado de código interactivo con razonamiento activado.
- Procesamiento de documentos largos y multiformes: el pipeline image-text-to-text más 1M de contexto permite pasar manuales extensos, informes o capturas de pantalla y hacer preguntas sobre ellos en una única pasada (prefill de 1.106,4 tok/s a 1M y 2.698,6 tok/s a 32K).
- Servidor de inferencia local multiuso con un único proceso: `llama-server` con `-np 1` y MTP draft permite servir el modelo en una sola GPU de consumo, con 202,6 tok/s de decodificación en RTX 5090 (Chiral-4.5 M) y 256K de contexto q8_0.
- Búsqueda semántica y recuperación en corpus grandes tipo RAG a escala extrema: la verificación needle 4/4 a 1M y 128K respalda el uso de un único prompt de contexto masivo en lugar de un pipeline RAG clásico, reduciendo el número de llamadas y el coste de orquestación.
- Investigación sobre cuantización de baja precisión: la imatrix multidominio incluida y las cuatro variantes de pesos con SHA-256 documentados permiten reproducir y comparar PPL y suites de 8 tareas en condiciones controladas.

## Benchmarks y rendimiento

Rendimiento de inferencia en una sola RTX 4090 (24 GB, sm_89) con `Qwen4-35B-A3B-CHIRAL_35-release.gguf` (15,22 GiB), KV chiral_35 y MTP `d=2`:

| Contexto | Needle | Prefill (tok/s) | Decode (tok/s) | Ganancia | Aceptación MTP | Reasign. grafo | VRAM pico neta |
|---|:---:|---:|---:|---:|---:|:---:|---:|
| 32K (32.764) | Sí | 2.698,6 | 157,1 | +16,3% | 79,2% (2,58) | 0 / 0 | 22,29 GiB |
| 128K (131.068) | Sí | 2.525,9 | 134,8 | +3,9% | 82,6% (2,58) | 0 / 0 | 22,29 GiB |
| 512K (524.284) | Sí | 1.761,7 | 98,3 | +24,4% | 79,2% (2,58) | 0 / 0 | 22,29 GiB |
| 1M (1.039.996) | Sí | 1.106,4 | 58,9 | +15,0% | 57,1% (2,14) | 0 / 0 | 22,30 GiB |

Decodificación en contexto corto (2K) para código: 192,6 tok/s con KV chiral_35 y MTP d=2, frente a 199,3 tok/s con KV q8_0.

Calidad de las cuantizaciones (perplejidad WikiText-2 en 145 chunks y suite de 8 tareas):

| Archivo | Cuantizacion | Tamano | WT2 Full PPL | Suite 8 tareas |
|---|---|---:|---:|---:|
| `Qwen4-35B-A3B-CHIRAL_35-release.gguf` | Chiral-3.5 Release | 15,22 GiB | 6,7184 | 339,8 / 800 |
| `Qwen4-35B-A3B-CHIRAL_35-fair.gguf` | Chiral-3.5 Fair | 15,22 GiB | 6,7351 | 342,5 / 800 |
| `Qwen4-35B-A3B-CHIRAL_45_M.gguf` | Chiral-4.5 M | 20,42 GiB | 6,6718 | 354,7 / 800 |

Nota adicional: `Chiral-4.5 M` obtiene 354,7/800 (+17,5 puntos sobre Q4_K_M) y 195,7/400 en 4 revisiones de código, y mejora a Q4_K_M con la misma imatrix en perplejidad WikiText-2 completa (6,6718 frente a 6,6738) con 68 MiB menos de tamaño. En RTX 5090 (32 GB, sm_120) alcanza 202,6 tok/s de decodificación en servidor y 23,88 GiB de pico con KV q8_0 a 256K. La tabla de perplejidad y decodificación de la RTX 5090 aparece truncada en la información disponible (cabeceras "WT2 10c PPL" y "WT2 Full (145c) PPL" sin todos los valores por variante).

## Requisitos de hardware

- VRAM estimada para inferencia: 22,30 GiB de pico neto en RTX 4090 con Chiral-3.5 a 1M de contexto (KV chiral_35); 23,88 GiB de pico en RTX 5090 con Chiral-4.5 M a 256K (KV q8_0). Con Chiral-3.5 y KV chiral_35 en RTX 5090 se puede escalar el contexto hasta 1M.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para el preset Chiral-3.5 con 1M; RTX 5090 (32 GB) para el preset de alta precisión Chiral-4.5 M con 256K q8_0. No se documentan resultados en A100, H100 ni otras GPU de datacenter.
- Cabida en GPU de consumo: sí, en una única GPU de 24 GB (RTX 4090/3090) y de 32 GB (RTX 5090) es el escenario diseñado. No se documenta el comportamiento en 16 GB ni inferencia en CPU pura.
- Requisito de tabla Engram: la tabla Per-Layer Embedding se carga perezosamente por mmap desde CPU (`--ple ... --load-mode mmap --lazy-mode on`), de modo que parte de la memoria reside en RAM del sistema; debe descargarse `Qwen4-35B-A3B-engram-Q8_0.gguf` por separado.
- Opciones de despliegue: solo `llama.cpp-chiral` (server y CLI) con build CUDA y `-DGGML_CUDA_FA_QUANTS="q4_0-q4_0;q8_0-q8_0;f16-f16;chiral_35-chiral_35"`. El llama.cpp upstream no soporta los kernels CHIRAL_35/CHIRAL_45/chiral_35. No hay soporte documentado en vLLM, TGI ni Ollama.
- Latencia y throughput documentados: prefill entre 1.106,4 tok/s (1M) y 2.698,6 tok/s (32K); decodificación de 58,9 tok/s (1M) a 157,1 tok/s (32K) y 192,6 tok/s en 2K con MTP d=2 en RTX 4090.
- Arquitecturas de build CUDA indicadas: `sm_89` (RTX 4090) y `sm_120` (RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato/ejecución |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Chiral-GGUF (Chiral-3.5 / 4.5 M) | 35,896B (A3B) | 1.048.576 (chiral_35) / 262.144 (q8_0) | WT2 PPL 6,6718–6,7351; suite 339,8–354,7/800; 192,6 tok/s en 2K | Apache-2.0 | GGUF, requiere llama.cpp-chiral |
| Qwen4-35B-A3B Q4_K_M (misma imatrix, referencia del autor) | 35,896B (A3B) | No disponible | WT2 PPL 6,6738; suite 337,2/800 (inferido de la diferencia de +17,5 pts en Chiral-4.5 M) | Apache-2.0 | GGUF estándar llama.cpp |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35,896B (A3B) | No disponible | No disponible | Apache-2.0 | Safetensors (no confirmado en la información disponible) |

La información disponible solo permite comparar con la variante Q4_K_M del propio modelo y con el modelo base. No se proporcionan datos de otros modelos de la misma categoría (mismo tamaño o tarea), por lo que esa comparativa específica se considera no disponible.

## Limitaciones y advertencias

- El llama.cpp estándar no incluye los kernels CHIRAL_35, CHIRAL_45 ni chiral_35, ni la atención flash cuantizada con chiral_35; usar estos pesos con builds upstream produce resultados incorrectos o falla al cargar. Es obligatorio usar `llama.cpp-chiral` con los flags de CMake indicados.
- Los pesos de este repositorio no incluyen la tabla Per-Layer Embedding / Engram; hay que descargar y pasar `Qwen4-35B-A3B-engram-Q8_0.gguf` mediante `--ple`, o el modelo no se cargará correctamente.
- Riesgo de alucinación no cuantificado por el autor; la perplejidad de las cuantizaciones de 3,5 bpw (6,7184–6,7351) es superior a la de Chiral-4.5 M (6,6718) y al Q4_K_M (6,6738), por lo que el preset Chiral-3.5 puede degradar tareas sensibles a precisión numérica.
- La aceptación de MTP cae del 82,6% en 128K al 57,1% en 1M, lo que reduce la ganancia de la decodificación especulativa en contextos extremos (58,9 tok/s frente a 134,8 tok/s en 128K).
- El repositorio declara 0 descargas y 0 likes y fue creado el 2026-12-31; no existe todavía validación comunitaria independiente de las cifras reportadas.
- No hay datos sobre idiomas soportados, sesgos conocidos ni evaluación de seguridad; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el uso de los kernels y el formato Chiral añade una dependencia de un fork de terceros que conviene revisar antes de producción.
- Las cifras de rendimiento provienen de configuraciones muy concretas (`-ngl 99 -np 1 -fa on -b 512 -ub 128`, un único slot); no hay datos de concurrencia, batching múltiple ni servidores de producción con más de una petición simultánea.
- La información disponible está parcialmente truncada en las tablas de la RTX 5090, por lo que sus valores de perplejidad a 10 chunks y ciertos datos de decodificación por variante no se pueden citar con seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hypoxanthine/Qwen4-35B-A3B-Chiral-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper Chiral (arXiv:2612.42837): https://arxiv.org/abs/2612.42837
- Código y especificación del formato Chiral: https://github.com/HypoxanthineOvO/Chiral
- Fork de llama.cpp con kernels Chiral: https://github.com/HypoxanthineOvO/llama.cpp-chiral
- GGUF del modelo base con archivo Engram complementario: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
