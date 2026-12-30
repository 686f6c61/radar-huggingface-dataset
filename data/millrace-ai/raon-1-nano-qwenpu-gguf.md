# millrace-ai/Raon-1-nano-QwenPU-GGUF

## Resumen

Raon-1-nano-QwenPU-GGUF es una variante de investigacion del modelo Raon-1 nano de KRAFTON, publicada por millrace-ai (proyecto independiente de Tim Osterhus). Consiste en un fichero GGUF cuantizado en Q4_K_M que incrusta un procesador RISC-V de 32 bits con operaciones vectoriales dentro del grafo nativo de prediccion multi-token (MTP) del modelo. Las 23 tensores del bloque MTP 24 implementan el procesador compilado en lugar del bloque de borrador especulativo preentrenado.

El objetivo es demostrar que un modelo pequeno puede ejecutar codigo real sobre un procesador simulado dentro de su propio fichero de pesos: el invitado stories260K llego a HALT con codigo de salida 0 tras 37.080 retiradas y genero la linea exacta `Once upon a\n`. Es relevante porque reduce los requisitos de hardware de la demo original de QwenPU (40 GB) a 8 GB de VRAM en una GTX 1080, manteniendo paridad bit a bit con el modelo base en los puntos de control registrados.

Se trata de un artefacto de investigacion reproducibilidad, no de un modelo para produccion. La distribucion del modelo mantiene los terminos Apache-2.0 de Raon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Raon-1 nano con grafo MTP nativo modificado (bloque MTP 24 sustituido por procesador RISC-V compilado) |
| Parametros totales | No disponible (HF cuenta ~5,78 mil millones de elementos de tensor almacenados, incluyendo relleno y pesos compilados; el Q4_K_M_MTP original contiene ~3,19 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (Q4_K_M_MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4.225.760.128 bytes; SHA-256 `175f5d86395febe04ac97baf85d506fc8a53043cea44b8e1381c0bd83ebf5f9f`) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON Raon-1 nano Q4_K_M_MTP GGUF. La modificacion preserva la cuantizacion original de los pesos del modelo de lenguaje y amplia los FFN de texto hasta 28.672 filas. En el bloque MTP 24, 23 tensores implementan el procesador compilado en lugar del bloque de borrador especulativo. El grafo calcula direcciones del invitado, aritmetica, saltos y valores de escritura.

El lanzador de Windows usa el build fijado de KRAFTON llama.cpp (`b6626358828007d0140d42399705b73bb7a6444b`) para cargar el ELF invitado stories260K, realimentar el ganador del tied-head y la fila oculta, aplicar operaciones de cache y entregar la salida estandar del invitado al contexto de texto normal de Raon.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; el modelo es un port de peso, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline_tag `text-generation`, tag `conversational`).
- Ejecucion de un procesador RISC-V de 32 bits con operaciones vectoriales compilado dentro del grafo MTP.
- Carga y ejecucion de codigo invitado ELF (demostrado con stories260K).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en llama.cpp con soporte CUDA en Windows.
- Paridad bit a bit con Raon original en frontera de estado de texto, fila oculta y logits (259.840 logits).
- Tool calling, agentes y razonamiento multi-paso: no disponible.
- Vision, audio: no disponible.
- Multilingue: no disponible.

## Casos de uso

- Reproduccion del experimento QwenPU sobre hardware consumer: cargar el GGUF en llama.cpp con un lanzador compatible y ejecutar el invitado stories260K en una GTX 1080 (8 GiB), validando las retiradas y la salida canonica.
- Investigacion sobre co-diseno entre inferencia de LLM y simulacion de CPU: usar el grafo MTP como sustrato de computo para estudiar estimacion de MTP y decodificacion especulativa.
- Validacion de ports de cuantizacion: comprobar paridad bit a bit de logits y estado de texto frente al modelo base en fronteras registradas.
- Pruebas de reproducibilidad de builds: reconstruir el GGUF y los sidecars de perfil byte a byte en un checkout limpio de Windows y ejecutar el fixture CUDA acotado.
- Docencia y demostracion: mostrar un proceso RISC-V operando dentro de los pesos de un LLM con fines divulgativos, usando el guion de reproduccion fijado.
- Base para desarrollos derivados: partir de este GGUF como referencia para experimentos de portar otros invitados o emuladores al grafo MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento publicados son de ejecucion del invitado:

