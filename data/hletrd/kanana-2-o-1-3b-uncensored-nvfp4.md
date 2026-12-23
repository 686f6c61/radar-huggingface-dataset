# hletrd/kanana-2-o-1.3b-Uncensored-NVFP4

## Resumen

kanana-2-o-1.3b-Uncensored-NVFP4 es una cuantizacion NVFP4 (4 bits) del modelo omnimodal hletrd/kanana-2-o-1.3b-Uncensored, un derivado sin censura del kanana-2-o-1.3b de Kakao, de 1.300 millones de parametros y disenado para tareas de imagen-texto-a-texto (image-text-to-text) en coreano e ingles. El modelo original combina un decodificador de texto con torres de vision y audio, y esta version cuantizada reduce el peso del repositorio a 1,44 GB mediante la libreria compressed-tensors.

La cuantizacion aplica FP4 E2M1 con grupos de 16 y escalas FP8 E4M3 a las 224 proyecciones lineales del decodificador de texto, mientras que lm_head, las 225 tensores de vision y las 268 tensores de audio se mantienen en BF16 sin alterar. El resultado es un modelo de 4 bits que cabe en GPU de consumo y que, segun la model card, mantiene un 88,75% de acuerdo top-1 con la version BF16 y una divergencia KL media de 0,0511.

