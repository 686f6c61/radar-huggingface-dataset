# loom-draft/bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom

## Resumen

`bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF` (cuantizacion Q4_K_M). No es un modelo nuevo ni un fine-tuning: es un port del GGUF original a la pila de ejecucion Loom de ROCm/hrx-system, orientado a GPUs AMD Strix Halo.

El modelo subyacente es un Qwen de 35B parametros totales con arquitectura MoE y 3B parametros activos por token (segun la nomenclatura A3B), en una variante "uncensored" publicada por bartowski. El paquete esta pensado para servir el modelo con `loom-serve` o Lemonade mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion y una unica peticion concurrente.

Su relevancia es fundamentalmente de infraestructura: demuestra la ejecucion de un MoE de 35B en GPUs de memoria unificada AMD (Strix Halo) con un rendimiento de decodificacion superior a llama.cpp ROCm en un 7-12 % en las mediciones publicadas, aunque con un prefill entre un 76 % y un 78 % mas lento. Es un runtime en estado de borrador (draft), no una version estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Por la nomenclatura del checkpoint (`Qwen4-35B-A3B`) se trata de un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, pero no se dispone de datos sobre numero de capas, dimension de atencion, numero de expertos, tipo de atencion ni mecanismo de routing.

Tampoco hay informacion sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo RLHF, DPO u otro tipo de alineamiento, ni que significa exactamente la etiqueta "Uncensored" en terminos de datos o procedimiento. El paquete Loom en si no modifica los pesos: es un port generado por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime, sin LLM en el bucle de generacion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (limite `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Muestreo (sampling): no determinado.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta optimizado para GPUs de memoria unificada de AMD y se sirve con `loom-serve` o Lemonade, lo que permite ejecutar un MoE de 35B en hardware de consumo sin GPU dedicada NVIDIA.
- Asistente conversacional de contexto largo: con 40.960 tokens por peticion puede mantener conversaciones multi-turno extensas o procesar documentos largos en una sola llamada, aunque con una sola peticion concurrente.
- Procesamiento de documentos de hasta 32k tokens: los benchmarks publicados cubren prefill de documentos de 1k a 32k tokens, por lo que el caso de uso de resumen o extraccion sobre documentos largos es viable, teniendo en cuenta que el prefill es entre un 76 % y un 78 % mas lento que llama.cpp.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar con clientes y SDK existentes de OpenAI sin cambios de codigo, util para entornos de desarrollo y pruebas.
- Evaluacion de la pila Loom: el paquete sirve como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp ROCm en un MoE de 35B, con datos de decode y prefill por longitud de contexto.
- Generacion de texto sin filtros de contenido: la variante "Uncensored" esta orientada a casos donde se requiere menor rechazo de peticiones, aunque no hay documentacion sobre el alcance real de esa modificacion.
- Despliegue en pipelines de investigacion: licencia MIT y formato GGUF facilitan el uso en entornos academicos y de investigacion, con la caveat de que el runtime esta en estado de borrador.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, medida el 2026-12-19):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 46,7 | +7 % |
| Decode tok/s, contexto 2k | 45,8 | +7 % |
| Decode tok/s, contexto 32k | 45,4 | +12 % |
| Prefill tok/s, documento 1k | 244,9 | -76 % |
| Prefill tok/s, documento 2k | 246,0 | -77 % |
| Prefill tok/s, documento 8k | 247,6 | -78 % |
| Prefill tok/s, documento 16k | 252,8 | -77 % |
| Prefill tok/s, documento 32k | 252,6 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 35B en Q4_K_M, lo que tipicamente requiere del orden de 20-22 GB de memoria, pero el dato no esta confirmado en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners AMD DevLab Dispatch (X2-LA03-S01-D04) a 85 W.
- GPU NVIDIA: no se documenta soporte ni rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en equipos AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia comparativa. El paquete no es compatible con vLLM, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: decode de 45,4-46,7 tok/s y prefill de 244,9-252,8 tok/s en Strix Halo a 85 W con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom` | 35B totales / 3B activos | 40.960 tokens | 46,7 tok/s decode, 244,9 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime Loom draft |
| `bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF` | 35B totales / 3B activos | no disponible | referencia llama.cpp ROCm: ~43,6 tok/s decode (inferido del margen +7 %) | MIT (heredada) | Hugging Face, GGUF estandar |
| Otros MoE de ~30-35B (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria fuera del ecosistema Qwen no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 publicado ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp: entre un 76 % y un 78 % por debajo, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento y muestreo no determinados: no se debe asumir su funcionamiento en produccion.
- La variante "Uncensored" implica un filtrado de contenido reducido; no hay documentacion sobre sesgos, riesgos de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no documentados.
- Licencia MIT: permite uso comercial, pero el modelo base puede arrastrar condiciones adicionales no reflejadas en la informacion disponible.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo a 85 W); el rendimiento en otras GPUs no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/bartowski-OpenUncensored_Qwen4-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50516767611
