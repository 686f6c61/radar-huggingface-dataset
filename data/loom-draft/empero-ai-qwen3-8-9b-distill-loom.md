# loom-draft/empero-ai-Qwen3.8-9B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` es un paquete de inferencia en formato Loom (programas `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-9B-Distill-GGUF` (concretamente el fichero `Qwen3.8-9B-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y su proposito no es aportar pesos nuevos, sino portar un modelo de 9B a un runtime especifico para GPUs AMD (ROCm/hrx-system), con enfasis declarado en el chip Strix Halo.

El interes practico esta en el rendimiento medido: frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, el mismo runner y los mismos prompts, el paquete iguala la decodificacion (39,3 tok/s en prompt corto, 32,5 tok/s tras 32k de contexto) y mejora el prefill entre un 30 % y un 55 % segun la longitud del documento. Es, por tanto, una pieza de evaluacion de runtime mas que un modelo nuevo, y conviene tratarla como borrador experimental.

El estado del proyecto es claramente preliminar: el propio autor lo etiqueta como "draft runtime", indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; los pesos provienen de un GGUF Qwen3.8-9B-Distill) |
| Parametros totales | 9B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset; el servidor de referencia se arranca con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.8-9B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Modelo base | `empero-ai/Qwen3.8-9B-Distill-GGUF` |
| Generador | loom-port, commit `c78994a957` (sin LLM en el bucle) |
| Runtime objetivo | ROCm/hrx-system `4804a0259e`, GPU AMD (medido en Strix Halo) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB reportado por Hugging Face (no refleja el peso real del paquete) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card de este repositorio no describe el modelo en si: documenta exclusivamente el proceso de portado, que consiste en compilar el GGUF original a programas `.loom` mediante la herramienta `loom-port` en el commit `c78994a957`, construida contra ROCm/hrx-system `4804a0259e` con backports de runtime propios.

