# AegonInfer/Qwen4-35B-A3B-aegon

## Resumen

Qwen4-35B-A3B-aegon es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo Qwen4-35B-A3B de Qwen, preparado por AegonInfer para su motor de inferencia en dispositivo Aegon, orientado a Android sobre Snapdragon 8 Gen 3 (Adreno 750 Vulkan y Hexagon v75 NPU). El modelo base es un MoE disperso de 35.000 millones de parametros totales con 3.000 millones activos por token, formado por 40 capas 256xTop-8 mas un decodificador Engram de 20.000 millones de parametros con mezcla 3:1 de DeltaNet y GQA. El archivo publicado ocupa 23,13 GB y aplica un perfil de cuantizacion mixta `q2_m` con expertos en 2 y 3 bits.

Su relevancia radica en que demuestra la ejecucion de un MoE de 35B en un telefono de 12 GB de RAM mediante streaming de expertos desde almacenamiento, cache fijada de 2,2 GiB y arranque zero-copy por `mmap`. No es un modelo nuevo ni un fine-tuning: es un artefacto de despliegue que conserva la licencia Apache 2.0 del upstream y anade metadatos de perfil de cuantizacion, checksums y benchmarks verificados en un Galaxy S24 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso de 40 capas (256 expertos, Top-8) + decodificador Engram de 20B con mezcla 3:1 DeltaNet + GQA |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (Top-8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Perfil `q2_m`: expertos en `Q2_G64` (grupo 64, 2 bits SoA, 2,25 bits/peso) o `Q3_G32` (grupo 32, 3 bits SoA, 3,5 bits/peso) segun error medido; atencion, expertos compartidos, embeddings y `lm_head` en `Q4_G32`; GPTQ con captura de calibracion del BF16 oficial |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (texto copiado literalmente del upstream) |
| Formato de pesos | `.aegon` v1 (archivo unico `Qwen4-35B-A3B-q2_m.aegon`, 23.129.326.336 bytes, tensores alineados a 128 bytes, config y tokenizer embebidos, registros de expertos alineados a 4 KiB para I/O directo) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados con Top-8, lo que da 35B de parametros totales y 3B activos por token. Se anade un decodificador Engram de 20B que combina DeltaNet (atencion lineal) y GQA en proporcion 3:1, una hibridacion pensada para reducir el coste de atencion en contextos largos. El modelo es solo texto: no incluye codificador de vision.

El artefacto publicado no reentrena el modelo. AegonInfer parte de los safetensors BF16 oficiales de `Qwen/Qwen4-35B-A3B` y aplica cuantizacion GPTQ con una captura de calibracion del propio BF16. Cada experto enrutado se almacena en `Q2_G64` o `Q3_G32` segun cual reduzca mas el error medido, mientras que atencion, expertos compartidos, embeddings y `lm_head` se mantienen en `Q4_G32`. El resultado se empaqueta en un archivo `.aegon` v1 con alineacion a 128 bytes y registros de expertos alineados a 4 KiB para lectura directa desde disco, lo que permite `mmap` zero-copy al arrancar. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo solo texto (sin vision ni audio).
- Razonamiento y resolucion de tareas de conteo y busqueda de codigo en textos largos, segun los prompts de benchmark publicados.
- Decodificacion especulativa integrada mediante n-gramas (`AEGON_SPECULATIVE=1`), sin drafter neuronal companion.
- Ejecucion en tres backends de Snapdragon 8 Gen 3: Hexagon v75 NPU, Vulkan sobre Adreno GPU e hibrido (prefill en Vulkan, decode en Hexagon).
- Streaming de expertos desde almacenamiento con cache fijada en RAM, lo que permite cargar un modelo de 23 GB en un telefono de 12 GB.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.

## Casos de uso

- Inferencia local en Android de alta gama: ejecutar un MoE de 35B en un Galaxy S24 Ultra con 12 GB de RAM usando Hexagon v75, con un pico de RSS de 1,3 a 1,9 GiB y una cache de expertos fijada de 2,2 GiB. Es adecuado porque el formato `.aegon` y el streaming de expertos evitan cargar los 23 GB completos en memoria.
- Asistentes offline sin SDK propietario: el motor Aegon no requiere SDKs de proveedor, lo que facilita integrar el modelo en aplicaciones Android que deban funcionar sin conexion y sin dependencias de terceros.
- Procesado de documentos largos en dispositivo: con prompts de 1.446 tokens el modelo mantiene 5,77 tok/s de decode y una tasa de acierto de cache del 60,2%, suficiente para tareas de extraccion de codigo o busqueda de patrones en textos extensos.
- Prototipado de pipelines hibridos GPU/NPU: el backend hibrido (prefill en Vulkan, decode en Hexagon) permite evaluar reparto de carga entre Adreno 750 y Hexagon v75 en un mismo dispositivo.
- Evaluacion de cuantizacion mixta MoE: el perfil `q2_m` sirve como referencia para estudiar el compromiso entre bits por peso (2,25 frente a 3,5) y error de reconstruccion en expertos enrutados con GPTQ.
- Demostraciones de decodificacion especulativa n-grama: activando `AEGON_SPECULATIVE=1` se puede medir la ganancia de la decodificacion especulativa integrada sin necesidad de un drafter neuronal adicional.
- Banco de pruebas de movilidad: los datos de prefill (8,80 a 10,01 tok/s) y decode (5,77 a 9,45 tok/s) con `--temp 0` permiten comparar backends y politicas de cache en condiciones reproducibles.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 y Hexagon v75 NPU), `--temp 0`, sin SDKs de proveedor, segun `BENCHMARKS.md` §R2 para este archivo exacto:

