# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits del modelo multimodal Ornith-1.5-35B-A3B (arquitectura MoE de 35.505.251.456 parámetros totales), publicada por el usuario kingjones777 y orientada específicamente a GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con 128 GB de memoria unificada. El paquete emplea el tipo de tensor propietario `Q4_0_ROCMFP4_COHERENT` (ftype 102), que requiere un fork de llama.cpp con soporte ROCmFPX para formatos FP4/FP8 nativos de AMD.

El artefacto pesa 18,93 GiB (4,58 bits por peso), aproximadamente el 55 % del tamaño de la versión de 8 bits (34,20 GiB), y conserva las capas de embedding y de salida en q6_K. Incluye además la cabeza de borrador MTP dentro de los pesos base (`nextn_predict_layers = 1`), aunque las mediciones del autor indican que la decodificación especulativa MTP supone una pérdida neta de rendimiento en esta cuantización.

Su relevancia radica en que ofrece una vía verificada para ejecutar un modelo MoE multimodal de 35B con contexto de 131.072 tokens en hardware AMD de consumo, con velocidades medidas de 1790,3 tok/s de procesamiento de prompt y 70,1 tok/s de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); metadatos internos `qwen35moe` |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | 3B (según el sufijo A3B del nombre; no desglosado en la información disponible) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102), 4,58 BPW; variantes AGENT (ftype 111, 114, 115) con q8_0 en embeddings y salida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (18,93 GiB para ftype 102); requiere build de llama.cpp con ROCmFPX |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B, ornith-ai/Ornith-1.5-35B-A3B-GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Tamaño del repositorio | 21,2 GB |
| Descargas / likes | 819 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos identificado en los metadatos como `qwen35moe`, con 35,5B de parámetros totales y aproximadamente 3B activos por token. La cuantización se generó directamente desde el GGUF BF16 del autor original, sin reconversión desde safetensors. El autor verificó tras la cuantización que `tie_word_embeddings` es `false`, por lo que `output.weight` es un tensor independiente y la protección de cabeza (`token_embd.weight` y `output.weight` en q6_K) es real y comprobada en la cabecera del archivo.

La innovación técnica principal es el uso de tipos de tensor ROCmFP4/ROCmFPX, formatos FP4/FP8 nativos de AMD ausentes en llama.cpp principal, implementados en el fork ROCmFPX. El modelo incluye la cabeza de borrador MTP (`qwen35moe.nextn_predict_layers = 1`, tensores `blk.40.nextn.*`) para decodificación especulativa, activable con `--spec-type draft-mtp --spec-draft-ngl 999` y sin `--model-draft`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Capacidades multimodales de imagen a texto: el autor reporta resultado "pass" en la prueba de visión, con un archivo `mmproj` BF16 asociado.
- Modo de razonamiento opcional ("thinking"), activable por petición mediante `chat_template_kwargs.enable_thinking`; por defecto desactivado en el comando de ejemplo.
- Soporte de tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en automáticos, con un total de 8 casos.
- Caché de prompt eficiente: en el segundo turno se reutilizaron 6962 de 6986 tokens de prompt.
- Contexto largo de 131.072 tokens.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local multimodal en Strix Halo: el modelo puede procesar imágenes y texto en una máquina con Ryzen AI Max+ 395 y 128 GB de memoria unificada, aprovechando el contexto de 131.072 tokens para conversaciones largas con historial extenso.
- Automatización con tool calling: los 7/8 aciertos en tool calls reportados permiten integrar el modelo en flujos de agentes que invocan funciones externas, aunque conviene validar el comportamiento en el dominio concreto de producción.
- Generación de código asistida: el autor mide 70,2 tok/s en generación de código, suficiente para completado interactivo y revisión en editor local.
- Análisis de documentos extensos: con 131.072 tokens de contexto y caché de prompt (6962/6986 tokens reutilizados en el segundo turno), es adecuado para resumir o consultar repositorios y documentos largos de forma iterativa.
- Procesamiento de capturas y diagramas: la capacidad image-text-to-text permite extraer texto o describir diagramas técnicos sin salir del entorno local.
- Despliegue en servidor local compatible con OpenAI: el autor indica `endpoints_compatible` y ofrece un comando `superroc serve` con `--served-model-name`, lo que facilita integrarlo como backend en aplicaciones existentes.
- Evaluación de cuantizaciones en AMD: sirve como referencia reproducible para comparar cuantizaciones ROCmFP4 frente a alternativas en gfx1151, dado que el autor documenta medianas de 5 ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento en hardware AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), 128 GB, ROCm 7.2.4, con Super Roc 0.20.0:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 1790,3 |
| Prompt tok/s (p8k) | 1863,5 |
| Generación tok/s (p1k) | 70,1 |
| Generación tok/s (p8k) | 64,15 |
| Generación de código tok/s | 70,2 (media de 2 prompts) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | off |

