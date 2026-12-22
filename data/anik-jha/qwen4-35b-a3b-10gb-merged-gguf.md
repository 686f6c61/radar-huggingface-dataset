# anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF

## Resumen

Qwen4-35B-A3B-10GB-Merged-GGUF es una cuantizacion GGUF derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario anik-jha. Se trata de una poda de expertos (expert pruning mediante la tecnica REAP) sobre un modelo de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, que reduce el fichero de pesos de 23,0 GB a 7,6 GB y permite ejecutarlo en una GPU de 10 GB con contexto de 32K.

La innovacion principal es que el adaptador de correccion del autor (que en la version anterior se cargaba por separado) se fusiona dentro de los pesos de los expertos, eliminando la sobrecarga en tiempo de inferencia. El resultado es un modelo que rinde practicamente igual que la version sin podar (86 de 130 problemas en LiveCodeBench frente a 87 del build anterior) pero con una velocidad de generacion de 56,8 tokens/s en una DGX Spark, y de hasta 102,5 tokens/s con el modelo auxiliar DFlash2 de decodificacion especulativa.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B en hardware consumer con calidad de codigo cercana al modelo completo, a costa de mantener en disco una tabla de n-gramas de 10,7 GB que el modelo consulta bajo demanda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 256 expertos por capa, 8 activos por token |
| Parametros totales | 35B (modelo base); 11.114.509.440 parametros en los pesos publicados en el Hub |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 32K en GPU de 10 GB; hasta 128K con 9,8 GB de VRAM |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (modelo), IQ4_NL (tabla n-gram), BF16 (helper DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 256 subredes por capa, de las que se activan 8 por token. Esta version aplica una poda REAP que conserva 66 expertos por capa: los 64 con mayor relevancia en texto con abundante codigo, mas 2 expertos restaurados y reentrenados. El fichero de modelo pasa de 23,0 GB a 7,6 GB.

El adaptador de correccion del build anterior se ha fusionado (merged) en los pesos de los expertos de forma previa a la inferencia, de modo que no se carga ningun adaptador en tiempo de ejecucion. La tabla de n-gramas del modelo base (10,7 GB, en cuantizacion IQ4_NL) se mantiene en disco y el modelo lee 16 filas por palabra generada. El modelo incluye como archivo opcional un helper DFlash2 de RadixArk (0,75 GB, BF16) para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas de programacion.
- Generacion de codigo y resolucion de problemas competitivos (evaluado en LiveCodeBench, HumanEval+ y MBPP+).
- Decodificacion especulativa mediante el helper DFlash2 opcional.
- Conversacion multi-turno (tag "conversational").
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Contexto extendido hasta 128K con ~9,8 GB de VRAM.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de programacion local en equipos con GPU de 10 GB: el modelo resuelve 86 de 130 problemas de LiveCodeBench con 32K de contexto, lo que permite integrarlo en IDEs o terminales sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: el fichero GGUF se carga con llama.cpp y puede servir peticiones concurrentes (la evaluacion se hizo con 16 peticiones simultaneas), lo que encaja en tareas de revision o generacion de tests automatizados.
- Prototipado rapido en portatiles con RTX 3080/4070: con 8,2 GB de VRAM a 32K de contexto, el modelo cabe en tarjetas consumer de 10 GB sin descargar a memoria del sistema.
- Servicio de atencion a desarrolladores internos: la ventana de 32K y la velocidad de 56,8 tokens/s (102,5 con DFlash) permiten respuestas interactivas en herramientas de chat interno.
- Evaluacion de modelos podados en investigacion: el repo incluye la carpeta `selections/` con los expertos conservados y restaurados por capa, y `eval/` con hashes, version de llama.cpp, registros de entrenamiento y mediciones, util para reproducir el estudio de poda REAP.
- Generacion de codigo con contexto largo (hasta 128K): con 9,8 GB de VRAM el modelo puede procesar repositorios o ficheros extensos en una sola pasada.
- Correccion de respuestas repetitivas: el script `redraw.py` detiene respuestas que se repiten y reintenta hasta tres veces, util en produccion para evitar bucles degenerados.

## Benchmarks y rendimiento

| Benchmark | Plain cut (25% expertos) | Este repo | Build anterior 10 GB |
|---|---|---|---|
| LiveCodeBench (de 130) | 65 | 86 | 87 |
| HumanEval+ (de 164) | 126 | 137 | 135 |
| MBPP+ (de 378) | 233 | 250 | 233 |

| Metrica | Unsloth UD-Q4_K_XL (sin podar) | Build anterior 10 GB | Este repo |
|---|---|---|---|
| Fichero de modelo | 23,0 GB | 7,6 GB | 7,6 GB |
| Adaptador | ninguno | 0,6 GB | ninguno |
| VRAM a 32K | 23,1 GB | 8,8 GB | 8,2 GB |
| VRAM a 128K | 24,7 GB | 10,4 GB | 9,8 GB |
| Velocidad (1 peticion) | 55,3 tok/s | 36,6 tok/s | 56,8 tok/s |
| Velocidad con DFlash | 91,3 tok/s | 59,2 tok/s | 102,5 tok/s |
| LiveCodeBench (de 130) | no ejecutado | 87 | 86 |

Las mediciones de velocidad se realizaron en una NVIDIA DGX Spark con una peticion a la vez, temperatura 0 y sin penalizaciones, sobre 30 problemas de codigo. Con los ajustes de muestreo de "Run it", la velocidad con DFlash baja a 75,4 tok/s. Las diferencias en HumanEval+ y MBPP+ frente al plain cut son borderline (McNemar p = 0,07 y p = 0,06).

## Requisitos de hardware

- VRAM estimada: 8,2 GB a 32K de contexto; 9,8 GB a 128K (medido en DGX Spark).
- GPU recomendadas: NVIDIA DGX Spark (medicion oficial); cualquier GPU con 10 GB o mas de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 10 GB o superiores (RTX 3080 10GB, RTX 4070, RTX 4080, RTX 4090).
- Despliegue: llama.cpp (formato GGUF nativo); compatible con endpoints de inferencia. vLLM, Ollama y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 56,8 tokens/s con una peticion (temperatura 0); 102,5 tokens/s con el helper DFlash2; 75,4 tokens/s con DFlash y ajustes de muestreo por defecto.
- Almacenamiento: el modelo (7,6 GB) y la tabla n-gram (10,7 GB) deben estar accesibles; la tabla permanece en disco y se lee bajo demanda.
- Requiere ademas el fichero `Qwen4-35B-A3B-ngram-table-IQ4_NL.gguf_file` (obligatorio) y opcionalmente `Qwen4-35B-A3B-DFlash2-helper-BF16.gguf` (0,75 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench (de 130) | VRAM 32K | Licencia |
|---|---|---|---|---|---|
| Este repo (poda REAP 25%) | 35B totales / 3B activos | 32K (128K con 9,8 GB) | 86 | 8,2 GB | Apache 2.0 |
| Build anterior 10 GB | 35B / 3B | 32K | 87 | 8,8 GB | Apache 2.0 |
| Unsloth UD-Q4_K_XL sin podar | 35B / 3B | 32K | no ejecutado | 23,1 GB | Apache 2.0 |
| Version 16 GB del autor | 35B / 3B (50% expertos) | no disponible | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- La poda elimina expertos poco usados en texto con codigo; el rendimiento en dominios distintos del codigo no esta evaluado.
- Las mejoras en HumanEval+ y MBPP+ frente al plain cut son borderline (p = 0,07 y p = 0,06) y no se pueden distinguir de la casualidad con confianza estricta.
- El autor no explica la diferencia en MBPP+ frente al build anterior; la fusion del adaptador estaba pensada para reproducir, no para mejorar.
- Requiere la tabla n-gram de 10,7 GB en disco; sin ella el modelo no funciona correctamente.
- Riesgo de respuestas repetitivas: el propio autor incluye `redraw.py` para detectar y reintentar, lo que sugiere degeneracion ocasional en generacion larga.
- Las mediciones de velocidad son de una DGX Spark; en una GPU de 10 GB los numeros diferiran.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No hay informacion sobre sesgos, alucinacion o comportamiento en tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build anterior 10 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Version 16 GB con DFlash: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
