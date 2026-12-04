# haipm1998/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un paquete de despliegue en formato `.basalt` del modelo Qwen4-35B-A3B-Uncensored-NVFP4, publicado por el usuario haipm1998. No se trata de un modelo entrenado desde cero, sino de una reempaquetadura lista para ejecutar con el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (arquitectura `sm_120`). El paquete incluye el drafter especulativo MTP, el codificador de vision Qwen3-VL y un perfil de enrutamiento de expertos ajustado (`qwen4exp-40x256.prof`).

El modelo subyacente es un transformer de mezcla de expertos (MoE) con arquitectura `qwen4exp`: 40 capas, 256 expertos por capa y tamano oculto de 2048. Con 35.000 millones de parametros totales y unos 3.000 millones activos por token (denotado por el sufijo A3B), esta disenado para ejecutarse en hardware de consumo mediante cuantizacion agresiva de los expertos enrutados a NVFP4 y de las proyecciones densas a Q6_K. El contexto nativo alcanza 1.048.576 tokens.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un MoE grande en una GPU de 16 GiB mediante colocacion hibrida de expertos entre VRAM y RAM fijada (page-locked), con velocidades de decodificacion superiores a 78 tok/s y una tasa de aceptacion del drafter especulativo en torno al 61-68%. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE, 40 capas, 256 expertos por capa, hidden size 2048) |
| Parametros totales | 35.000 millones (aproximado, segun denominacion 35B) |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativo; configurado a 524.288 en el benchmark |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas Q6_K (250 tensores); normas y tensores pequenos en BF16/F32; tabla PLE F8_E4M3 convertida a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propietario del motor Basalt); tamano 45,36 GB (42,24 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, con un tamano oculto de 2048. El modelo base es Qwen4-35B-A3B-Uncensored-NVFP4, del cual este paquete es una reempaquetadura bit a bit de los expertos enrutados en NVFP4, sin recuantizacion adicional. Las proyecciones densas se almacenan en Q6_K y las normas y tensores pequenos en BF16/F32. La tabla PLE (`per_layer_token_embd`) se convierte de F8_E4M3 a Q8_0.

El paquete incorpora tres componentes tecnicos destacables: un drafter especulativo MTP (multi-token prediction) que acelera la decodificacion, un codificador de vision Qwen3-VL de aproximadamente 864 MiB que se mantiene en RAM fijada y solo ocupa ranuras de cache de expertos durante la codificacion de imagenes, y un perfil de enrutamiento de expertos (`qwen4exp-40x256.prof`) que optimiza la colocacion de expertos entre VRAM y RAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables: `none`, `low`, `high` (por defecto; `medium` se mapea a `high`) y `max` (`xhigh`).
- Capacidad de vision mediante el codificador Qwen3-VL incluido, con modo `dynamic` que carga el encoder solo al procesar imagenes.
- Razonamiento multi-paso con trazas de pensamiento controlables por el modo de esfuerzo.
- Decodificacion especulativa mediante drafter MTP, con tasas de aceptacion del 61-68% en las pruebas publicadas.
- Soporte de contexto largo de hasta 1.048.576 tokens nativos, con techo elastico de KV configurable (524.288 tokens en el benchmark sobre 16 GiB de VRAM).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codificacion local: con modo de esfuerzo `low`, el modelo genera respuestas mas cortas y rapidas, adecuado para autocompletado y revision de codigo en un equipo de desarrollo sin depender de la nube. La decodificacion superior a 90 tok/s en prompts cortos lo hace viable para uso interactivo.
- Analisis de documentos extensos: la ventana de contexto de hasta 524.288 tokens configurada permite procesar libros completos, bases de codigo o expedientes largos en una sola pasada, con velocidades de prefill de 4.208 tok/s en cache caliente.
- Procesamiento de imagenes y documentos escaneados: el codificador Qwen3-VL integrado permite extraer informacion de capturas, diagramas o PDFs renderizados, con el encoder en RAM fijada para no desplazar expertos de la VRAM.
- Despliegue en estaciones de trabajo con GPU de consumo: la colocacion hibrida de expertos (62% en VRAM, 38% en RAM) permite ejecutar un MoE de 35B en una RTX 5060 Ti de 16 GiB, lo que habilita prototipado e investigacion en hardware asequible.
- Generacion de contenido sin filtros de censura: al tratarse de una variante "uncensored", puede emplearse en investigacion sobre sesgos, red teaming y evaluacion de seguridad de modelos, con las precauciones legales y eticas correspondientes.
- Experimentacion con decodificacion especulativa: el drafter MTP incluido y el perfil de expertos permiten estudiar el rendimiento de tecnicas de aceleracion en arquitecturas MoE con cuantizacion NVFP4 sobre Blackwell.

## Benchmarks y rendimiento

Medidos con `basalt serve` en una NVIDIA GeForce RTX 5060 Ti (16 GiB VRAM, `sm_120`, PCIe 13,4 GB/s), Intel Core i5-12400F (AVX2), 80 GiB RAM, Windows x64, CUDA 13.4. Configuracion: `--kv int8 --max-context 524288 --max-running 1 --vision dynamic --expert-cache auto --vram-reserve-mib 700 --expert-profile qwen4exp-40x256.prof`. Colocacion: 10,5 GiB (62%) de expertos en VRAM, 6,4 GiB (38%) en RAM fijada, 0% en SSD.

| Carga | Tokens de prompt | Velocidad de prefill | Velocidad de decodificacion | Aceptacion MTP | Tasa de acierto de expertos en GPU |
|---|---:|---:|---:|---:|---:|
| Prompt corto | 478 | 274,5 tok/s (1,74 s) | 90,3 tok/s (367 tok) | 203 / 323 (62,8%) | 98,4% |
| Prompt largo (frio) | 11.772 | 437,6 tok/s (26,9 s) | 78,7 tok/s (940 tok) | 443 / 724 (61,2%) | 98,5% |
| Prompt largo (caliente) | 12.804 | 4.208,1 tok/s (3,04 s) | 92,8 tok/s (186 tok) | 114 / 168 (67,9%) | 97,2% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 45,36 GB en disco; en ejecucion, la configuracion de referencia usa 10,5 GiB de expertos en VRAM mas el techo elastico de KV (aproximadamente 100-220 MiB adicionales a 256K-512K de contexto con `--kv int8`).
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, GPUs de datacenter Blackwell). El motor Basalt requiere esta arquitectura.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GiB con colocacion hibrida de expertos en RAM fijada (38% de expertos fuera de VRAM).
- RAM del sistema: 80 GiB en la configuracion de referencia; se requiere RAM suficiente para alojar los expertos no residentes en VRAM y el encoder de vision (~864 MiB).
- Opciones de despliegue: motor Basalt (fork parcheado `pmhaidn/basalt`, rama `qwen4-35b-a3b-fork`), con servidor via `python -m serve.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 274,5 a 4.208,1 tok/s segun cache; decodificacion de 78,7 a 92,8 tok/s en las tres cargas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / 3B activos | 1.048.576 nativo | Apache 2.0 | Hugging Face (0 descargas) | Paquete `.basalt` para motor Basalt en Blackwell |
| Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Modelo base del paquete | Checkpoint de origen en NVFP4 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona con el motor Basalt y requiere GPUs NVIDIA Blackwell (`sm_120`); no es portable a otros motores de inferencia ni a arquitecturas anteriores.
- El fork de Basalt necesario (`pmhaidn/basalt`) incluye parches especificos (conversion de escala PLE a F32, `--short-read` y correccion de prestamo-devolucion de KV elastico); usar la version principal sin estos parches puede provocar fallos.
- La variante "uncensored" elimina filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; debe usarse con supervision y en contextos de investigacion controlados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de calidad.
- El rendimiento medido corresponde a una unica configuracion de hardware (RTX 5060 Ti, 16 GiB, 80 GiB RAM); en equipos con menos RAM el 38% de expertos no residentes podria provocar spill a SSD y degradar gravemente la latencia.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion comunitaria; la fecha de creacion (2026-12-04) es posterior a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (Qwen3-VL, drafter MTP) pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/haipm1998/Qwen4-35B-A3B-Uncensored-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fork parcheado de Basalt: https://github.com/pmhaidn/basalt/tree/qwen4-35b-a3b-fork
