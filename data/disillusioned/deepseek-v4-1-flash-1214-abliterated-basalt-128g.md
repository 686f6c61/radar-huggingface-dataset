# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G es un empaquetado en formato Basalt v3 de un modelo DeepSeek V4.1 Flash de tipo Mixture of Experts (MoE) en precision mixta, convertido por el usuario disillusioned a partir de la release GGUF de OrcaRouter. El modelo es solo texto: se omiten los pesos de vision y de DSpark, y se incluye tokenizer, plantilla de chat y una tabla Engram IQ4_NL de 110,6 GB. La etiqueta "128G" hace referencia al objetivo de memoria de OrcaRouter, no al tamano en disco del archivo (227,55 GB).

La relevancia de este paquete radica en que demuestra una inferencia MoE de gran escala sobre hardware de consumo mediante un motor (Basalt 0.10.0) que combina pesos residentes en GPU, expertos en RAM y expertos respaldados por NVMe, con lecturas solapadas. En una configuracion de 2x RTX PRO 6000 Max-Q (96 GB cada una) se miden unos 120 tok/s de decodificacion estables desde prompts de 58 tokens hasta 205.156 tokens, con prefill que escala de 3,9k a 5,1k tok/s. El modelo ha sido "abliterated", es decir, se ha reducido su comportamiento de rechazo, lo que exige salvaguardas adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en precision mixta (Basalt v3 pack) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion medida con `--max-context 1048576`); ejemplo de despliegue con 131.072 |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS (expertos enrutados); IQ4_NL (tabla Engram, 110,6 GB); KV cache fp8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Basalt (.basalt, archivo unico de 227,55 GB); origen GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts en el que los expertos enrutados se almacenan en formatos de cuantizacion muy agresivos (IQ1_S, IQ1_M, IQ2_XXS) mientras que la tabla Engram, de 110,6 GB, se guarda en IQ4_NL. El empaquetado Basalt separa explicitamente pesos densos y expertos enrutados, lo que permite colocarlos en distintos niveles de memoria (VRAM, RAM y NVMe) y gestionar la lectura bajo demanda de los expertos no residentes. El modelo base es la release GGUF de OrcaRouter, que a su vez aplico un proceso de "abliteration" para reducir el comportamiento de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original mas alla de la mencion a "DSpark" (cuyos pesos se omiten en este paquete) y la tabla Engram. El motor Basalt 0.10.0 aporta soporte de decodificacion especulativa (`--spec 8` para prompt lookup), KV cache en fp8 y modos de colocacion `--gpu-mode split` y `--ple-io direct`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo "thinking" activable: la model card reporta fases de razonamiento (por ejemplo, 4,34 s en una ejecucion de prosa) antes del primer token visible.
- Conversacion multi-turno con ventanas de contexto muy largas (hasta ~1M tokens configurados).
- Generacion de prosa y respuestas estructuradas (workloads "structured", "conversation" y "prose" medidas en los benchmarks).
- Capacidad de procesar prompts de hasta 205.156 tokens medidos, con prefill de 5.107 tok/s en ese tamano.
- No incluye vision ni DSpark (pesos omitidos en este empaquetado).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Analisis de documentos largos: el modelo mantiene decodificacion a ~120 tok/s con prompts de 205k tokens, lo que permite resumir o extraer informacion de contratos, informes o bases de codigo extensas sin degradacion de velocidad.
- Atencion al cliente multi-turno: con contexto configurable hasta 1M tokens y modo thinking, puede gestionar conversaciones largas con historial extenso y razonamiento previo a la respuesta.
- Generacion de prosa y contenido editorial en ingles y chino: los benchmarks de "prose" muestran 124,9 tok/s de decodificacion con TTFT de 0,17 s en prompts cortos.
- Investigacion sobre alineacion y seguridad: al ser un modelo "abliterated" con licencia MIT, es util para estudiar comportamiento de rechazo, sesgos y eficacia de salvaguardas en entornos controlados.
- Despliegue en hardware de consumo con expertos en NVMe: la configuracion de una RTX 5090 (32 GB) con 64 GB de RAM y SSD NVMe PCIe 5.0 coloca 18,9 GiB en GPU, 7,9 GiB en RAM y 79,1 GiB de expertos en NVMe, lo que permite ejecutar el modelo en una estacion de trabajo.
- Evaluacion de motores de inferencia MoE: el paquete incluye artefactos de benchmark (`bench-deepseek128g-2card-20261221.json`) y metodologia reproducible para comparar motores y configuraciones de colocacion de expertos.
- Procesamiento por lotes de prompts estructurados: el workload "structured" alcanza 126,5 tok/s de decodificacion y 538 tok/s de prefill con TTFT de 0,18 s.

