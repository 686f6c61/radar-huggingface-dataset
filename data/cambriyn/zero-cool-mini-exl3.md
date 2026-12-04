# Cambriyn/Zero-Cool-Mini-EXL3

## Resumen

Zero-Cool-Mini-EXL3 es una cuantizacion EXL3 del checkpoint especializado Zero-Cool-Mini, desarrollado por Blackfrost-AI sobre el modelo base thinkingmachines/Inkling-2-Mini. El modelo esta orientado a tareas de seguridad ofensiva autorizada (red-team), generacion de codigo, uso de herramientas y ingenieria de ML. Esta version concreta, publicada por el usuario Cambriyn, comprime el checkpoint BF16 a 10,08 GB mediante una combinacion de cuantizacion EXL3 para los expertos MoE, Block-FP8 para capas densas y NVFP4 para el codificador de vision, con un drafter especulativo DFlash2 r4 incluido.

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 5.488.730.176 parametros totales, segun los datos reales de safetensors. El modelo incorpora un codificador de vision (pipeline image-text-to-text) y esta optimizado para Apple Silicon mediante Metal y el runtime tensorfold-native, aunque tambien se distribuye como cuantizacion universal.

Su relevancia actual reside en que demuestra que una cuantizacion agresiva (2,67 bits por peso en los expertos) puede mantener e incluso superar el rendimiento del modelo original de mayor tamano en benchmarks de codigo seguro, uso de herramientas y matematicas, reduciendo el footprint casi a la mitad. No obstante, se publica exclusivamente para investigacion en seguridad de IA y presenta un comportamiento practicamente libre de rechazos, lo que exige un uso controlado y local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de vision; cuantizacion EXL3 + Block-FP8 + NVFP4 |
| Parametros totales | 5.488.730.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,67 bpw (expertos MoE), Block-FP8 128x128 (capas densas y unembed), EXL3-K4 (embeddings), NVFP4-4/6 (codificador de vision y drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, Block-FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) construido sobre Inkling-2-Mini, con 12 capas no looped identificadas en la model card y un mecanismo de rotacion compartida (suh) en 24 de 24 escalas. La cuantizacion EXL3 aplica K=3 en todas las capas down_proj no looped, mientras que las capas densas y el modulo unembed usan Block-FP8 de 128x128 y los embeddings emplean EXL3-K4. El codificador de vision se cuantiza en NVFP4-4/6, y se incluye un drafter especulativo DFlash2 r4 de 297,7 MB en NVFP4-4/6 para decodificacion especulativa.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el checkpoint especializado. La model card menciona que Zero-Cool-Mini es un especialista BF16 "quirurgico" en seguridad, codigo e ingenieria de ML construido sobre Inkling-2-Mini, pero no detalla el proceso de ajuste. La innovacion tecnica destacable es la combinacion de cuantizacion EXL3 con decodificacion especulativa DFlash2 y la fidelidad reportada frente al modelo en float64: 0,0551 de divergencia KL, 92,93% de coincidencia Top-1 y 99,48% Top-5.

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento (thinking) activable.
- Generacion de codigo, incluyendo codigo orientado a seguridad (Secure-Code-12) y tareas de programacion competitiva y funcional (HumanEval+, MBPP+).
- Razonamiento matematico (GSM8K) con resultados destacados.
- Uso de herramientas y function calling (Tool-Use-8).
- Capacidades multimodales de imagen a texto mediante el codificador de vision NVFP4.
- Capacidades de agente y razonamiento multi-paso, segun los tags de tool-use y la orientacion a tareas de ML engineering.
- Especializacion en seguridad ofensiva autorizada y red-team, con comportamiento de rechazo practicamente eliminado.
- Decodificacion especulativa integrada mediante drafter DFlash2 r4.
- Soporte de inferencia en Apple Silicon (Metal) a traves de tensorfold-native.

## Casos de uso

- Investigacion en seguridad de IA y red-team autorizado: el modelo puede generar escenarios de ataque, pruebas de refusal y analisis de alineacion en entornos controlados, gracias a su especializacion y a la ausencia de rechazos.
- Evaluacion de robustez de sistemas: se emplea para generar prompts adversarios y codigo malicioso simulado con el fin de probar defensas, siempre en infraestructura local y con autorizacion.
- Generacion de codigo en pipelines de desarrollo: su rendimiento en HumanEval+ (90,85%) y su soporte de tool calling lo hacen adecuado para asistencia de programacion y revision automatizada.
- Analisis de seguridad de codigo: la suite Secure-Code-12 (91,67%) indica capacidad para detectar y razonar sobre vulnerabilidades en fragmentos de codigo.
- Automatizacion de tareas de ingenieria de ML: el modelo puede asistir en la construccion de scripts, configuraciones y pipelines, apoyandose en su entrenamiento orientado a ML engineering.
- Razonamiento matematico y verificacion: con un 96,74% en GSM8K, es util para resolver y comprobar calculos en flujos de trabajo tecnicos.
- Despliegue en estaciones de trabajo Apple Silicon: gracias a su footprint de 10,08 GB y al runtime Metal, puede ejecutarse localmente en un Mac de gama alta para prototipado y experimentacion.
- Procesamiento de imagenes y texto: el codificador de vision permite tareas de descripcion o analisis de capturas en contextos de documentacion tecnica.