El detalle tecnico relevante del paquete es la configuracion de ejecucion: `completion_spin_ns=4294967295` activa la espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. Las mediciones de rendimiento se tomaron con esa combinacion. No se aplica decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con rendimiento de decodificacion medido hasta 32k de contexto.
- Procesamiento de prompts largos (prefill) con ventaja medida frente a llama.cpp ROCm en documentos de 1k a 32k tokens.
- Tool calling: no determinado ("not determined" en la tabla de caracteristicas).
- Razonamiento / modo thinking: no determinado ("not determined").
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD: el paquete permite reproducir la comparativa Loom frente a llama.cpp ROCm con identico GGUF, runner y prompts, util para decidir que motor desplegar en hardware AMD antes de comprometerse con una arquitectura de servicio.
- Prototipado de asistentes conversacionales en Strix Halo: con 40.960 tokens de contexto y decodificacion de 32,5-39,3 tok/s, es viable montar un asistente local de un solo usuario para resumen y Q&A sobre documentos extensos.
- Procesamiento de documentos largos (RAG offline): el prefill de 1.254-1.644 tok/s en documentos de 1k a 32k reduce el coste de ingerir contexto largo frente a llama.cpp, lo que favorece cargas de analisis de contratos, informes o expedientes.
- Banco de pruebas de kernels generados: el paquete sirve para ejecutar y auditar los programas `.loom` producidos por loom-port, comparando tokens greedy y log-probs top-5 contra la referencia de llama.cpp.
- Integracion en pipelines internos con cliente HTTP: al exponer una API estilo OpenAI en el puerto 8080, puede conectarse a clientes existentes sin reescribir el codigo de aplicacion, aunque limitado a una peticion concurrente.
- Laboratorio de investigacion sobre portabilidad GGUF: util para estudiar como se traduce un checkpoint cuantizado Q4_K_M a un formato de programas especifico de GPU y que coste de correccion introduce el portado.
- Demo local en Lemonade: via `lemonade pull loom-draft/empero-ai-Qwen3.8-9B-Distill-loom`, una vez que una release de hrx-loom incluya la revision necesaria.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner `X2-LA03-S01-D03`), limite de potencia 85 W, Linux, hrx-loom `loom-serve` del commit `c78994a957` (hrx-system `4804a02`), comparado con llama.cpp ROCm `llamacpp-rocm/b1410` con `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 39,3 | +0 % |
| Decodificacion tok/s, contexto 2k | 38,6 | -1 % |
| Decodificacion tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.611,3 | +55 % |
| Prefill tok/s, documento 2k | 1.644,3 | +52 % |
| Prefill tok/s, documento 8k | 1.574,5 | +45 % |
| Prefill tok/s, documento 16k | 1.474,2 | +40 % |
| Prefill tok/s, documento 32k | 1.254,4 | +30 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; diferencias dentro de ±3 % se consideran empate; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna fila; techo roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, pero el paquete no publica cifra de memoria ni de pool.
- GPU objetivo: AMD con ROCm; las mediciones se hicieron en Strix Halo (APU con memoria unificada) bajo limite de 85 W.
- GPU recomendadas: no disponible. El paquete esta construido contra ROCm/hrx-system y no declara compatibilidad con NVIDIA ni con GPUs AMD discretas concretas.
- Cabe en GPU de consumo: no confirmado; el unico hardware documentado es Strix Halo.
- Opciones de despliegue: `loom-serve` desde hrx-loom (`pipx install "hrx-loom[hf]==0.3.0"`), o compilando `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`; tambien via Lemonade (`lemonade pull`). Las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Flujo de descarga: `loom-fetch huggingface:loom-draft/empero-ai-Qwen3.8-9B-Distill-loom:chat --output=Qwen3.8-9B`.
- Latencia y throughput: 39,3 tok/s de decodificacion en prompt corto, 32,5 tok/s tras 32k de contexto, prefill de 1.254-1.644 tok/s; con concurrencia limitada a 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` | 9B (Q4_K_M) | 40.960 tokens por peticion | 39,3 tok/s decode; hasta 1.644 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom, runtime en borrador |
| `empero-ai/Qwen3.8-9B-Distill-GGUF` (modelo base) | 9B (Q4_K_M) | no disponible | no disponible en la informacion proporcionada | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 9B (Q4_K_M) | 65.536 en la configuracion de prueba | Referencia: decodificacion equivalente, prefill entre un 30 % y un 55 % inferior | no disponible | Runtime estable y ampliamente desplegado |

No se dispone de datos para comparar con otros modelos de 9B de la misma categoria (por ejemplo, variantes Qwen de 8-9B) porque la informacion proporcionada no incluye sus cifras ni la identidad exacta del checkpoint base.

## Limitaciones y advertencias

- Runtime en borrador: las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Correccion sin verificar: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con varios usuarios simultaneos sin escalado horizontal.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, pese a que el modelo original la tiene.
- Tool calling, modo thinking y muestreo sin determinar: no deben asumirse en produccion.
- Limite de salida de 4.096 tokens impuesto por el preset.
- Rendimiento medido con espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en GPU; en entornos con CPU compartida el rendimiento puede degradarse.
- Mediciones tomadas en runners DevLab que cambian entre sesiones, con 3 sesiones por metrica y una sola muestra en la mayoria de las filas; el margen de ruido declarado es de ±3 %.
- Sesgos, riesgo de alucinacion y cobertura idiomatica: no disponibles. La cuantizacion Q4_K_M introduce perdida de precision frente a pesos sin cuantizar.
- Licencia MIT declarada por el publicador del paquete; conviene verificar la licencia del modelo base `empero-ai/Qwen3.8-9B-Distill-GGUF` antes de uso comercial, ya que no aparece en la informacion proporcionada.
- Tamano de repo reportado de 0,0 GB: la cifra de Hugging Face no refleja el peso real del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-9B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (despliegue): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50077905782
- Datos brutos de rendimiento y roofline: `info.json` dentro del repositorio del paquete
