# loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom

## Resumen

`loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom` es un paquete de ejecucion para AMD Loom (`.loom` programs y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF`, en concreto el archivo `Qwen4-35B-A3B-UD-Q4_K_M-abliterated-00001-of-00002.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle de generacion.

El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos (arquitectura MoE, segun la nomenclatura A3B), en una variante "abliterated" (sin mecanismos de rechazo) y cuantizado en UD-Q4_K_M. El paquete Loom anade la capa de ejecucion especifica para GPU AMD Strix Halo (APU con memoria unificada), con un servidor compatible con la API de OpenAI en `/v1/chat/completions`.

Su relevancia es acotada y experimental: es un runtime en estado de borrador ("draft runtime") que no funciona todavia con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde el commit indicado. Los datos de rendimiento publicados muestran un decode de ~47 tok/s en Strix Halo a 85 W, con un prefill de ~250 tok/s, muy por debajo de llama.cpp en prefill (-75 % a -78 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para Loom) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo la nomenclatura del nombre (`Qwen4-35B-A3B`) indica un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La variante "abliterated" implica una modificacion de los pesos para eliminar los comportamientos de rechazo del modelo original, aunque no se documenta el metodo exacto ni el dataset empleado.

El paquete Loom en si no modifica el checkpoint GGUF: es un envoltorio de ejecucion generado por `loom-port` que compila kernels especificos para AMD Strix Halo (ROCm/hrx-system). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo base. El paquete Loom soporta un maximo de 4096 tokens de salida (preset `max_tokens`) y 1 peticion concurrente.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Tool calling: estado no determinado en la tarjeta del modelo.
- Razonamiento / modo thinking: estado no determinado.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no soportada por Loom, aunque el modelo upstream la tiene.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta disenado para ejecutar el modelo en APUs AMD con memoria unificada mediante Loom, sin necesidad de GPU discreta. Adecuado para entornos de desarrollo donde se quiera un modelo de 35B MoE en hardware de consumo.
- Prototipado de aplicaciones con API OpenAI: el servidor expone `/v1/chat/completions`, lo que permite sustituir directamente un endpoint OpenAI por el local en scripts y clientes existentes.
- Procesamiento de documentos largos: con 40.960 tokens de contexto, el modelo puede analizar documentos extensos en una sola peticion, aunque el prefill es lento (~250 tok/s, lo que supone ~160 s para un documento de 40k tokens).
- Experimentacion con modelos "abliterated": util para investigacion sobre comportamiento de modelos sin mecanismos de rechazo, en un entorno controlado y local.
- Evaluacion comparativa de runtimes: el paquete incluye metricas frente a llama.cpp ROCm, por lo que sirve para estudiar diferencias de rendimiento entre motores en Strix Halo.
- Generacion de codigo y texto en un solo flujo: el modelo base Qwen4 es de proposito general, pero el paquete Loom no declara soporte verificado de tool calling ni modo thinking, por lo que su uso en pipelines de CI/CD o agentes no esta garantizado.
- Chat interactivo de baja concurrencia: con 1 peticion concurrente y ~47 tok/s de decode, es adecuado para uso individual, no para servicio multiusuario.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento de inferencia en AMD Strix Halo (DevLab Dispatch runner X2-LA03-S04-D07, limite de 85 W, Linux), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,4 | +8 % |
| Decode tok/s, contexto 2k | 46,7 | +9 % |
| Decode tok/s, contexto 32k | 46,1 | +14 % |
| Prefill tok/s, documento 1k | 250,0 | -75 % |
| Prefill tok/s, documento 2k | 251,2 | -77 % |
| Prefill tok/s, documento 8k | 249,2 | -78 % |
| Prefill tok/s, documento 16k | 254,6 | -77 % |
| Prefill tok/s, documento 32k | 254,4 | -77 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, mismo GGUF y mismos prompts en ambos motores, sin ajuste fino de parametros. Cada motor cargado una vez para las filas de 1 stream. La medicion se realizo el 2026-12-20. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un GGUF UD-Q4_K_M de un modelo de 35B, se estima en torno a 20-22 GB de memoria, aunque no se proporciona cifra oficial. En Strix Halo la memoria es unificada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware validado en la tarjeta.
- Compatibilidad con GPU de consumo: no hay datos para NVIDIA/AMD discretas; el paquete Loom es especifico de AMD Strix Halo (ROCm/hrx-system).
- Opciones de despliegue: `loom-serve` (desde `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. No se menciona soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~47 tok/s de decode (casi constante entre prompt corto y 32k de contexto) y ~250 tok/s de prefill en Strix Halo a 85 W, con 1 peticion concurrente.
- Nota critica: el runtime publicado (hrx-loom 0.3.0 y Lemonade) no puede servir este paquete todavia; hay que compilar `loom-serve` desde el commit indicado con Bazel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom | 35B totales / 3B activos (MoE) | 40.960 | MIT | Paquete Loom para Strix Halo | Runtime en estado de borrador; prefill lento vs llama.cpp |
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 35B totales / 3B activos (MoE) | no disponible | MIT | GGUF para llama.cpp y otros motores | Modelo base sin el envoltorio Loom; soporta vision segun la tarjeta de Loom |
| llama.cpp ROCm (motor, no modelo) | no aplica | 65.536 (configuracion `-c 65536`) | MIT | Multiplataforma | Referencia de rendimiento: prefill 4x mas rapido, decode 8-14 % mas lento |

No se dispone de datos de modelos comparables de la misma categoria (Qwen4 35B-A3B) fuera del ecosistema Qwen, por lo que la comparativa se limita al modelo base y al motor de referencia.

## Limitaciones y advertencias

- Runtime en estado de borrador: no funciona con hrx-loom 0.3.0 ni con Lemonade publicados; requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Correctness sin evidencia: las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la tarjeta, por lo que no hay garantia de equivalencia numerica con llama.cpp.
- Prefill muy lento: entre un 75 % y un 78 % por debajo de llama.cpp ROCm en todas las longitudes de documento (1k a 32k tokens), lo que penaliza el procesamiento de prompts largos.
- Concurrencia limitada a 1 peticion simultanea.
- Vision no soportada por Loom aunque el modelo upstream la tiene.
- Tool calling, modo thinking y sampling no determinados: no aptos para pipelines de agentes o function calling sin validacion previa.
- Variante "abliterated": los mecanismos de rechazo han sido eliminados, lo que incrementa el riesgo de contenido inapropiado o danino; no recomendada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no declarados.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del modelo base (MIT segun la tarjeta).
- Hardware especifico: validado solo en AMD Strix Halo; no hay datos de funcionamiento en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom
- Modelo base GGUF: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50627590876
