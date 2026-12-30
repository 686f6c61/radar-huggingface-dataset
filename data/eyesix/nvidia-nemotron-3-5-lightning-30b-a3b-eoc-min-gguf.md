# Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF

## Resumen

La ficha que sigue corresponde a `Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF`, una cuantizacion GGUF del modelo de NVIDIA `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. No es un modelo entrenado de cero, sino una redistribucion en precision mixta (3,036 bits por peso efectivos) generada por el usuario Eyesix a partir de los pesos oficiales BF16 de NVIDIA y del GGUF intermedio de `ggml-org`.

La serie EoC-Min busca reducir al minimo viable la huella de memoria manteniendo generacion coherente en hardware local restringido. El archivo unico ocupa 11,98 GB y permite ejecutar un modelo de 31.577.940.288 parametros en un equipo con 16 GiB de memoria unificada, con un pico de RSS medido de 10,77 GB a 4K de contexto.

Su relevancia practica es inmediata: demuestra que un modelo de 30B con arquitectura de mezcla de expertos, disenado por NVIDIA y publicado en BF16, puede servirse en llama.cpp y Ollama en un MAC con 16 GiB con velocidades utilizables (19,18 tokens/s en decodificacion monostream) sin perder demasiada calidad en tareas de razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre de modelo A3B, compatible con mezcla de expertos) |
| Parametros totales | 31.577.940.288 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K demostrado en pruebas NIAH (4K–32K); maxima oficial no disponible |
| Tipos de cuantizacion | GGUF con asignacion personalizada de precision mixta; 3,036 bits por peso efectivos; KV cache `q4_0` (benchmarks) y `q8_0` (NIAH) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (`other` en el Hub, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (archivo unico: `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min.gguf`, 11,98 GB) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no documenta la arquitectura interna del modelo base ni los datos de entrenamiento. El identificador `A3B` indica, por convencion de NVIDIA, un modelo con aproximadamente 30.000 millones de parametros totales y alrededor de 3.000 millones activos por token, es decir, una mezcla de expertos dispersa. No obstante, la informacion disponible no confirma numero de expertos, dimension de capas, atencion empleada ni si hay modulos hibridos.

Lo que si esta documentado es el proceso de cuantizacion: la conversion se realizo directamente desde los pesos BF16 oficiales de NVIDIA (a traves del GGUF intermedio de `ggml-org`) usando llama.cpp upstream, con una asignacion de precision mixta por capa y cuantizacion calibrada. El resultado son 3,036 bits por peso efectivos, un 81,0% menores que el BF16 de 16 bits.

## Capacidades

- Generacion de texto conversacional y multidominio, segun los tags `conversational` y `text-generation`.
- Razonamiento con modo de pensamiento nativo: la evaluacion de GSM8K se hizo con presupuesto de 4096 tokens y modo thinking, sin errores de formato.
- Resolucion de problemas matematicos (GSM8K) y de conocimiento general (MMLU, ARC-Challenge, TruthfulQA).
- Generacion de codigo: HumanEval evaluado con pass@1 sobre el conjunto completo de 164 problemas.
- Seguimiento de instrucciones verificable: IFEval a nivel de prompt y de restriccion individual.
- Recuperacion de informacion en contexto largo: prueba de aguja en un pajar (NIAH) entre 4K y 32K con 100% de acierto.
- Compatibilidad con los endpoints de inferencia del Hub (`endpoints_compatible`) y con el formato conversacional de llama.cpp.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistencia local en portatiles y equipos de sobremesa con 16 GiB: el pico de RSS de 10,77 GB a 4K deja margen para el sistema operativo, y la velocidad de 19,18 tokens/s permite conversacion interactiva sin GPU dedicada.
- Despliegue en un Apple Silicon Mac mini M4: es el escenario medido y validado por el autor, con carga en 12,99 s y funcionamiento via `llama-server` con Flash Attention activado.
- Razonamiento matematico con traza: el modelo alcanza 90,67% en GSM8K con thinking nativo a 4096 tokens; resulta adecuado para tutoria o generacion de explicaciones paso a paso en entornos sin red.
- Asistencia de programacion fuera de linea: 79,27% de pass@1 en HumanEval permite autocompletado y generacion de funciones en entornos con requisitos de privacidad de codigo.
- Analisis de documentos largos: con 100% en NIAH hasta 32K, puede emplearse para extraer datos concretos de contratos, informes o registros extensos usando KV cache `q8_0` (11,17 GB de pico).
- Evaluacion preliminar de calidad de cuantizaciones: los benchmarks con 95% de intervalo de Wilson publicados permiten usar este GGUF como referencia al comparar otras precisiones del mismo modelo base.
- Prototipado de aplicaciones via Ollama: un solo comando (`ollama run hf.co/Eyesix/...`) habilita un backend compatible con la API conversacional, util para pruebas de producto sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluados de forma determinista (`temperature = 0`, `llama-server`, `-fa on`, KV cache `q4_0`) en un Apple M4 Mac mini con 16 GiB de memoria unificada.

| Benchmark | Split / protocolo | Resultado | IC 95% Wilson |
|---|---|---|---|
| MMLU | 570 items estratificados (10 por materia) | 71,23% (406/570) | 67,4% – 74,8% |
| ARC-Challenge | Test completo (1.172 items) | 88,65% (1.039/1.172) | 86,7% – 90,3% |
| TruthfulQA MC1 | Test completo (817 items) | 67,93% (555/817) | 64,7% – 71,0% |
| MMLU-Pro (directo) | 280 estratificados (20 por categoria) | 47,50% (133/280) | 41,7% – 53,3% |
| MMLU-Pro (CoT) | 84 estratificados (6 por categoria) | 61,90% (52/84) | 51,2% – 71,5% |
| GSM8K | 150 items, thinking nativo, 4096 tokens | 90,67% (136/150) | 84,9% – 94,4% |
| HumanEval | Test completo (164 items, pass@1) | 79,27% (130/164) | 72,4% – 84,8% |
| IFEval | 120 items (strict / loose) | 62,50% / 67,50% | 53,6% – 70,7% (strict) |
| IFEval (instruccion) | 177 restricciones (strict / loose) | 68,93% / 74,01% | — |
| Needle-in-a-Haystack | Aguja unica, 4K–32K, KV `q8_0` | 100,0% (9/9) | — |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: archivo de 11,98 GB; pico de RSS medido de 10,77 GB con 4K de contexto y 11,17 GB con 32K y KV cache `q8_0`.
- Equipo de referencia: Apple M4 Mac mini con 16 GiB de memoria unificada; es el unico hardware con mediciones publicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por las cifras de memoria, cualquier GPU con 16 GB o mas de VRAM (RTX 4080, RTX 4090, A100 40GB, H100) tendria capacidad suficiente, aunque no hay pruebas publicadas que lo confirmen.
- Cabe en consumer GPU: si, siempre que dispongan de al menos 16 GB de VRAM o memoria, segun la huella declarada; sin mediciones concretas por modelo de tarjeta.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF`); tambien aparece como `endpoints_compatible`. vLLM y TGI no estan mencionados.
- Rendimiento en Apple M4: 19,18 tokens/s de decodificacion monostream a 4K, 50,89 tokens/s de prefill a 4K y 18,74 tokens/s de decodificacion agregada con 4 flujos. Tiempo de carga del modelo: 12,99 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix Nemotron-3.5-Lightning-30B-A3B eoc-min GGUF | 31,58B (A3B) | 32K demostrado | MMLU 71,23%; GSM8K 90,67%; HumanEval 79,27% | OpenMDW-1.1 | GGUF en el Hub, llama.cpp, Ollama |
| Eyesix Nemotron-3.5-Lightning-30B-A3B eoc GGUF (build equilibrado de la misma serie) | 31,58B (A3B) | no disponible | no disponible en esta ficha | OpenMDW-1.1 | GGUF en el Hub |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B (A3B) | no disponible | no disponible en esta ficha | OpenMDW-1.1 | Pesos BF16 en el Hub |
| ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 31,58B (A3B) | no disponible | no disponible en esta ficha | OpenMDW-1.1 | GGUF en el Hub |

