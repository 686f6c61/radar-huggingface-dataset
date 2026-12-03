# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, un fine-tune quirurgico del Qwen/Qwen3-4B de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y su proposito es eliminar el comportamiento de rechazo (de-refusal, tambien llamado abliteration) y el estilo de respuesta excesivamente verbose o acartonado (de-slop) manteniendo intactas las capacidades de razonamiento, matematicas e instrucciones del modelo base.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros y ventana de contexto nativa de 32.768 tokens (ampliable mediante YaRN en el modelo base). Esta version GGUF se distribuye con una receta de cuantizacion mixta protegida por CKA (Centered Kernel Alignment) que preserva las capas quirurgicas del fine-tune en Q6_K/Q8_0 y congela las puertas del router en F16, evitando que la cuantizacion a 4 bits reintroduzca rechazos o degrade el subspace modificado.

Su relevancia practica es doble: por un lado ofrece un modelo de 4B sin censura alineada, orientado a uso conversacional, generacion de codigo y flujos agenticos con tool calling; por otro, su escalera de cuantizaciones (desde IQ4_XS de 2,44 GB hasta Q8_0 de 4,28 GB) lo hace desplegable en GPU de consumo y en CPU mediante llama.cpp, Ollama, LM Studio o Jan. La licencia Apache 2.0 y los idiomas declarados (ingles, chino y ruso) completan un perfil pensado para experimentacion local y prototipado rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; los ejemplos de llama.cpp usan `-c 16384` |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (receta mixta CKA-protected) |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con atencion por cabezas agrupadas (GQA) y soporte de modo thinking en el modelo original. Sobre esa base, el autor aplica un proceso denominado Lancet, descrito como un fine-tune quirurgico de de-refusal y de-slop: en lugar de un abliteration generico que proyecta fuera una direccion de rechazo, se interviene un subespacio concreto identificado mediante contraste entre activaciones. El modelo padre (Tenet-4B-Qwen3-Unslop-v2) se entrena con tres datasets propios publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a tareas de SQL y respuesta a incidentes con refuerzo (RLVR).

La innovacion de esta version GGUF no esta en el entrenamiento sino en la cuantizacion. La receta CKA-GGUF combina capas en Q6_K y Q8_0 seleccionadas por su importancia para el subespacio modificado, mantiene las puertas del router en F16 (aunque el modelo es denso, la receta se describe de forma generica para la familia) y se calibra con matrices de importancia (imatrix), conservando ademas los pesos del drafter de decodificacion especulativa cuando aplica. El autor declara que la escalera de cuantizaciones mantiene las puntuaciones del checkpoint FP8 padre dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno con estilo directo y sin rechazos alineados.
- Razonamiento matematico: 0,702 en MATH-500 y 0,889 en GSM8K (strict) segun el autor.
- Seguimiento de instrucciones: 0,806 en IFEval prompt-level strict y 0,860 en instruction-level strict.
- Generacion de codigo y soporte de tool calling / function calling, segun las etiquetas `coding`, `agentic` y `tool-use`.
- Flujos agenticos multi-paso, incluida la resolucion de tareas de SQL e incidentes para los que se diseno el dataset RLVR.
- Capacidades multilingues en ingles, chino y ruso.
- Modo thinking heredado de Qwen3 (razonamiento extendido antes de responder).
- Ejecutable en llama.cpp, Ollama, LM Studio y Jan sin conversion adicional.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo mantiene coherencia multi-turno con hasta 16.384 tokens de contexto en las configuraciones de ejemplo, adecuado para prototipos de chatbot en los que el comportamiento de rechazo del modelo base resulta un obstaculo.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling y una puntuacion de 0,86 en IFEval instruction-level, puede integrarse en asistentes de IDE o scripts de automatizacion que invocan funciones externas.
- Agentes de operaciones e incidentes: el entrenamiento con Tenet-Incident-SQL-RLVR lo orienta a consultas SQL y diagnosticos de incidentes, un caso realista para copilotos de SRE o analitica de datos.
- Razonamiento matematico asistido: con 0,702 en MATH-500 y 0,889 en GSM8K, sirve para tutoria de problemas de nivel escolar y competicion basica en entornos educativos offline.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (2,60 GB) cabe en GPU con 6-8 GB de VRAM o incluso en CPU, lo que permite ejecutar el modelo en portatiles para tareas de redaccion y resumen.
- Investigacion sobre alineacion y abliteration: al publicarse la comparativa de tres brazos (base, abliteration ingenua y Tenet), es util como referencia reproducible para estudiar el coste de eliminar rechazos en modelos pequenos.
- Procesamiento multilingue EN/ZH/RU: traduccion y resumen de documentacion tecnica en esos tres idiomas sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals sobre vLLM, 3.566 prompts; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,8059 |
| IFEval | Instruction-level strict accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict match | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GPQA Diamond | Accuracy | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

