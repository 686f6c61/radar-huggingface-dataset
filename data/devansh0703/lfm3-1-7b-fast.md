# devansh0703/lfm3-1.7b-fast

## Resumen

`devansh0703/lfm3-1.7b-fast` es un paquete de pesos cuantizados para un motor de inferencia CUDA propio, derivado del modelo base `LiquidAI/LFM3-1.7B` de Liquid AI. No es un modelo nuevo: es una redistribucion en dos formatos optimizados (INT4 zero-point para la fase de decodificacion y FP8 e4m3 para la fase de prefill) pensada para ejecutar LFM3-1.7B en GPU NVIDIA de consumo con tensor cores FP8 (sm_89 o superior, por ejemplo RTX 40 / Ada).

El objetivo es acelerar la inferencia en hardware modesto: segun la model card, en una RTX 4060 Laptop de 8 GB alcanza 209,7 tok/s de decodificacion en contexto corto y unos 9.937 tok/s de prefill, frente a 146,1 tok/s y 6.185 tok/s de Ollama con el GGUF oficial Q4_K_M, con una perplejidad practicamente identica al checkpoint bf16 (6,4058 frente a 6,4057).

Su relevancia es acotada pero concreta: demuestra que es posible exprimir un modelo de 1,7B en GPUs de gama media con kernels CUDA a medida, y documenta que vLLM 0.33.0 todavia no soporta la arquitectura LFM3 (el backend de transformers rechaza la capa convolucional). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card menciona una capa convolucional, sin detallar el tipo) |
| Parametros totales | 1,7B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (valor `max_seq` usado en el ejemplo de `Lfm3Engine`) |
| Tipos de cuantizacion | INT4 zero-point W4A16 con grupo de 64 (`lfm3_zp4g64.safetensors`) y FP8 e4m3 con escala por matriz (`lfm3_fp8.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (pesos); codigo del motor MIT |
| Formato de pesos | safetensors (dos ficheros: 0,933 GB INT4 y 1,466 GB FP8) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Lo unico documentado es que ambos ficheros de pesos se cuantizan directamente desde el checkpoint bf16 original de LiquidAI/LFM3-1.7B.

La innovacion tecnica de este repositorio esta en el motor de inferencia, no en el modelo. El motor separa dos regimenes: decodificacion con pesos INT4 zero-point (W4A16, grupo de 64, con escalas fp16 y zero-points empaquetados en uint8) y prefill con pesos FP8 e4m3 y escala fp32 por matriz, aprovechando los tensor cores FP8 de las GPU Ada. La desquantizacion INT4 sigue la formula `w = (q - zp) * scale`, con el nibble bajo correspondiente al indice k par. El motor admite un fallback `prefill="fp16"` para GPU sin tensor cores FP8 y compila kernels CUDA personalizados mediante `nvcc` en tiempo de ejecucion (JIT). Tambien ofrece `use_graph=True`, presumiblemente para capturar el grafo CUDA y reducir overhead de lanzamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base LFM3-1.7B.
- Inferencia optimizada en dos fases: prefill con FP8 sobre tensor cores y decodificacion con INT4 W4A16.
- Soporte de contexto largo de hasta 8.192 tokens segun la configuracion de ejemplo.
- Compatibilidad con el tokenizador oficial de `LiquidAI/LFM3-1.7B` via `transformers.AutoTokenizer`.
- Captura de grafo CUDA (`use_graph=True`) para reducir latencia en decodificacion.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en portatil con GPU de gama media: el motor esta calibrado para una RTX 4060 Laptop de 8 GB, donde usa 2,57 GB de VRAM, lo que deja margen para el resto del sistema en equipos con 8 GB.
- Servicio de generacion de texto de baja latencia en una sola GPU: 209,7 tok/s de decodificacion en contexto corto y 203,6 tok/s a 1k de contexto permiten atender peticiones interactivas de un solo flujo sin colas.
- Procesamiento por lotes de documentos de hasta 8k tokens: el prefill de 9.507 tok/s a 2.048 tokens hace viable indexar o resumir lotes de textos cortos en una GPU de consumo.
- Prototipado y evaluacion de modelos LFM3 sin depender de vLLM: dado que vLLM 0.33.0 no carga LFM3, este motor sirve como via alternativa para probar el modelo en local.
- Investigacion sobre cuantizacion: los dos formatos publicados (INT4 zero-point y FP8 e4m3) permiten comparar calidad y rendimiento frente al bf16 original con una perplejidad casi identica (6,4058 frente a 6,4057).
- Despliegue en entornos con GPU Ada y requisitos de licencia permisiva en el codigo: el motor es MIT, lo que facilita integrarlo en herramientas internas, siempre que se respete la licencia de los pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una RTX 4060 Laptop de 8 GB con un solo flujo:

| Metrica | HF bf16 | Ollama 0.40.14 + GGUF Q4_K_M oficial | Este motor | vs Ollama | vs HF |
|---|---|---|---|---|---|
| Decodificacion, contexto corto | 49,1 tok/s | 146,1 tok/s | 209,7 tok/s | 1,44x | 4,27x |
| Decodificacion, contexto 1k | no disponible | 143,0 tok/s | 203,6 tok/s | 1,42x | no disponible |
| Prefill en frio 512 | 4.928 tok/s | 6.185 tok/s | 9.937 tok/s | 1,61x | 2,02x |
| Prefill en frio 1024 | no disponible | 6.862 tok/s | 9.741 tok/s | 1,42x | no disponible |
| Prefill en frio 2048 | no disponible | 7.365 tok/s | 9.507 tok/s | 1,29x | no disponible |
| Perplejidad (held-out) | 6,4057 | 6,5179 | 6,4058 | mejor | igual |
| VRAM | 3,46 GB | 1,17 GB | 2,57 GB | - | - |

La model card indica ademas 199 tok/s de decodificacion a 4k de contexto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 2,57 GB medidos en la configuracion del motor (INT4 para decodificacion y FP8 para prefill); el checkpoint bf16 ocupa 3,46 GB.
- GPU recomendadas: NVIDIA con tensor cores FP8, es decir, sm_89 o superior (RTX 40 / Ada en adelante). El hardware de referencia de las mediciones es una RTX 4060 Laptop de 8 GB.
- Cabe en GPU de consumo: si, en RTX 4060 y superiores de la familia Ada; en GPU sin FP8 se puede usar el fallback `prefill="fp16"`, aunque no se publican cifras de rendimiento para ese modo.
- Opciones de despliegue: exclusivamente el motor `Lfm3Engine` del repositorio de GitHub; vLLM 0.33.0 no soporta LFM3-1.7B y Ollama solo puede usar el GGUF oficial, no estos pesos.
- Dependencias: PyTorch 2.14 con CUDA 13.0, `safetensors`, `transformers`, `huggingface_hub` y `nvcc` para compilar los kernels JIT.
- Latencia y throughput: 209,7 tok/s de decodificacion en contexto corto, 203,6 tok/s a 1k y 199 tok/s a 4k; prefill de 9.937 tok/s a 512 tokens y 9.507 tok/s a 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RTX 4060 Laptop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| devansh0703/lfm3-1.7b-fast (este) | 1,7B | 8.192 | 209,7 tok/s decodificacion, 9.937 tok/s prefill, PPL 6,4058 | LFM Open License v1.0 (pesos), MIT (motor) | Hugging Face + GitHub |
| LiquidAI/LFM3-1.7B (bf16) | 1,7B | no disponible | 49,1 tok/s decodificacion, 4.928 tok/s prefill, PPL 6,4057 | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B GGUF Q4_K_M via Ollama 0.40.14 | 1,7B | no disponible | 146,1 tok/s decodificacion, 6.185 tok/s prefill, PPL 6,5179 | LFM Open License v1.0 | Ollama |

No se dispone de comparativas con otros modelos de 1,7B en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los kernels requieren GPU NVIDIA sm_89 o superior para el modo FP8; el fallback a fp16 existe pero no esta cuantificado en rendimiento.
- Ecosistema limitado: no es compatible con vLLM (0.33.0 no soporta LFM3), ni con Ollama ni con llama.cpp, que solo consumen el GGUF oficial; el unico runtime es el motor del autor.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo, seguridad o tasas de alucinacion del modelo base.
- Idiomas: la model card no declara idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Licencia: los pesos heredan la LFM Open License v1.0, con condiciones propias que deben revisarse antes de uso comercial; el codigo del motor es MIT.
- Madurez: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, sin senales de mantenimiento ni comunidad; las dependencias (PyTorch 2.14, CUDA 13.0) son muy especificas.
- Compilacion JIT: requiere `nvcc` en el entorno de ejecucion, lo que complica el despliegue en contenedores o entornos gestionados.
- La perplejidad reportada es un unico valor sobre un conjunto held-out no descrito; no sustituye a una evaluacion por tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/devansh0703/lfm3-1.7b-fast
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Codigo del motor: https://github.com/devansh0703/lfm3-1.7b-fast
- Licencia de los pesos: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
