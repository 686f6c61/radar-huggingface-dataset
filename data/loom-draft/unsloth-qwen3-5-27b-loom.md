# loom-draft/unsloth-Qwen3.5-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-27B-loom` es un paquete de despliegue para AMD Loom (formato `.loom` con programas y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `unsloth/Qwen3.5-27B-GGUF`, en su variante `Qwen3.5-27B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es un port generado automaticamente con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system, pensado para ejecutarse en GPU AMD Strix Halo (APU con memoria unificada).

El interes practico del paquete es de infraestructura mas que de modelado: permite servir el GGUF de Qwen3.5-27B en el runtime Loom con una API compatible con OpenAI (`/v1/chat/completions`), y el autor publica una comparativa medida frente a llama.cpp ROCm en runners de AMD DevLab Dispatch a 85 W. El modelo subyacente es un transformer denso de 27.000 millones de parametros con capacidad multimodal de entrada de imagen en su version original, aunque Loom no soporta imagen.

Se trata de un borrador de runtime ("draft runtime"): los programas se generaron contra una revision concreta de hrx-system y no los sirven ni hrx-loom 0.3.0 publicado ni Lemonade sin recompilar `loom-serve`. El repositorio ocupa 0.0 GB y tiene 89 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-27B); el paquete es un port a runtime Loom |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE, segun la denominacion del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Pipeline HF | image-text-to-text (heredado del modelo base; Loom no soporta imagen) |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: es un port del GGUF `Qwen3.5-27B-UD-Q4_K_XL.gguf` de Unsloth, generado con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime. La arquitectura efectiva es la del modelo Qwen3.5-27B en cuantizacion Q4_K_XL, ejecutada mediante kernels generados para el runtime Loom sobre AMD Strix Halo. No se documentan en la informacion disponible datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del modelo subyente mas alla de lo que indica su nombre.

En el plano de runtime, el paquete define un preset con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa no aplica: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida de hasta 4.096 tokens.
- Procesamiento de prompts largos (prefill medido hasta 32k tokens).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo original la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.

## Casos de uso

- Inferencia local en equipos con APU AMD Strix Halo: el paquete esta construido especificamente para estos runners (memoria unificada, limite de 85 W), de modo que se puede servir un modelo de 27B en Q4 sin GPU discreta de gran VRAM.
- Asistente de chat con contexto largo en local: con 40.960 tokens por peticion se pueden mantener conversaciones multi-turno o adjuntar documentos extensos (hasta ~32k tokens) en un flujo de trabajo de escritorio.
- Procesamiento de documentos largos por lotes: el prefill medido (257-408 tok/s segun longitud) permite analizar documentos de 1k a 32k tokens en un servidor personal o estacion de trabajo, por ejemplo para resumenes o extraccion de informacion.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y datos frente a llama.cpp ROCm, por lo que sirve para reproducir benchmarks de decodificacion y prefill en el mismo hardware y decidir que motor desplegar.
- Integracion en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar a librerias y frameworks que ya hablan con la API de OpenAI sin adaptadores propios, util en prototipos internos.
- Desarrollo de kernels y portabilidad: al ser un draft runtime generado automaticamente, es un caso de prueba para validar `loom-serve` recien compilado y kernels generados antes de adoptar una version estable de hrx-loom.
- Backend de generacion de codigo o texto en entornos sin conectividad: un modelo de 27B cuantizado en Q4 ejecutado localmente permite tareas de autocompletado y redaccion tecnica sin enviar datos a la nube.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen frente al mejor llama.cpp entre ROCm y Vulkan; ±3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,6 | +1 % |
| Decode tok/s, contexto 2k | 12,4 | +1 % |
| Decode tok/s, contexto 32k | 10,4 | -5 % |
| Prefill tok/s, documento 1k | 407,2 | +20 % |
| Prefill tok/s, documento 2k | 408,0 | +17 % |
| Prefill tok/s, documento 8k | 387,5 | +10 % |
| Prefill tok/s, documento 16k | 346,2 | +2 % |
| Prefill tok/s, documento 32k | 257,3 | -18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Condiciones: llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin drafting en ninguno de los dos motores; Loom cronometrado por el cliente y llama.cpp por su servidor. El roofline no se calculo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es un Q4_K_XL de 27B (del orden de 15-17 GB de pesos) y el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch (por ejemplo `X2-LA03-S03-D06`) con limite de 85 W.
- GPU NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system y no se documenta soporte CUDA.
- Cabida en GPU de consumo: no disponible; no hay datos para RTX 4090 ni similares.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-27B-loom`), o `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decodificacion de 10,4-12,6 tok/s y prefill de 257-408 tok/s segun longitud de contexto en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-27B-loom | 27B (Q4_K_XL) | 40.960 tokens por peticion | 12,6 tok/s decode corto; 407 tok/s prefill 1k (Strix Halo, 85 W) | MIT | Paquete `.loom` en HF; requiere runtime draft |
| unsloth/Qwen3.5-27B-GGUF | 27B (varias cuantizaciones GGUF) | no disponible | no disponible en la informacion | no disponible | GGUF estandar, ejecutable en llama.cpp |
| llama.cpp ROCm b1413 sirviendo el mismo GGUF | 27B (Q4_K_XL) | 65.536 tokens (`-c 65536`) | Referencia de la comparativa: Loom +1 % en decode corto, -18 % en prefill 32k | MIT (del paquete) | Runtime estable y ampliamente usado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de hrx-system y no los sirven hrx-loom 0.3.0 publicado ni Lemonade; hay que recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la implementacion de referencia de llama.cpp.
- Sin soporte de imagen en Loom, aunque el modelo base es image-text-to-text.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion.
- Concurrencia de 1 peticion: no apto para servir a multiples usuarios simultaneos sin cambiar el preset.
- Limite de salida de 4.096 tokens por peticion en el preset publicado.
- Rendimiento inferior a llama.cpp en prefill de 32k (-18 %) y en decode con contexto de 32k (-5 %).
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base Qwen3.5-27B antes de uso comercial.
- Repositorio con 0.0 GB de tamano declarado y 89 descargas: comprobar la integridad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-27B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50674329206
