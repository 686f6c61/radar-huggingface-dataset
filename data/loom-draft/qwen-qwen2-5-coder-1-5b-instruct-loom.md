# loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF` en la cuantizacion Q4_K_M, junto con un fichero `model.json` y programas `.loom` generados con la herramienta `loom-port`. El autor es la organizacion `loom-draft`, vinculada al ecosistema Loom (ROCm/hrx-system), orientado a ejecutar modelos en GPUs AMD, en este caso Strix Halo.

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1.5 mil millones de parametros especializado en generacion de codigo e instrucciones, con 32.768 tokens de contexto. La relevancia de este paquete concreto es que ofrece una via de inferencia alternativa a llama.cpp sobre hardware AMD, con mediciones publicadas de throughput frente a llama.cpp ROCm b1412 en runners Strix Halo a 85 W.

Es un paquete en estado de borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, decoder-only) |
| Parametros totales | 1.5B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: es el GGUF `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` original de Qwen, convertido a un formato de despliegue propietario de Loom mediante `loom-port` (generador automatico, sin LLM en el bucle). La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso con atencion por ventana deslizante y contexto nativo de 32.768 tokens.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la model card proporcionada; esos datos corresponden a la documentacion oficial de Qwen y no aparecen en este repositorio. La innovacion tecnica del paquete es el runtime: kernels generados para AMD (ROCm/hrx-system), servidor compatible con la API `/v1/chat/completions` de OpenAI, y opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto y codigo en el modelo base (Qwen2.5-Coder-1.5B-Instruct).
- Instrucciones conversacionales via API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion.
- Concurrencia: 1 peticion concurrente (segun la tabla de features del autor).
- Maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Tool calling: no determinado por el autor.
- Razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen y audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Autocompletado y asistencia de codigo en editor: el modelo base esta especializado en codigo y el servidor expone una API compatible con OpenAI, por lo que puede conectarse a extensiones de IDE que consuman esa interfaz.
- Generacion de codigo en scripts y pipelines: para tareas de generacion de fragmentos cortos (hasta 4.096 tokens de salida) en entornos con GPU AMD Strix Halo.
- Procesamiento de documentos largos: el contexto de 32.768 tokens permite resumir o extraer informacion de ficheros de hasta ~32k tokens, con throughput de prefill medido de 324,4 tok/s a 32k y 1.204,2 tok/s a 8k.
- Evaluacion comparativa de runtimes: el paquete incluye benchmarks frente a llama.cpp ROCm en el mismo hardware, util para decidir entre motores de inferencia en AMD.
- Prototipado local en equipos con GPU integrada AMD: el modelo Q4_K_M de 1.5B cabe en memoria compartida de Strix Halo y permite inferencia local sin GPU dedicada.
- Pruebas de integracion de API: el endpoint `/v1/chat/completions` con una sola peticion concurrente sirve para validar integraciones de clientes OpenAI antes de pasar a modelos mayores.
- Educacion y experimentacion con runtimes: el paquete documenta el flujo `loom-fetch` / `loom-serve` y la compilacion de `loom-serve` desde fuente, util para aprender el stack Loom.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 167,5 | +6 % |
| Decode tok/s, contexto 2k | 158,1 | +5 % |
| Decode tok/s, contexto 32k | 75,3 | no medido |
| Prefill tok/s, documento 1k | 4.144,2 | -29 % |
| Prefill tok/s, documento 2k | 3.011,8 | -44 % |
| Prefill tok/s, documento 8k | 1.204,2 | -73 % |
| Prefill tok/s, documento 16k | 632,8 | -83 % |
| Prefill tok/s, documento 32k | 324,4 | -88 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: comparacion sin ajuste fino en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa y pool fijo; medicion del 2026-12-20 en runner X2-LA05-S01-D04. El autor indica que el roofline no se calculo. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un GGUF Q4_K_M de 1.5B ocupa del orden de 1 GB de pesos, pero el autor no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (GPU integrada de la serie Ryzen AI Max), unica plataforma medida.
- Cabe en GPU de consumo: si, en GPUs integradas AMD Strix Halo con memoria compartida; no hay datos para NVIDIA ni otras AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom), Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom`), o compilacion desde fuente de loom-port en el commit `85a695125d`.
- Latencia y throughput: ver tabla de benchmarks (decode 167,5 tok/s en prompt corto; prefill 4.144,2 tok/s en 1k; 324,4 tok/s en 32k).
- Nota de despliegue: hrx-loom 0.3.0 y Lemonade publicados no sirven estos programas todavia; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (GGUF) | 1.5B | 32.768 | MIT (Qwen) | Hugging Face, ampliamente soportado | Modelo base de este paquete; funciona en llama.cpp, vLLM, Ollama |
| Este paquete (Loom) | 1.5B | 32.768 | MIT | Hugging Face (121 descargas) | Solo runtime Loom en AMD Strix Halo; draft |
| Otros modelos de codigo ~1.5B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa de calidad frente a otros modelos de codigo de tamano similar no esta disponible en la informacion proporcionada. La unica comparativa publicada es de rendimiento del runtime Loom frente a llama.cpp ROCm sobre el mismo modelo.

## Limitaciones y advertencias

- Paquete en estado de borrador: el autor advierte explicitamente de que hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo; requiere compilar `loom-serve` desde un commit concreto.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que los kernels generados reproduzcan la salida de llama.cpp.
- Rendimiento de prefill inferior a llama.cpp: entre -29 % y -88 % segun longitud del documento; el decode es ligeramente superior (+5 % a +6 %).
- Concurrencia limitada a 1 peticion concurrente, lo que restringe su uso en produccion con multiples usuarios.
- Tool calling y muestreo no determinados por el autor.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado.
- Hardware restringido: solo medido en AMD Strix Halo; no hay datos para otras GPUs.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia (MIT segun los tags); conviene verificar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son los propios de un modelo de 1.5B de codigo.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50630706370): https://github.com/loom-fun/loom-port/actions/runs/50630706370
- `info.json` del paquete: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom/blob/main/info.json
