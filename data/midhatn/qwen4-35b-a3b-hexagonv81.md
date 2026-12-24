# MidhatN/Qwen4-35B-A3B-HexagonV81

## Resumen

Qwen4-35B-A3B-HexagonV81 es una distribucion cuantizada y adaptada para dispositivos moviles del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario MidhatN bajo la familia de herramientas "Harmony" (vinculo harmony-hexagon-v81). El modelo base es un transformer de mezcla de expertos (MoE) de unos 35.000 millones de parametros totales, de los que A3B indica unos 3.000 millones activos por token. El paquete no se limita a los pesos de texto: el autor anade una suite multimodal "todo en uno" que integra subtitulos de imagen (ming-image), reconocimiento de voz (cohere-transcribe), sintesis de voz (audar-tts) y OCR en arabe (waraqa-ocr), todo orientado a ejecucion en el SoC Snapdragon SM8850 (Adreno 840) con Android 16.

La propuesta de valor concreta es la compresion: el repositorio ocupa 158,1 GB, pero la variante principal V6-B con cuantizacion Q4E2 pesa 22,74 GB frente a los aproximadamente 111 GB del BF16 original, y segun el autor conserva el 99,81 % de la media macro de nueve tareas de evaluacion. Ademas, se anuncia decodificacion especulativa (DFlash2/Dfly2) y un mecanismo denominado Engram (EG-B9) para acelerar la generacion en el Neural Processing Unit del movil.

