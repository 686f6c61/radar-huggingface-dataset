# loom-draft/bartowski-Qwen2.5-32B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen2.5-32B-Instruct-GGUF`, en concreto la cuantizacion `Qwen2.5-32B-Instruct-Q4_K_M.gguf`. El autor del paquete es `loom-draft` y lo genera con la herramienta `loom-port` (sin bucle de LLM), orientada al runtime Loom de ROCm/hrx-system sobre GPUs AMD, con foco declarado en Strix Halo.

El interes practico es la comparativa de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware: Loom iguala la decodificacion en contexto corto (11,1 tok/s frente a un margen de -1 %) y mejora un 71 % en decodificacion con 32k de contexto (7,2 tok/s), aunque pierde entre un 44 % y un 61 % en prefill. Es relevante ahora porque demuestra una via alternativa de inferencia para modelos de 32B en hardware AMD con memoria unificada, y porque documenta de forma transparente las limitaciones del runtime (paquete en estado de borrador, sin evidencia de los tests de correccion).

El modelo subyacente es Qwen2.5-32B-Instruct, un transformer denso de 32.500 millones de parametros con 32.768 tokens de contexto y licencia MIT, servido aqui a traves de una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-32B-Instruct); empaquetado como paquete Loom sobre GGUF |
| Parametros totales | 32B (modelo base Qwen2.5-32B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles (no declarados en la model card del paquete) |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-32B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Tool calling | no determinado |
| Razonamiento / thinking | no aplicable |
| Decodificacion especulativa | no aplicable (sin cabezal MTP en el GGUF ni drafter publicado) |
| Entrada de imagen / audio | no aplicable |

## Arquitectura y entrenamiento

El modelo base es el transformer denso Qwen2.5-32B-Instruct de Alibaba Qwen, del que este repositorio no aporta informacion de entrenamiento: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El paquete Loom tampoco modifica los pesos, por lo que la arquitectura, el entrenamiento y las capacidades son exactamente los del checkpoint GGUF original de `bartowski`.

La aportacion tecnica de este repositorio es el runtime: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El servidor `loom-serve` expone una API compatible con OpenAI y permite dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa la espera activa para completados de GPU (consume CPU mientras hay trabajo en vuelo) y que es la configuracion usada en las mediciones de rendimiento, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No hay decodificacion especulativa porque el GGUF no incluye cabezal MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato chat mediante `/v1/chat/completions` con esquema OpenAI.
- Contexto de 32.768 tokens por peticion, con hasta 4.096 tokens de salida segun el preset.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-32B-Instruct (no verificados de forma independiente en este paquete).
- Tool calling / function calling: no determinado en la model card del paquete.
- Agentes y razonamiento multi-paso: no determinado; la concurrencia de 1 peticion y la ausencia de modo thinking limitan el uso como agente paralelo.
- Capacidades multilingues: no disponibles (idiomas no declarados en el paquete).
- Capacidades especiales: sin modo thinking, sin vision, sin audio y sin decodificacion especulativa (marcadas como no aplicables).

## Casos de uso

- Inferencia local de un 32B en AMD Strix Halo: el paquete permite servir Qwen2.5-32B-Instruct en cuantizacion Q4_K_M sobre un APU con memoria unificada, un escenario donde cargar 32B en VRAM dedicada es inviable. Es el caso de uso principal declarado por el autor.
- Documentos largos con contexto de 32k: la mejora del 71 % en decodificacion a 32k de contexto frente a llama.cpp ROCm lo hace adecuado para resumenes y preguntas sobre documentos extensos, aunque el prefill es mas lento (110,8 tok/s a 32k).
- Asistente de codigo en estaciones de trabajo AMD: el modelo base Qwen2.5-32B-Instruct es fuerte en generacion de codigo y el paquete expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores.
- Chat multi-turno de un solo usuario: con 1 peticion concurrente y 32k de contexto, encaja en uso interactivo individual (asistente personal, analisis de textos) mas que en servicio multiusuario.
- Prototipado y evaluacion de runtimes: util para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF, el mismo runner y los mismos prompts, con metodologia documentada (mediana de 3 sesiones).
- Integracion mediante Lemonade: el paquete se puede desplegar con `lemonade pull` o con `loom-fetch` + `loom-serve`, lo que facilita pruebas en pipelines de investigacion sobre hardware AMD.
- Evaluacion de cuantizacion Q4_K_M en produccion: sirve para medir el impacto de la cuantizacion de 4 bits en un 32B antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D08), limite de potencia de 85 W, Linux, comparado con llama.cpp ROCm `llamacpp-rocm/b1408` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 11,1 | -1 % |
| Decodificacion tok/s, contexto 2k | 10,6 | +1 % |
| Decodificacion tok/s, contexto 32k | 7,2 | +71 % |
| Prefill tok/s, documento 1k | 157,8 | -50 % |
| Prefill tok/s, documento 2k | 120,6 | -61 % |
| Prefill tok/s, documento 8k | 142,5 | -49 % |
| Prefill tok/s, documento 16k | 127,6 | -48 % |
| Prefill tok/s, documento 32k | 110,8 | -44 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: Loom servido con espera activa (`completion_spin_ns=4294967295`), llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; mediana de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto); sin barrido de ajustes en ninguno de los dos motores; sin drafting en las filas de un stream; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100`; medido el 2026-12-15. El margen dentro de +-3 % se considera empate. No se calculo el techo roofline. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un 32B ocupa del orden de 18-20 GB de pesos, mas la memoria del pool de KV cache para 32k de contexto.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas en la model card; el runtime es ROCm/hrx-system, por lo que requiere GPU AMD.
- Compatibilidad con GPU de consumo: no hay datos para RTX 4090 ni para GPUs NVIDIA; el paquete esta orientado a `amdgpu://` y no documenta soporte fuera de ROCm.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Nota de version: los programas se generaron con loom-port `40c6eb6cf9` y hrx-loom 0.3.0 publicado no puede servirlos todavia; hay que compilar `loom-serve` desde ese mismo commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 11,1 tok/s en decodificacion con prompt corto y 7,2 tok/s a 32k de contexto; prefill entre 110,8 y 157,8 tok/s segun el tamano del documento (Strix Halo a 85 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct (GGUF Q4_K_M, llama.cpp ROCm) | 32B | 32.768 | Mejor prefill (-44 % a -61 % frente a Loom), peor decodificacion a 32k (-71 % frente a Loom) | MIT | Amplia, via llama.cpp |
| Qwen2.5-32B-Instruct-loom (este paquete) | 32B | 32.768 | 11,1 tok/s decodificacion corta; 7,2 tok/s a 32k; prefill 110,8-157,8 tok/s | MIT | Paquete en estado de borrador, solo runtime Loom |
| Qwen2.5-Coder-32B-Instruct | 32B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 (no confirmado en la informacion disponible) | no disponible |

