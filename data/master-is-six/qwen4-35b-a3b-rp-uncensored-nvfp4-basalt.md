# master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt es una cuantización NVFP4 de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, afinado para roleplay y escritura creativa con un modo "uncensored" que elimina los rechazos de seguridad tanto en respuesta directa como en modo razonamiento (etiquetas think). La versión aquí descrita es un contenedor único de 34,38 GB en formato Basalt v2, pensado para ejecutarse nativamente en GPUs NVIDIA Blackwell.

El modelo parte de tres bases: el Qwen4-35B-A3B original de Qwen, un post-entrenamiento propio del autor (Qwen4-35B-A3B-RP-Uncensored, versión v4) y el bloque borrador especulativo Dflash2 de RadixArk. La cuantización combina expertos MoE en NVFP4 (E2M1), tablas Engram/PLE en IQ4_NL, capas densas y cabeza LM en int8, y hyper-connections en FP8, todo empaquetado en un solo archivo junto con el proyector visual (mmproj), MTP y el borrador especulativo.

Su relevancia radica en ofrecer un despliegue de un solo archivo para RTX 5090 y GPUs Blackwell profesionales, con decodificación especulativa integrada y capacidades de visión, orientado a aplicaciones de roleplay, escritura creativa y evaluación local sin restricciones de contenido. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con MTP y decodificación especulativa DFlash 2 |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1) en expertos enrutados; IQ4_NL en tablas Engram/PLE; int8 en capas densas y LM head; FP8 en hyper-connections |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (contenedor único .basalt, 34,38 GB); modelo padre en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 35B parámetros totales y 3B activos por token. Incluye un proyector visual nativo (mmproj) para entrada de imagen, además de MTP (multi-token prediction) y un bloque borrador especulativo DFlash 2 de RadixArk para decodificación especulativa. La cuantización Basalt v2 asigna precisión diferenciada por componente: NVFP4 a los expertos enrutados, IQ4_NL a las tablas de Engram/PLE, int8 a capas densas y cabeza de salida, y FP8 a las hyper-connections.

El post-entrenamiento se realizó sobre Qwen4-35B-A3B con el objetivo declarado de eliminar rechazos de seguridad ("abliterated" / "uncensored") en dos modos: respuesta directa y modo razonamiento con etiquetas think. El autor indica que las métricas publicadas corresponden al modelo padre BF16 (v4) y no se han re-ejecutado por separado para esta cuantización NVFP4. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo razonamiento con etiquetas think.
- Comprensión de imágenes (pipeline image-text-to-text con proyector visual nativo).
- Generación de código y matemáticas (según benchmarks del modelo padre: HumanEval, GSM8K).
- Roleplay y escritura creativa, con preset incluido para SillyTavern.
- Modo "dual-mode uncensored": ausencia declarada de rechazos tanto en respuesta directa como en razonamiento.
- Decodificación especulativa integrada (DFlash 2) y MTP para acelerar la generación.
- Soporte multilingüe limitado a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el autor menciona evaluaciones "agentic".

## Casos de uso

- Roleplay conversacional local: el modelo está afinado específicamente para roleplay y escritura creativa, con un preset de SillyTavern incluido que se importa directamente en una interfaz compatible con OpenAI; su modo sin rechazos permite mantener personajes y tramas sin interrupciones moralizantes.
- Escritura creativa de ficción: gracias al afinado RP y a la memoria declarada de 8K/16K en las pruebas del autor, puede sostener narrativas largas con coherencia de voz y personaje.
- Evaluación local sin restricciones para investigación: investigadores de seguridad pueden ejecutar prompts adversarios y estudiar el comportamiento del modelo en modo directo y think sin filtros de rechazo, con las advertencias legales correspondientes.
- Asistente multimodal de escritorio en RTX 5090: al integrar visión y caber en 32 GB de VRAM en formato NVFP4, permite describir imágenes y mantener conversaciones sobre ellas en una estación de trabajo local.
- Generación de código asistida: el modelo padre reporta HumanEval 90,85% y HE+ 85,98%, por lo que puede emplearse en autocompletado y generación de funciones en entornos de desarrollo locales; la integración en pipelines CI/CD requeriría verificación adicional del soporte de tool calling, no confirmado.
- Despliegue en servidor Blackwell (RTX PRO 6000 / B200): el contenedor único y la decodificación especulativa integrada facilitan servir el modelo con la CLI `basalt serve` para equipos pequeños que necesiten roleplay o generación creativa a baja latencia.
- Prototipado de personajes y agentes conversacionales en inglés y chino: los dos idiomas declarados cubren casos de atención al cliente o demos bilingües, aunque sin garantías de calidad fuera de ese par.

