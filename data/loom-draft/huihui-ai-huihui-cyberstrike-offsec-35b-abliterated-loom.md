# loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom

## Resumen

Loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF` (concretamente el fichero `Huihui-CyberStrike-OffSec-35B-abliterated-Q8_0.gguf`). No es un modelo nuevo: es un artefacto de empaquetado que permite ejecutar ese GGUF de 35B parametros sobre GPUs AMD mediante el runtime hrx-loom (ROCm/hrx-system).

El modelo subyacente pertenece a la familia CyberStrike-OffSec de huihui-ai, una variante "abliterated" (sin rechazos) orientada a tareas de seguridad ofensiva. El paquete esta pensado para hardware AMD Strix Halo y para el ecosistema Loom/Lemonade, con una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia actual es acotada pero tecnica: demuestra la portabilidad de un GGUF de 35B a un runtime propio de AMD con mejoras de throughput frente a llama.cpp ROCm (hasta +16 % en prefill de 2k tokens segun las mediciones del autor), aunque se trata de un runtime en estado de borrador ("draft runtime") que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF de 35B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom); llama.cpp configurado con `-c 65536` |
| Tipos de cuantizacion | Q8_0 (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El checkpoint subyacente es `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF`, una variante "abliterated" de la familia CyberStrike-OffSec de huihui-ai, que en la practica implica un ajuste fino que elimina los mecanismos de rechazo del modelo original. No se han publicado en esta ficha datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, dirigidos al runtime hrx-loom (ROCm/hrx-system, commit `cffb8e5e85`). El paquete incluye un preset con `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), ajustes usados en las mediciones de rendimiento.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion; limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de runtimes AMD: el paquete sirve para medir rendimiento de hrx-loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware (Strix Halo), con metricas de decode y prefill ya publicadas.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion y un prefill medido de 1.124,8 tok/s a 32k, es adecuado para analisis de documentos extensos en una unica pasada.
- Investigacion en seguridad ofensiva: el modelo base es una variante "abliterated" de CyberStrike-OffSec, pensada para tareas de pentesting y analisis de seguridad; el paquete permite ejecutarlo en GPUs AMD sin depender de CUDA.
- Desarrollo de integraciones con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes que hablen ese protocolo sin cambios de codigo.
- Pruebas de portabilidad de GGUF: util para validar el flujo `loom-fetch` / `loom-serve` sobre checkpoints de 35B en Q8_0 antes de adoptar el runtime en produccion.
- Prototipado local en Strix Halo: con 55,7 tok/s de decode en prompt corto y 54,0 tok/s a 2k de contexto, es viable para asistentes interactivos de baja concurrencia en equipos con esa GPU.

## Benchmarks y rendimiento

Mediciones del autor del paquete frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD DevLab Dispatch Strix Halo (limite de 85 W), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 55,7 | +6 % |
| Decode tok/s, contexto 2k | 54,0 | +4 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1246,0 | +4 % |
| Prefill tok/s, documento 2k | 1510,0 | +16 % |
| Prefill tok/s, documento 8k | 1520,9 | +13 % |
| Prefill tok/s, documento 16k | 1347,7 | +9 % |
| Prefill tok/s, documento 32k | 1124,8 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 3 sesiones (4 streams: mediana no registrada); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; ruido del mismo runner estimado en +/-3 %. Medicion del 2026-12-20 en runner X2-LA03-S01-D06. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un GGUF Q8_0 de 35B requiere del orden de 35 GB o mas de memoria, pero el dato exacto no se ha publicado en esta ficha.
- GPU objetivo: AMD Strix Halo (mediciones realizadas en AMD DevLab Dispatch Strix Halo, limite de 85 W).
- Compatibilidad con GPU consumer: no disponible; el paquete esta dirigido a `amdgpu://` via ROCm, no a CUDA.
- Despliegue: `lemonade pull loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom`, o bien `pipx install "hrx-loom[hf]==0.3.0"` con `loom-fetch` y `loom-serve`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 55,7 tok/s de decode en prompt corto, 54,0 tok/s a 2k de contexto, prefill entre 1.124,8 y 1.520,9 tok/s segun longitud (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF | 35B | no disponible | referencia frente a la que se mide | MIT (segun este repo) | GGUF en Hugging Face |
| Este paquete (Loom) | 35B | 40.960 tokens | +3 % a +16 % en prefill y +4 % a +6 % en decode frente a llama.cpp ROCm | MIT | `.loom` en Hugging Face |
| llama.cpp ROCm b1412 (motor) | n/a | 65.536 (`-c 65536`) | linea base de comparacion | n/a | software libre |

No se dispone de datos de otros modelos de 35B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no los pueden servir las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente y salida maxima de 4.096 tokens, lo que restringe su uso en produccion con carga paralela.
- Sin soporte de imagen en Loom, aunque el modelo original si la soporta.
- Tool calling, razonamiento y muestreo no determinados: no se puede asumir su funcionamiento en integraciones de agentes.
- El modelo base es una variante "abliterated" orientada a seguridad ofensiva: presenta riesgo elevado de generar contenido que otros modelos rechazarian; conviene evaluar el cumplimiento legal y de politica antes de desplegarlo.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo o tasas de alucinacion para este checkpoint.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Repositorio con 59 descargas y 0 likes; tamano del repo reportado como 0,0 GB, lo que sugiere que los pesos no estan alojados en este repositorio sino resueltos por `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50564486610
