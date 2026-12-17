# Jugan1996/Gemma-4-31B-it-WarpBit-v6

## Resumen

Gemma-4-31B-it-WarpBit-v6 es una cuantización de 2,50 bits por peso del modelo denso google/gemma-4-31B-it (31.000 millones de parámetros, 60 capas, 58,3 GiB en BF16), publicada por el usuario Jugan1996 sobre el runtime WarpBit v0.6 de Lishu-Technologies. El objetivo es comprimir el modelo base hasta 9,63 GiB de pesos en GPU (una reducción de 6,05x) para que quepa y se ejecute sin offload en una única GPU de consumo de 12 GB, como una NVIDIA RTX 3060, dentro de vLLM 0.34 o superior.

La técnica empleada es una cuantización de 256 estados mediante código De Bruijn con doble pipeline (256S Dual-Pipeline), sin datos de calibración ni destilación, complementada con una cabeza de salida lm_head en formato H4-Chirp de 4,125 bits y una tabla de embeddings en RAM fijada (zero-copy) que no consume VRAM. El autor reporta métricas de fidelidad de cuantización de 13,994 dB de SQNR en el cuerpo de 60 capas y 19,918 dB en lm_head, así como resultados de evaluación zero-shot en ARC-Easy, ARC-Challenge, GSM8K, BoolQ y pruebas de ejecución de código Python.