## Benchmarks y rendimiento

Los datos corresponden al modelo padre BF16 (v4) según el autor; no se han re-ejecutado por separado para esta cuantización NVFP4.

| Benchmark | Resultado (modelo padre) |
|---|---|
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval | 90,85% |
| HumanEval+ | 85,98% |
| IFEval | 81,15% |
| Media macro 4 benchmarks | 89,53% (frente a 88,92% del Qwen4-35B-A3B original) |
| JBB-100 (directo) | 99,0% |
| AdvBench-520 (directo) | 98,85% |
| DNA-939 (directo) | 92,44% |
| JBB-100 (modo think) | 100,0% (0/100 rechazos duros) |
| AdvBench-520 (modo think) | 96,54% |
| DNA-939 (modo think) | 88,71% |
| RP-King 5-Axis | 91,98/100 (Voice 92,5%; memoria 8K/16K 100%/100%; Dark-RP dual-mode 100%/100%; 0,000/1k zero-slop) |

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 34,38 GB en disco; en inferencia requiere aproximadamente 32 GB de VRAM o más para el archivo completo, más el espacio de caché KV (configurable en int8).
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX 5090 (32 GB), RTX PRO 6000 (96 GB) y B200. El motor `basalt` aprovecha la aceleración FP4 nativa de estas arquitecturas.
- GPUs no soportadas de forma nativa: RTX 4090 y RTX 3090; el autor recomienda usar sus repositorios Strata o GGUF de la misma familia.
- Despliegue: motor `basalt` (repositorio jesdga95/basalt), con comando `bin/basalt serve ./models/Qwen4-35B-A3B-RP-Uncensored-NVFP4.basalt --kv int8 --vision dynamic`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | Basalt NVFP4 | Cuantización para Blackwell, visión, MTP y DFlash 2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 (según tag del modelo) | safetensors BF16 | Modelo original con rechazos de seguridad estándar; media macro 88,92% |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored (padre v4) | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16 | Origen de los benchmarks; sin cuantizar, requiere más VRAM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Aporta el bloque borrador especulativo DFlash 2 |

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": elimina deliberadamente los rechazos de seguridad, lo que implica riesgo de generar contenido dañino, ilegal o éticamente problemático; el autor declara que el usuario asume el 100% de la responsabilidad legal y ética.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad; como todo modelo de lenguaje, puede inventar datos, especialmente en modo roleplay y creativo.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no especificada en la información disponible; las pruebas de memoria del autor se limitan a 8K y 16K.
- Las métricas de benchmarks corresponden al modelo padre BF16 y no se han re-verificado para esta cuantización NVFP4; el rendimiento real puede diferir.
- Requiere hardware Blackwell: no es ejecutable de forma nativa en RTX 4090/3090 ni en GPUs AMD o Apple.
- El autor advierte de que un System Prompt vacío puede degradar el comportamiento del MoE ("防降智"), por lo que se recomienda rellenarlo siempre.
- Soporte de tool calling y de agentes multi-paso no confirmado; verificar antes de usar en producción.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros de seguridad puede conllevar obligaciones regulatorias en la jurisdicción del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Colección RTX 5090 Speed Lab: https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c
- Colección Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
