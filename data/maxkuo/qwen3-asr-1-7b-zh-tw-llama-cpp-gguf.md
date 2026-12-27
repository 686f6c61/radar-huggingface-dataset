# Maxkuo/Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF

## Resumen

Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF es la versión cuantizada en formato GGUF para llama.cpp y Ollama de Maxkuo/Qwen3-ASR-1.7B-zh-TW, un modelo de reconocimiento automático del habla (ASR) derivado de Qwen3-ASR-1.7B y ajustado por Maxkuo para mandarín de Taiwán y alternancia de código entre mandarín e inglés. El modelo base pesa 2.031.739.904 parámetros y está orientado a la transcripción de voz conversacional con salida en chino tradicional.

Su relevancia reside en la mejora medible frente al Qwen3-ASR-1.7B oficial en grabaciones de hablantes taiwaneses: reduce la tasa de error en clases con términos en inglés de 8,87 % a 5,46 % y en conversación con code-switching de 10,13 % a 8,44 %, manteniendo un rendimiento equivalente en mandarín general. Además, elimina la generación de texto ficticio en grabaciones de silencio, problema que en el modelo base afectaba a un 30,7 % de los casos.

Esta ficha documenta exclusivamente la distribución GGUF: los archivos requieren siempre dos piezas, el modelo de lenguaje y el codificador de audio (`mmproj`), con cuantizaciones disponibles desde BF16 hasta Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR multimodal con codificador de audio y modelo de lenguaje Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor `-c` usado en la configuración recomendada de llama-server) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (el codificador de audio se ofrece en BF16 y Q8_0) |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-ASR-1.7B orientado a mandarín de Taiwán y alternancia mandarín-inglés, distribuido como cuantizaciones GGUF con un codificador de audio separado (`mmproj`). Maxkuo no detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni la existencia de fases de RLHF o DPO.

Los resultados publicados en la ficha indican una reducción del 38 % en la tasa de error en clases de la NTUML2021 (grabaciones de máquina de aprendizaje en taiwanés con términos en inglés) y una tasa nula de alucinación sobre 153 grabaciones de silencio, frente a la generación de frases en un 17,6–30,7 % del modelo base. Los GGUF se compararon con la versión MLX 8-bit del modelo; las cifras de referencia del modelo base se obtuvieron con vLLM en fp8.

## Capacidades

- Transcripción de voz a texto en mandarín de Taiwán y en inglés.
- Alternancia de código (code-switching) mandarín-inglés, con especial mejora en clases y reuniones técnicas.
- Reconocimiento de discurso legislativo y grabaciones de reuniones.
- Efecto nulo de alucinación en grabaciones de silencio según las pruebas del autor.
- Compatible con la API de transcripción de llama-server y Ollama (`/v1/audio/transcriptions`).
- Integración con herramientas basadas en llama.cpp mediante los archivos GGUF y `mmproj`.
- No se documentan capacidades de tool calling ni de agentes; es un modelo específico de ASR.

## Casos de uso

- Transcripción de clases de NTUML2021 y similar: el modelo reduce la tasa de error a 5,46 % en lectures de máquina de aprendizaje con términos en inglés, lo que lo hace adecuado para transcribir grabaciones universitarias taiwanesas.
- Gestión de reuniones con code-switching: transcribe conversaciones en las que se mezcla mandarín y terminología técnica en inglés, con una tasa de error de 8,44 % en ASCEND.
- Transcripción de sesiones legislativas: mantiene un rendimiento comparable al modelo base (5,36–5,43 % de error en el conjunto Legislative Yuan IVOD) y sirve para actas automáticas de discurso político en mandarín de Taiwán.
- Reconocimiento de voz para lecturas y audiolibros: obtiene 3,51 % de error en Common Voice 19 zh-TW, adecuado para transcripción de voz leída.
- Subtitulado de contenido en inglés: con una tasa de error de 14,48 % en las pruebas del autor, es viable para subtitulado asistido o post-edición en vídeo.
- Despliegue local en GPU de consumo: la cuantización Q8_0 ocupa 2,52 GB junto con el codificador de audio, lo que permite ejecutarlo en un MacBook con chip M5 o GPU de 8 GB o más.
- Aplicaciones de dictado y transcripción offline: se integra en servidores llama-server o Ollama mediante la API de transcripciones, con temperatura 0 para mayor determinismo.
- Fine-tuning o integración en pipelines con herramientas basadas en llama.cpp (por ejemplo, dictado o transcripción de bajo nivel).