Medición aislada de decodificación para ftype 102 (2 calentamientos descartados, mediana de 5, 300 tokens, mismo prompt): 60,34 tok/s (rango 60,33–60,38). Con MTP activado: 55,84 tok/s (0,93×), es decir, pérdida neta.

## Requisitos de hardware

- VRAM/memoria: el archivo ftype 102 ocupa 18,93 GiB; con el `mmproj` BF16 y el contexto de 131.072 tokens se necesita margen adicional, por lo que 32 GB de memoria unificada o dedicada es un mínimo razonable y 128 GB (configuración medida) permite holgura.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. Builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer: no compatible con GPUs NVIDIA en su forma actual, porque los tipos de tensor ROCmFP4/ROCmFPX no existen en llama.cpp principal.
- Despliegue: Super Roc 0.20.0, fork ROCmFPX de llama.cpp, y Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`. No carga en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: 1790,3 tok/s de prompt (p1k) y 70,1 tok/s de generación (p1k) en el hardware medido; 60,34 tok/s en la medición aislada de decodificación.
- MTP: activable con `--spec-type draft-mtp --spec-draft-ngl 999` y sin `--model-draft`; el autor advierte de no usar `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` como borrador, porque cargaría un segundo modelo completo de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ftype 102) | 35,5B totales / ~3B activos | 131.072 | Q4_0_ROCMFP4_COHERENT, 18,93 GiB, 4,58 BPW | apache-2.0 | GGUF para ROCmFPX/Super Roc |
| Ornith-1.5-35B-A3B GGUF 8 bits (base del autor) | 35,5B totales / ~3B activos | no disponible | 8 bits, 34,20 GiB | apache-2.0 | GGUF |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF (ftype 106) | 35,5B totales / ~3B activos | no disponible | ROCmFP4, Q5_K en embeddings y 4 bits en `output.weight` | no disponible | GGUF para ROCm |
| Variantes AGENT de este repo (ftype 111, 114, 115) | 35,5B totales / ~3B activos | 131.072 | q8_0 en embeddings y salida, más precisión en tensores de atención | apache-2.0 | GGUF para ROCmFPX |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estas variantes; la comparación se limita a tamaño, precisión y compatibilidad.

## Limitaciones y advertencias

- Los archivos no cargan en llama.cpp estándar, Ollama ni LM Studio: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en el proyecto principal.
- Dependencia de un fork de terceros (ROCmFPX / Super Roc) y de un backend ROCm concreto (medido con ROCm 7.2.4); la compatibilidad futura no está garantizada.
- La decodificación especulativa MTP resultó en pérdida neta de rendimiento en todas las variantes medidas (55,84 frente a 60,34 tok/s, 0,93×).
- Riesgo de confusión con el repositorio `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF`: contiene los mismos 753 tensores con metadatos extra y cargarlo como borrador duplica el modelo completo.
- El autor señala que otra cuantización pública ROCmFP4 del mismo modelo (ftype 106) no protege la cabeza de salida pese a afirmar "FP16 embedding/norm preservation"; conviene verificar cabeceras antes de confiar en una cuantización.
- No hay información sobre sesgos, tasas de alucinación, cobertura idiomática ni evaluación de calidad en benchmarks estándar.
- Licencia apache-2.0 en el artefacto de cuantización; no se detallan restricciones adicionales del modelo base en la información disponible.
- Las velocidades publicadas corresponden a una única petición simultánea; el rendimiento bajo carga concurrente no está medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base en GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cuantización ROCmFP4 alternativa: https://huggingface.co/julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF
- Repositorio MTP alternativo (no usar como borrador): https://huggingface.co/mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF
