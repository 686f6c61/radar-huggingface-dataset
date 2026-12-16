# Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX

## Resumen

NVIDIA Nemotron 3.5 Transcribe 30B-A4B es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA que combina un codificador de voz con un decodificador de lenguaje Nemotron 3.5 de arquitectura MoE (Mixture of Experts). El modelo cuenta con 30.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Está diseñado para transcripción multilingüe en 14 idiomas, incluyendo español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, checo, eslovaco, hindi, japonés, coreano y chino.

La versión aquí presentada es una cuantización comunitaria en formato GGUF creada por el usuario Harsha001, específicamente optimizada para el fork ROCmFPX de llama.cpp orientado a GPUs AMD (como Strix Halo). Se ofrecen cuatro variantes de cuantización del decodificador (Q8_0, Q6_K, Q4_0 con expertos en 4 bits) más un codificador de voz en F16 que debe acompañar a cualquier decodificador. Esta cuantización es relevante porque permite ejecutar un modelo ASR de 30B parámetros en hardware consumer con memoria unificada, manteniendo una tasa de error de palabras (WER) cercana a la del modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz + decodificador de lenguaje Nemotron 3.5 MoE |
| Parametros totales | 30B (aproximadamente) |
| Parametros activos | Aproximadamente 4B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (6 bits en expertos, 8 bits en el resto), Q4_0_ROCMFP4_STRIX (4 bits en expertos, 8 bits en el resto), Encoder F16 |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, cs, sk, hi, ja, ko, zh, multilingual |
| Licencia | OpenMDW 1.1 (modelo base NVIDIA); cuantizaciones derivadas bajo la misma licencia |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida compuesta por un codificador de voz (speech encoder) seguido de un decodificador de lenguaje basado en Nemotron 3.5 con arquitectura MoE. El decodificador activa aproximadamente 4.000 millones de parámetros de los 30.000 millones totales por cada token generado, lo que reduce el coste computacional durante la inferencia. El modelo incluye una capa de predicción multi-token (multi-token-prediction) que se conserva en los archivos cuantizados. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las cuantizaciones ROCmFPX se generaron convirtiendo primero el decodificador a BF16 con el conversor propio de NVIDIA (incluido en NeMo-Speech.cpp) y cuantizándolo después con ROCmFPX usando `LLAMA_ROCMFPX_TENSOR_SCALE=1` y una matriz de importancia. Los embeddings de tokens se mantienen en Q8_0. El codificador de voz es el F16 original de NVIDIA sin modificar. Los archivos del decodificador incluyen tensores de escala por tensor (`.scale`) y requieren ROCmFPX en el commit `367cdf8bf` o posterior.

## Capacidades

- Transcripción automática del habla (ASR) multilingüe en 14 idiomas.
- Reconocimiento de voz con codificador dedicado y decodificador de lenguaje de gran tamaño.
- Soporte de predicción multi-token en el decodificador.
- Ejecución mediante NeMo-Speech.cpp compilado contra el árbol ROCmFPX.
- Compatibilidad con decodificación greedy (utilizada en las pruebas de calidad).
- Capacidad de funcionar en CPU (probado en ARM de DGX Spark) y en GPUs AMD mediante ROCmFPX.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar archivos de audio (`meeting.wav`) mediante `nemo-speech transcribe` con el decodificador Q8_0_ROCMFPX y el codificador F16, aprovechando la ventana de contexto del decodificador de lenguaje para mantener coherencia en transcripciones largas.
- Subtitulado multilingüe: al soportar 14 idiomas, puede generar subtítulos en español, inglés, francés, alemán, etc., usando la opción `-l` para seleccionar el idioma de salida.
- Despliegue en hardware AMD Strix Halo: la variante Q4_0_ROCMFP4_STRIX (18,7 GB) está diseñada específicamente para GPUs AMD con memoria unificada, permitiendo transcripción en equipos sin GPUs NVIDIA.
- Procesamiento de audio en servidores con CPU: las pruebas de calidad se realizaron en CPU (ARM de DGX Spark), lo que demuestra viabilidad para despliegues sin acelerador gráfico.
- Integración en pipelines de transcripción batch: mediante NeMo-Speech.cpp se pueden procesar múltiples archivos de audio en secuencia con un solo modelo cargado en memoria.
- Investigación en ASR multilingüe: el modelo permite evaluar el rendimiento de un decodificador MoE de 30B en tareas de reconocimiento de voz, comparando cuantizaciones (Q8_0, Q6_K, Q4_0) frente a BF16.
- Transcripción de contenido en hindi, japonés, coreano o chino: el soporte multilingüe amplio permite aplicaciones de transcripción para mercados asiáticos sin necesidad de modelos específicos por idioma.

## Benchmarks y rendimiento

