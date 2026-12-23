# loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `unsloth/Qwen2.5-VL-7B-Instruct-GGUF`, en su variante `UD-Q4_K_XL`. No es un modelo nuevo ni un fine-tune: es un artefacto de compilacion que traduce el GGUF original a programas ejecutables sobre el runtime ROCm `hrx-system`, orientado a GPUs AMD Strix Halo (APUs con memoria unificada).

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un modelo multimodal de 7.000 millones de parametros de la familia Qwen2.5-VL de Alibaba, con arquitectura transformer y vision encoder integrado. En este paquete, sin embargo, la entrada de imagen no esta soportada por el runtime Loom: solo se expone la ruta de texto a traves de una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero concreta: demuestra la viabilidad de servir modelos GGUF de 7B en hardware AMD Strix Halo con un runtime alternativo a llama.cpp, con ventajas de decodificacion en contextos largos (hasta +29 % a 32k tokens) a costa de un prefill notablemente mas lento. Es un artefacto en estado de borrador ("draft runtime"), con 144 descargas y sin evidencia publicada de tests de correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-VL, con vision encoder; no expuesto en Loom) |
| Parametros totales | 7B (heredados del checkpoint base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base, Qwen2.5-VL-7B-Instruct, es un transformer decoder-only con un encoder de vision acoplado, entrenado por Alibaba sobre datos multimodales (texto e imagen) con etapas de ajuste supervisado e instruccion. Los detalles exactos de numero de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

El paquete Loom no modifica los pesos: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF `Qwen2.5-VL-7B-Instruct-UD-Q4_K_XL.gguf` sin intervencion de un LLM en el bucle. El runtime se compila contra ROCm/`hrx-system` (commit `cffb8e5e85`) con backports propios de loom-port. La innovacion tecnica relevante no esta en el modelo sino en el runtime: espera activa de completions en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que se reserva por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas exactos no disponibles en la ficha).
- Razonamiento y respuesta conversacional multi-turno dentro de una ventana de 40.960 tokens.
- Codigo y matematicas: capacidades heredadas de Qwen2.5-VL-7B-Instruct, no verificadas en este paquete.
- Tool calling / function calling: no aplicable segun la model card del paquete Loom.
- Modo de razonamiento o "thinking": no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Muestreo (sampling): no determinado.
- API HTTP compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.

## Casos de uso

- Asistente conversacional local en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes existentes sin adaptadores.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, es adecuado para resumir o responder preguntas sobre documentos extensos, aunque el prefill a 16k-32k es lento (290,9 y 157,5 tok/s respectivamente), por lo que conviene limitar el tamano del documento.
- Evaluacion de runtimes alternativos a llama.cpp en hardware AMD: el paquete incluye benchmarks comparativos y es util como banco de pruebas para medir decodificacion y prefill en Strix Halo.
- Prototipado de aplicaciones de chat en un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida lo hacen apto para uso individual, no para servicios multiusuario.
- Generacion de texto y codigo en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm en Strix Halo, permite disponer de un modelo de 7B cuantizado en equipos con memoria unificada.
- Integracion en pipelines de desarrollo con Lemonade: `lemonade pull loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` permite desplegar el modelo con un solo comando para pruebas de integracion.

## Benchmarks y rendimiento

Los datos publicados comparan el runtime Loom con llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 46,3 | +1 % |
| Decode tok/s, contexto 2k | 44,4 | +3 % |
| Decode tok/s, contexto 32k | 27,7 | +29 % |
| Prefill tok/s, documento 1k | 1206,4 | -13 % |
| Prefill tok/s, documento 2k | 1030,8 | -27 % |
| Prefill tok/s, documento 8k | 501,8 | -61 % |
| Prefill tok/s, documento 16k | 290,9 | -75 % |
| Prefill tok/s, documento 32k | 157,5 | -83 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF cuantizado UD-Q4_K_XL de 7B, que en la practica ocupa del orden de 4-5 GB de pesos, mas el pool de memoria fijo reservado por el preset.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch (X2-LA03-S03-D02) bajo Linux.
- GPU NVIDIA: no soportada por este paquete; el runtime es ROCm/`hrx-system`.
- Cabe en GPU de consumo: si, en equipos con APU AMD Strix Halo; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: 46,3 tok/s de decode en prompt corto, 27,7 tok/s a 32k de contexto, 1206,4 tok/s de prefill a 1k y 157,5 tok/s a 32k (Strix Halo, 85 W, espera activa).
- Nota: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` | 7B | 40.960 | Loom (GGUF empaquetado) | MIT | Runtime ROCm para Strix Halo, solo texto, 1 peticion concurrente |
| `unsloth/Qwen2.5-VL-7B-Instruct-GGUF` | 7B | 32.768 (nativo Qwen2.5-VL) | GGUF | MIT | Mismo checkpoint sin empaquetar; sirve con llama.cpp y soporta vision |
| Qwen2.5-VL-7B-Instruct (original Alibaba) | 7B | 32.768 | safetensors | MIT (según el paquete) | Modelo upstream con vision; requiere vLLM/TGI/transformers |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre el mismo GGUF | 7B | 65.536 configurado (`-c 65536`) | GGUF | MIT | Referencia de rendimiento en los benchmarks; prefill mas rapido, decode mas lento en contexto largo |

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un runtime no publicado; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit `85a695125d`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo upstream es multimodal, Loom no soporta entrada de imagen.
- Sin tool calling ni modo de razonamiento: no aplicable en este paquete.
- Concurrencia limitada a 1 peticion y maximo de 4.096 tokens de salida.
- Prefill lento en contextos largos: entre -61 % y -83 % frente a llama.cpp a partir de 8k tokens, lo que penaliza el procesamiento de documentos extensos.
- Riesgo de alucinacion: inherente a un modelo de 7B cuantizado a Q4; no se han publicado evaluaciones de calidad.
- Sesgos e idiomas: no hay informacion sobre sesgos conocidos ni sobre los idiomas soportados en este paquete.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base de Qwen2.5-VL antes de uso comercial.
- Hardware restringido: solo AMD Strix Halo bajo ROCm; no hay soporte para NVIDIA ni para GPUs consumer de otras familias.
- El modelo se publico el 2026-12-15 y se actualizo el 2026-12-20; con 144 descargas y 0 likes, el ecosistema de usuarios es minimo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50667702145): https://github.com/loom-fun/loom-port/actions/runs/50667702145