Su relevancia actual radica en que permite desplegar un modelo omnimodal (texto, imagen y audio) con licencia abierta Kanana Open License en hardware modesto, con soporte de vLLM y un plugin de Kakao incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omnimodal (decodificador de texto + torres de vision y audio); detalles internos no disponibles |
| Parametros totales | 1.300 millones (1.3b, segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 (W4A16): FP4 E2M1 con grupos de 16 y escalas FP8 E4M3 en lineales del decodificador de texto; BF16 en lm_head, vision y audio |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (other) |
| Formato de pesos | safetensors (compressed-tensors), 1,44 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer omnimodal de 1.300 millones de parametros que integra un decodificador de texto con modulos de vision y audio, lo que permite entrada de imagen-texto y salida de texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original ni en la variante Uncensored.

Esta version concreta es una cuantizacion post-entrenamiento realizada con compressed-tensors: las 224 proyecciones lineales del decodificador de texto se cuantizan a FP4 E2M1 con escalas por grupo de 16 en FP8 E4M3, mientras que lm_head, los 225 tensores de vision y los 268 tensores de audio permanecen en BF16 con coseno de similitud 1,000000 respecto al original. La model card indica que en la actualizacion del 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala, y se eliminaron las escalas de activacion porque redondear las activaciones degradaba demasiado la precision en GPU Blackwell. El modelo requiere el plugin de vLLM de Kakao, incluido en la carpeta vllm/ del repositorio, junto con vLLM 0.34.0.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision en BF16.
- Procesamiento de audio mediante la torre de audio en BF16.
- Razonamiento y matematicas basicas: GSM8K flex del 55,34% en la variante Uncensored (frente al 51,48% del base).
- Seguimiento de instrucciones: IFEval estricto del 81,29% en prompt y del 73,75% en instruccion.
- Plantilla con modo think y no_think (etiquetas think), segun la evaluacion en BF16 con plantilla por defecto no_think.
- Variante sin censura: el autor la etiqueta como uncensored, con cambios minimos en MMLU (-0,06 pp) y HellaSwag (+0,02 pp) respecto al base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en coreano e ingles: el modelo acepta imagen y texto y responde en texto, con una ventana de 32.768 tokens que permite mantener conversaciones multi-turno con historial largo.
- Descripcion y analisis de imagenes en produccion: la torre de vision permanece en BF16, por lo que la calidad de percepcion visual no se ve afectada por la cuantizacion del decodificador.
- Transcripcion y comprension de audio: la torre de audio en BF16 permite integrar el modelo en pipelines de analisis de voz o audio sin cuantizar esa parte.
- Despliegue en GPU de consumo: con 1,44 GB de pesos en NVFP4, el modelo cabe en tarjetas de gama media y permite servir inferencia local con vLLM y el plugin de Kakao.
- Evaluacion de modelos sin censura: util para investigadores que necesitan estudiar el comportamiento de un modelo omnimodal sin filtros de contenido, comparando contra el base kanana-2-o-1.3b.
- Prototipado rapido de aplicaciones multimodal: el tamano reducido y el formato compressed-tensors facilitan iterar en entornos con VRAM limitada antes de escalar a modelos mayores.
- Fine-tuning o adaptacion sobre la variante cuantizada: el formato safetensors y la licencia abierta permiten experimentar con adaptadores sobre el modelo en entornos de investigacion.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a BF16 (ventanas de 512 tokens, escalas aplicadas por vLLM):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| hletrd NVFP4 (W4A16) | 1,44 GB | 0,04506 | 0,05360 | 0,05465 | 0,05110 | 88,75% | 6/7 (BF16 6/7) |

Perplejidad en vLLM sobre NVIDIA DGX Spark:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| hletrd NVFP4 | solo pesos | 41,4 | 44,6 |
| BF16 | - | 38,7 | 43,4 |

Con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 50,0 y 51,6, motivo por el que el autor elimino las escalas de activacion.

Capacidad frente al modelo base (BF16, transformers, plantilla no_think, decodificacion greedy, max_len 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09% | 54,03% | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02% / 51,48% | 14,40% / 55,34% | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29% | 47,27% | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36% | 54,38% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08% / 83,09% | 73,75% / 81,29% | -3,33 / -1,80 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,44 GB en NVFP4; con cache KV y overhead de vLLM, se estima un consumo de entre 3 y 6 GB segun la longitud de contexto (estimacion propia, no confirmada por el autor).
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor); cualquier GPU Blackwell con soporte NVFP4 deberia funcionar, aunque no se confirma en la model card.
- GPU de consumo: cabe en tarjetas consumer con 8 GB o mas de VRAM, siempre que el backend soporte NVFP4; no se especifican modelos concretos.
- Opciones de despliegue: vLLM 0.34.0 con el plugin de Kakao incluido en la carpeta vllm/ del repositorio; llama.cpp, Ollama y TGI no estan mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento MMLU |
|---|---|---|---|---:|---:|
| hletrd/kanana-2-o-1.3b-Uncensored-NVFP4 | 1,3B | 32.768 | NVFP4 (1,44 GB) | Kanana Open License | 54,03% (BF16) |
| hletrd/kanana-2-o-1.3b-Uncensored | 1,3B | no disponible | BF16 | Kanana Open License | 54,03% |
| kakaocorp/kanana-2-o-1.3b | 1,3B | no disponible | BF16 | Kanana Open License | 54,09% |

La version NVFP4 reduce el tamano de 1,44 GB frente al BF16 del modelo base, con una perdida de calidad medida en KL media de 0,0511 y 88,75% de acuerdo top-1. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta uncensored implica que el modelo puede generar contenido sin filtros; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion propio de un modelo de 1,3B: MMLU del 54% y GSM8K estricto del 14,40% indican capacidad limitada en razonamiento y matematicas.
- La cuantizacion NVFP4 solo es compatible con backends que soporten ese formato; la model card solo documenta vLLM con el plugin de Kakao.
- El modelo requiere codigo personalizado (custom_code) y el plugin de vLLM incluido en el repositorio, lo que anade complejidad de despliegue.
- Idiomas limitados a coreano e ingles; no se garantiza un rendimiento adecuado en castellano.
- La licencia Kanana Open License Agreement impone condiciones especificas de uso; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de un uso comercial.
- Las escalas de activacion se eliminaron por la perdida de precision en GPU Blackwell; el rendimiento puede variar en otras arquitecturas.
- No hay informacion sobre soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/LICENSE
- Aviso de datasets: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/NOTICE