Es relevante ahora porque el movimiento "edge AI" esta llevando modelos MoE de decenas de miles de millones de parametros a telefonos de gama alta: aqui se documentan rendimientos medidos en silicio real (hasta 673,2 tok/s de prefill y 36,0 tok/s de decode en el NPU) en lugar de solo resultados en densidad de bits. La ficha se basa en la model card publicada el 13 de diciembre de 2026 y actualizada el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (maestro Qwen4-35B-A3B), cuantizacion "trellis" / FITQ (Q4E2), con decodificacion especulativa DFlash2 y modulo Engram EG-B9 |
| Parametros totales | ~35.000 millones (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (el modelo base Qwen4-35B-A3B la define; no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | Q4E2 (22,74 GB, variante principal V6-B), Q4RF, W2 (LMHEAD), Q4/Q8 en los componentes auxiliares (Cohere Nano C11 294 MB, Cohere 2B Pro C11 1,28 GB), v2-int8 para el NPU |
| Idiomas soportados | en, ar, zh, ja, es, fr, de, pt y multilingue |
| Licencia | apache-2.0-mit-audarai-open-1.0 (combinada de varios terminos; ver NOTICE) |
| Formato de pesos | No disponible de forma explicita; el repo emplea la herramienta harmony-hexagon-v81 con artefactos por cuantizacion (Q4E2, Q4RF, W2) |
| Tamano del repositorio | 158,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Pipeline | image-text-to-text |
| Descargas / likes | 0 descargas / 2 likes |

## Arquitectura y entrenamiento

El autor no entrena un modelo nuevo: parte de los pesos de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con unos 35.000 millones de parametros totales y 3.000 millones activos por token, y los somete a un pipeline propio de cuantizacion y adaptacion ("Harmony v3.0.0", con variantes denominadas V6-B, Hexagon V79, V81 y V85). La cuantizacion emplea esquemas denominados FITQ y "trellis quantization", y se publica en dos formatos principales: Q4E2 (22,74 GB) y Q4RF. El resultado comprime los aproximadamente 111 GB del BF16 hasta una quinta parte sin degradar la evaluacion mas alla del 0,19 % de la macro media.

La innovacion clave del paquete es el offload por hardware: se generan kernels especificos para el NPU Hexagon v81 y la GPU Adreno 840 del Snapdragon SM8850 (Vulkan v2-int8), se injerta un cabezal de salida cuantizado a 2 bits (W2_LMHEAD) y se activa decodificacion especulativa con modelos borrador DFlash2 "soup" y el modulo Engram EG-B9. El autor informa de que la ejecucion puede hacerse con cero "fallbacks" desde el NPU, y que en el peor caso el 60 % del prompt se derrama a almacenamiento UFS. Junto al modelo de texto se empaquetan modulos auxiliares para imagen (ming-image), ASR (cohere-transcribe), TTS (audar-tts) y OCR en arabe (waraqa-ocr). No se publican datos sobre el dataset de entrenamiento, uso de RLHF/DPO ni procedimiento de alineamiento, dado que el modelo base no se re-entrena.

## Capacidades

- Generacion de texto multilingue en 8 idiomas declarados (en, ar, zh, ja, es, fr, de, pt) con enfasis especial en arabe (MSA y dialectos).
- Razonamiento y preguntas de conocimiento (MMLU 57 materias, ARC-Challenge, TruthfulQA, WinoGrande), con resultados de laboratorio cuando el NPU esta libre y resultados en muro cuando hay derrame a UFS.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el modulo ming-image empaquetado en la suite.
- Reconocimiento automatico del habla bilingue ingles/arabe en modo offline (cohere-transcribe, con variantes Nano C11 de 294 MB y 2B Pro de 1,28 GB).
- Sintesis de voz (audar-tts) y OCR para arabe (waraqa-ocr) como componentes auxiliares del paquete.
- Decodificacion especulativa (DFlash2/Dfly2) y aceleracion por Engram EG-B9: el propio autor reporta 36,0 tok/s de decode y 673,2 tok/s de prefill en el SM8850.
- Ejecucion en el Neural Processing Unit de Snapdragon SM8850 con kernels Hexagon v81 y en la GPU Adreno 840 via Vulkan.
- Aptitudes de "tool calling", function calling, agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada (son capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas en esta ficha).

## Casos de uso

- **Asistentes de voz offline en movil**: el paquete integra ASR (Cohere Nano C11, 294 MB) y TTS (audar-tts) junto a un LLM de 35B-A3B cuantizado a Q4E2 (22,74 GB). Un telefono con SM8850 y suficiente UFS puede mantener conversaciones de voz como asistente local sin red.
- **OCR y traduccion de documentos arabes en dispositivos de campo**: waraqa-ocr extrae el texto de imagenes y el modelo traduce y resume ese texto en arabes MSA o dialectal. Aprovecha los buenos resultados en AlGhafa (79,44 % MSA, 64,20 % dialectos).
- **Accesibilidad en Android 16**: descripciones de imagenes y lectura en voz alta para personas con discapacidad visual mediante ming-image + audar-tts, sin necesidad de conexion a internet.
- **Transcripcion multilingue de reuniones o notas de voz**: Cohere 2B Pro obtiene 3,58 % WER en ingles y 5,62 % en arabe; util para actas en equipos que trabajen en ambos idiomas con un requisito de 1,28 GB de peso adicional.
- **Asistencia a desarrolladores en entorno movil**: con 673,2 tok/s de prefill en el NPU y decodificacion especulativa, el modelo puede autocompletar y explicar codigo en un editor Android sin salir del telefono.
- **Evaluacion comparativa de cuantizacion antes de desplegar**: su JSON de resultados (KL 0,084 sobre 420 documentos de 7 dominios, 90,86 % de acuerdo top-1 con BF16) sirve para decidir si Q4E2 es una alternativa valida al modelo original en un despliegue concreto.
- **Base para desarrolladores de IA en el borde con Android 16**: los kernels Hexagon v81 y Vulkan v2-int8 y los datos de latencia/throughput publicados permiten estimar el presupuesto energetico y de memoria de aplicaciones que integren un MoE de este tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre lm-evaluation-harness 0.4.13 (0-shot, variante V6-B + Q4E2 de 22,74 GB frente al original de ~111 GB):

| Tarea | Variante Q4E2 | Original BF16 | Retencion |
|---|---|---|---|
| MMLU 57 materias (EN) | 81,44 % | 81,96 % | 99,36 % |
| WinoGrande (EN, 1.267 preguntas) | 71,35 % | 71,19 % | 100,22 % |
| ARC-Challenge (EN, acc_norm) | 59,64 % | 60,67 % | 98,31 % |
| TruthfulQA MC2 (EN, 817 preguntas) | 51,80 % | 54,20 % | 95,57 % |
| INCLUDE-44 (AR, 552 preguntas) | 67,03 % | 66,85 % | 100,27 % |
| ARC-Challenge ar (acc_norm) | 82,93 % | 83,28 % | 99,59 % |
| Arabic-MMLU (57 materias) | 59,47 % | 61,93 % | 96,03 % |
| AlGhafa MSA (895 preguntas) | 79,44 % | 76,42 % | 103,95 % |
| AlGhafa dialectos (500 preguntas) | 64,20 % | 62,00 % | 103,55 % |
| Media macro 9 tareas | 68,59 % | 68,72 % | 99,81 % |
| Perplejidad WikiText-2 | 12,3656 | 12,2247 | — |

Fidelidad frente al BF16 en un conjunto retenido de 420 documentos (1.148.260 tokens) y 26 documentos arabes (66.503 tokens):

| Metrica | Valor |
|---|---|
| Divergencia KL media agrupada (7 dominios) | 0,083868 |
| Acuerdo top-1 frente a BF16 | 90,86 % |
| KL media en arabe (PPL 20,74 → 20,14) | 0,178708 |

ASR (fleurs, 1.075 WAV reales) con las variantes C11 cuantizadas Q4/Q8:

| Modelo | WER EN normalizado | WER AR normalizado |
|---|---|---|
| Cohere Nano C11 (294 MB) | 4,64 % (FP16: 4,66 %) | 6,69 % (FP16: 5,05 %) |
| Cohere 2B Pro C11 (1.280 MB) | 3,58 % (FP16: 3,64 %) | 5,62 % (FP16: 3,95 %) |

Rendimiento en silicio (SM8850, Redmagic 11 Pro NX809J a 2.112 MHz, P=2000, K_super=2048, 0 fallbacks):

| Escenario | Prompt prefill | Decode (codigo) |
|---|---|---|
| NPU libre ("zero-miss") | 673,2 tok/s | 36,0 tok/s |
| 60 % de prompt en UFS ("wall") | 384,8 tok/s | 24,3 tok/s |

La mayor caida se observa en TruthfulQA MC2 (-5,42 % de retencion); todo lo demas se mantiene por encima del 95 % respecto al modelo original. Los resultados por hardware se declaran medidos en un dispositivo concreto y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM/RAM minima para la variante principal: 22,74 GB en Q4E2 (variante V6-B). El formato Q4RF y otros cuantizados no publican tamano exacto en la ficha.
- Sobra memoria para los modulos auxiliares: Cohere Nano C11 294 MB o Cohere 2B Pro C11 1,28 GB; TTS y OCR no concretan.
- GPU/NPU objetivo: Snapdragon SM8850, NPU Hexagon v81 con kernels dedicados y GPU Adreno 840 via Vulkan v2-int8. El autor publica datos de silicio concretos sobre Redmagic 11 Pro NX809J (2.112 MHz).
- No cabe en GPUs de consumo de 24 GB si se carga en memoria junto con el contexto y los modulos auxiliares; en una RTX 4090 de 24 GB con 22,74 GB de pesos el margen para KV cache es muy ajustado y no se documenta.
- En A100/H100 de 40 u 80 GB se puede ejecutar el Q4E2, pero sin decodificacion especulativa ni los kernels Hexagon que justifican este paquete; en esos entornos conviene usar las herramientas estandar de inferencia.
- Opciones de despliegue: el repo usa el runtime "harmony-hexagon-v81"; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la ficha publicada.
- Latencia/throughput medidos: prefill 673,2 tok/s (NPU libre) o 384,8 tok/s (con derrame a UFS) y decode 36,0 tok/s o 24,3 tok/s con el borrador DFlash2 + EG-B9.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ~35B / ~3B | No disponible | MMLU 81,96 %, macro 9 tareas 68,72 % | No disponible en la ficha | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-HexagonV81 (V6-B, Q4E2) | ~35B / ~3B | No disponible | MMLU 81,44 %, macro 9 tareas 68,59 %; 22,74 GB | apache-2.0-mit-audarai-open-1.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B-HexagonV85 | No disponible | No disponible | Variante declarada en las etiquetas, sin datos de evaluacion en esta ficha | No disponible | Referenciada por etiquetas, no enlazada |
| Cohere Nano C11 / 2B Pro C11 | No disponible | No disponible | WER EN 4,64 % / AR 6,69 % (Nano); EN 3,58 % / AR 5,62 % (2B Pro) | No disponible | Empaquetado dentro de este repositorio |

El paquete no se puede comparar con otras distribuciones de Qwen4-35B-A3B "cuantizadas de forma ligera" por que el autor no publica datos de terceros. La referencia util es el BF16 original: se reduce el almacenamiento a ~20 % con una perdida inferior al 0,2 % en la macro media de nueve tareas.

## Limitaciones y advertencias

- Todo el contenido tecnico (benchmarks, throughput, exactitud) proviene del propio autor. Los resultados de silicio se han obtenido en un Redmagic 11 Pro concreto, por lo que la latencia puede variar en otros dispositivos con SM8850.
- La cuantizacion Q4E2 provoca caidas puntuales: TruthfulQA MC2 baja de 54,20 % a 51,80 % (-5,42 % de retencion); ARC-Challenge EN baja 1,03 puntos; Arabic-MMLU 2,46 puntos. En tareas de veracidad y matematicas finas, conviene validar contra el BF16 antes de desplegar.
- El conjunto de evaluacion es de 0-shot y el numero de preguntas totales (12.063) es pequeno: no es representativo de dominios especializados ni de contextos muy largos.
- Licencia combinada (apache-2.0-mit-audarai-open-1.0): el uso comercial puede requerir revision del fichero NOTICE enlazado; no se garantiza que el uso comercial de todos los componentes (audar-tts, ming-image, waraqa-ocr, cohere-transcribe) cumpla la misma licencia. Por defecto, trate como "otro" y no como Apache 2.0 puro.
- El pipeline es de tipo image-text-to-text, pero no se documentan capacidades de vision en benchmarks; no hay resultado concreto de VQA ni de tareas de descripcion de imagen.
- No se documentan ni la longitud de contexto ni los datos de entrenamiento (no hay informacion sobre RLHF/DPO ni sobre el corpus), dado que se trata de un reempaquetado del modelo base.
- No se describe soporte de tool calling, function calling ni agentes multi-paso, si bien el modelo base Qwen4-35B-A3B puede ofrecerlos. Es un aspecto a verificar antes de usarlo en pipelines agenticos.
- El modelo esta etiquetado como "qwen4-35b-a3b" heredando 35B totales; el propio autor no verifica el recuento efectivo de parametros activos en la version cuantizada.
- El campo de descargas del repositorio es 0 y el numero de likes es 2: no hay evidencia de uso en produccion; considere este paquete como experimental.
- Se mencionan "etiquetas think" pero no se documenta en la ficha publicada un modo de razonamiento explicito, por lo que no se puede asumir un comportamiento de cadena de pensamiento.
- Existe riesgo de alucinacion por cuantizacion aunque los KL (0,084 general y 0,179 en arabe) son moderados; en aplicaciones de alto riesgo (legal, salud, financiero) conviene usar el BF16 original o salvaguardas adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81
- Aviso de licencia (NOTICE): https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81/blob/main/NOTICE
- Resultados de la suite "Harmony v3.0.0 Intelligence Benchmark": https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81/blob/main/eval_results/intelligence_benchmark_v300.json
- Resultados de fidelidad KL (420 documentos): https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81/blob/main/eval_results/eval_v6b_ac_420doc.json
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
