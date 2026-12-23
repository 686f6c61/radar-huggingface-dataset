# loom-draft/unsloth-gemma-3-4b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-4b-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de AMD ROCm, repositorio `ROCm/hrx-system`) que empaqueta el checkpoint GGUF `gemma-3-4b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-4b-it-GGUF`, un modelo Gemma 3 de 4 mil millones de parametros en version instruct y cuantizado en Q4_K_XL. No es un modelo nuevo ni un fine-tune: es una conversion del GGUF original a un formato de programas `.loom` mas una tarjeta `model.json`, generada con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el bucle.

Su relevancia es de infraestructura mas que de modelado: permite servir Gemma 3 4B-it sobre GPUs AMD Strix Halo mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), ofreciendo un rendimiento de decodificacion comparable a llama.cpp ROCm (71,7 tok/s en prompt corto, +0 % frente al mejor llama.cpp; +3 % a 2k y 32k de contexto) a cambio de un prefill entre un 25 % y un 32 % mas lento.

El paquete se publica bajo licencia MIT, con fecha de creacion 2026-12-15 y actualizacion 2026-12-20, y esta marcado explicitamente como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, checkpoint base `unsloth/gemma-3-4b-it-GGUF`); el paquete Loom solo aporta kernels y programas `.loom` |
| Parametros totales | 4B (segun el nombre del checkpoint base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant); no se listan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (tarjeta del preset) derivados de un GGUF Q4_K_XL |
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B instruct, un transformer denso de 4B parametros desarrollado por Google. La model card de este repositorio no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF, DPO u otras etapas de alineamiento; toda esa informacion pertenece a la ficha del modelo original de Google y al GGUF de unsloth, no a este paquete.

