# johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt es un pack de inferencia en formato Basalt del modelo Qwen4-35B-A3B de Qwen con el adaptador de "uncensored" de Atomic Chat fusionado a escala 1.8. Lo publica el usuario johnlockejrr y está pensado exclusivamente para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, ventana de contexto de hasta 1.048.576 tokens y torre de visión, por lo que el pipeline es image-text-to-text. El pack empaqueta en un único archivo de 34,4 GB los pesos cuantizados (expertos NVFP4 calibrados, proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8), el tokenizador, el protocolo de chat, la torre de visión y dos drafters de decodificación especulativa (MTP propio y DFlash 2 de RadixArk).

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B con contexto de 1M en una sola tarjeta Blackwell de 32 GB, con hasta 64 peticiones concurrentes y decodificación especulativa verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B), 256 expertos enrutados por capa, top-8; incluye GDN, QSA, hiperconexiones de 4 flujos y rank 256, torre de visión y MTP |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados; proyecciones densas int8; cabeza de salida int8; hiperconexiones FP8 (E4M3); embeddings Q8_0; tabla n-gram IQ4_NL; drafter cuantizado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros con 3B activos y capacidad de visión. Sobre él se aplicó el adaptador de Atomic Chat para eliminar rechazos ("uncensored") fusionado a escala 1.8 en FP32 y redondeado a BF16. Según la model card, de los tensores del checkpoint fusionado, 1.344 quedaron idénticos byte a byte a la revisión `849378c` de Qwen, incluida la torre de visión y los tensores MTP.

El pack Basalt aplica cuantización agresiva por tipo de tensor: los expertos enrutados se cuantizan a NVFP4 con estadísticas de entrada por experto (escalas ponderadas y feedback de error GPTQ), las matrices de atención, GDN, QSA y expertos compartidos a int8 por filas, las hiperconexiones a FP8 y la cabeza de salida a int8. Incluye decodificación especulativa con dos drafters: MTP (por defecto en modo multi-tarjeta) y DFlash 2 de RadixArk (por defecto en una sola tarjeta), que redacta bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text); hasta 16.384 tokens fusionados para imagen y 12.288 por defecto para vídeo (`--video-max-tokens` hasta 262.144).
- Contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa con drafters MTP y DFlash 2, verificada.
- Servidor con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.
- Comportamiento "uncensored": según la model card, 0/20 rechazos en paneles EN y XSTest frente a 19/20 en el Qwen BF16 original.
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con hasta 1M tokens de contexto y API compatible con OpenAI, se puede mantener historial extenso de conversaciones multi-turno sin truncar.
- Análisis de documentos extensos con imágenes: el modelo procesa hasta 16.384 tokens fusionados por imagen junto a texto largo, útil para revisión de informes, contratos o expedientes escaneados.
- Procesamiento de vídeo: con hasta 262.144 tokens de vídeo configurables, permite resumir o responder preguntas sobre grabaciones largas.
- Despliegue local en una sola GPU Blackwell de 32 GB: el pack cabe completo con todos los expertos en VRAM, adecuado para entornos con requisitos de privacidad o sin conexión.
- Servicio de alto rendimiento con concurrencia: hasta 64 peticiones simultáneas con decodificación especulativa para reducir latencia en cargas de generación.
- Investigación sobre alineación y censura: el modelo con adaptador a escala 1.8 y 0/20 rechazos sirve para estudiar el efecto de adaptadores de "uncensored" en modelos MoE multimodales.
- Evaluación comparativa de cuantización: el pack permite medir el impacto de NVFP4/int8/FP8 frente a BF16 en un MoE de 35B.

## Benchmarks y rendimiento

La model card incluye mediciones del origen Atomic Chat (no del pack Basalt) sobre el checkpoint 1.8 BF16 y sus variantes en el Hub:

| Formato | GB | Top-1 vs. Qwen BF16 | Mean KL vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| BF16 1.8 (merged) | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |
| FP8 1.8 | 60,17 | 88,987% | 0,099439 | 0/20 | 0/20 |
| NVFP4 1.8 (Hub) | 46,88 | 85,617% | 0,171614 | 0/20 | 0/20 |

Como referencia, el Qwen BF16 original obtuvo 19/20 rechazos en inglés y 1/20 rechazos seguros en el mismo panel. La model card advierte de que el NVFP4 del Hub usa un redondeo distinto al de este archivo Basalt, y que estas cifras no son puntuaciones del pack. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 32,0 GiB para alojar todos los expertos en una tarjeta Blackwell de 32 GB; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU: NVIDIA Blackwell (sm_120); el motor Basalt está diseñado para esta arquitectura.
- No cabe en GPU consumer no Blackwell según la documentación disponible.
- Despliegue: exclusivamente con Basalt 0.7.0 o superior, que expone API compatible con OpenAI y Anthropic.
- Opciones de contexto: `--kv int8` reduce la caché KV; `--max-context` ajusta la ventana (por defecto 8.192).
- Drafting: DFlash 2 por defecto en una tarjeta; MTP en modo multi-tarjeta o con `--drafter mtp`; `--spec 0` lo desactiva.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt | 35B (3B activos) | 1.048.576 | apache-2.0 | Pack Basalt, solo motor Basalt |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16/FP8/NVFP4) | 35B (3B activos) | 1.048.576 | apache-2.0 | Safetensors/GGUF, 46,88–113,65 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | no disponible | Safetensors |

El pack Basalt ofrece el menor tamaño (34,4 GB) frente a los 46,88 GB del NVFP4 del Hub y los 113,65 GB del BF16, a costa de un formato propietario y dependencia del motor Basalt. El modelo base mantiene el comportamiento con rechazos (19/20 en inglés) frente a los 0/20 del adaptador.

## Limitaciones y advertencias

- Solo soporta inglés según la model card.
- El pack requiere Basalt 0.7.0 o superior y GPU NVIDIA Blackwell; no es portable a otros motores como llama.cpp, vLLM u Ollama.
- El adaptador "uncensored" a escala 1.8 elimina rechazos de seguridad (0/20 en EN y XSTest), lo que implica mayor riesgo de generar contenido dañino o inapropiado en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- La cuantización NVFP4 de expertos reduce la fidelidad frente a BF16 (85,617% Top-1 y KL 0,171614 en el Hub, con redondeo distinto al de este pack).
- El tamaño de 34,4 GB implica que las tarjetas de 16 GB descargan expertos a RAM, con la penalización de latencia correspondiente.
- El repositorio tiene 256 descargas y 1 like, con validación comunitaria escasa.
- No se documentan sesgos específicos del modelo más allá de los propios del base.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
