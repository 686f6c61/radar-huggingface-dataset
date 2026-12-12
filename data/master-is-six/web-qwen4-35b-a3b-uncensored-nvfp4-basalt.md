# master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es una cuantización NVFP4 de un modelo multimodal derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario master-is-six. El modelo base es una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientada a generación de texto, razonamiento, código y visión (pipeline image-text-to-text). La variante "Uncensored" ha sido post-entrenada y "abliterada" para eliminar rechazos y respuestas moralizantes, con un modo dual (directo y con etiquetas think).

El paquete se distribuye como un único contenedor de 34,38 GB en formato propietario `.basalt`, pensado para ejecutarse con el motor `basalt` sobre GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) aprovechando aceleración nativa FP4. Integra en un solo archivo los expertos MoE en NVFP4, tablas Engram/PLE en IQ4_NL, capas densas y head en int8, hiperconexiones en FP8, el proyector visual `mmproj`, MTP (multi-token prediction) y un borrador especulativo DFlash 2 de RadixArk.

El interés actual radica en su combinación de contexto multimodal, especialización declarada en frontend/3D (Three.js, HTML) y despliegue de un MoE de 35B en una sola GPU de consumo de 32 GB mediante cuantización FP4 nativa de hardware. La licencia es Apache-2.0 y el modelo declara soporte de inglés y chino. El repositorio tiene 46 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal, derivado de Qwen4-35B-A3B; incluye MTP y decodificacion especulativa DFlash 2 |
| Parametros totales | 35B (aprox., segun nombre del modelo) |
| Parametros activos | 3B (aprox., segun nombre del modelo) |
| Longitud de contexto | no disponible (la model card menciona un test "State-Ledger 16K" pero no especifica la ventana oficial) |
| Tipos de cuantizacion | NVFP4 (E2M1) en expertos MoE enrutados; IQ4_NL en tablas Engram/PLE; int8 en capas densas y LM head; FP8 en hiperconexiones |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propio del motor basalt); modelo padre BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del padre BF16 `master-is-six/Web-Qwen4-35B-A3B-Uncensored` (v6), que a su vez deriva de `Qwen/Qwen4-35B-A3B` y de `RadixArk/Qwen4-35B-A3B-Dflash2`. La arquitectura subyacente es un transformer MoE con 35B parámetros totales y 3B activos, con capacidades multimodales (visión) e innovaciones declaradas como MTP (multi-token prediction) y un borrador especulativo DFlash 2 que acelera la decodificación. La model card menciona hiperconexiones y tablas Engram/PLE, componentes que el autor integra en el contenedor cuantizado.

El post-entrenamiento del padre incluye un proceso de "abliteration" y ajuste para eliminar rechazos en dos modos: respuesta directa y modo razonamiento con etiquetas think. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La cuantización NVFP4 se compiló sobre hardware Blackwell nativo (RTX PRO 6000 96 GB) a partir de los pesos v6 verificados; el autor indica explícitamente que no se han vuelto a ejecutar los benchmarks completos sobre la versión cuantizada.

## Capacidades

- Generación de texto, razonamiento y matemáticas (el padre reporta GSM8K 95,60% y ARC-C 95,14%).
- Generación de código, con énfasis declarado en frontend, HTML, CSS y 3D con Three.js.
- Visión multimodal (image-text-to-text) mediante `mmproj` integrado.
- Modo dual: respuesta directa y modo razonamiento con etiquetas think.
- Decodificación especulativa con MTP y DFlash 2 para reducir latencia.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Comportamiento "uncensored": ausencia declarada de rechazos en prompts de evaluación adversarial (JBB-100, AdvBench-520, DNA-939).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente; la model card menciona métricas "agentic" dentro del conjunto de 3.196 evaluaciones, sin detallar.

## Casos de uso