No hay datos suficientes para comparar frente a modelos de otras familias o tamanos.

## Limitaciones y advertencias

- Todas las evaluaciones son del propio autor de la cuantizacion, con muestras reducidas en varios benchmarks (570 items en MMLU, 150 en GSM8K, 280 en MMLU-Pro directo, 84 en MMLU-Pro CoT); los intervalos de confianza son amplios y algunos protocolos no coinciden con el test completo estandar.
- No hay benchmark publicado que cuantifique la perdida de calidad respecto al modelo base en BF16, por lo que no puede asegurarse que la cuantizacion preserve el rendimiento oficial de NVIDIA.
- Idioma: no se declaran idiomas soportados; no hay evidencia de calidad en castellano.
- La cuantizacion a 3,036 bits por peso puede degradar tareas sensibles a precision numerica o a razonamiento profundo; no se han publicado pruebas en ese sentido.
- Riesgo de alucinacion: TruthfulQA MC1 de 67,93% indica margen perceptible de respuesta no veraz; debe validarse en flujos de conocimiento factual.
- Tool calling, uso de agentes y capacidades multimodales no constan como soportados por el repositorio; no deben asumirse.
- Licencia OpenMDW-1.1: existen terminos de redistribucion y uso adicionales a los de un permiso permisivo clasico; conviene revisar el texto completo antes de uso comercial.
- La longitud maxima oficial de contexto no esta declarada; 32K es el maximo verificado experimentalmente en NIAH, con KV `q8_0`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ausencia de validacion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF
- Build equilibrado de la misma serie: https://huggingface.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
