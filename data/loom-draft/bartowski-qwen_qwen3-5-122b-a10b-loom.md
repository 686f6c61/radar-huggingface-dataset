# loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen_Qwen3.5-122B-A10B-IQ2_S.gguf` de bartowski, que a su vez deriva del modelo Qwen3.5-122B-A10B de Alibaba Qwen. El paquete lo publica el usuario `loom-draft` y su proposito es ejecutar ese checkpoint GGUF en GPUs AMD mediante el runtime Loom (ROCm/hrx-system), en concreto sobre la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un transformer de tipo MoE con 122B parametros totales y 10B activos por token, segun la nomenclatura del nombre del checkpoint. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente. Es relevante ahora porque permite probar un modelo MoE de gran tamano en hardware AMD de consumo profesional sin depender de llama.cpp, aunque el propio autor lo marca como runtime en borrador (draft) y las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

La informacion disponible es escasa: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, no declara pipeline ni idiomas, y la model card no incluye datos de entrenamiento, benchmarks ni requisitos de memoria mas alla de lo indicado en las tablas de caracteristicas y correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el nombre del checkpoint Qwen3.5-122B-A10B); el paquete Loom genera programas `.loom` a partir del GGUF |
| Parametros totales | 122B (segun el nombre del checkpoint) |
| Parametros activos | 10B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ2_S (GGUF `Qwen_Qwen3.5-122B-A10B-IQ2_S.gguf`); el paquete Loom no ofrece otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`weights.loom`, `program/*.loom`, `model.json`, `tokenizer.json`, `llm_config.json`); derivado de GGUF IQ2_S |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`hrx-loom` 0.3.0 o build de `loom-serve` desde el commit `c78994a957` de loom-port) |
| Hardware objetivo | AMD Strix Halo (gfx1151), `amdgpu://` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-122B-A10B, un transformer con mezcla de expertos (MoE) de 122.000 millones de parametros totales y 10.000 millones activos por token, segun la nomenclatura del checkpoint. El paquete publicado no contiene el modelo en si, sino el resultado de compilar el GGUF IQ2_S de bartowski a programas Loom mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del runtime. La generacion se hizo con el generador solo, sin LLM en el bucle.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo original mas alla de lo que implica su arquitectura MoE. En el lado del runtime, la card indica que la decodificacion especulativa no es aplicable y que no se ha determinado el soporte de razonamiento (etiquetas think) ni de tool calling.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling: estado "not determined" en la card; no hay evidencia de que funcione.
- Razonamiento / thinking (etiquetas think): estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos MoE grandes en hardware AMD: el paquete permite ejecutar un checkpoint de 122B parametros en una APU Strix Halo (gfx1151) con el runtime Loom, util para comparar su comportamiento frente a llama.cpp en el mismo GGUF.
- Prototipado de asistentes conversacionales: la API compatible con OpenAI permite conectar clientes existentes (curl, SDK de OpenAI) cambiando solo la URL base y el nombre del modelo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden pasar informes, contratos o articulos completos en una sola peticion para resumen o extraccion de informacion.
- Analisis de codigo en repositorios medianos: el contexto de 40k tokens permite incluir varios ficheros y preguntar por dependencias o errores, siempre que no se requiera tool calling (no confirmado).
- Generacion de texto por lotes en local: con una sola peticion concurrente, el paquete sirve para trabajos secuenciales de generacion (redaccion, reescritura, clasificacion) sin coste de API externa.
- Pruebas de integracion de runtimes: util para desarrolladores de Loom que quieran validar `loom-serve`, `loom-fetch` y el flujo de Lemonade contra un modelo grande real.
- Investigacion sobre cuantizacion IQ2_S: permite estudiar la perdida de calidad de una cuantizacion de 2 bits en un MoE de 122B frente al modelo en f32, aunque las puertas de correctitud aun no estan medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Un MoE de 122B en cuantizacion IQ2_S requiere, como referencia de orden de magnitud, decenas de GB de memoria, pero la card no publica cifras.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete. No se mencionan otras GPU.
- Cabe en GPU de consumo: no confirmado; el unico hardware citado es la APU Strix Halo, que comparte memoria entre CPU y GPU.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o build desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hace falta el build del commit indicado.
- Ajustes de ejecucion recomendados por la card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom` | 122B totales / 10B activos | 40.960 tokens | Loom (`.loom`, `weights.loom`) | MIT | Publicado en HF, 0 descargas, runtime en borrador |
| `bartowski/Qwen_Qwen3.5-122B-A10B-GGUF` | 122B totales / 10B activos | no disponible | GGUF (incluye IQ2_S) | MIT (segun la card del paquete) | Publicado en HF; es la fuente del paquete Loom |
| Qwen3.5-122B-A10B (original) | 122B totales / 10B activos | no disponible | safetensors (presumible) | no disponible | No se detalla en la informacion proporcionada |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible. La unica comparacion mencionada es frente a llama.cpp como referencia de correccion (puertas `golden`, `compare`, `kl`), pero sin resultados medidos.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin mediciones: todas las puertas de correctitud y el rendimiento en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir varios usuarios o lotes en paralelo.
- Maximo de 4.096 tokens de salida por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling, razonamiento (etiquetas think) y muestreo figuran como "not determined": no se deben asumir en produccion sin validarlos.
- Sin soporte de entrada de imagen en Loom, aunque el modelo original si la tiene.
- Cuantizacion IQ2_S (2 bits): es una cuantizacion muy agresiva que puede degradar la calidad respecto al modelo en f32; no hay mediciones que cuantifiquen esa perdida.
- Repositorio de 0,0 GB y 0 descargas: no hay evidencia de uso ni de mantenimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni puertas de correctitud medidas.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano.
- Licencia MIT declarada en la card; conviene verificar la licencia del modelo base Qwen original antes de uso comercial, ya que la informacion proporcionada no la detalla.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3.5-122B-A10B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom France (loom.fr), que son servicios no relacionados con este runtime y no aportan informacion tecnica sobre el modelo.
