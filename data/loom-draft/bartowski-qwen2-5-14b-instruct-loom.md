# loom-draft/bartowski-Qwen2.5-14B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-14B-Instruct-loom` es un paquete de despliegue para el runtime **Loom** (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen2.5-14B-Instruct-GGUF` en concreto la cuantizacion `Qwen2.5-14B-Instruct-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es una conversion de formato generada automaticamente con la herramienta `loom-port`, que produce programas `.loom` y una tarjeta `model.json` para servir el modelo con `loom-serve` o con Lemonade.

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parametros de Alibaba Qwen, con 32.768 tokens de contexto por peticion y licencia MIT. La relevancia de este repositorio concreto es que ofrece una via de ejecucion optimizada para GPUs AMD Strix Halo (APUs con memoria unificada), con mediciones publicadas frente a llama.cpp ROCm en el mismo hardware.

Se trata de un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), segun el modelo base |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer denso de 14B parametros entrenado por Alibaba Qwen. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5 y no se reproducen en este repositorio.

La innovacion tecnica de este paquete no esta en los pesos sino en el runtime: `loom-port` (commit `85a695125d`) genera kernels y programas `.loom` a partir del GGUF original sin modificar, orientados a GPUs AMD via ROCm/hrx-system (commit `cffb8e5e85`). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta 1 peticion concurrente, un maximo de 4.096 tokens de salida (preset `max_tokens`) y 32.768 tokens de contexto. Incluye opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificacion especulativa: el GGUF no tiene cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional e instrucciones (hereda las capacidades de Qwen2.5-14B-Instruct: razonamiento, codigo, matematicas y multilingueismo segun el modelo base).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 32.768 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Maximo de 4.096 tokens de salida por defecto.
- Tool calling / function calling: no determinado en la tarjeta ("not determined").
- Razonamiento con modo thinking: no aplica (el modelo base no es de razonamiento).
- Entrada de imagen: no aplica. Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Muestreo: no determinado ("not determined").

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete permite servir Qwen2.5-14B-Instruct en Q4_K_M con `loom-serve` sobre ROCm, sin GPU dedicada, gracias a la memoria unificada de Strix Halo y a la ventana de 32.768 tokens.
- Procesamiento de documentos largos (hasta ~32k tokens): la tarjeta reporta 12,8 tok/s de decodificacion con 32k de contexto, un +94 % frente al mejor backend de llama.cpp en el mismo hardware, lo que lo hace adecuado para resumen y Q&A sobre documentos extensos.
- Sustitucion de llama.cpp en pipelines ROCm existentes: al exponer una API OpenAI-compatible, se puede conectar a clientes y frameworks que ya hablan `/v1/chat/completions` sin cambiar el codigo de aplicacion.
- Evaluacion del runtime Loom en fase de borrador: util para desarrolladores que quieran medir el rendimiento de los kernels generados por `loom-port` frente a llama.cpp ROCm/Vulkan en tareas de prefill y decode.
- Generacion de codigo y asistencia tecnica en local: hereda las capacidades de Qwen2.5-14B-Instruct en codigo y matematicas, con cuantizacion Q4_K_M que reduce la huella de memoria a ~9-10 GB de pesos.
- Prototipado de agentes de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida por defecto, es adecuado para flujos secuenciales de un solo usuario (no para servidores multi-cliente).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D06), limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 23,9 | -2 % |
| Decode tok/s, contexto 2k | 22,8 | +4 % |
| Decode tok/s, contexto 32k | 12,8 | +94 % |
| Prefill tok/s, documento 1k | 389,7 | -45 % |
| Prefill tok/s, documento 2k | 247,8 | -64 % |
| Prefill tok/s, documento 8k | 325,8 | -45 % |
| Prefill tok/s, documento 16k | 274,4 | -44 % |
| Prefill tok/s, documento 32k | 219,6 | -38 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la tarjeta.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint Q4_K_M de un modelo de 14B ocupa aproximadamente 9-10 GB de pesos; con 32k de contexto el consumo total de memoria es mayor (la tarjeta no da la cifra exacta).
- Hardware medido: AMD Strix Halo (APU con memoria unificada), a 85 W de limite de potencia.
- GPU recomendadas: el paquete esta orientado a AMD via ROCm (Strix Halo en las mediciones). No hay datos para NVIDIA ni para GPUs AMD discretas.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos de RTX 4090 u otras consumer.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que hace falta compilar desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-14B-Instruct-loom`, con la misma advertencia de version), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: ver tabla de benchmarks (23,9 tok/s decode en prompt corto, 12,8 tok/s a 32k; prefill entre 219,6 y 389,7 tok/s segun longitud del documento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-14B-Instruct-loom` | 14B denso | 32.768 | Decode 23,9 tok/s (corto), 12,8 tok/s (32k) en Strix Halo | MIT | Paquete Loom (borrador), GGUF Q4_K_M |
| `bartowski/Qwen2.5-14B-Instruct-GGUF` | 14B denso | 32.768 | Mismo modelo, mismo GGUF; sirve con llama.cpp | MIT | GGUF, ampliamente disponible |
| Qwen2.5-14B-Instruct (original) | 14B denso | 32.768 | Modelo de referencia de Alibaba | MIT (segun el paquete) | Pesos originales en Hugging Face |

La diferencia entre las tres opciones es el runtime y el formato de empaquetado, no los pesos: el paquete Loom rinde mejor en decode a contexto largo (+94 % a 32k) pero peor en prefill (-38 % a -64 %) frente a llama.cpp ROCm en el mismo hardware.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y muestreo no determinados: no se ha verificado el soporte de function calling ni los parametros de muestreo.
- Concurrencia limitada a 1 peticion: no apto para servidores multi-cliente sin escalado externo.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- Rendimiento en prefill inferior a llama.cpp ROCm (-38 % a -64 %): penaliza cargas con prompts muy largos.
- Mediciones en un unico tipo de hardware (Strix Halo, 85 W) y con runners que difieren entre sesiones; no hay datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan los del modelo base Qwen2.5-14B-Instruct.
- Licencia MIT: permite uso comercial segun los terminos del modelo base, pero conviene verificar la licencia original de Qwen2.5-14B-Instruct antes de produccion.
- Tamano del repo reportado como 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos o que la metadata es incompleta; verificar antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-14B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50534105568
