# karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k

## Resumen
Muse-Glimmer-1.5-30B-FITQ-16G-32k es un punto de control cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664. Su objetivo es ejecutar el modelo completo en un presupuesto de 16 GiB de VRAM con una ventana de contexto de 32.000 tokens, empleando un bitrate efectivo de 2,93 bpw y un tamano de pesos de 13,86 GB.

Resuelve el problema de la memoria necesaria para servir un modelo de 30.000 millones de parametros en GPUs de gama profesional con 16 GB, como la NVIDIA RTX A4000 (arquitectura sm_86). La cuantizacion es independiente del hardware: el mismo archivo `.fitq` funciona en CUDA sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y en Apple Metal sin reconversion especifica.

El repositorio incluye ademas un borrador especulativo DFlash-2 en GGUF (5 capas, B=16, 1,49 GB) que permite decodificacion especulativa sin perdida con los runtimes AmpereXceed-Dense (axd) y VoltaXceed-Dense (vxd). El modelo deriva de un modelo base con licencia Apache 2.0, por lo que la distribucion y el uso comercial estan permitidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 30B nominales segun el nombre del modelo; los metadatos del Hub reportan 2.772.159.744 en pesos completos, dato no coincidente con la nomenclatura de 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (ajuste de cuantizacion `32k`) |
| Tipos de cuantizacion | FITQ 1.0 con trellis quantization, bitrate efectivo 2,93 bpw; KV cache en `q8`; borrador especulativo VTQ_T4 en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | `.fitq` (formato propio, hardware-neutral) + borrador `.gguf` |

Datos adicionales del punto de control:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 15,3 GB |
| Presupuesto de VRAM objetivo | 16 GiB |
| Modo de calidad declarado | `--quality fast` |
| Verificacion de integridad | `fitq verify PASS`, SHA-256 `829d924d39596ccb4b348ff2...` |
| GPU de referencia | NVIDIA RTX A4000 16GB (sm_86) |
| Fecha de publicacion | 2026-12-20 04:12:56 UTC |
| Descargas / likes | 31 / 0 |

## Arquitectura y entrenamiento
Se trata de un derivado cuantizado, no de un modelo entrenado desde cero. El punto de control original es meta-models/Muse-Glimmer-1.5-30B, un modelo con pipeline image-text-to-text, es decir, con capacidades de vision y lenguaje. La model card no especifica la arquitectura del transformer base (numero de capas, dimensiones, atencion, etc.), ni los datos de entrenamiento, ni si se aplico RLHF o DPO; toda esa informacion deberia consultarse en la ficha del modelo base.

La innovacion tecnica de esta version es el esquema FITQ 1.0: una cuantizacion en red (trellis quantization) que reduce el modelo hasta 2,93 bits por peso manteniendo la asignacion determinista y neutral respecto al hardware. La conversion se realizo en EPYC2 con tres Tesla V100 (sm_70) usando el fork publico wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq. El archivo resultante no necesita reconvertirse para distintas generaciones de GPU; lo unico que determina la asignacion de cuantizacion es el presupuesto de VRAM (16 GiB), el contexto (32k) y el tipo de KV cache (q8).

El repositorio incorpora un borrador especulativo DFlash-2 (`muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf`, 5 capas, B=16, 1,49 GB / 1,39 GiB, VTQ_T4) compatible con los runtimes AmpereXceed-Dense y VoltaXceed-Dense, para decodificacion especulativa sin perdida (`--no-relax`). El mismo borrador sirve tanto para la variante original como para la variante sin censura del modelo base.

## Capacidades
- Generacion de texto conversacional en ingles y coreano segun los ejemplos de la model card (idiomas adicionales no disponibles).
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), lo que permite prompts multimodales.
- Razonamiento y generacion de codigo: el ejemplo de uso incluido es la escritura de una busqueda binaria iterativa en Python.
- Decodificacion especulativa sin perdida mediante el borrador DFlash-2 incluido y los runtimes `axd` y `vxd`.
- Ejecucion con KV cache en `q8` y contexto de hasta 32.000 tokens.
- Portabilidad de hardware: mismo archivo `.fitq` en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, y en Metal.
- Soporte de tool calling / function calling, agentes y multilingue: no disponible en la informacion proporcionada.
- Capacidades especiales (modo de razonamiento elaborado, audio, etc.): no disponible.

