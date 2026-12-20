# johnlockejrr/Qwen4-35B-A3B-Alembic-v1-Basalt

## Resumen

Qwen4-35B-A3B-Alembic-v1-Basalt es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B-Alembic-v1, un fine-tune de Qwen4-35B-A3B (mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token) especializado en escritura y optimizacion de kernels CUDA y Triton, construccion de sistemas de ML y runtimes de inferencia. Lo publica el usuario johnlockejrr en formato propietario Basalt, pensado para ejecutarse en GPUs NVIDIA Blackwell (arquitectura `sm_120`).

El archivo unico de 34,4 GB (32,0 GiB) integra pesos fusionados, tokenizador, protocolo de chat, torre de vision, el drafter MTP nativo de Qwen y el drafter DFlash 2 de RadixArk, de modo que no hace falta descargar adaptadores ni drafters por separado. La cuantizacion es mixta: expertos enrutados en NVFP4 calibrado con GPTQ, proyecciones densas en INT8, router y proyecciones Gated DeltaNet en BF16, hyper-connections en FP8 E4M3 y una tabla n-gram por capa en IQ4_NL.

Es relevante porque demuestra un flujo completo de fusion de LoRA, calibracion y cuantizacion de baja precision sobre un MoE de 35B para hardware Blackwell, con decodificacion especulativa incluida y soporte de contexto de hasta 1.048.576 tokens. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con Gated DeltaNet, hyper-connections y torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto en Basalt: 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), INT8 (proyecciones densas y cabeza de salida), BF16 (router, alpha/beta de Gated DeltaNet, torre de vision), FP8 E4M3 (hyper-connections), IQ4_NL (tabla n-gram), Q8_0 (embeddings), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, 256 expertos por capa y top-8 por token, segun los datos del empaquetado. Incorpora proyecciones Gated DeltaNet con parametros alpha/beta, hyper-connections con 4 streams y rango 256, y una tabla n-gram por capa de 160.003.584 filas de 128 valores que el modelo consulta usando los ultimos tokens como clave. Tambien incluye una torre de vision y dos drafters para decodificacion especulativa: el MTP nativo de Qwen y DFlash 2 de RadixArk.

El fine-tune Alembic v1 se aplico como un adaptador PEFT con 604 pares de matrices LoRA de rango 64 (`alpha=128`, `rank=64`). La fusion se realizo sobre los pesos BF16 originales de Qwen en FP32 y se redondeo una sola vez a BF16. El adaptador modifica el backbone compartido y deja congelados los expertos enrutados y la torre de vision. La calibracion de la cuantizacion se hizo capa a capa sobre el modelo Alembic fusionado, con 1.737.086 tokens de conversaciones SmolTalk, ejemplos no ingleses de Aya y codigo de Self-OSS-Instruct-SC2; con esas estadisticas se seleccionaron escalas para grupos de 16 pesos y se propago el error de redondeo entre columnas mediante GPTQ.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Escritura y optimizacion de kernels CUDA y Triton, y construccion de sistemas de ML e inferencia (especialidad del fine-tune Alembic).
- Modo de razonamiento con niveles de esfuerzo (bajo para tareas rapidas de codigo, alto para kernels complejos), con etiquetas think.
- Capacidades de vision a traves de la torre de vision incluida en el archivo.
- Decodificacion especulativa integrada con dos drafters (MTP y DFlash 2).
- Servidor con APIs compatibles con OpenAI y Anthropic a traves de Basalt, lo que habilita tool calling y function calling en el formato de esas APIs.
- Contexto largo de hasta 1.048.576 tokens, con opcion de cache KV en INT8.
- Consulta de tabla n-gram por token, leida desde SSD o desde RAM.

## Casos de uso