| Metrica | Valor |
|---|---|
| Hardware | Windows 10 Pro, NVIDIA GTX 1080 8 GiB, CUDA 12.4 |
| Retiradas del invitado | 37.080 hasta HALT (codigo de salida 0) |
| Registros canonicos reconstruidos | 150.405, coincidentes con el interprete QwenPU fijado |
| Salida generada | `Once upon a\n` (12 bytes) |
| Tiempo de ejecucion del invitado | 14 h 21 min 54 s + 4 min 22 s de preparacion y sembrado |
| Comprobaciones de texto aparcadas | 37.082 aprobadas |
| Logits verificados | 259.840, coincidencia bit a bit |

## Requisitos de hardware

- VRAM estimada: ~4,2 GB de pesos en Q4_K_M; la demo original de QwenPU requeria 40 GB para cargar modelo y procesador juntos, y la demo solo de procesador cabia en 24 GB; este port ejecuto el invitado en 8 GiB.
- GPU recomendada: NVIDIA GTX 1080 8 GiB (hardware nativo de captura, CUDA 12.4); otras GPUs CUDA con al menos 8 GB no se han validado en la informacion disponible.
- GPU consumer: si, en GTX 1080 8 GiB segun el autor; no disponible para otras.
- Despliegue: llama.cpp con el build fijado de KRAFTON (`b6626358828007d0140d42399705b73bb7a6444b`) y el lanzador de investigacion de Windows. vLLM, Ollama y TGI no estan confirmados como soportados en la informacion disponible.
- Latencia y throughput: 14 h 21 min 54 s para la ejecucion completa del invitado en GTX 1080; no hay metricas de tokens/s del modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Base / origen | Formato | Licencia | Notas |
|---|---|---|---|---|
| Raon-1-nano-QwenPU-GGUF (este) | KRAFTON Raon-1 nano + QwenPU | GGUF Q4_K_M_MTP | Apache-2.0 | Procesador RISC-V en MTP; demo en 8 GiB |
| KRAFTON/Raon-1-nano-gguf | KRAFTON | GGUF Q4_K_M_MTP | Apache-2.0 | Modelo base sin port QwenPU |
| QwenPU original | Divyansh Agrawal | no disponible | no disponible | Requeria 40 GB con modelo + procesador; 24 GB solo procesador |

## Limitaciones y advertencias

- Modelo de investigacion (tag `research`), no pensado para produccion ni para atencion al usuario generica.
- La ejecucion del invitado es extremadamente lenta: ~14,4 horas en una GTX 1080 para una salida de 12 bytes.
- Depende de un build fijado de llama.cpp de KRAFTON y de un lanzador de Windows; la reproducibilidad exige seguir el guia fijado.
- El recuento de parametros de HF (~5,78 mil millones) incluye relleno y pesos compilados; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay datos de sesgos, alucinacion ni idiomas soportados en la informacion disponible; la capacidad conversacional del modelo no esta evaluada mas alla de las pruebas de paridad.
- La licencia Apache-2.0 se mantiene para la distribucion del modelo; la distribucion de codigo fuente documenta las licencias de los componentes (QwenPU, stories260K, KRAFTON/GPL).
- Solo se ha validado CUDA en Windows; otros backends no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/Raon-1-nano-QwenPU-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Repositorio fuente: https://github.com/tim-osterhus/qwenpu-raon
- Guia de reproduccion en Windows: https://github.com/tim-osterhus/qwenpu-raon/blob/main/docs/REPRODUCE-WINDOWS.md
- Indice de evidencias: https://github.com/tim-osterhus/qwenpu-raon/tree/main/evidence
- Recibo de terminal CUDA: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/story-cuda-terminal.json
- Recibo de paridad de texto: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/story-cuda-text-parity.json
- Recibo de build limpio: https://github.com/tim-osterhus/qwenpu-raon/blob/main/evidence/clean-windows-build.json
- QwenPU: https://github.com/divagr18/QwenPU/tree/6e2767aaa59b69ea03300c0a5199d7b36debbe50
- Runtime llama.cpp fijado: https://github.com/krafton-ai/llama.cpp/tree/b6626358828007d0140d42399705b73bb7a6444b
- stories260K: https://huggingface.co/karpathy/tinyllamas/tree/0bd21da7698eaf29a0d7de3992de8a46ef624add/stories260K
- Autor: https://timosterhus.com/
