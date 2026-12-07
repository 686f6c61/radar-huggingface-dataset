# beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, publicada por el usuario beamster. No es un modelo entrenado desde cero, sino un empaquetado optimizado del modelo base de Qwen (arquitectura `qwen4_moe`) para su ejecucion en Apple Silicon mediante el runtime Sushi, un motor de inferencia especializado en chips de la serie M de Apple. El objetivo es hacer viable en un Mac de gama alta un modelo MoE de aproximadamente 31 mil millones de parametros reales con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion agresivo (4 bits en los expertos enrutados, 6 bits en el tronco denso) con una perdida de calidad medida y acotada: una divergencia KL media de 0,0499 frente a la referencia BF16 y un acuerdo top-1 del 93,68 % en el conjunto de prueba `8cat`. Ademas, incorpora una torre de vision preservada en BF16 y una capa MTP (multi-token prediction) para decodificacion especulativa, lo que permite superar los 200 tokens por segundo en decodificacion sobre un M5 Max.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y su formato de pesos es safetensors con cuantizacion de tipo trellis (STQ), especifico del runtime Sushi y no compatible directamente con llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), 40 capas x 256 expertos enrutados, con torre de vision y capa MTP |
| Parametros totales | 30.937.951.635 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M), segun la model card |
| Tipos de cuantizacion | STQ trellis: `PAIR1 K4.0` (4,0 bpw) en expertos enrutados; `SPEC1 K6.0` (6,0 bpw) en tronco denso y `lm_head`; 8-bit affine (group_size 64/128) en embeddings, gates GDN, proyecciones PLE y MTP denso; BF16/F32 en torre de vision, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion STQ propietaria del runtime Sushi; libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, mas una torre de vision y una capa MTP de borrador hiperconectada que combina QSA y MoE. Esta capa MTP se usa para decodificacion especulativa, lo que explica las tasas de decodificacion superadas por encima de los 200 tokens por segundo pese a ser un modelo de gran tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del empaquetado no los detalla.

La innovacion tecnica de este empaquetado es la cuantizacion STQ (Sushi Trellis Quantization), que aplica un esquema de trellis con alineacion KL de extremo a extremo para minimizar la divergencia respecto a la referencia BF16. Los expertos enrutados se comprimen a 4,0 bits por peso y el tronco denso a 6,0 bits, mientras que los componentes sensibles (vision, routers, normas) se mantienen sin cuantizar. Ademas, se incluye una tabla N-gram PLE de 128 fragmentos en BF16 (38,15 GiB) que reside solo en SSD y se mapea en memoria bajo demanda, sin consumir RAM de GPU. Opcionalmente se puede activar un modo de razonamiento en bucle mediante LoRAs de capa cero (`Looped-Qwen4-35B-A3B`), desactivado por defecto.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de vision: la torre de vision se conserva en BF16, por lo que el modelo acepta entradas de imagen.
- Decodificacion especulativa mediante capa MTP, con aceleracion significativa en inferencia.
- Razonamiento en bucle opcional (modo `--loop`) con profundidad configurable y variante LoopCD-Hidden.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de contexto largo: ventana de 1.048.576 tokens con cuantizacion de KV a 8 bits.

## Casos de uso

- Analisis de documentos extensos en local: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sobre un Mac con suficiente RAM unificada, sin depender de la nube.
- Asistencia de codigo en estaciones de trabajo Apple Silicon: el modelo puede integrarse en editores o terminales mediante el runtime Sushi, aprovechando la decodificacion a mas de 200 tok/s para autocompletado y generacion de fragmentos.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, todo en local.
- Investigacion y prototipado de modelos MoE: al ser una cuantizacion reproducible con metricas de KLD publicadas, sirve para estudiar el impacto de la compresion trellis en modelos de mezcla de expertos.
- Despliegue de asistentes privados sin conexion: al ejecutarse integramente en Apple Silicon con licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Evaluacion de decodificacion especulativa: la capa MTP incluida permite medir y comparar tecnicas de draft modeling en hardware de consumo, con datos de throughput publicados por el autor.
- Razonamiento iterativo con bucle: el modo `--loop` opcional permite experimentar con profundidad de razonamiento adicional en tareas que requieren refinamiento, sin alterar el comportamiento estandar cuando esta desactivado.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (medida con `sushi kld compare`, KV quant off, contexto 8192):

| Conjunto de prueba | KLD media (hasta EOS) | Acuerdo top-1 |
|---|---:|---:|
| `8cat` (16x512) | 0,049943 | 93,68 % |
| `code8-prose8` (16x512) | 0,035642 (0,036890 completo) | 94,34 % |

Throughput en Apple Silicon M5 Max 128 GB (con `--mtp --kv-quant 8 --mtp-head-kv-quant`):

| Nivel de contexto | Prefill (tok/s) | TTFT | Decodificacion (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 4.677 | 0,91 s | 204,7 |
| 8k | 4.386 | 1,01 s | 211,6 |
| 16k | 3.958 | 2,14 s | 177,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM (RAM unificada) para pesos en GPU: 18,41 GiB en residente (15,15 GiB expertos enrutados + 2,27 GiB tronco/`lm_head`/`embed_tokens` + 442,4 MiB MTP + 576,1 MiB vision).
- Presupuesto total de memoria del modelo: 21,30 GiB incluyendo arenas y margenes.
- Contexto completo de 1M tokens (KV quant 8, MTP y vision activos): 38,23 GiB de factura total de GPU.
- Espacio en disco: 56,82 GiB (18,67 GiB de pesos + 38,15 GiB de fragmentos N-gram BF16 solo en SSD).
- Hardware recomendado: Apple Silicon de gama alta; el autor publica mediciones sobre un M5 Max de 128 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (se requiere al menos ~38 GiB para contexto completo; ~21 GiB para pesos y margenes).
- Opciones de despliegue: runtime Sushi (`sushi serve`, `sushi bench`, `sushi memory-bill`). No compatible directamente con vLLM, llama.cpp, Ollama ni TGI, al usar cuantizacion STQ propietaria y libreria `mlx`.
- Latencia y throughput: prefill de 3.958 a 4.677 tok/s y decodificacion de 177,6 a 211,6 tok/s segun contexto, medidos en M5 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw | ~30,9B reales | 1M | STQ 4,0/6,0 bpw | Apache 2.0 | Hugging Face, runtime Sushi |
| Qwen4-35B-A3B (base) | ~30,9B reales | 1M (segun model card del empaquetado) | BF16 | Apache 2.0 | Hugging Face |
| Looped-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de benchmarks no esta disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: KLD media de 0,0499 y acuerdo top-1 del 93,68 % frente a BF16, lo que implica divergencias en la generacion respecto al modelo original.
- El formato STQ es propietario del runtime Sushi; no es portable a ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita su uso fuera de Apple Silicon.
- La tabla N-gram PLE ocupa 38,15 GiB en disco y requiere acceso a SSD; el rendimiento puede degradarse si el almacenamiento es lento.
- El contexto completo de 1M tokens exige ~38,23 GiB de memoria unificada, lo que restringe su uso a equipos de gama muy alta.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la documentacion proporcionada.
- El modo de razonamiento en bucle esta desactivado por defecto y su comportamiento no esta validado mas alla de las pruebas del autor.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
- LoRAs de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
