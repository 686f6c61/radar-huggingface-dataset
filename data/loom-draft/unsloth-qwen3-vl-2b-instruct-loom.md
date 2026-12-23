# loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez de Qwen3-VL-2B-Instruct de Alibaba. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino ofrecer una via de ejecucion optimizada para GPUs AMD, en concreto el APU Strix Halo, mediante el runtime `hrx-loom` y el generador `loom-port`.

El interes practico del paquete es el rendimiento medido frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware: entre un 4 % y un 19 % mas de velocidad de prefill y hasta un 8 % mas de decodificacion en contextos cortos y de 2k tokens, con una perdida del 10 % en decodificacion a 32k. Sin embargo, la propia model card lo etiqueta como runtime en borrador: no funciona con la version publicada de hrx-loom 0.3.0 ni con Lemonade, y requiere compilar `loom-serve` desde un commit concreto de loom-port.

El modelo subyacente es un vision-language de 2B parametros con licencia MIT. Es importante senalar que la implementacion de Loom no expone la entrada de imagen: el paquete sirve unicamente como modelo de texto, pese a que el modelo original si es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL-2B-Instruct; transformer multimodal en origen) |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza el checkpoint GGUF `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf` de Unsloth sin modificarlo. La model card no documenta la arquitectura interna del modelo base, el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; toda esa informacion corresponde al modelo original Qwen3-VL-2B-Instruct y no aparece en la informacion disponible.

La innovacion tecnica del paquete es el propio runtime Loom: `loom-port` genera programas `.loom` a partir del GGUF (sin LLM en el bucle) y `loom-serve` los ejecuta sobre ROCm/hrx-system. La model card describe dos ajustes relevantes de ejecucion: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: no soportada por Loom, aunque el modelo original Qwen3-VL-2B-Instruct si la admite.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento o modo thinking: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Concurrencia: 1 peticion simultanea.
- Limite de salida: 4.096 tokens (`max_tokens` del preset).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete esta optimizado para ese hardware y ofrece 148,7 tok/s de decodificacion en prompt corto, adecuado para chat interactivo con baja latencia percibida.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill de 2.564,8 tok/s a 32k y los 40.960 tokens de contexto permiten resumir o extraer informacion de contratos, informes o articulos extensos en una sola peticion.
- Clasificacion y extraccion de informacion por lotes: con prefill de 5.575,6 tok/s en documentos de 1k, es viable procesar volumenes moderados de textos cortos en pipelines offline.
- Prototipado de aplicaciones LLM con API OpenAI: el endpoint `/v1/chat/completions` permite reutilizar SDKs existentes sin adaptar el codigo cliente.
- Evaluacion de rendimiento de runtimes AMD: el paquete sirve como banco de pruebas reproducible frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- Asistente de codigo o texto de baja huella: al ser un modelo de 2B en Q4_K_XL, cabe en memoria unificada de APUs y sirve para autocompletado o borradores donde no se requiere maxima calidad.
- No es adecuado para tareas que requieran vision, tool calling verificado o mas de una peticion concurrente, segun las limitaciones documentadas.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, mismo runner y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 148,7 | +5 % |
| Decode tok/s, contexto 2k | 129,5 | +8 % |
| Decode tok/s, contexto 32k | 38,7 | -10 % |
| Prefill tok/s, documento 1k | 5.575,6 | +10 % |
| Prefill tok/s, documento 2k | 5.747,2 | +14 % |
| Prefill tok/s, documento 8k | 4.153,2 | +4 % |
| Prefill tok/s, documento 16k | 3.331,6 | +11 % |
| Prefill tok/s, documento 32k | 2.564,8 | +19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card tampoco incluye resultados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`): todas figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_XL de 2B, por lo que el peso de los pesos ronda el orden de 1,5-2 GB y debe sumarse la memoria del pool fijo y la cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas.
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB de VRAM o mas, aunque no hay mediciones publicadas en NVIDIA ni en GPUs AMD discretas.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) o Lemonade, con la salvedad de que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: 148,7 tok/s de decode en prompt corto, 129,5 tok/s a 2k y 38,7 tok/s a 32k; prefill entre 2.564,8 y 5.747,2 tok/s segun longitud del documento.
- No compatible con vLLM, llama.cpp, Ollama ni TGI como formatos de despliegue del paquete (el GGUF subyacente si podria cargarse en llama.cpp por separado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom | 2B | 40.960 tokens | 148,7 tok/s decode corto (Strix Halo) | MIT | Paquete Loom, runtime en borrador |
| unsloth/Qwen3-VL-2B-Instruct-GGUF | 2B | no disponible en la informacion | no disponible | MIT (heredada) | GGUF estandar, sirve en llama.cpp |
| Qwen3-VL-2B-Instruct (original) | 2B | no disponible en la informacion | no disponible | MIT | Pesos originales, multimodal completo |

La comparativa con otros modelos de 2B de la misma categoria (por ejemplo, alternativas de la familia Qwen o Llama de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin soporte de imagen: aunque el modelo base es vision-language, Loom no expone la entrada de imagen.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia, por lo que no hay garantia publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a una peticion simultanea.
- Tool calling y muestreo: estado "no determinado".
- Decodificacion especulativa no disponible (sin cabeza MTP ni drafter).
- Rendimiento a 32k inferior a llama.cpp en un 10 %.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime.
- Solo hay mediciones en Strix Halo; el rendimiento en otras GPUs es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50672119572
