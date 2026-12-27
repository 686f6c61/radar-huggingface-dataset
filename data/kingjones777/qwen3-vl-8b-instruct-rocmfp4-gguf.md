# kingjones777/Qwen3-VL-8B-Instruct-ROCmFP4-GGUF

## Resumen

Qwen3-VL-8B-Instruct-ROCmFP4-GGUF es una recuantizacion en formato GGUF del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por el usuario kingjones777. El objetivo concreto del repositorio es ofrecer pesos de 4 y 8 bits nativos para GPU AMD con arquitectura RDNA3.5 / Strix Halo (gfx1151), mediante tipos de tensor FP4 y FP8 propios del fork ROCmFPX de llama.cpp. El paquete incluye el proyector multimodal mmproj-BF16.gguf, necesario para el procesamiento de imagenes.

El modelo base tiene 8.190.735.360 parametros y tarea image-text-to-text (entrada de imagen y texto, salida de texto). La propuesta practica es ejecutar un VLM de 8B en hardware AMD de consumo y en APUs como el Ryzen AI MAX+ 395, donde un GGUF convencional de 8 bits puede no caber o resultar lento.

La relevancia actual radica en que los tensor types ROCmFP4 y ROCmFPX no existen en llama.cpp mainline: requieren un build especifico del fork. El autor reporta 44,86 tokens/s en decodificacion con la variante de 4,81 bits/parametro (4,60 GiB) sobre una maquina inactiva con ROCm 7.2.4, y verificacion de vision 4/4 con el proyector BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer Qwen3-VL (modelo base Qwen/Qwen3-VL-8B-Instruct); detalles internos de capas no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion del repositorio; la medicion del autor usa `-c 4096` |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por cada 32 pesos), ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); normas y escalas en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes Q4_0_ROCMFP4_COHERENT, Q6_0_ROCMFPX_AGENT, Q8_0_ROCMFPX y Q8_0_ROCMFPX_AGENT) + mmproj-BF16.gguf |

Variantes publicadas y tamano en disco:

| Archivo | Cuantizacion | Bits/peso medios | Tamano | Decodificacion |
|---|---|---:|---:|---:|
| Qwen3-VL-8B-Instruct-Q4_0_ROCMFP4_COHERENT.gguf | Mixta 4/6 bits (ROCmFP4 en FFN y atencion; Q6_K en cabeza de salida y embedding de entrada) | 4,81 | 4,93 GB (4,60 GiB) | 44,86 t/s |
| Qwen3-VL-8B-Instruct-Q6_0_ROCMFPX_AGENT.gguf | Mixta 6/8 bits (ROCmFPX 8-bit y 6-bit en FFN y atencion; Q8_0 en cabeza y embedding) | 7,57 | 7,75 GB (7,22 GiB) | 28,50 t/s |
| Qwen3-VL-8B-Instruct-Q8_0_ROCMFPX.gguf | 8 bits (ROCmFPX 8-bit en FFN y atencion; Q8_0 en cabeza y embedding) | 8,29 | 8,49 GB (7,91 GiB) | 26,29 t/s |
| Qwen3-VL-8B-Instruct-Q8_0_ROCMFPX_AGENT.gguf | 8 bits (Q8_0 en todas las capas; ROCmFPX 8-bit en FFN y atencion) | 8,41 | 8,61 GB (8,02 GiB) | 26,08 t/s |

Fichero adicional: mmproj-BF16.gguf, 1,16 GB en BF16. Tamano total del repositorio: 31,0 GB.

## Arquitectura y entrenamiento

Los pesos derivan de Qwen/Qwen3-VL-8B-Instruct, un modelo de la familia Qwen3-VL con capacidad de vision (entrada de imagen y texto). La recuantizacion de kingjones777 no modifica la arquitectura del modelo base, pero si la representacion numerica de sus tensores: en las variantes ROCmFP4 los pesos de las capas feed-forward y de atencion se almacenan en un formato de 4 bits con dos escalas por cada 32 pesos (4,5 bits/peso efectivos), mientras que la cabeza de salida y el embedding de entrada se mantienen en Q6_K. En las variantes ROCmFPX se combinan bloques de 6 y 8 bits (6,5 y 8,25 bits/peso) segun el archivo. Las normas y las escalas permanecen en FP32.

