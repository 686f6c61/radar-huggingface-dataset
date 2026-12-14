# IteraCompute/cohere-transcribe-2.0-MXFP4

## Resumen

IteraCompute/cohere-transcribe-2.0-MXFP4 es una versión cuantizada en formato OCP MXFP4 del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs y redistribuido en precisión mixta por IteraCompute. El modelo base es un sistema ASR de aproximadamente 2B parámetros con arquitectura FastConformer más decodificador Transformer con atención GQA, capaz de transcribir audio en 14 idiomas. Esta build cuantizada reduce el peso de los safetensors de 4,00 GiB en BF16 a 1,45 GiB, un 63,8 % menos, manteniendo una fidelidad de cuantización de 18,975 dB de SQNR medio.

El interés de esta ficha radica en que permite ejecutar un modelo ASR multilingüe de gama media en GPUs de consumo con 4-8 GB de VRAM (RTX 3060, 4060, 4090, 5070, 5090), en servidores Ampere/Hopper mediante kernels Marlin W4A16 de vLLM (A100, L40S, H100) y en aceleradores AMD Instinct con ROCm. Es la primera build abierta en MXFP4 con `compressed-tensors` para este modelo base, publicada bajo licencia Apache 2.0 y con artefactos verificables (SHA256SUMS, `quantization-run.json` y script de validación estructural).

La relevancia actual está en la combinación de compresión agresiva (4 bits por peso en las matrices lineales) con preservación byte a byte en BF16 de los componentes críticos para la calidad de transcripción: cabezas CTC de timestamps de palabra, front-end de submuestreo de audio, puente encoder-decoder, embeddings y normas. Esto permite desplegar ASR multilingüe en entornos con restricciones de memoria sin renunciar a la funcionalidad de marcas temporales a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer decoder con GQA; ASR con cabezas CTC auxiliares para timestamps de palabra |
| Parametros totales | Aproximadamente 2B (según model card del autor; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (OCP microscaling, bloques de 32 elementos con escala E8M0), W4A16; 568 matrices lineales cuantizadas; componentes protegidos en BF16 |
| Idiomas soportados | en, zh, ja, ko, vi, ar, de, el, es, fr, it, nl, pl, pt (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2.395 tensores), compatible con vLLM y `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base combina un encoder FastConformer, variante eficiente de Conformer con convoluciones depthwise y atención, con un decodificador Transformer que emplea atención con query grouping (GQA). Incluye cabezas CTC auxiliares (`aux_ctc.*`) para la predicción de timestamps y límites de palabra, un front-end de submuestreo de audio (`encoder.pre_encode.*`), un puente encoder-decoder y embeddings de vocabulario de 16K tokens atados. Esta build cuantizada no reentrena el modelo: parte del commit fijado `48365bd792a8542f8a833ee468c261106a9dc80d` de CohereLabs/cohere-transcribe-2.0 y aplica cuantización post-entrenamiento.

La innovación técnica de esta build es la búsqueda de escala E8M0 por bloque: cada bloque de 32 elementos en las 568 matrices lineales cuantizadas evalúa tres candidatos de exponente potencia de dos (`floor(log2(amax/6)) + {-1, 0, +1}`) para minimizar el error cuadrático de reconstrucción de pesos, alcanzando 18,975 dB de SQNR medio y 18,70 dB mínimo. Los componentes sensibles a la precisión (cabezas CTC de 40,5 MiB, front-end de 10,3 MiB, puente de 2,5 MiB, embeddings de 32,0 MiB, convoluciones depthwise, BatchNorms y RMSNorms) se conservan en BF16 nativo (0,53 GiB en total), mientras que las matrices lineales cuantizadas y sus escalas ocupan 0,92 GiB. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: inglés, chino, japonés, coreano, vietnamita, árabe, alemán, griego, español, francés, italiano, neerlandés, polaco y portugués.
- Generación de transcripciones con marcas temporales a nivel de palabra gracias a las cabezas CTC auxiliares preservadas en BF16.
- Procesamiento de audio con front-end de submuestreo integrado en el propio modelo.
- Decodificación autoregresiva mediante el decodificador Transformer con GQA.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR.
- No se documenta modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir audio de reuniones multilingües en texto con timestamps de palabra, útil para generar actas indexadas y búsquedas por segmento temporal.
- Subtitulado automático de vídeo: las cabezas CTC de timestamps permiten alinear cada palabra con su instante de emisión, lo que facilita la generación de subtítulos SRT/VTT sincronizados en 14 idiomas.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call center para extraer motivos de contacto, cumplimiento y análisis de sentimiento, ejecutable en GPUs de 4-8 GB dentro de infraestructura propia.
- Documentación clínica dictada: conversión de dictados médicos en español, francés o alemán a texto estructurado, con despliegue en servidores con A100 o L40S mediante vLLM Marlin W4A16.
- Indexación y búsqueda de archivos de audio: transcripción masiva de podcasts, entrevistas o archivos de radio para construir índices de búsqueda textual, aprovechando la reducción de VRAM que permite procesar lotes mayores por GPU.
- Asistentes de voz en dispositivos: integración en aplicaciones de escritorio o edge con GPUs de consumo (RTX 4060, 5070) gracias al peso de 1,45 GiB, permitiendo dictado y comandos por voz sin conexión.
- Investigación lingüística multilingüe: análisis de corpus orales en 14 idiomas con un único modelo, comparando fenómenos fonéticos y léxicos entre lenguas con la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de cuantización: SQNR medio de 18,975 dB y mínimo de 18,70 dB sobre las 568 matrices lineales cuantizadas, frente a los aproximadamente 20,5 dB de la build hermana NVFP4. No se proporcionan cifras de WER, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,45 GiB de pesos en MXFP4 más overhead de activaciones y caché; cabe con holgura en GPUs de 4 GB.
- GPUs recomendadas: RTX 3060, 4060, 4090, 5070 y 5090 para consumo; A100, L40S y H100 para servidores mediante kernels Marlin W4A16 de vLLM; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB), RTX 5070 y RTX 5090.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors` y kernels Marlin; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/cohere-transcribe-2.0-MXFP4 | ~2B | No disponible | MXFP4 W4A16 | Apache 2.0 | Hugging Face, vLLM |
| IteraCompute/cohere-transcribe-2.0-NVFP4 | ~2B | No disponible | NVFP4 (group_size=16) | Apache 2.0 | Hugging Face, NVIDIA Blackwell |
| CohereLabs/cohere-transcribe-2.0 (BF16) | ~2B | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento (WER u otras métricas ASR) para establecer una comparación cuantitativa entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión frente a BF16 (SQNR de 18,975 dB), lo que puede degradar ligeramente la calidad de transcripción en comparación con el modelo base; no se han publicado mediciones de WER que cuantifiquen esta diferencia.
- El soporte de kernels depende del hardware: Marlin W4A16 en RTX 30/40 y Hopper, kernels específicos en Blackwell y ROCm en AMD; no se garantiza funcionamiento en GPUs más antiguas o sin soporte de `compressed-tensors`.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar palabras o frases no presentes en el audio, especialmente en segmentos con ruido o acentos no representados en el entrenamiento.
- Cobertura limitada a 14 idiomas; no se documenta el rendimiento en lenguas no incluidas ni en variedades dialectales.
- El recuento de parámetros (~2B) procede de la model card del autor y está marcado como no verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y las dependencias de vLLM.
- No se documentan sesgos específicos del modelo cuantizado; los sesgos del modelo base no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-MXFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build hermana NVFP4: https://huggingface.co/IteraCompute/cohere-transcribe-2.0-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