- Generacion y optimizacion de kernels CUDA/Triton: el fine-tune esta entrenado especificamente para escribir kernels y optimizarlos; se usaria como asistente en un flujo de desarrollo de kernels con nivel de esfuerzo alto de razonamiento.
- Desarrollo de runtimes de inferencia: el modelo conoce detalles de sistemas de ML y runtimes, adecuado para tareas de diseno y depuracion de motores de ejecucion.
- Asistencia de codigo en produccion: servido mediante las APIs compatibles con OpenAI y Anthropic de Basalt, puede integrarse en pipelines existentes sin adaptadores adicionales.
- Analisis de documentos largos: con hasta 1.048.576 tokens de contexto y cache KV en INT8, permite procesar repositorios, logs o documentacion extensa en una sola pasada.
- Tareas con entrada visual: la torre de vision BF16 incluida permite procesar imagenes junto con texto (capturas de codigo, diagramas).
- Despliegue local en GPUs Blackwell: el empaquetado NVFP4/INT8 y la lectura de la tabla n-gram desde SSD o RAM estan pensados para equipos con VRAM limitada y arquitectura `sm_120`.
- Generacion acelerada con decodificacion especulativa: el drafter DFlash 2 por defecto o el MTP nativo reducen la latencia en tareas de codigo repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta release de Basalt. La model card indica explicitamente que los resultados de KernelBench descritos en el informe tecnico de Alembic v1 corresponden al modelo upstream y que esta distribucion no tiene resultados propios de calidad ni de throughput.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell (`sm_120`), requisito del motor Basalt para esta release.
- Tamano del archivo de pesos: 34,4 GB (32,0 GiB).
- VRAM estimada: no disponible de forma explicita; los expertos que no caben en VRAM pueden residir en RAM del sistema.
- Tabla n-gram: 10,7 GiB en IQ4_NL, leida desde SSD por defecto; con `--ple-io ram` requiere unos 11 GiB de RAM libre adicionales.
- Contexto: por defecto 8.192 tokens en Basalt; ajustable con `--max-context` segun memoria disponible; opcion `--kv int8` para reducir la cache KV.
- Despliegue: motor Basalt (MIT), con servidor que expone APIs compatibles con OpenAI y Anthropic. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: DFlash 2 por defecto en GPU unica; `--drafter mtp` para el drafter nativo; `--spec 0` para desactivarla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Alembic-v1-Basalt | 35B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | `.basalt` | Hugging Face, motor Basalt |
| xero0000/Qwen4-35B-Alembic-v1 (upstream) | 35B totales, ~3B activos | no disponible | Apache-2.0 | PEFT/LoRA sobre Qwen | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache-2.0 | no disponible | Hugging Face |

Los tres comparten la misma base y licencia Apache-2.0; la diferencia principal de esta release es la cuantizacion mixta NVFP4/INT8 y el empaquetado para Blackwell con drafters incluidos.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- El formato `.basalt` es propietario y solo funciona con el motor Basalt; no es compatible con safetensors, GGUF ni con los motores habituales.
- Requiere GPUs NVIDIA Blackwell (`sm_120`); no hay soporte documentado para generaciones anteriores.
- La cuantizacion NVFP4/INT8 puede degradar la calidad respecto al modelo BF16 original; no hay evaluaciones publicadas de calidad para esta release.
- En modo de razonamiento, la decodificacion voraz (greedy) puede provocar repeticiones; los autores recomiendan `temperature=0.6`, `top_p=0.95` y `top_k=20`.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de evaluacion de alucinacion.
- El contexto por defecto en Basalt es de 8.192 tokens; usar el maximo de 1.048.576 exige memoria adicional.
- Sin descargas ni likes registrados en el momento de la consulta; es una release comunitaria sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Alembic-v1-Basalt
- Modelo base (Alembic v1): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Web de Basalt: https://basaltllm.com
- Informe tecnico de Alembic v1: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1/blob/main/paper/PAPER.md
- Archivo de pesos: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Alembic-v1-Basalt/resolve/main/Qwen4-35B-A3B-Alembic-v1.basalt
- Checksum SHA-256: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Alembic-v1-Basalt/blob/main/sha256.txt
