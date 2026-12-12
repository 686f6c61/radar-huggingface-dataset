# lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-MLP-SM120

## Resumen

Este repositorio contiene una cuantización experimental NVFP4 del modelo de reconocimiento de voz Mistral AI Voxtral Mini 4B Realtime 2602, publicada por el Dr. Lucas Spohn (Idana AG, Friburgo). No se trata de un modelo nuevo, sino de un artefacto de cuantización parcial: un delta empaquetado de 1,29 GiB que cuantiza únicamente las 78 proyecciones lineales de las MLP del decodificador (gate, up y down en las 26 capas), manteniendo en mayor precisión el codificador, la atención, las normalizaciones, los embeddings y la cabeza de salida. El modelo base original en BF16 sigue siendo necesario para la inferencia.

La relevancia del artefacto está en su objetivo de despliegue: reduce la memoria GPU asignada por Torch de 9,52 GiB a 5,75 GiB (aproximadamente un 40% menos) y mejora el throughput de transcripción en 1,24x respecto al BF16, con un coste mínimo en calidad (WER en alemán de 4,959% a 5,053% y en inglés de 5,095% a 5,169% sobre 1.000 grabaciones FLEURS). Está orientado a GPUs SM120 (arquitectura Blackwell), probado en una RTX 5070 Ti, y usa un cargador nativo de Transformers con llamadas estrictamente secuenciales.

Se distribuye bajo licencia Apache 2.0, con soporte declarado para alemán e inglés, y está marcado explícitamente como experimental. Para servir flujos concurrentes en producción, el autor remite a un checkpoint vLLM separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de reconocimiento de voz en tiempo real (Voxtral Realtime), con cuantización parcial NVFP4 en las MLP del decodificador |
| Parametros totales | 4B (modelo base Voxtral Mini 4B Realtime 2602) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con cuantización parcial: W4A16 para una o dos filas, W4A4 para entradas mayores; 78 lineales MLP cuantizadas (gate/up/down en 26 capas) |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 |
| Formato de pesos | Delta empaquetado NVFP4 (1,29 GiB) para cargador nativo de Transformers; requiere el base BF16 original; librería pytorch |

## Arquitectura y entrenamiento

El modelo base es Voxtral Mini 4B Realtime de Mistral AI, un sistema de reconocimiento de voz en tiempo real con arquitectura transformer que combina un codificador de audio con un decodificador de lenguaje. Este repositorio no entrena el modelo: aplica una cuantización parcial post-entrenamiento sobre las proyecciones MLP del decodificador, dejando intactos el codificador, la atención, las normalizaciones, los embeddings y la cabeza de salida para preservar la calidad de representación acústica.

La calibración se realizó con estadísticas de activación de audio de 64 grabaciones públicas de FLEURS, sin entrenamiento con etiquetas de transcripción ni adaptadores. El cargador nativo usa grafos CUDA compartidos y debe invocarse de forma secuencial; no soporta peticiones concurrentes. La cuantización es de tipo NVFP4 (punto flotante de 4 bits) con política de activaciones W4A16/W4A4 según el tamaño de la entrada.

## Capacidades

- Reconocimiento automático de voz (ASR) en tiempo real sobre audio mono a 16 kHz en formato WAV.
- Transcripción en alemán e inglés.
- Simulación de llegada de audio en tiempo real mediante el modo `--paced`.
- Inferencia secuencial con cargador nativo de Transformers sobre GPUs SM120.
- Cuantización parcial que preserva componentes sensibles (codificador, atención, embeddings) en mayor precisión.
- No dispone de tool calling, capacidades de agente, visión ni generación de texto general: su pipeline es exclusivamente `automatic-speech-recognition`.
- Para servir concurrente con caché KV FP8 y plugin vLLM, el autor remite al repositorio vLLM separado.

## Casos de uso

- Transcripción por lotes en una sola GPU consumer: el delta NVFP4 permite ejecutar el modelo en una RTX 5070 Ti con 5,75 GiB de memoria Torch asignada, frente a los 9,52 GiB del BF16, liberando VRAM para otros procesos.
- Subtitulado y actas de reuniones en inglés o alemán: el modelo transcribe audio mono a 16 kHz con un WER de en torno al 5%, adecuado para borradores que se revisan después.
- Procesamiento de audio en streaming simulado: el modo `--paced` permite validar pipelines que reciben audio en tiempo real antes de pasar a un servidor concurrente.
- Evaluación comparativa de recetas de cuantización: sirve como referencia reproducible para medir el impacto de NVFP4 en WER y memoria frente al BF16 original.
- Despliegue en estaciones de trabajo con GPUs Blackwell (SM120): el artefacto está pensado para este hardware y evita depender de GPUs de centro de datos.
- Prototipado de asistentes de voz en alemán: el soporte nativo del idioma y la reducción de memoria permiten iterar en local sin infraestructura dedicada.
- Investigación sobre cuantización parcial: la separación entre componentes cuantizados y protegidos facilita estudiar qué capas toleran menor precisión sin degradar la transcripción.

