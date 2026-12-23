# loom-draft/bartowski-Qwen_Qwen3-0.6B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y un fichero `model.json`) generado a partir del checkpoint GGUF `bartowski/Qwen_Qwen3-0.6B-GGUF`, en concreto de la cuantizacion `Qwen_Qwen3-0.6B-Q4_K_M.gguf`. El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba. El paquete lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle de generacion.

El interes de esta publicacion no esta en el modelo en si, sino en el runtime: Loom es un stack de ejecucion para GPUs AMD (en concreto Strix Halo, con ROCm) que compila los kernels del modelo a partir del GGUF sin modificarlo. La model card incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con ventajas de entre el 8 % y el 14 % en decodificacion a contexto corto y 2k, y una caida del 11 % a 32k.

Se trata de un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde el mismo commit de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. Ademas, las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B); paquete de ejecucion Loom sobre GGUF |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para este checkpoint concreto; esa informacion corresponde a la model card original de Qwen3 y no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el propio runtime Loom: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF sin modificarlo, y `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`). El paquete se sirve con un preset propio y soporta un maximo de 4.096 tokens de salida (`max_tokens` del preset) y una unica peticion concurrente. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. Tampoco aplican razonamiento con esfuerzo configurable, entrada de imagen ni entrada o salida de audio.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos de hasta 32k.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens por respuesta (limite del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Sampling: no determinado en la model card.
- Capacidades multimodales (imagen, audio): no aplicables en este paquete.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Evaluacion de rendimiento de runtimes AMD: el paquete sirve para medir throughput de decodificacion y prefill de Loom frente a llama.cpp ROCm sobre Strix Halo a 85 W, con datos publicados de 296,3 tok/s en decodificacion corta y 44,7 tok/s a 32k de contexto.
- Pruebas de integracion con API compatible con OpenAI: al exponer `/v1/chat/completions`, permite validar clientes y pipelines existentes contra un backend Loom sin cambiar el codigo de aplicacion.
- Prototipado de asistentes conversacionales ligeros: con 0,6B de parametros y Q4_K_M, el modelo cabe holgadamente en memoria y responde con baja latencia en contextos cortos, adecuado para demos y entornos de desarrollo.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido alcanza 8.879,3 tok/s con documentos de 1k y 3.116,3 tok/s con 32k, lo que permite resumir o extraer informacion de documentos largos en un solo paso.
- Validacion de kernels generados: las puertas `kernel_tests`, `golden`, `compare` y `kl` definidas en la model card permiten comprobar la correccion numerica del runtime frente a la referencia de llama.cpp antes de llevar el paquete a produccion.
- Banco de pruebas para desarrollo de `loom-port`: al ser un paquete generado automaticamente a partir de un GGUF conocido, sirve como caso de regresion para nuevas revisiones del generador y de `hrx-system`.
- Despliegue en equipos con GPU AMD integrada: el objetivo declarado es Strix Halo, por lo que encaja en estaciones de trabajo y portatiles con esa plataforma donde no hay GPU NVIDIA disponible.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (AMD DevLab Dispatch Strix Halo, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismos prompts; mediana de 6 sesiones; Loom con espera activa `completion_spin_ns=4294967295`):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 296,3 | +8 % |
| Decodificacion tok/s, contexto 2k | 239,2 | +14 % |
| Decodificacion tok/s, contexto 32k | 44,7 | -11 % |
| Prefill tok/s, documento 1k | 8.879,3 | -30 % |
| Prefill tok/s, documento 2k | 9.066,8 | -25 % |
| Prefill tok/s, documento 8k | 5.672,3 | -29 % |
| Prefill tok/s, documento 16k | 4.420,3 | -8 % |
| Prefill tok/s, documento 32k | 3.116,3 | +8 % |
| 4 streams, decodificacion agregada | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: los runners difieren entre sesiones; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; llama.cpp se ejecuta con `-ngl 99 -cram 0 -c 65536 -np 1`; no se hizo barrido de ajuste en ninguno de los dos motores; el roofline no se calculo. Medicion del 2026-12-19 en un runner X2-LA03-S01-D02 con Linux, `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 0,6B, por lo que el peso en memoria es de unos pocos cientos de MB, aunque la model card no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (ROCm), con `--device=amdgpu://`; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no hay datos publicados para NVIDIA ni para GPU de consumo; el paquete esta orientado a AMD.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque se recomienda compilar desde `loom-port` commit `85a695125d`) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-0.6B-loom`), con la advertencia de que la version publicada de Lemonade todavia no sirve estos programas.
- Opciones de memoria: `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.
- Latencia y throughput: 296,3 tok/s de decodificacion en contexto corto, 239,2 tok/s a 2k y 44,7 tok/s a 32k; prefill entre 3.116,3 y 9.066,8 tok/s segun el tamano del documento.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3-0.6B-loom` | 0,6B | 32.768 | Loom (AMD) | MIT | Publicado en HF, estado borrador |
| `bartowski/Qwen_Qwen3-0.6B-GGUF` | 0,6B | 32.768 (segun modelo base) | llama.cpp, Ollama y otros | MIT | Publicado en HF |
| Qwen3-0.6B (original) | 0,6B | 32.768 (segun modelo base) | safetensors, vLLM, TGI | MIT | Publicado en HF |

La diferencia entre estas tres opciones no esta en el modelo, que es el mismo, sino en el formato y el runtime: el paquete Loom solo anade valor si el objetivo es ejecutar sobre GPU AMD con el stack Loom; para cualquier otro entorno, el GGUF de bartowski o los pesos originales de Qwen3 son la via directa. No se dispone de comparativas de calidad (benchmarks) entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` con backports de runtime; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia, y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento inferior en prefill: entre un 25 % y un 30 % por debajo del mejor llama.cpp en documentos de 1k, 2k y 8k, y un 11 % por debajo en decodificacion a 32k.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para tareas de generacion larga.
- Tool calling, razonamiento y sampling figuran como "not determined" en la model card; no deben asumirse en produccion.
- Sin soporte multimodal: no aplican imagen ni audio.
- Modelo de 0,6B: la capacidad de razonamiento y de codigo es limitada en comparacion con modelos de mayor tamano; no hay benchmarks de calidad publicados que permitan cuantificarlo.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; son riesgos inherentes a modelos de este tamano.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (`hrx-loom`, `loom-port`, ROCm) cuyas condiciones deben revisarse por separado.
- Los resultados de rendimiento se midieron en runners concretos y pueden variar entre sesiones y equipos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50536861156
