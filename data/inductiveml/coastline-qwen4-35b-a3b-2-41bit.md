# inductiveML/Coastline-Qwen4-35B-A3B-2.41bit

## Resumen

Coastline-Qwen4-35B-A3B-2.41bit es una compresión de modelo completo del modelo base Qwen/Qwen4-35B-A3B, publicada por inductiveML (inductive.ml) mediante su pipeline propietario de compresión post-entrenamiento. El resultado ocupa 22,06 GB en disco (10,54 GB de pesos activos en GPU a 2,41 bits por peso, más una tabla Engram de capa 2 cuantizada a 4 bits de 11,52 GB), frente a los 111,04 GB del modelo BF16 original. La compresión busca preservar la calidad del original con una divergencia KL reducida respecto a otras cuantizaciones agresivas de 2-3 bits.

La relevancia del modelo está en su orientación explícita a Apple Silicon: se distribuye en formato MLX a través de la librería coastline-mlx, con kernels Metal personalizados y un servidor HTTP/SSE compatible con la API de OpenAI. El autor reporta selección automática de modo de memoria según la RAM unificada del equipo, permitiendo ejecutarlo desde Macs de 16 GB (streaming desde SSD NVMe) hasta equipos de 36-128 GB con mmap Metal sin copia.

La arquitectura subyacente es un transformer MoE (Qwen4-35B-A3B), aunque la model card no detalla la configuración interna de expertos ni la longitud de contexto del modelo base. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | no disponible (el nombre indica 35B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos activos a 2,41 bpw; tabla Engram a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos ficheros: pesos activos y tabla Engram |
| Tamano en disco | 22,06 GB total (10,54 GB activos + 11,52 GB Engram) |
| Libreria de inferencia | coastline-mlx (Apple Silicon / Metal) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo es una compresión post-entrenamiento del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La model card no especifica el número exacto de parámetros totales y activos, la composición del dataset de entrenamiento ni si el modelo base empleó RLHF o DPO; solo se indica que la compresión la realiza un pipeline propietario de inductive.ml.

La innovación técnica destacable es la tabla Engram de capa 2 cuantizada a 4 bits (11,52 GB), que se suma a los pesos activos comprimidos a 2,41 bpw. El runtime coastline-mlx implementa kernels Metal personalizados y tres modos de gestión de memoria: metal_nocopy (mmap Metal sin copia, para equipos de 36-128 GB), cpu_mmap (para 24-32 GB) y ssd_stream (streaming directo desde NVMe con F_NOCACHE, para equipos de 16 GB). El autor reporta que el modo ssd_stream no genera crecimiento de la caché de páginas del sistema operativo.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiquetado conversational).
- Razonamiento zero-shot: el autor reporta resultados en PIQA, ARC-C y Wino.
- Razonamiento STEM y matemáticas: evaluado en MMLU-STEM y GSM8K.
- Generación de código: evaluado en HumanEval, con pass@8 reportado de 94,5% en modo ChatML.
- Servidor compatible con la API de OpenAI (HTTP/SSE), integrable con Open WebUI, Cursor, Cline, Jan y el SDK de Python de OpenAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (los idiomas no están listados).
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de 16 GB: el modo ssd_stream permite ejecutar el modelo con 10,59 GB de RAM Metal activa y 40,0 tok/s de decodificación, haciendo viable un modelo de 35B en hardware de gama de entrada Apple.
- Asistente de código en Cursor o Cline: el servidor compatible con OpenAI en http://127.0.0.1:8080/v1 permite apuntar el IDE al modelo local; el rendimiento en HumanEval (72,6% raw, 91,5% ChatML) lo hace adecuado para autocompletado y generación de funciones.
- Chat de terminal interactivo: el comando `coastline-mlx chat` ofrece una interfaz de conversación local sin dependencias de nube, útil para entornos con requisitos de privacidad.
- Sustitución de API en prototipos: gracias a la compatibilidad con el SDK de OpenAI, se puede desarrollar contra el modelo local y migrar a un servicio remoto sin cambiar el código de cliente.
- Razonamiento matemático y STEM en local: con GSM8K al 89,0% raw y 92,0% ChatML y MMLU-STEM al 74,50%, sirve para resolver problemas de matemáticas y ciencia en portátiles Apple de 24-32 GB.
- Despliegue en Mac Studio o MacBook Pro de 36-128 GB: el modo metal_nocopy ofrece 753 tok/s de prefill y 59,4 tok/s de decodificación con 22,18 GB de RAM Metal activa, adecuado para servir a varios usuarios locales o para tareas de generación por lotes.
- Evaluación comparativa de cuantizaciones: el modelo incluye métricas de divergencia KL frente a BF16 y frente a Unsloth UD-IQ2_XS, por lo que resulta útil como referencia en estudios de compresión de modelos MoE.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Qwen4-35B-A3B BF16 | Coastline 2.41bit | Unsloth UD-IQ2_XS |
|---|---|---|---|
| Tamano total en disco | 111,04 GB | 22,06 GB | 24,47 GB |
| Pesos activos en GPU | 70,08 GB (16,00 bpw) | 10,54 GB (2,41 bpw) | 12,89 GB (2,94 bpw) |
| Divergencia KL C4 held-out | 0,0000 | 0,1295 | 0,2894 |
| Divergencia KL STEM/Code/Math | 0,0000 | 0,0867 | 0,1012 |
| Razonamiento zero-shot (PIQA/ARC-C/Wino) | 72,54% | 71,79% | 70,15% |
| MMLU-STEM (400) | 75,75% | 74,50% | 73,25% |
| GSM8K (200, raw / ChatML) | 91,5% / 85,5% | 89,0% / 92,0% | 86,0% / 83,5% |
| HumanEval (164, raw / ChatML) | 70,1% / 95,1% | 72,6% / 91,5% (pass@8: 94,5%) | 50,6% / 92,7% |
| All-6 combinado (raw / ChatML) | 75,83% / 79,00% | 75,24% / 78,89% | 70,05% / 76,65% |