## Benchmarks y rendimiento

Resultados publicados por el autor para el runtime nativo (throughput sobre seis pares de 24 clips; calidad sobre 2.000 grabaciones FLEURS):

| Medición | BF16 original | NVFP4 nativo |
|---|---:|---:|
| Throughput de transcripción | 1,00x | 1,24x |
| Memoria GPU pico asignada por Torch | 9,52 GiB | 5,75 GiB (aprox. 40% menos) |
| WER alemán (1.000 grabaciones) | 4,959% | 5,053% |
| WER inglés (1.000 grabaciones) | 5,095% | 5,169% |

El propio autor advierte que la equivalencia de calidad no está establecida y que cambios medios pequeños pueden ocultar regresiones individuales grandes; remite a KNOWN-ISSUES.md y NATIVE-EVALUATION.md. Los resultados del runtime vLLM se documentan en su repositorio aparte.

## Requisitos de hardware

- VRAM estimada: 5,75 GiB de asignación Torch en pico con NVFP4 nativo, más el modelo base BF16 que debe estar disponible; no es el uso total del dispositivo.
- GPU objetivo: SM120 (Blackwell). Probado en RTX 5070 Ti.
- Cabe en GPU consumer de la generación Blackwell; no se documenta compatibilidad con arquitecturas anteriores (Ampere, Ada) ni con GPUs de centro de datos.
- Entorno probado: Linux, Python 3.12, PyTorch con índice CUDA 13.0 (`cu130`), `huggingface_hub==2.4.0`.
- Despliegue: cargador nativo de Transformers con grafos CUDA, llamadas secuenciales; para concurrencia, vLLM 0.33.0 con Marlin y caché KV FP8 en el repositorio vLLM del autor.
- Throughput: 1,24x respecto a BF16 en la medición del autor; no se publican cifras absolutas de latencia.
- Entrada restringida a WAV mono a 16 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Voxtral NVFP4 MLP SM120) | 4B (base) | no disponible | ASR en tiempo real, cuantización parcial NVFP4 | apache-2.0 | Hugging Face, experimental, 0 descargas |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (BF16) | 4B | no disponible | ASR en tiempo real en precisión completa | apache-2.0 | Hugging Face (modelo base) |
| lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-vLLM-SM120 | 4B (base) | no disponible | ASR concurrente con vLLM, caché KV FP8 | apache-2.0 | Hugging Face (repo del mismo autor) |
| Otras alternativas ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparaciones con modelos ASR de otros desarrolladores.

## Limitaciones y advertencias

- Artefacto experimental: el autor no establece equivalencia de calidad con el BF16 y documenta posibles regresiones individuales pese a cambios medios pequeños en WER.
- Requiere el modelo base BF16 original además del delta NVFP4; no es un checkpoint autónomo.
- Solo soporta alemán e inglés de forma declarada.
- Entrada limitada a WAV mono a 16 kHz.
- El cargador nativo exige llamadas secuenciales; no admite usuarios concurrentes. Para concurrencia hay que usar el repositorio vLLM.
- Dependencia de hardware SM120 (Blackwell); sin soporte documentado en otras arquitecturas.
- Riesgo de alucinación y errores de transcripción inherentes al modelo base, no evaluados en detalle en esta ficha.
- Sesgos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de garantía de calidad desaconsejan producción sin validación propia.
- Sin descargas ni likes en el momento de la consulta; ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-MLP-SM120
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Checkpoint vLLM del mismo autor: https://huggingface.co/lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-vLLM-SM120
- Repositorio de benchmarks: https://github.com/lspohn/voxtral-realtime-benchmarks
- Perfil del autor: https://huggingface.co/lspohn
- Documentación interna citada en la model card: KNOWN-ISSUES.md, NATIVE-EVALUATION.md, NOTICE, LICENSE, CITATION.cff (incluidos en el repositorio)