Los datos de calidad provienen de la evaluación del autor en 73 clips limpios en inglés de LibriSpeech (`hf-internal-testing/librispeech_asr_dummy`), en CPU, con decodificación greedy. El WER (Word Error Rate) mide la tasa de error de palabras (menor es mejor). KLD y "same top" comparan las predicciones del siguiente token del decodificador frente a BF16 sobre texto.

| Decoder | WER | KLD vs BF16 | same top token |
|---|---|---|---|
| BF16 (referencia) | 2,09 % | 0 | 100 % |
| stock Q8_0 | 1,91 % | 0,0124 | 95,6 % |
| NVIDIA IQ4_NL experts | 2,17 % | 0,0338 | 92,1 % |
| Q8_0_ROCMFPX | 2,43 % | 0,0175 | 94,4 % |
| Q6_K_ROCMFPX | 2,35 % | 0,0228 | 93,6 % |
| Q4_0_ROCMFP4_STRIX | 2,35 % | 0,0411 | 91,2 % |

El autor señala que en 73 clips cortos, una palabra incorrecta desplaza el WER aproximadamente 0,07 %, por lo que todas las variantes transcriben de forma similar a BF16. La muestra de JFK ("ask not what your country can do for you") se transcribe palabra por palabra con Q8_0_ROCMFPX. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización del decodificador más el codificador F16 (1,67 GB). Q8_0_ROCMFPX: 34,0 GB + 1,67 GB; Q6_K_ROCMFPX: 27,6 GB + 1,67 GB; Q4_0_ROCMFP4_STRIX: 18,7 GB + 1,67 GB.
- GPU recomendadas: el autor indica que las cuantizaciones están orientadas a GPUs AMD (ROCmFPX), con la variante Q4_0_ROCMFP4_STRIX pensada para Strix Halo (memoria unificada de 128 GB). No se proporcionan recomendaciones específicas para NVIDIA A100, H100 o RTX 4090.
- Cabe en GPU consumer: la variante Q4_0_ROCMFP4_STRIX (18,7 GB) es la más adecuada para equipos con memoria unificada o GPUs con al menos 20 GB de VRAM; Q6_K (27,6 GB) y Q8_0 (34,0 GB) requieren más memoria.
- Opciones de despliegue: NeMo-Speech.cpp (probado en commit `d8a1abf`) compilado contra el fork ROCmFPX de llama.cpp. Para tipos estándar de llama.cpp, el autor recomienda usar la versión de AtomicChat (`AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF`).
- Latencia y throughput: solo se midió velocidad en la CPU ARM de un NVIDIA DGX Spark, donde el tipo 6-bit de ROCmFPX es lento por falta de kernel ARM. No se proporcionan cifras concretas de latencia ni throughput, y el autor solicita números de la comunidad para GPUs AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Transcribe 30B-A4B (BF16) | 30B totales, ~4B activos | No disponible | WER 2,09 % en LibriSpeech dummy | OpenMDW 1.1 | Hugging Face (nvidia) |
| NVIDIA Nemotron 3.5 Transcribe 30B-A4B GGUF (stock Q8_0, AtomicChat) | 30B totales, ~4B activos | No disponible | WER 1,91 % en LibriSpeech dummy | OpenMDW 1.1 | Hugging Face (AtomicChat) |
| Esta versión ROCmFPX (Q8_0/Q6_K/Q4_0) | 30B totales, ~4B activos | No disponible | WER 2,35-2,43 % en LibriSpeech dummy | OpenMDW 1.1 | Hugging Face (Harsha001) |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Los archivos requieren el fork ROCmFPX de llama.cpp en el commit `367cdf8bf` o posterior; no funcionan con llama.cpp estándar.
- El parche `nemo-speech-cpp-rocmfpx.patch` desactiva la decodificación especulativa (drafter), cuya llamada al código común de llama.cpp difiere en ROCmFPX. La decodificación simple no se ve afectada.
- Solo se ha probado la compilación para CPU; no hay pruebas publicadas en GPU AMD.
- La cuantización Q6_K_ROCMFPX es lenta en CPU ARM por falta de kernel específico.
- La evaluación de calidad se limita a 73 clips cortos en inglés; no hay datos de WER en otros idiomas ni en audio ruidoso o de dominio específico.
- El modelo base es de NVIDIA bajo licencia OpenMDW 1.1; las cuantizaciones son versiones modificadas de los pesos originales. Es necesario revisar los términos de la licencia para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción ni limitaciones de contexto.
- El tamaño del repositorio es de 81,9 GB, lo que requiere espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-ROCmFPX
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Versión GGUF estándar (AtomicChat): https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- ROCmFPX (fork de llama.cpp): https://github.com/HarshaVardhan3002/ROCmFPX
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
