# loom-draft/ggml-org-Flint-v1.1-loom

## Resumen

Loom-draft/ggml-org-Flint-v1.1-loom no es un modelo de lenguaje original, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `ggml-org/Flint-v1.1-GGUF` (concretamente la cuantizacion `Flint-v1.1-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo Flint-v1.1 sobre GPUs AMD Strix Halo mediante el runtime ROCm/hrx-system.

Su relevancia es de infraestructura mas que de modelado: demuestra un pipeline de portado automatico (`loom-port`, sin LLM en el bucle) que convierte un GGUF estandar en programas ejecutables por Loom, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete es un borrador de runtime: requiere un `loom-serve` compilado desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no lo sirven.

El modelo subyacente es Flint-v1.1 en cuantizacion Q4_K_M, con un contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida segun el preset. El repositorio ocupa 0,1 GB y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Flint-v1.1; el paquete es un port Loom de un GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo Flint-v1.1 ni su proceso de entrenamiento: no se indican numero de parametros, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es la capa de despliegue: el paquete contiene programas `.loom` generados por `loom-port` (commit `c78994a957`) a partir del GGUF `Flint-v1.1-Q4_K_M.gguf` sin modificar, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime de loom-port.

El runtime expone un servidor HTTP con endpoint compatible con OpenAI, soporte de un unico flujo concurrente, un preset de `max_tokens` de 4.096 y opciones de arranque como `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens segun el preset.
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento o modo thinking: no determinado (no se mencionan etiquetas think).
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Idiomas: no disponibles.

## Casos de uso

- Servicio local de chat sobre AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una APU Strix Halo usando `loom-serve`, util para prototipos de asistentes conversacionales en hardware de escritorio sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.258,8 tok/s en documentos de 32k, es adecuado para resumir o responder preguntas sobre documentos extensos en local.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts, tal como hace la model card.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/ggml-org-Flint-v1.1-loom`, de modo que encaja en flujos de despliegue gestionado una vez el runtime publicado soporte el commit requerido.
- Experimentacion con portado automatico de GGUF: util para desarrolladores que quieran validar el pipeline `loom-port` sobre un checkpoint Q4_K_M concreto.
- Inferencia de baja concurrencia en entornos de desarrollo: con 1 peticion concurrente y 65,6 tok/s de decode en prompt corto, es apto para uso interactivo individual, no para cargas multi-usuario.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D05), limite de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 65,6 | +7 % |
| Decode tok/s, contexto 2k | 61,7 | +5 % |
| Decode tok/s, contexto 32k | 43,0 | -10 % |
| Prefill tok/s, documento 1k | 1.711,9 | +6 % |
| Prefill tok/s, documento 2k | 1.747,2 | +12 % |
| Prefill tok/s, documento 8k | 1.706,4 | +6 % |
| Prefill tok/s, documento 16k | 1.461,0 | +1 % |
| Prefill tok/s, documento 32k | 1.258,8 | +0 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: medianas de 3 sesiones, sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen dentro de +-3 % considerado empate. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,1 GB, lo que sugiere un modelo pequeno en Q4_K_M, pero no se confirma el tamano en memoria.
- GPU objetivo: AMD Strix Halo (APU), con runtime ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado especificamente para el runtime Loom sobre AMD.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port) o Lemonade (`lemonade pull`), con la salvedad de que hrx-loom 0.3.0 publicado aun no sirve estos programas.
- Throughput medido: 65,6 tok/s de decode en prompt corto y 1.711,9 tok/s de prefill en documento de 1k sobre Strix Halo a 85 W.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Flint-v1.1-loom | no disponible | 40.960 | 65,6 tok/s decode (Strix Halo) | MIT | Hugging Face, runtime Loom en borrador |
| ggml-org/Flint-v1.1-GGUF (modelo base) | no disponible | no disponible | referencia de llama.cpp | no disponible | Hugging Face |
| llama.cpp ROCm b1410 sirviendo el mismo GGUF | no disponible | 65.536 configurado | hasta +10 % en decode a 32k frente a Loom | no disponible | open source |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto.
- Concurrencia limitada a 1 peticion simultanea.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence".
- Decodificacion especulativa no disponible (sin cabecera MTP ni drafter para este modelo).
- Tool calling, razonamiento y muestreo figuran como "no determinado", por lo que no deben asumirse en produccion.
- Sin datos de idiomas soportados ni de sesgos o alucinacion del modelo subyacente.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-10 %).
- Los runners de medicion varian entre sesiones, lo que introduce variabilidad en las cifras.
- Licencia MIT declarada en el paquete; las condiciones del modelo base Flint-v1.1 no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50080663972