| Prompt | Prefill (tok/s) | Decode (tok/s) | Peak RSS | Cache fijada | Acierto de cache |
|---|---|---|---|---|---|
| 30 tokens, conteo | 8,80 (8,56-8,82) | 9,45 (9,38-9,62) | 1.775 MiB | 2,2 GiB | 90,2% |
| 588 tokens, conteo | 10,01 (9,97-10,28) | 6,51 (6,41-6,85) | 1.578 MiB | 2,2 GiB | 68,0% |
| 1.446 tokens, buscar codigo en texto largo (1 ejecucion) | 9,95 | 5,77 | 1.308 MiB | 2,2 GiB | 60,2% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 23,13 GB en disco; en ejecucion necesita unos 3,8 GiB disponibles para cargar, con un pico de RSS de 1,3 a 1,9 GiB y una cache de expertos fijada de 2,2 GiB. En un telefono con unos 6 GiB de RAM libre funciona, pero rinde peor si la memoria escasea.
- GPU/NPU recomendadas: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75 NPU; el dispositivo de referencia es el Galaxy S24 Ultra (SM-S928U1). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no aplica; el artefacto esta pensado para Android con Vulkan y Hexagon, no para CUDA.
- Despliegue: motor Aegon (`aegon-cli`) con backends `--backend vulkan`, `--backend hexagon` o hibrido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 8,80 a 10,01 tok/s y decode de 5,77 a 9,45 tok/s en S24 Ultra; respuestas cotidianas cortas decodifican a 6,2-6,7 tok/s.
- Almacenamiento: se recomienda almacenamiento rapido, ya que los expertos se transmiten desde disco con registros alineados a 4 KiB para I/O directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-aegon (este) | 35B totales / 3B activos | no disponible | 5,77-9,45 tok/s decode en S24 Ultra | Apache 2.0 | Hugging Face, formato `.aegon` |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, safetensors BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base upstream: mismo numero de parametros y misma licencia, pero el upstream se distribuye en BF16 safetensors y este artefacto en `.aegon` cuantizado a 2-3 bits para ejecucion en dispositivo.

## Limitaciones y advertencias

- Modelo solo texto: no hay codificador de vision, por lo que no admite tareas de imagen.
- El rendimiento depende fuertemente de la RAM disponible: con unos 6 GiB libres el archivo necesita unos 3,8 GiB para cargar y se degrada si falta memoria.
- Los benchmarks publicados usan prompts repetitivos y faciles para la cache (conteo); las respuestas cotidianas cortas bajan a 6,2-6,7 tok/s, por debajo de los 9,45 tok/s del mejor caso.
- Solo se ha probado en Hexagon v75 sobre el dispositivo de referencia; no hay datos de otros SoC, GPU o backends.
- La cuantizacion a 2-3 bits en expertos introduce perdida de precision frente al BF16 upstream; no se publican metricas de calidad (perplejidad, benchmarks academicos) que la cuantifiquen.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base sin ajuste especifico, deben asumirse los del upstream.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permisiva para uso comercial, pero el texto de licencia se copia del upstream y no se anaden restricciones propias; conviene verificar el `LICENSE` incluido.
- Dependencia de un motor propietario de terceros (Aegon) y de un formato `.aegon` v1 no estandar: la portabilidad fuera de ese runtime es nula.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Qwen4-35B-A3B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos del repositorio: `LICENSE`, `manifest.json`, `BENCHMARKS.md` (referenciados en la model card)
