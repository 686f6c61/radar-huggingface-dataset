# loom-draft/unsloth-Qwen3-1.7B-loom

## Resumen

`loom-draft/unsloth-Qwen3-1.7B-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `unsloth/Qwen3-1.7B-GGUF` en cuantizacion `UD-Q4_K_XL`, generado con la herramienta `loom-port` (sin LLM en el bucle) a partir del modelo base Qwen3-1.7B de Alibaba. No es un modelo entrenado desde cero ni un fine-tune: es una conversion de formato que traduce el GGUF a programas `.loom` y una tarjeta `model.json`, orientada a ejecutar inferencia sobre GPUs AMD (en concreto, Strix Halo) mediante el runtime `hrx-loom`.

Su relevancia es de infraestructura mas que de modelado: demuestra que un GGUF de 1.700 millones de parametros de la familia Qwen3 puede servirse con una API compatible con OpenAI a traves de un runtime alternativo a llama.cpp, con mejoras medidas de hasta el 18 % en prefill a 32k tokens y una ligera ventaja en decodificacion a contexto corto. Es un artefacto de borrador ("draft runtime") publicado por el autor `loom-draft`, con 85 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B); el paquete es una conversion a formato Loom |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (generados desde GGUF) |
| Modelo base | unsloth/Qwen3-1.7B-GGUF |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3. Sobre ese checkpoint, el autor aplica `loom-port` (commit `85a695125d`), un generador que compila el GGUF `Qwen3-1.7B-UD-Q4_K_XL.gguf` a programas `.loom` y una tarjeta `model.json` para el runtime `hrx-loom`. El proceso se ejecuta contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios, y no incorpora ningun LLM en el bucle de generacion.

No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, ni si el modelo base recibio RLHF o DPO; esos detalles corresponden a la model card de Qwen3-1.7B y no aparecen en la informacion proporcionada. La innovacion tecnica destacable del paquete es el propio pipeline de conversion y el runtime: soporte de espera activa en completions de GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y una API OpenAI-style en `/v1/chat/completions`. La model card indica que la decodificacion especulativa no aplica (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida por defecto.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: no aplica (entrada de imagen marcada como no aplicable).
- Audio: no aplica (entrada/salida de audio marcada como no aplicable).
- Decodificacion especulativa: no aplica.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Servicio de chat local en GPU AMD: el paquete se sirve con `loom-serve` o con Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`) y expone un endpoint OpenAI-style, adecuado para prototipos de asistentes conversacionales en hardware Strix Halo.
- Evaluacion de rendimiento de runtimes alternativos: util para comparar `hrx-loom` frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, ya que la model card documenta una metodologia reproducible en runners DevLab Dispatch.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido a 32k es de 2.524,7 tok/s (+18 % frente a llama.cpp), lo que permite resumir o extraer informacion de documentos extensos en una sola peticion.
- Integracion en pipelines de desarrollo con Lemonade: el comando `lemonade pull` facilita incorporar el modelo a entornos de desarrollo que ya usan ese servidor.
- Pruebas de correctitud de kernels generados: el paquete incluye gates (`kernel_tests`, `golden`, `compare`, `kl`) pensados para validar la salida frente a la referencia de llama.cpp; util para equipos que verifican runtimes de inferencia.
- Investigacion sobre portabilidad de GGUF a formatos nativos: sirve como caso de estudio de conversion automatica de checkpoints sin reentrenamiento.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D03, limite de 85 W, Linux, 2026-12-20), frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 148,6 | +2 % |
| Decode tok/s, contexto 2k | 130,3 | +6 % |
| Decode tok/s, contexto 32k | 39,2 | -10 % |
| Prefill tok/s, documento 1k | 5.094,2 | +0 % |
| Prefill tok/s, documento 2k | 5.393,3 | +11 % |
| Prefill tok/s, documento 8k | 4.026,3 | +4 % |
| Prefill tok/s, documento 16k | 3.267,3 | +9 % |
| Prefill tok/s, documento 32k | 2.524,7 | +18 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 6 sesiones (3 muestras para `decode_32k` y `prefill_8k`; 4 para `decode_2k`; 1 para el resto), sin drafting en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es UD-Q4_K_XL de un modelo de 1,7B, por lo que el peso en memoria es del orden de 1 GB en cuantizacion de 4 bits, aunque el paquete no publica cifra exacta.
- GPU objetivo: AMD Strix Halo (las mediciones se hicieron en runners DevLab Dispatch con limite de 85 W).
- Cabe en GPU consumer: si, al ser un modelo de 1,7B en Q4; no se especifican modelos concretos.
- Opciones de despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`), o compilacion desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: decode de 148,6 tok/s en prompt corto y 39,2 tok/s a 32k de contexto; prefill entre 2.524,7 y 5.393,3 tok/s segun longitud del documento.
- Advertencia de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-1.7B-loom` | 1,7B | 40.960 | MIT | `.loom` + `model.json` | Paquete de runtime para AMD Loom; draft |
| `unsloth/Qwen3-1.7B-GGUF` | 1,7B | no disponible | MIT (heredada) | GGUF | Modelo base del paquete; compatible con llama.cpp |
| Qwen3-1.7B (original) | 1,7B | no disponible | MIT (segun el paquete) | safetensors/GGUF | Checkpoint de referencia de Alibaba |

No se dispone de datos de rendimiento de calidad de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card; no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Tool calling y modo thinking figuran como "not determined"; no se debe asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion concurrente y maximo de 4.096 tokens de salida por defecto.
- La decodificacion a contexto 32k es un 10 % mas lenta que llama.cpp, por lo que en cargas de contexto muy largo llama.cpp puede ser preferible.
- El paquete no publica informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; esos riesgos son los del modelo base Qwen3-1.7B y no estan documentados aqui.
- El tamano del repo aparece como 0,0 GB en los metadatos, lo que puede indicar que los ficheros no estan subidos o que la medicion no es fiable.
- Las mediciones se hicieron en runners DevLab Dispatch concretos y pueden no reproducirse en otro hardware.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-1.7B-loom
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50669010778