## Benchmarks y rendimiento

Los resultados del modelo base (vLLM, fp8) frente al Qwen3-ASR-1.7B oficial son:

| Conjunto de prueba | Qwen3-ASR-1.7B | Este modelo |
|---|---|---|
| Taiwanese Mandarin lectures with English terms (NTUML2021) | 8,87 | 5,46 |
| Taiwan Mandarin, read (Common Voice 19) | 3,75 | 3,17 |
| Mandarin-English code-switching (ASCEND) | 10,13 | 8,44 |
| English sentences, mean of 3 sets | 16,16 | 14,48 |
| General Mandarin, 12 domains (GigaSpeechBench) | 3,93 | 3,94 |

Estos datos son tasas de error en porcentaje (menor es mejor). En 153 grabaciones de silencio, el modelo base alucinó en un 30,7 % de los casos (17,6 % con el paquete oficial qwen-asr); este modelo no alucinó en ninguna.

Los resultados de los GGUF medidos con llama-server 1.2.0 sobre MacBook M5, un enunciado a la vez, frente a la versión MLX 8-bit:

| Test set | Enunciados | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 3,58 | 3,48 | 3,51 | 3,61 | 3,51 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 288 | 5,43 | 5,37 | 5,36 | 5,41 | 5,42 |
| NTUML2021 | parcial | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- BF16: archivos `Qwen3-ASR-1.7B-zh-TW-BF16.gguf` + `mmproj-Qwen3-ASR-1.7B-zh-TW-BF16.gguf`, 4,71 GB en total.
- Q8_0: 2,52 GB en total (recomendado por el autor).
- Q6_K: 2,03 GB en total.
- Q5_K_M: 1,83 GB en total (menos precisión en inglés).
- Cabe en GPU de consumo de 8 GB o más; probado en un MacBook con M5.
- Opciones de despliegue: llama-server 1.2.0 (comando sugerido con `-ngl 99 -c 4096 -np 1 -n 448 --temp 0 --cache-ram 0`), Ollama 0.40.16 (mediante Modelfile) y API compatible con `/v1/audio/transcriptions`.
- LM Studio 0.4.28 carga el modelo (probado con la versión 0.6B) pero su API no acepta audio.
- Latencia y throughput: no disponible.
- Nota sobre memoria: sin `--cache-ram 0` el servidor retiene prompts antiguos y alcanzó unos 9 GB tras aproximadamente 550 peticiones en pruebas con la versión 0.6B.
- Grabaciones probadas de hasta 22 segundos; para audio más largo, segmentar previamente en pausas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NTUML2021, % error) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B oficial | no disponible | no disponible | 8,87 | no disponible | no disponible |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (MLX 8-bit) | no disponible | no disponible | no disponible | cc-by-sa-4.0 | MLX |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (fp8 vLLM) | no disponible | no disponible | 5,46 | cc-by-sa-4.0 | fp8 |
| Este modelo (GGUF Q8_0) | 2.031.739.904 | 4096 | no disponible (referencia MLX 8-bit) | cc-by-sa-4.0 | GGUF |

No se identifican en la información disponible otros modelos comparables de transcripción taiwanesa fuera de la familia Qwen3-ASR-1.7B-zh-TW.

## Limitaciones y advertencias

- Puede emitir caracteres simplificados en algunas entradas; convertir con OpenCC (`s2tw`) si se requiere chino tradicional.
- Tasa de error en inglés sensiblemente mayor que en mandarín (14,48 % frente a 5,46 % en NTUML2021), lo que limita su uso en inglés cuando se requiere alta precisión.
- Las grabaciones de referencia probadas llegan a 22 segundos; audios más largos deben segmentarse en pausas.
- No compatible todavía con la API de audio de LM Studio 0.4.28.
- Sin `--cache-ram 0`, el servidor llama-server tiene crecimiento de memoria no acotado en sesiones largas.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribución y a compartir bajo la misma licencia; revisar implicaciones para productos propietarios.
- No se documentan idiomas distintos de zh y en.
- Las cifras de rendimiento del modelo base corresponden a vLLM fp8; las del GGUF se midieron con llama-server 1.2.0 en un MacBook con M5.
- No hay datos de sesgo documentados en la información disponible.
- No hay evidencia de soporte de tool calling, agentes ni otras tareas fuera de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión GGUF alternativa (Handy, transcribe.cpp): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Versión MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Demo en navegador: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