## Casos de uso
- Asistente de programacion en una estacion de trabajo con RTX A4000: el modelo cabe en 16 GiB de VRAM con contexto de 32k, de modo que puede resolver tareas de codigo que requieren leer varios ficheros de un proyecto en un unico prompt.
- Atencion al cliente multimodal: al aceptar imagenes y texto, puede gestionar conversaciones en las que el usuario adjunta capturas de pantalla o fotos de productos, con 32k tokens de contexto para historial.
- Analisis de documentos escaneados en entornos on-premise: el modelo no necesita salir a la nube porque la cuantizacion a 13,86 GB permite ejecutarlo en una GPU de oficina con 16 GB.
- Prototipado rapido con decodificacion especulativa: el borrador DFlash-2 incluido permite acelerar la generacion en los runtimes `axd`/`vxd`, util en entornos de desarrollo donde se prioriza latencia interactiva.
- Despliegue en flotas heterogeneas: al ser un formato `.fitq` neutral respecto al hardware, el mismo archivo puede servirse en V100, A100, H100 o RTX 30/40/50 sin reconvertir, lo que simplifica la gestion de artefactos.
- Evaluacion comparativa de cuantizacion: para investigadores que quieran medir el impacto de FITQ 1.0 a 2,93 bpw frente al modelo base, el repositorio ofrece verificacion SHA-256 y un drafter reutilizable.
- Inferencia en Apple Silicon: la especificacion FITQ 1.0 contempla ejecucion en Metal, lo que permite usar el modelo en equipos Mac con memoria unificada suficiente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones frente al modelo base sin cuantizar.

## Requisitos de hardware
- VRAM estimada: 16 GiB para los pesos (13,86 GB) mas la KV cache en `q8` para un contexto de 32.000 tokens; la cifra de 16 GiB es el presupuesto declarado por el autor.
- GPU de referencia: NVIDIA RTX A4000 16GB (sm_86). El mismo archivo funciona en sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, por lo que cubre V100, A100, RTX 30/40/50 y H100.
- Compatibilidad con consumer GPU: se indica que el formato es portable a CUDA sm_80+ y Metal; el encaje exacto en GPUs de consumo con 16 GB (RTX 4080, 4060 Ti 16GB) es previsible por la VRAM declarada, aunque no se documenta especificamente.
- Despliegue: runtimes FITQ (`axd` para AmpereXceed-Dense y `vxd` para VoltaXceed-Dense), con opcion de decodificacion especulativa usando el drafter GGUF incluido. No se menciona soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el efecto de la decodificacion especulativa sin perdida depende del borrador de 5 capas DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-16G-32k | 30B nominales | 32k | 16 GiB | Apache 2.0 | FITQ 1.0 + GGUF (drafter) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B nominales | no disponible | no disponible | Apache 2.0 | no disponible |
| Otros modelos cuantizados de 30B a 3-4 bits | 30B | 32k aprox. | 16-24 GiB | variable | GGUF/AWQ/GPTQ |

La informacion disponible no incluye otros modelos de referencia comparables con datos de rendimiento; la comparativa se limita a la relacion con el modelo base del que deriva.

## Limitaciones y advertencias
- Es un derivado cuantizado a 2,93 bpw en modo `--quality fast`; es esperable cierta perdida de calidad frente al modelo base de 30B, aunque el autor no publica mediciones del deterioro.
- Los metadatos del Hub reportan 2.772.159.744 parametros en pesos completos, incoherente con el nombre de 30B; conviene verificar la ficha del modelo base antes de asumir el tamano real.
- No se documentan los idiomas soportados; los ejemplos de la model card solo cubren ingles y coreano.
- No se especifican sesgos conocidos, tasas de alucinacion ni comportamiento en contextos largos cercanos al limite de 32k.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar la atribucion al modelo base meta-models/Muse-Glimmer-1.5-30B y sus terminos.
- La ejecucion requiere los runtimes específicos `axd` o `vxd`; no hay integracion documentada con ecosistemas como vLLM, llama.cpp u Ollama, lo que limita su adopcion directa en pipelines estandar.
- El repositorio tiene solo 31 descargas y 0 likes, y el punto de control es reciente (20 de diciembre de 2026), por lo que la validacion comunitaria es minima.
- El borrador especulativo DFlash-2 solo esta probado con `axd` y `vxd`; fuera de esos runtimes no se garantiza la aceleracion.

## Enlaces
- Punto de control en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense (axd): https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense (vxd): https://github.com/wjsghk7664/VoltaXceed-Dense
- Ficheros de verificación: `SHA256SUMS.txt` y `LICENSE` en el repositorio del punto de control
