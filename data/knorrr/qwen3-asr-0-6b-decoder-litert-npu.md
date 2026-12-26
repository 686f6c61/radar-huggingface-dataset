# Knorrr/qwen3-asr-0.6b-decoder-litert-npu

## Resumen

Knorrr/qwen3-asr-0.6b-decoder-litert-npu es una conversión a LiteRT de un decodificador de texto (el componente "thinker" del modelo de lenguaje) del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio no contiene el modelo completo, sino únicamente los ficheros del decodificador de texto compilados de forma anticipada para los procesadores neurales (NPU/HTP) de Qualcomm Snapdragon, junto con la tabla de embeddings en FP16.

El problema que resuelve es técnico: los ficheros per-chip de litert-community fallaban en el HTP de Snapdragon porque el flujo residual de Qwen3 alcanza valores de aproximadamente 5.800 y su cuadrado en RMSNorm supera los 65.504 de FP16, provocando que todos los logits devolvieran 131008. Esta versión normaliza cada fila dividiéndola por su valor máximo antes de RMSNorm (mismo resultado en FP32) e implementa una caché de clave/valor para evitar recalcular todas las posiciones en cada paso.

El repositorio pesa 20,2 GB y contiene ficheros para los chips SM8450, SM8550, SM8650, SM8750, SM8850, SM8950 y SM8975. Solo los ficheros SM8650 se han probado en un teléfono real (Galaxy S24 Ultra); el resto se ha validado en el simulador HTP de Qualcomm sobre x86.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (decodificador de texto de Qwen3-ASR), compilado a LiteRT/TFLite para NPU Qualcomm HTP; incluye caché de clave/valor |
| Parametros totales | 0,6B (modelo base Qwen3-ASR-0.6B; el repo no desglosa los parámetros exactos del decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 slots de caché en la variante w8; 135 slots (0..134) en la versión inicial FP16. Prompt de 70 embeddings en la versión inicial; 288 filas de prompt en w8 |
| Tipos de cuantizacion | FP32 (encoder), FP16 (embeddings y versión inicial del decoder), 8-bit (pesos de prefill y step en la versión per-chip) |
| Idiomas soportados | No disponibles en la metadatos; el autor valida con clips en inglés y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), más `embed.f16` (tabla de embeddings en FP16 little-endian) |

## Arquitectura y entrenamiento

El componente es el decodificador de texto (denominado "thinker" en la nomenclatura de Qwen) de Qwen3-ASR-0.6B, un transformer con dimensión de modelo 1024, 28 capas, 8 cabezas de atención con dimensión de cabeza 128 y longitud de contexto de 512 slots en la variante cuantizada. El vocabulario es de 151.936 tokens, con pesos de embeddings compartidos entre la tabla de entrada `embed_tokens` y la cabeza de salida (tied output head). El RoPE utiliza theta 1e6.