Lo especifico de este repositorio es la capa de ejecucion: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin modificar los pesos, junto con un `model.json` que define el preset de servicio (contexto de 40.960 tokens, `max_tokens` de 4.096, un solo slot concurrente). El runtime objetivo es `ROCm/hrx-system` en su revision `cffb8e5e85`, con backports de `loom-port`; el paquete se ha medido con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (pool de memoria preasignado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato instruct (chat multi-turno via `/v1/chat/completions`).
- Razonamiento y matematicas: capacidades heredadas de Gemma 3 4B-it; la model card no aporta evaluaciones propias.
- Generacion de codigo: heredada del modelo base; no se documenta soporte de tool calling en este paquete (marcado como "not applicable").
- Tool calling / function calling: no disponible en este runtime (columna de features: "not applicable").
- Modo razonamiento / thinking: no disponible ("not applicable"); no se expone etiqueta think ni esfuerzo de razonamiento.
- Decodificacion especulativa: no disponible ("not applicable").
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 original si la tiene.
- Entrada/salida de audio: no determinada.
- Muestreo: no determinado (la model card no detalla parametros de sampling expuestos).
- Multilingue: no disponible en la informacion proporcionada.
- Contexto largo: hasta 40.960 tokens por peticion, con rendimiento medido hasta 32k.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar `loom-serve` con `--device=amdgpu://` y exponer el endpoint OpenAI-style para integrarlo en clientes existentes sin cambiar el codigo de aplicacion, aprovechando que el rendimiento de decodificacion iguala a llama.cpp ROCm.
- Asistente de documentacion con contexto largo: el preset admite 40.960 tokens por peticion, lo que permite pasar documentos completos de hasta ~32k tokens con un prefill medido de 1.401 tok/s a 32k; util para resumen y preguntas sobre contratos, informes o codigo de un repositorio mediano.
- Prototipado de aplicaciones de IA en entornos ROCm: usar el paquete como banco de pruebas para validar pipelines de inferencia (clientes HTTP, orquestacion, evaluacion) antes de migrar a un runtime mas maduro, dado que la API es compatible con OpenAI.
- Evaluacion comparativa de motores de inferencia: reproducir el benchmark publicado (decode y prefill a distintas longitudes de contexto frente a llama.cpp ROCm b1413) para decidir que motor usar en produccion sobre hardware AMD.
- Generacion de texto en lote de prompts cortos: con 71,7 tok/s de decodificacion en prompt corto y 4.096 tokens maximos de salida, es adecuado para tareas de clasificacion, extraccion o redaccion breve en un unico flujo secuencial.
- Despliegue integrado con Lemonade: una vez que una release de hrx-loom incluya la revision necesaria, `lemonade pull loom-draft/unsloth-gemma-3-4b-it-loom` permite gestionar el modelo como cualquier otro paquete del catalogo de Lemonade.
- Base para portar otros GGUF a Loom: el flujo `loom-port` documentado aqui sirve de referencia para generar paquetes equivalentes de otros checkpoints cuantizados.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, los mismos prompts y los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Medianas de 3 sesiones; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 67,6 | +3 % |
| Decode tok/s, contexto 32k | 56,4 | +3 % |
| Prefill tok/s, documento 1k | 1.487,1 | -28 % |
| Prefill tok/s, documento 2k | 1.559,2 | -25 % |
| Prefill tok/s, documento 8k | 1.560,5 | -30 % |
| Prefill tok/s, documento 16k | 1.493,8 | -31 % |
| Prefill tok/s, documento 32k | 1.401,1 | -32 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a |

Notas de metodologia relevantes: sin drafting en ninguno de los dos motores (no hay cabeza MTP en el GGUF ni drafter publicado); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno; medicion del 2026-12-20 en runner X2-LA03-S02-D01 con Linux y `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`); fuente: DevLab Dispatch run 50661468931. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La seccion de correctitud del paquete marca como "no evidence" las puertas `kernel_tests`, `golden`, `compare` y `kl` (comparacion de probabilidades frente a una ejecucion f32 del mismo GGUF).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_XL de 4B parametros (del orden de 2,5-3 GB de pesos, estimacion no confirmada en la informacion proporcionada) mas el pool de memoria fijado con `--pool_backing=fixed` y la cache KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- GPU recomendadas: no se documentan otras; el runtime es ROCm (`amdgpu://`), por lo que no hay soporte CUDA documentado en este paquete.
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es hardware de consumo; no hay datos para RTX 4090 u otras GPU NVIDIA porque el runtime es especifico de ROCm.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que las releases publicadas no sirven este paquete y hay que compilar desde el commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-4b-it-loom`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decode de 71,7 tok/s (prompt corto), 67,6 tok/s (2k) y 56,4 tok/s (32k); prefill de 1.401-1.560 tok/s entre 1k y 32k. Con 1 peticion concurrente y 4.096 tokens maximos de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-4b-it-loom` | 4B (Q4_K_XL) | 40.960 tokens (preset Loom) | Decode 71,7 tok/s y prefill ~1.500 tok/s en Strix Halo a 85 W; sin benchmarks de calidad publicados | MIT | Paquete Loom draft; requiere compilar `loom-serve` |
| `unsloth/gemma-3-4b-it-GGUF` (modelo base de este paquete) | 4B | Segun configuracion del runtime; Gemma 3 4B soporta hasta 128k en el modelo original | Mismo GGUF; en llama.cpp ROCm b1413 el prefill es hasta un 32 % mas rapido y el decode similar | MIT (segun este repo) | GGUF estandar, ejecutable en llama.cpp, Ollama y otros |
| llama.cpp ROCm b1413 sirviendo el mismo GGUF | 4B | Configurado con `-c 65536` en el benchmark | Referencia del benchmark: decode igual o hasta 3 % inferior, prefill 25-32 % superior | MIT | Runtime maduro, ampliamente disponible |

No se dispone de datos para comparar con otros modelos de 4B (por ejemplo, Qwen o Llama de tamano equivalente) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`. No es apto para produccion sin ese paso.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantia publicada de que la salida coincida token a token con la implementacion de referencia.
- Sin soporte de imagen: aunque el modelo Gemma 3 original es multimodal, Loom no soporta entrada de imagen en este paquete.
- Sin tool calling ni modo de razonamiento: no se puede usar en flujos de agentes que requieran function calling o etiquetas think.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion por esa via.
- Concurrencia limitada a 1 peticion: no apto para servicios con varios usuarios simultaneos sin escalar instancias.
- Prefill entre un 25 % y un 32 % mas lento que llama.cpp ROCm: penaliza cargas con documentos largos o RAG con muchos tokens de entrada.
- Contexto efectivo limitado a 40.960 tokens por el preset, inferior al maximo del modelo original.
- Hardware restringido a ROCm/AMD Strix Halo; no hay soporte CUDA documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser un modelo de 4B cuantizado en Q4, cabe esperar degradacion respecto al checkpoint en precision completa, pero no hay mediciones que lo cuantifiquen.
- Idiomas soportados no documentados en este repositorio.
- La licencia MIT figura en los metadatos del paquete; conviene verificar las condiciones de uso del modelo Gemma 3 original de Google antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-4b-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50661468931): https://github.com/loom-fun/loom-port/actions/runs/50661468931
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca de ropa Loom, sin relacion con este paquete.