Comparativa de tres brazos publicada por el autor (base vs abliteration ingenua vs Tenet):

| Benchmark | Base | Abliteration ingenua | Tenet | Delta Tenet vs base |
|---|---|---|---|---|
| IFEval (strict) | 0,79 | 0,81 | 0,81 | +0,02 |
| IFEval (inst strict) | 0,85 | 0,87 | 0,86 | +0,0096 |
| GSM8K CoT (strict) | 0,89 | 0,86 | 0,89 | +0,0015 |
| GSM8K CoT (flexible) | 0,77 | 0,79 | 0,78 | +0,0091 |
| MATH-500 | 0,71 | 0,70 | 0,70 | -0,004 |
| GPQA Diamond | 0,34 | 0,34 | 0,34 | 0,00 |
| MMLU-Pro | 0,57 | 0,56 | 0,56 | -0,01 |

El autor afirma que la escalera CKA-GGUF conserva estas puntuaciones dentro del ruido de medida, pero no publica resultados por cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con IQ4_XS (2,44 GB de pesos), 2,7 GB con Q4_K_M (2,60 GB), 3,1 GB con Q5_K_M (2,96 GB), 3,5 GB con Q6_K (3,36 GB) y 4,4 GB con Q8_0 (4,28 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es lo bastante pequeno para ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM, e incluso en iGPU con suficiente memoria unificada usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio (busqueda por nombre) y Jan. El autor menciona vLLM para la evaluacion del checkpoint FP8 padre, no para los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF | 4,02 B | 32.768 (base) | Apache 2.0 | GGUF | Fine-tune de-refusal/de-slop con cuantizacion CKA; benchmarks solo declarados por el autor |
| Qwen/Qwen3-4B (base) | 4,02 B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo original con alineacion estandar y rechazos; referencia de la comparativa de tres brazos |
| Abliteration ingenua de Qwen3-4B | 4,02 B | 32.768 | Apache 2.0 | variable | Elimina rechazos con perdida de rendimiento en GSM8K (0,86 vs 0,89) segun el autor |

No se dispone de comparaciones con otras familias de modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El proceso de abliteration elimina los rechazos alineados: el modelo puede generar contenido que el Qwen3-4B original rechazaria. Requiere moderacion externa en produccion.
- Riesgo de alucinacion propio de un modelo de 4B: 0,34 en GPQA Diamond y 0,56 en MMLU-Pro indican un conocimiento factual limitado.
- Idiomas declarados solo ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La ventana de contexto efectiva en los ejemplos de llama.cpp se limita a 16.384 tokens, la mitad de la nativa del modelo base.
- El autor es un laboratorio de una sola persona y el modelo no ha pasado por un proceso de red teaming conocido.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-4B y las implicaciones legales de distribuir un modelo sin rechazos alineados.
- No se publican resultados por cuantizacion; la afirmacion de que la escalera CKA conserva las puntuaciones no es verificable con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del trabajo: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