## Benchmarks y rendimiento

Rendimiento medido en 2x NVIDIA RTX PRO 6000 Max-Q (96 GB GDDR7 cada una, 300 W), 64 GB de RAM, Basalt 0.10.0, `--kv fp8 --max-context 1048576 --gpu-mode split --ple-io direct`, expertos completamente residentes en 192 GB de VRAM y tabla Engram de 110,6 GB leida desde NVMe bajo demanda. Decodificacion greedy, prompts verificados en frio (`cached_tokens=0`).

| Workload | Prompt tokens | Decode tok/s | Prefill tok/s | TTFT s |
|---|---:|---:|---:|---:|
| structured | 58 | 126,5 | 538 | 0,18 |
| conversation | 68 | 125,5 | 590 | 0,18 |
| prose | 48 | 124,9 | 492 | 0,17 |
| 25k | 25.269 | 119,6 | 3.946 | 6,56 |
| 51k | 51.224 | 120,2 | 4.491 | 11,66 |
| 102k | 102.317 | 119,9 | 4.969 | 21,22 |
| 205k | 205.156 | 119,9 | 5.107 | 41,11 |

Con modo thinking activado, las tasas de decodificacion se mantienen en 118-125 tok/s en servidor; el TTFT pasa a medirse hasta el primer token de contenido e incluye la fase de razonamiento (4,34 s en la ejecucion de prosa). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en la configuracion de 2x RTX PRO 6000 Max-Q, los expertos y pesos densos ocupan 192 GB de VRAM (sin offload de expertos). En una RTX 5090 de 32 GB, la colocacion de arranque del baseline de 8 GiB es 18,9 GiB en GPU, 7,9 GiB en RAM y 79,1 GiB de expertos respaldados por NVMe.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Max-Q (96 GB cada una) para expertos completamente residentes; NVIDIA RTX 5090 (32 GB, Blackwell SM 120) con 64 GB de RAM y SSD NVMe PCIe 5.0 para configuracion con expertos en disco.
- Cabe en GPU de consumo: si, en RTX 5090 con 32 GB, aunque con expertos en NVMe y dependencia del ancho de banda del SSD.
- Opciones de despliegue: Basalt 0.10.0 (servidor `./bin/basalt serve`), con `--gpu-mode split` para multi-GPU, `--kv fp8`, `--max-context`, `--resident-budget-gib`, `--ram-reserve-mib`, `--ple-io direct` y `--spec 8` para prompt lookup. Requiere driver NVIDIA compatible, cuBLAS 13 y uv.
- Latencia y throughput: decodificacion ~120 tok/s independiente del contexto (58 a 205k tokens); prefill de 3,9k a 5,1k tok/s entre 25k y 205k tokens; TTFT de 0,17-0,18 s en prompts cortos y 41,11 s para un prompt de 205k tokens.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base del que deriva este empaquetado:

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G | Basalt | 227,55 GB | MIT | Solo texto; omite vision y DSpark; tabla Engram IQ4_NL |
| orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF | GGUF | no disponible | no disponible | Modelo base; misma reduccion de rechazo |

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se ha reducido su comportamiento de rechazo y puede generar contenido danino. La model card lo marca como uso de investigacion y exige salvaguardas antes del despliegue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking anade una fase de razonamiento que puede aumentar la latencia del primer token visible.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- No incluye pesos de vision ni de DSpark, por lo que no admite tareas multimodales.
- La tabla Engram de 110,6 GB no cabe en la VRAM restante junto a los expertos ni en 64 GB de RAM en la configuracion de dos tarjetas, y se lee desde NVMe bajo demanda; esto introduce dependencia del rendimiento del SSD.
- En configuraciones de una sola GPU con expertos en NVMe, el rendimiento esta limitado por los niveles SSD/RAM.
- La licencia MIT permite uso comercial, pero el aviso de uso de investigacion de la model card deberia revisarse antes de produccion.
- El archivo unico ocupa 227,55 GB en disco; el etiquetado "128G" corresponde al objetivo de memoria, no al tamano del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G
- Modelo base (GGUF): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/tree/5eb4c98642af002456366f559d3b27419d2cc53b
- Notas de uso del modelo base: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Release de Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/platforms.md#release-archives
- Metodologia de benchmark: https://basaltllm.com/showcase/engine-comparison/
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Artefacto de benchmark: `bench-deepseek128g-2card-20261221.json` (en el repositorio del modelo)
