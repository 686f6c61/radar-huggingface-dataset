# loom-draft/ggml-org-gemma-3-4b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-4b-it-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` y una tarjeta `model.json` generados a partir del checkpoint GGUF sin modificar `ggml-org/gemma-3-4b-it-GGUF` (concretamente la cuantizacion `gemma-3-4b-it-Q4_K_M.gguf`), mediante la herramienta `loom-port` en su commit `85a695125d`, sin intervencion de un LLM en el proceso de generacion.

El modelo subyacente es Gemma 3 4B instruct, un transformer denso de aproximadamente 4.000 millones de parametros con ventana de contexto de 40.960 tokens por peticion segun la configuracion incluida en el paquete. Su relevancia radica en que permite ejecutar ese checkpoint en GPUs AMD Strix Halo a traves de `loom-serve` o Lemonade, con un rendimiento de decodificacion declarado ligeramente superior a llama.cpp ROCm en contextos largos (hasta +4 % a 32k tokens), aunque con prefill entre un 15 % y un 23 % mas lento.

Se trata de un paquete en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia sin compilar `loom-serve` desde el commit indicado. El repositorio tiene 91 descargas, 0 likes y un tamano declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 3 4B instruct); el paquete es un runtime Loom, no una arquitectura nueva |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Gemma 3 4B); no se detalla en la informacion disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-3-4b-it-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: reutiliza el checkpoint GGUF de `ggml-org/gemma-3-4b-it-GGUF` sin modificar y lo traduce a programas `.loom` mediante `loom-port`. La arquitectura efectiva es la del modelo base Gemma 3 4B instruct, un transformer denso; no se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica relevante esta en el runtime: los programas `.loom` se generan con `loom-port` contra ROCm/hrx-system `cffb8e5e85`, con backports de runtime propios, y se sirven con `loom-serve`. El paquete permite dos ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling / function calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento o modo "thinking": no aplicable; no se mencionan etiquetas think.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene.
- Entrada o salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: desplegar `loom-serve --model=gemma-3-4b-it` con el endpoint `/v1/chat/completions` permite exponer un asistente conversacional en la propia maquina con 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens y un prefill de 1.571 a 1.739 tokens/s entre 1k y 32k documentos lo hacen viable para resumir o consultar documentos extensos en un equipo Strix Halo.
- Integracion en Lemonade: `lemonade pull loom-draft/ggml-org-gemma-3-4b-it-loom` permite gestionar el paquete desde Lemonade, aunque la version publicada 0.3.0 aun no puede servirlo sin el `loom-serve` recompilado.
- Evaluacion de rendimiento de runtimes AMD: el paquete incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en decodificacion y prefill, util para decidir entre motores en hardware Strix Halo.
- Pruebas de inferencia en entornos con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que esperan la API de OpenAI sin adaptadores adicionales.
- Experimentacion con el ecosistema Loom: el paquete sirve como referencia de como `loom-port` genera programas `.loom` desde un GGUF, util para quien trabaje en el runtime o en portar otros checkpoints.
- Generacion de texto de un solo flujo con latencia controlada: la decodificacion medida es de 72,1 tokens/s en prompt corto y 57,5 tokens/s a 32k de contexto, adecuada para asistencia interactiva de un unico usuario.

## Benchmarks y rendimiento

Mediciones declaradas en la model card sobre runners AMD DevLab Dispatch Strix Halo al limite de 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` usando el mismo GGUF, los mismos prompts y los mismos runners. llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`. Los valores son la mediana de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 72,1 | +1 % |
| Decodificacion, contexto de 2k | 69,0 | +3 % |
| Decodificacion, contexto de 32k | 57,5 | +4 % |
| Prefill, documento de 1k | 1.685,9 | -16 % |
| Prefill, documento de 2k | 1.771,0 | -15 % |
| Prefill, documento de 8k | 1.739,4 | -20 % |
| Prefill, documento de 16k | 1.691,8 | -21 % |
| Prefill, documento de 32k | 1.571,5 | -23 % |
| 4 flujos, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Notas metodologicas: un margen dentro de +-3 % se considera empate; el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %; no se hizo barrido de ajuste en ningun motor; Loom se sirvio con espera activa (`completion_spin_ns=4294967295`). Medicion realizada el 2026-12-20 en un runner X2-LA03-S02-D01, Linux, con `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`. La roofline no se calculo. Los datos brutos estan en `info.json` y en la ejecucion de DevLab Dispatch 50554631669.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de aproximadamente 4B, por lo que el peso ronda los 2,5-3 GB, pero la informacion no da la cifra exacta del paquete.
- GPU objetivo documentada: AMD Strix Halo, en runners AMD DevLab Dispatch al limite de 85 W.
- GPU recomendadas: no se listan otras GPU; el runtime es AMD (ROCm/hrx-system).
- Cabida en GPU de consumo: no disponible; la unica plataforma medida es Strix Halo (APU con memoria unificada).
- Opciones de despliegue: `loom-serve` (desde `hrx-loom[hf]==0.3.0` o compilado desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decodificacion de 72,1 tokens/s en prompt corto, 69,0 a 2k de contexto y 57,5 a 32k; prefill entre 1.571,5 y 1.771,0 tokens/s segun longitud del documento.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-3-4b-it-loom` (este paquete, runtime Loom) | ~4B (Gemma 3 4B) | 40.960 tokens | Decodificacion 57,5-72,1 tok/s; prefill 1.571-1.771 tok/s en Strix Halo | MIT | Paquete `.loom` en Hugging Face; requiere `loom-serve` compilado desde `loom-port 85a695125d` |
| `ggml-org/gemma-3-4b-it-GGUF` (modelo base, mismo GGUF) | ~4B | No disponible en la informacion | Referencia de comparacion en las mediciones (llama.cpp ROCm) | No disponible en la informacion | GGUF en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | ~4B | 65.536 configurado (`-c 65536`) | Decodificacion hasta un 4 % por debajo de Loom; prefill entre un 15 % y un 23 % por encima de Loom | No disponible en la informacion | Runtime llama.cpp |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctividad no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con varios usuarios.
- Salida maxima de 4.096 tokens por peticion segun el preset.
- Sin soporte de tool calling ni de razonamiento/thinking en Loom, lo que descarta flujos de agentes que dependan de function calling.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tiene; audio y muestreo sin determinar.
- Prefill entre un 15 % y un 23 % mas lento que llama.cpp, lo que penaliza cargas con documentos muy largos.
- Mediciones realizadas en un unico tipo de hardware (AMD Strix Halo, 85 W) y con runners que varian entre sesiones; no hay datos para otras GPU.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete; conviene revisar tambien los terminos del modelo base Gemma 3 y del GGUF de origen antes de un uso comercial.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50554631669
- Datos brutos de rendimiento: `info.json` dentro del repositorio del paquete