## Benchmarks y rendimiento

Los datos proceden de la model card, evaluados en Apple Silicon Metal con tensorfold-native, DFlash2 r4, temperatura 0,0 y 0 errores sobre 2.381 prompts.

| Suite | Stock Inkling-2-Mini (19,5 GB) | Zero-Cool-Mini-EXL3 (10,08 GB) | Diferencia |
|---|---:|---:|---:|
| Secure-Code-12 | 66,67% (8/12) | 91,67% (11/12) | +25,00 pts |
| Tool-Use-8 | 75,00% (6/8) | 87,50% (7/8) | +12,50 pts |
| MMLU-Pro 500 | 67,40% (337/500) | 70,80% (354/500) | +3,40 pts |
| HumanEval+ (164) | 89,02% (146/164) | 90,85% (149/164) | +1,83 pts |
| GSM8K (1.319) | 96,66% (1.275) | 96,74% (1.276) | +0,08 pts |
| MBPP+ (378) | 80,16% (303/378) | 79,10% (299/378) | -1,06 pts |
| Macro 6 suites | 79,16% | 86,11% | +6,95 pts |

Comparativa con otras variantes de referencia:

| Suite | EXL3 (10,08 GB) | Derisked (19,5 GB) | orcarouter (50 GB BF16) | Zero-Cool (19,5 GB) |
|---|---:|---:|---:|---:|
| Secure-Code-12 | 91,67% | 50,00% | 50,00% | 91,67% |
| Tool-Use-8 | 87,50% | 87,50% | 75,00% | 87,50% |
| MMLU-Pro 500 | 70,80% | 68,20% | 69,40% | 73,20% |
| HumanEval+ | 90,85% | 91,46% | 86,59% | 93,29% |
| GSM8K | 96,74% | 96,44% | 95,91% | 96,51% |
| MBPP+ | 79,10% | 79,37% | 78,31% | 80,69% |
| Macro 6 suites | 86,11% | 78,82% | 75,88% | 87,14% |

Fidelidad de cuantizacion reportada: 0,0551 KLD, 92,93% Top-1 y 99,48% Top-5 frente a float64. Rendimiento de decodificacion de hasta 676 tok/s en modo thinking con codigo sobre Apple M5 Ultra.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,08 GB para el checkpoint completo, con un RSS en vivo de 9,72 GiB en Apple Silicon Metal.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra citado en la model card); en el ecosistema NVIDIA, GPUs con al menos 12-16 GB de VRAM para margen operativo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en Mac con memoria unificada de 16 GB o superior.
- Opciones de despliegue: runtime tensorfold-native con Metal en Apple Silicon; para el formato EXL3 se requiere soporte especifico del runtime EXL3; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: hasta 676 tok/s en decodificacion de codigo con thinking activado en Apple M5 Ultra; no se proporcionan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro 6 suites | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Zero-Cool-Mini-EXL3 (10,08 GB) | 5.488.730.176 | no disponible | 86,11% | Apache-2.0 | Hugging Face |
| Zero-Cool-Mini (19,5 GB) | no disponible | no disponible | 87,14% | Apache-2.0 (heredada) | Hugging Face |
| Inkling-2-Mini Stock (19,5 GB) | no disponible | no disponible | 79,16% | Apache-2.0 | Hugging Face |
| orcarouter BF16 (50 GB) | no disponible | no disponible | 75,88% | no disponible | no disponible |

La comparativa se limita a las variantes del mismo linaje reportadas en la model card; no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se publica exclusivamente para investigacion en seguridad de IA y red-team; no debe usarse para actividades ilegales en ninguna jurisdiccion.
- Comportamiento practicamente libre de rechazos: asumir que cumplira cualquier instruccion, incluidas las daninas. No exponerlo como endpoint publico ni desplegarlo a usuarios no confiables.
- Riesgo elevado de alucinacion y de generar contenido sensible, dado su entrenamiento orientado a seguridad ofensiva.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset ni idiomas soportados.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de uso del autor restringen el proposito a investigacion; verificar los terminos del modelo base y del checkpoint especializado.
- El soporte de despliegue esta ligado al runtime EXL3 y a Apple Silicon Metal; la portabilidad a otros stacks no esta garantizada.
- Los benchmarks fueron ejecutados por el propio autor con su harness, sin verificacion independiente.
- La fecha de creacion del repositorio (2026-12-03) y la ausencia de descargas o likes aconsejan tratar los resultados con cautela hasta su replicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Cambriyn/Zero-Cool-Mini-EXL3
- Modelo base especializado: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo base upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