El proyector multimodal se distribuye aparte como mmproj-BF16.gguf, en BF16 y 1,16 GB, y es imprescindible para la rama de vision. El autor no publica datos de entrenamiento propios: no se indica numero de tokens, composicion del dataset ni si hubo ajuste por RLHF o DPO en el modelo base, por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica del repositorio es el uso de tensor types FP4/FP8 especificos de AMD procedentes del fork ROCmFPX de llama.cpp, orientados a gfx1151.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text).
- Comprension de imagenes: el autor verifica 4/4 respuestas correctas sobre una imagen de cuatro cuadrantes de color (rojo, azul, amarillo y verde) con el proyector BF16.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3-VL-8B-Instruct, no detalladas en el repositorio.
- Soporte multilingue: no disponible (el repositorio no declara idiomas).
- Tool calling, function calling y comportamiento de agente: los nombres de archivo `_AGENT` sugieren variantes orientadas a agentes, pero el repositorio no describe capacidades de tool calling ni de razonamiento multi-paso.
- Modo de pensamiento: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` aparece en los metadatos del Hub.

## Casos de uso

- Descripcion y etiquetado de imagenes en un APU Strix Halo: usando `Qwen3-VL-8B-Instruct-Q4_0_ROCMFP4_COHERENT.gguf` (4,60 GiB) junto con mmproj-BF16.gguf, el modelo cabe en la memoria unificada de un Ryzen AI MAX+ 395 y genera descripciones a 44,86 tokens/s, adecuado para indexar bibliotecas de imagenes locales.
- Asistente visual de escritorio en Linux con GPU AMD: con llama.cpp compilado para ROCm 7.2.4 y `-ngl 999 -fa off` (la vision exige Flash Attention desactivada), se puede integrar en un asistente que responda a capturas de pantalla sin depender de la nube.
- Control de calidad visual en linea de produccion: la variante Q6_0_ROCMFPX_AGENT (7,22 GiB, 28,50 t/s) ofrece mayor fidelidad numerica que la de 4 bits para inspeccion de defectos en imagenes, a costa de menor velocidad.
- Analisis documental con imagenes: extraccion de informacion de capturas, diagramas o fotografias combinando texto e imagen en una misma peticion, con el proyector BF16 cargado.
- Prototipado de agentes multimodales en local: el sufijo `_AGENT` en las variantes Q6 y Q8 indica builds pensados para flujos de agente; sirven de base para experimentar con pipelines de razonamiento visual sin salida a servicios externos.
- Evaluacion de cuantizacion en hardware AMD: el repositorio documenta procedimiento de medicion (12 muestras, dos calentamientos, 300 tokens generados, spread maximo/minimo), util como referencia para comparar variantes de 4,81 a 8,41 bits/peso sobre la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta mediciones de velocidad de decodificacion y una verificacion funcional de vision.

| Variante | Bits/peso | Tamano | Decodificacion (t/s) | Spread |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_COHERENT | 4,81 | 4,60 GiB | 44,86 | 1,0013 |
| Q6_0_ROCMFPX_AGENT | 7,57 | 7,22 GiB | 28,50 | 1,0004 |
| Q8_0_ROCMFPX | 8,29 | 7,91 GiB | 26,29 | 1,0015 |
| Q8_0_ROCMFPX_AGENT | 8,41 | 8,02 GiB | 26,08 | 1,0012 |

Condiciones de medida: Ryzen AI MAX+ 395 (Strix Halo, gfx1151) inactivo, ROCm 7.2.4, parametros `-ngl 999 -c 4096 -fa on -fit off -np 1`, generaciones de 300 tokens, 12 muestras con dos calentamientos sobre el mismo prompt. El autor advierte de que una pasada anterior, con otros procesos compartiendo la GPU, leyo un 20 % por debajo con un spread superior al 20 %. La vision se verifico 4/4 con mmproj-BF16.gguf y requiere `-fa off`.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,60 GiB (Q4 ROCmFP4), 7,22 GiB (Q6 ROCmFPX), 7,91 a 8,02 GiB (Q8 ROCmFPX), mas 1,16 GB del proyector BF16 y la cache KV para el contexto elegido.
- GPU objetivo del repositorio: AMD RDNA3.5 / Strix Halo (gfx1151), concretamente Ryzen AI MAX+ 395 con ROCm 7.2.4. No hay datos de rendimiento para NVIDIA ni para otras gamas AMD.
- Cabe en GPU de consumo: si, en el caso de APUs Strix Halo con memoria unificada; no se aportan datos para RTX 4090, RTX 3090 u otras tarjetas convencionales, ni para GPUs AMD discretas distintas de gfx1151.
- Opciones de despliegue: llama.cpp del fork ROCmFPX. Los tensor types ROCmFP4 y ROCmFPX no existen en llama.cpp mainline, por lo que no se puede cargar con builds estandar, Ollama, vLLM ni TGI salvo que incorporen ese fork.
- Flags recomendadas: `-ngl 999 -c 4096 -fit off -np 1`; con `-fa on` para decodificacion de texto, `-fa off` obligatorio para vision.
- Throughput estimado: 44,86 t/s (Q4), 26,08 a 28,50 t/s (Q6/Q8) en decodificacion sobre un Ryzen AI MAX+ 395 inactivo. No se dan cifras de prefilling ni de latencia de vision.
- Requisito de aislamiento: un proceso co-residente en la GPU puede degradar la medicion un 20 % o mas, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-ROCmFP4-GGUF (este) | 8,19B | No disponible (medido con 4096) | ROCmFP4, ROCmFPX 6/8-bit, Q6_K, Q8_0 en GGUF | Apache 2.0 | Hugging Face, requiere llama.cpp ROCmFPX |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19B | No disponible en la informacion proporcionada | FP16/BF16 originales | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct GGUF de terceros en mainline | 8,19B | No disponible | Q4_K_M, Q5_K_M, Q8_0 estandar | Segun el publicador | Compatible con llama.cpp estandar, Ollama, LM Studio |

No se incluyen resultados de calidad comparados porque no hay benchmarks publicados en la informacion disponible. La principal diferencia frente al modelo base y frente a GGUF convencionales es la disponibilidad de tipos FP4/FP8 para AMD, a cambio de requerir un build especifico.

## Limitaciones y advertencias

- Requiere el fork ROCmFPX de llama.cpp: los tensor types ROCmFP4 y ROCmFPX no existen en mainline. Un llama.cpp estandar, Ollama o vLLM no cargaran estos archivos.
- La etiqueta de cuantizacion que muestra Hugging Face no es fiable para estos archivos; el autor recomienda leer la tabla de precision derivada de las cabeceras de los ficheros.
- La vision solo funciona con `-fa off`; con Flash Attention activado, la rama de imagen no opera correctamente segun el autor.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares), por lo que el impacto de la cuantizacion de 4 bits en la precision no esta cuantificado.
- No se declaran idiomas soportados ni limitaciones de contexto en el repositorio.
- Riesgo de alucinacion: no se aporta informacion especifica; es un caveat habitual en modelos de 8B, no documentado por el autor.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial. El repositorio no incluye documentacion adicional mas alla de la del modelo base.
- El modelo tiene 964 descargas y 0 likes; es una recuantizacion de terceros no oficial de Alibaba Qwen.
- Las cifras de rendimiento se obtuvieron en un unico hardware (Ryzen AI MAX+ 395) y pueden variar con otros procesos residentes en la GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3-VL-8B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Fork ROCmFPX de llama.cpp: no disponible en la informacion proporcionada (no se incluye URL)
- Documentacion, paper o demo: no disponibles en la informacion proporcionada