La compilación se realiza con `ai-edge-litert-sdk-qualcomm` 2.4.1 (QAIRT 2.52) y el repositorio expone dos firmas por chip: `prefill` (288 filas de prompt, pesos de 8 bits en la variante per-chip) y `step` (un token sobre una caché de 512 slots, pesos de 8 bits). La versión inicial (SM8650, un solo fichero de 16 bits) mantiene la caché de clave/valor y una máscara aditiva de 135 slots con valor -30000 para las posiciones enmascaradas. No se proporcionan datos de entrenamiento del modelo base; únicamente se indica que proviene de Qwen/Qwen3-ASR-0.6B en el commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` bajo Apache-2.0.

El audio encoder no está incluido en este repositorio: se toma del proyecto litert-community/Qwen3-ASR-0.6B, con firma `encode` que mapea mel [1,128,500] a [1,70,1024]. La innovación principal es la normalización previa a RMSNorm para evitar el overflow de FP16 en el HTP y la inclusión de la caché KV para reducir el coste computacional por paso.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y ruso (según lo validado por el autor; los idiomas completos no están documentados en el repositorio).
- Decodificación de texto token a token con gestión de caché de clave/valor y posiciones RoPE dinámicas.
- Prefill de prompts de hasta 288 filas (variante w8) o 70 embeddings (versión inicial).
- No incluye tool calling, function calling, razonamiento multi-paso ni agentes.
- No incluye capacidades de visión ni audio de entrada directa (el encoder de audio es un componente externo).
- Modo thinking no disponible.

## Casos de uso

- Reconocimiento automático del habla en dispositivos móviles con Snapdragon: se integraría el encoder (litert-community) y este decodificador en una app Android para transcripción on-device, aprovechando la NPU para reducir latencia y consumo frente a ejecución en CPU.
- Transcripción de notas de voz y dictado en aplicaciones de productividad: la caché de clave/valor y la ventana de 512 slots permiten transcripciones de audio de varios segundos sin recálculo completo.
- Subtitulado en tiempo real en dispositivos con chips SM8650 o superiores: la compilación ahead-of-time para HTP reduce la sobrecarga de arranque en comparación con ejecución en CPU.
- Procesamiento de voz en entornos offline o con privacidad estricta: el procesamiento local en NPU evita enviar audio a servidores externos.
- Validación y benchmarking de modelos NPU: el repositorio incluye scripts (`conversion-1.60.0/`) y resultados de simulador que sirven para evaluar el comportamiento de Qwen3-ASR en plataformas Qualcomm.
- Desarrollo de pipelines de conversión LiteRT: los scripts de exportación y verificación en PyTorch y simulador HTP son referencia para convertir otros modelos Qwen a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que los tokens generados coinciden exactamente con el modelo PyTorch en FP32 en un clip de prueba en inglés, tanto en el simulador HTP como en el Galaxy S24 Ultra para los ficheros SM8650.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio (el modelo se destina a memoria unificada de NPU en SoC Qualcomm, no a GPU dedicada).
- GPU recomendadas: no aplica; el despliegue está orientado a NPU Qualcomm HTP en chips Snapdragon SM8450, SM8550, SM8650, SM8750, SM8850, SM8950 y SM8975.
- Cabe en consumer GPU: no aplica, al ser objetivo NPU; en caso de ejecutarse en CPU/GPU habría que usar la fuente Qwen3-ASR-0.6B original.
- Opciones de despliegue: LiteRT con `ai-edge-litert-sdk-qualcomm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que solo los ficheros SM8650 se han probado en un teléfono real y que el resto solo se ha validado en simulador x86 (prueba de salida, no de velocidad ni memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Knorrr/qwen3-asr-0.6b-decoder-litert-npu (este) | 0,6B | 512 slots (w8) / 135 slots (v1) | Apache-2.0 | LiteRT/TFLite + embed.f16 | Solo decodificador; para NPU Qualcomm |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | Apache-2.0 | PyTorch/safetensors | Modelo base completo, encoder y decodificador |
| litert-community/Qwen3-ASR-0.6B | 0,6B | No disponible | Apache-2.0 | LiteRT | Incluye `encode` (audio encoder); su `decode` falla por overflow FP16 en HTP |

## Limitaciones y advertencias

- El repositorio contiene únicamente el decodificador de texto; no es un modelo completo de ASR y requiere el encoder de audio de litert-community/Qwen3-ASR-0.6B o similar.
- Solo los ficheros SM8650 se han probado en hardware real (Galaxy S24 Ultra); el resto de chips (SM8450, SM8550, SM8750, SM8850, SM8950, SM8975) solo se han validado en simulador x86, por lo que su velocidad y consumo reales en teléfono no están verificados.
- Los idiomas completos del modelo base no están documentados en el repositorio; la validación del autor se limita a inglés y ruso.
- La ventana de contexto está limitada a 512 slots en la variante w8, lo que restringe la duración máxima de audio transcribible en una pasada.
- Riesgo de alucinación no evaluado específicamente por el autor; no hay datos de benchmarks ni de sesgos conocidos.
- El modelo base Qwen3-ASR-0.6B es una versión 0.6B, con capacidad acotada frente a modelos de mayor tamaño para dominios complejos.
- El autor indica explícitamente que no es un lanzamiento de Qwen ni de Google.
- Las etiquetas de cuantización 8-bit se aplican solo a los ficheros per-chip de prefill y step; la versión inicial SM8650 mantiene FP16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Knorrr/qwen3-asr-0.6b-decoder-litert-npu
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio litert-community (encoder de audio): https://huggingface.co/litert-community/Qwen3-ASR-0.6B
- Scripts de conversión: incluidos en el repositorio bajo `conversion-1.60.0/` y `conversion/` (sin URL externa publicada)