La comparativa relevante es de motor, no de modelo: mismo GGUF y mismo hardware, Loom gana en decodificacion con contexto largo y pierde en prefill. No se dispone de datos de modelos comparables de otros tamanos o familias en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador: la model card indica explicitamente que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit de loom-port indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay verificacion publicada de que las salidas coincidan con la implementacion de referencia de llama.cpp ni con la matematica exacta del modelo.
- Rendimiento de prefill inferior a llama.cpp entre un 44 % y un 61 %, lo que penaliza cargas con prompts largos (RAG, analisis de documentos extensos).
- Concurrencia de 1 peticion: no apto para servicio multiusuario sin escalado horizontal.
- Tool calling y muestreo marcados como "not determined": no se debe asumir soporte de function calling en produccion.
- Sin decodificacion especulativa (no hay cabezal MTP en el GGUF ni drafter publicado), lo que limita el throughput maximo.
- Dependencia de hardware AMD y de ROCm; no hay datos de funcionamiento en NVIDIA ni en CPU.
- Riesgo de alucinacion y sesgos: no evaluados en este paquete; son los heredados del modelo base Qwen2.5-32B-Instruct, sin documentacion adicional aqui.
- Idiomas soportados no declarados en el paquete.
- La licencia MIT del paquete no exime de verificar los terminos del modelo base y de la cuantizacion de origen.
- Repositorio con 1 descarga y 0 likes: no hay comunidad ni soporte contrastado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-32B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 49486095273): https://github.com/loom-fun/loom-port/actions/runs/49486095273
- Fichero de metricas: https://huggingface.co/loom-draft/bartowski-Qwen2.5-32B-Instruct-loom/blob/main/info.json