Rendimiento en Apple Silicon (M4 Max, GPU de 40 núcleos, 48 GB):

| Modo | Prefill (pp512) | Decodificacion | RAM Metal activa | RAM Metal pico | Hardware recomendado |
|---|---|---|---|---|---|
| metal_nocopy | 753,0 tok/s | 59,4 tok/s (tg256) | 22,18 GB | 23,80 GB | Macs de 36-128 GB |
| cpu_mmap | 680+ tok/s | 35,9 tok/s (tg256) | 10,72 GB | 11,92 GB | Macs de 24-32 GB |
| ssd_stream | 416,3 tok/s | 40,0 tok/s (tg128) | 10,59 GB | 11,52 GB | Macs de 16 GB |

## Requisitos de hardware

- VRAM/RAM unificada: 22,18 GB activos en el modo metal_nocopy; 10,72 GB en cpu_mmap; 10,59 GB en ssd_stream (pico de 11,52 GB).
- GPU recomendadas: exclusivamente Apple Silicon con soporte Metal (el runtime es MLX). No se contemplan GPU NVIDIA o AMD en la información disponible.
- Cabe en consumer GPU: no aplica en el sentido habitual; el modelo está diseñado para Macs con memoria unificada. Cabe en Macs de 16 GB mediante streaming desde SSD.
- Opciones de despliegue: coastline-mlx (comandos serve, chat, generate, bench), servidor compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59,4 tok/s de decodificación y 753 tok/s de prefill en M4 Max de 48 GB; 35,9 tok/s en modo cpu_mmap; 40,0 tok/s en modo ssd_stream.
- Almacenamiento: 22,06 GB en disco; el modo ssd_stream requiere lectura directa desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad (All-6 raw / ChatML) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Coastline-Qwen4-35B-A3B-2.41bit | ~35B MoE (A3B) | no disponible | 22,06 GB | 75,24% / 78,89% | Apache 2.0 | safetensors MLX |
| Qwen4-35B-A3B BF16 (original) | ~35B MoE (A3B) | no disponible | 111,04 GB | 75,83% / 79,00% | Apache 2.0 | safetensors BF16 |
| Unsloth UD-IQ2_XS GGUF | ~35B MoE (A3B) | no disponible | 24,47 GB | 70,05% / 76,65% | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base citadas por el autor; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La compresión a 2,41 bpw introduce degradación medible: divergencia KL C4 de 0,1295 y pérdida de aproximadamente 0,59 puntos porcentuales en All-6 raw respecto a BF16.
- El modelo solo se ejecuta con el runtime coastline-mlx en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- La tabla Engram de capa 2 es un componente propietario del pipeline de compresión; su comportamiento fuera del runtime oficial no está documentado.
- Los benchmarks reportados (MMLU-STEM de 400 ejemplos, GSM8K de 200, HumanEval de 164) emplean muestras reducidas, lo que limita la significación estadística de las diferencias.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento multilingüe o conversaciones de contexto largo.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo comprimido.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar el fichero NOTICE para las atribuciones del modelo upstream.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es prácticamente inexistente.
- El autor no documenta el proceso de compresión; la reproducibilidad de los resultados depende del runtime propietario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inductiveML/Coastline-Qwen4-35B-A3B-2.41bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime coastline-mlx: https://github.com/inductiveML/coastline-mlx
- Sitio del autor: https://inductive.ml