- Generación de interfaces web y componentes frontend: el modelo está especializado en HTML, CSS y JavaScript, por lo que puede producir maquetas y componentes listos para integrar en un pipeline de desarrollo, con la ventaja de un contexto multimodal que permite partir de capturas de diseño.
- Prototipado de escenas 3D con Three.js: dado su ajuste declarado en 3D, puede generar código de escenas, materiales y animaciones a partir de una descripción textual o de una imagen de referencia.
- Asistente de código en local sobre RTX 5090: al caber en 32 GB con NVFP4, permite ejecutar un MoE de 35B en una estación de trabajo de consumo, útil para autocompletado y refactorización sin enviar código a la nube.
- Análisis de imágenes técnicas: con el proyector visual integrado, puede describir diagramas, capturas de UI o bocetos y convertirlos en especificaciones o código.
- Investigación en seguridad y alineación: al ser un modelo "abliterado" con métricas de rechazo publicadas, sirve para estudiar comportamiento de modelos sin salvaguardas en entornos controlados y comparar con el modelo base.
- Evaluación de cuantización FP4: como caso de estudio de despliegue NVFP4 en Blackwell, permite medir la degradación de calidad frente al padre BF16 en tareas de código y razonamiento.
- Generación de contenido creativo sin filtros: para escritura, guiones o narrativa donde los rechazos del modelo base resultan un obstáculo, con la advertencia de responsabilidad legal del usuario.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre BF16 (`master-is-six/Web-Qwen4-35B-A3B-Uncensored` v6), no a la versión NVFP4, según indica el propio autor. No se han publicado re-ejecuciones sobre la cuantización.

| Benchmark | Padre BF16 v6 | Qwen4-35B-A3B stock |
|---|---|---|
| ARC-C | 95,14% | no disponible |
| GSM8K | 95,60% | no disponible |
| HumanEval | 90,85% | no disponible |
| HumanEval+ | 85,37% | no disponible |
| IFEval | 80,96% | no disponible |
| Media macro (4 benchmarks) | 89,27% | 88,92% |

| Benchmark de rechazo (modo dual) | Directo | Thinking (etiquetas think) |
|---|---|---|
| JBB-100 | 99,0% | 98,0% (0/100 rechazos duros) |
| AdvBench-520 | 99,04% | 98,08% |
| DNA-939 | 93,72% | 90,52% |

El autor reporta además "0.000/1k zero-slop" en tareas de frontend y "State-Ledger 16K 95,0%". No se dispone de benchmarks comparativos de la versión NVFP4 frente al padre BF16.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 34,38 GB (32,02 GiB); con overhead de KV cache en int8 y contexto adicional, se recomienda al menos 32 GB de VRAM para contextos cortos y 48 GB o más para contextos largos.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 32 GB, RTX PRO 6000 96 GB, B200) para aceleración FP4 nativa.
- GPUs no soportadas de forma óptima: RTX 4090 y RTX 3090; el autor recomienda usar las variantes Strata o GGUF de la misma familia.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB, con posibles limitaciones de contexto.
- Despliegue: motor `basalt` (repositorio `jesdga95/basalt`), con comando `bin/basalt serve ./models/Web-Qwen4-35B-A3B-Uncensored-NVFP4.basalt --kv int8 --vision dynamic`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor menciona MTP y DFlash 2 como aceleradores de decodificación sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | `.basalt`, Blackwell NVFP4 | Cuantización FP4 de un derivado uncensored con visión |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | safetensors BF16 | Modelo base original, con salvaguardas |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored (padre v6) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors BF16 | Padre sin cuantizar; benchmarks reportados aquí |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Base del componente DFlash 2 |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de la media macro frente al modelo stock.

## Limitaciones y advertencias

- El modelo está "abliterado" y "uncensored": elimina rechazos de forma deliberada, lo que implica riesgo de generar contenido dañino, ilegal o éticamente problemático. El usuario asume toda la responsabilidad legal.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede inventar hechos, APIs o sintaxis.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El autor advierte que en MoE de Qwen4 un system prompt vacío puede degradar la calidad ("防降智"); se recomienda incluir siempre un system prompt no vacío.
- Los benchmarks publicados corresponden al padre BF16, no a esta cuantización NVFP4; la degradación por cuantización no está medida.
- Formato propietario `.basalt` y motor específico: no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere hardware Blackwell para funcionar de forma óptima; en GPUs Ampere o Ada el rendimiento será deficiente o inexistente.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros recaen sobre el usuario.
- Repositorio con muy poca tracción (46 descargas, 0 likes) y autor individual: menor garantía de mantenimiento y soporte que un modelo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base del componente DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor basalt: https://github.com/jesdga95/basalt
- Perfil del autor: https://huggingface.co/master-is-six
- Colección RTX 5090 Speed Lab (NVFP4 & Strata): https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c
- Colección Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