Es relevante ahora porque demuestra que un modelo de 31B puede desplegarse en hardware de consumo con vLLM y torch.compile, algo que normalmente exige GPUs de centro de datos de 40 u 80 GB. La ficha se basa únicamente en la información publicada en la model card; los datos no verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma-4), 60 capas, hidden=5376, intermediate=21504 |
| Parametros totales | 31B (modelo base google/gemma-4-31B-it) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | WarpBit v0.6 256S Dual-Pipeline a 2,50 bits/peso (cuerpo de 60 capas); lm_head H4-Chirp a 4,125 bits/peso; embed_tokens en RAM fijada zero-copy |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Gemma (licencia de pesos del modelo base); runtime WarpBit con AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (repo de 11,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Gemma-4 con 60 capas de decodificador, dimensión oculta de 5376 y dimensión intermedia de 21504, lo que hace que todas las proyecciones sean múltiplos exactos de 256 y encajen con el esquema de cuantización de 256 estados. La cuantización aplicada es WarpBit v0.6, un esquema de 256 estados basado en código De Bruijn con doble pipeline (kernel csrc/f2_256s_dualpipe.cu) que opera con 32 KB de memoria compartida por bloque. No se emplea GPTQ, ni datos de calibración, ni destilación: la conversión es 100% data-free.

El proceso de cuantización incluye un enlace de libro de códigos con clave de 384 bytes (vault_key_384b.json, formato Native64 Vault) y una cuantización separada de la cabeza de salida lm_head en formato H4-Chirp de 4,125 bits, desligada de la matriz de embeddings en tiempo de carga. La tabla de embeddings se mantiene en RAM fijada con copia cero, de modo que no consume VRAM. El autor menciona además compatibilidad con WarpInf-F2, un esquema de compresión de caché KV a 2 bits (7,11x) con desbordamiento a NVMe para ampliar el contexto. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo RLHF o DPO; la model card solo indica que gemma-4-31B-it es un checkpoint instruction-tuned con RLHF y delimitadores de turno.

## Capacidades

- Generación de texto conversacional e instruction-following, heredadas del modelo base gemma-4-31B-it.
- Razonamiento matemático y resolución de problemas aritméticos de varios pasos (verificado en GSM8K).
- Generación y ejecución de código Python (verificado con pruebas unitarias ejecutadas con exec()).
- Razonamiento de sentido común y respuesta a preguntas (ARC-Easy, ARC-Challenge, BoolQ).
- Soporte multilingüe limitado a inglés y chino según los metadatos del modelo.
- Compatibilidad con vLLM 0.34 o superior, torch.compile con CUDA Graphs y fusión de atención k_eq_v sin duplicación.
- Capacidad de ejecución en una sola GPU de consumo de 12 GB sin offload.
- No se indica soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 31B en estaciones de trabajo con una única GPU de 12 GB: el modelo cabe en 9,63 GiB de pesos y deja aproximadamente 1,7 GiB libres en Linux sin entorno gráfico, lo que permite servir un modelo de gran tamaño en hardware de consumo con vLLM.
- Asistente conversacional en inglés o chino: el modelo conserva la plantilla de chat oficial de Gemma-4 y puede gestionar conversaciones multi-turno mediante la API compatible con OpenAI de vLLM.
- Generación y revisión de código en pipelines de desarrollo: con un pass@1 del 90% en pruebas de ejecución Python, es adecuado para autocompletado, generación de funciones y corrección de errores en entornos con recursos limitados.
- Tutoría matemática y resolución de problemas: el 96% en GSM8K lo hace utilizable para explicar y resolver problemas aritméticos paso a paso en aplicaciones educativas.
- Clasificación y respuesta a preguntas sobre documentos: el 84% en BoolQ y el 96-100% en ARC permiten usarlo en tareas de comprensión lectora y verificación de afirmaciones.
- Evaluación e investigación de técnicas de cuantización extrema: sirve como caso de estudio reproducible de cuantización a 2,5 bits sin calibración, útil para investigadores que comparan esquemas de compresión de pesos.
- Prototipado de inferencia en el borde (edge deployment): el modelo está etiquetado para despliegue en el borde y puede integrarse en servidores locales con GPU única para aplicaciones de baja concurrencia.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados zero-shot en vLLM 0.34 o superior sobre una única NVIDIA RTX 3060 de 12 GB, con plantilla de chat oficial de Gemma-4, torch.compile y CUDA Graphs:

| Benchmark | Resultado medido | Protocolo |
|---|---|---|
| Velocidad de decodificación B=1 | 18,15 tok/s | Explicación de física en chino de 128 tokens |
| ARC-Easy oficial | 100,0% (50/50) | Split de test oficial (n=50) |
| ARC-Challenge oficial | 96,0% (48/50) | Split de test oficial (n=50) |
| GSM8K oficial | 96,0% (24/25) | Split de test principal oficial (n=25) |
| BoolQ oficial | 84,0% (42/50) | Split de validación oficial (n=50) |
| Python pass@1 en ejecución real | 90,0% (9/10) | Suite de pruebas unitarias con exec() |
| SQNR de cuantización | 13,994 dB / 19,918 dB | Cuerpo de 60 capas / lm_head H4-Chirp |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas como MMLU o HumanEval. El autor advierte que la perplejidad sobre WikiText-2 en texto sin formato no es un indicador válido para checkpoints instruction-tuned con RLHF y final_logit_softcapping.

## Requisitos de hardware

- VRAM estimada: 9,63 GiB de pesos en GPU (8,952 GiB del cuerpo de 60 capas más 0,677 GiB de lm_head); los embeddings residen en RAM fijada sin ocupar VRAM. El autor indica que quedan aproximadamente 1,7 GiB libres en GPUs de 12 GB sin entorno gráfico y unos 14 GiB libres en GPUs de 24 GB.
- GPU recomendadas: NVIDIA con al menos 12 GB de VRAM y arquitectura sm_80, sm_86, sm_89 o sm_90 (por ejemplo, RTX 3060 12 GB, A100, H100). El modelo fue verificado en una RTX 3060 de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más; no se indica compatibilidad con GPUs de menos de 12 GB.
- Opciones de despliegue: vLLM 0.34 o superior con el runtime WarpBit v0.6 y kernels CUDA compilados (warpbit build); requiere Linux o WSL2 y CUDA Toolkit (nvcc). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,15 tok/s en decodificación B=1 sobre RTX 3060 12 GB. No se proporcionan datos de latencia ni de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-WarpBit-v6 | 31B denso, cuantizado a 2,50 bits/peso (9,63 GiB) | No disponible | ARC-E 100%, ARC-C 96%, GSM8K 96%, BoolQ 84%, pass@1 90% (n=50/25/10) | Gemma (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face y ModelScope |
| google/gemma-4-31B-it (BF16) | 31B denso, 58,3 GiB | No disponible | No disponible en la información proporcionada | Gemma | Hugging Face |
| Otras cuantizaciones de 31B (GPTQ, AWQ, GGUF) | 31B denso | No disponible | No disponible | Según modelo base | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de la misma categoría (mismo tamaño o misma tarea) para establecer una comparación cuantitativa. El único punto de comparación documentado es el modelo base en BF16, que ocupa 58,3 GiB frente a los 9,63 GiB de esta versión.

## Limitaciones y advertencias

- La cuantización a 2,50 bits introduce pérdida de fidelidad (SQNR de 13,994 dB en el cuerpo), por lo que el rendimiento puede degradarse en tareas distintas de las evaluadas; las evaluaciones publicadas usan muestras pequeñas (n=25 a n=50), con alta incertidumbre estadística.
- Riesgo de alucinación inherente a un modelo de lenguaje instruction-tuned; no se han publicado evaluaciones de seguridad ni de tasas de alucinación.
- Idiomas soportados únicamente inglés y chino según los metadatos; el comportamiento en castellano no está documentado.
- La licencia de los pesos es la licencia Gemma, con sus restricciones de uso; el runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial, lo que debe revisarse antes de un uso comercial en producción.
- Requiere compilar kernels CUDA propios (warpbit build) y usar vLLM 0.34 o superior; no hay soporte documentado para llama.cpp, Ollama u otros motores, lo que limita la portabilidad.
- Dependencia de Linux o WSL2 y de CUDA Toolkit; no se documenta funcionamiento en macOS, CPU o GPUs sin soporte sm_80 o superior.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta; es una publicación reciente con poca validación externa de la comunidad.
- La ampliación de contexto mediante WarpInf-F2 (compresión de caché KV a 2 bits con desbordamiento a NVMe) es una técnica adicional del mismo runtime y puede afectar a la calidad de la atención en contextos largos; no se aportan métricas al respecto.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre comportamientos indeseados en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Gemma-4-31B-it-WarpBit-v6
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Resultados de telemetría v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Gemma-4-31B-it-WarpBit-v6
