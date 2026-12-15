# FastFlowLM/Parakeet-TDT-0.6B-v3-NPU2

## Resumen

Parakeet-TDT-0.6B-v3-NPU2 es un modelo de reconocimiento automático del habla (ASR) de tipo Transducer con decodificación TDT (Token-and-Duration Transducer), desarrollado por FastFlowLM a partir de la familia Parakeet de NVIDIA. El modelo cuenta con aproximadamente 627 millones de parámetros y está diseñado para transcribir audio en 25 idiomas europeos, incluyendo español, inglés, francés, alemán, italiano, portugués, neerlandés y la mayoría de lenguas eslavas y nórdicas.

La arquitectura combina un codificador FastConformer con un decodificador TDT, lo que permite emitir tokens de texto junto con predicciones de duración, reduciendo el número de pasos de decodificación frente a un Transducer clásico. El sufijo NPU2 indica que esta variante está orientada a ejecución en unidades de procesamiento neuronal (NPU) mediante el runtime de FastFlowLM, lo que la hace relevante para despliegues en dispositivos de borde con aceleración de IA integrada.

Con licencia CC-BY-4.0 y pesos en formato safetensors compatibles con la librería transformers, el modelo se posiciona como una opción ligera y multilingüe para transcripción en tiempo real, subtitulado y pipelines de voz en producción, con un tamaño de repositorio de 1,3 GB que facilita su distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.057.286 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet-TDT: un codificador FastConformer (una variante de Conformer con downsampling por capas que reduce la longitud de la secuencia de audio) acoplado a un decodificador Transducer con predicción conjunta de token y duración (TDT). La decodificación TDT permite saltar varios fotogramas en una sola predicción, lo que acelera la inferencia respecto a un RNN-T estándar sin sacrificar precisión.

El entrenamiento se realizó sobre los conjuntos de datos nvidia/Granary y nemo/asr-set-3.0, según los metadatos de la model card. No se dispone de información detallada sobre el número total de horas de audio, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. La variante NPU2 está empaquetada para su ejecución en NPU mediante el runtime de FastFlowLM, lo que implica posibles optimizaciones de grafos y operadores específicos para ese hardware.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, con especial cobertura de lenguas eslavas, nórdicas y romances.
- Transcripción de audio mono canal con salida de texto plano; el pipeline declarado es automatic-speech-recognition.
- Decodificación TDT con predicción de duración, adecuada para audio de larga duración y streaming.
- Soporte multilingüe sin necesidad de indicar el idioma de forma explícita (según la model card, aunque no se detalla el mecanismo de detección).
- Compatibilidad con la librería transformers y con el ecosistema NeMo de NVIDIA.
- Orientado a inferencia en NPU (variante NPU2), pensado para dispositivos con aceleración de IA integrada.
- No se declaran capacidades de visión, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de audio a texto.

## Casos de uso

- Subtitulado automático multilingüe en vídeo y streaming: el modelo transcribe audio en 25 idiomas europeos con un WER de 3,45 en español (FLEURS) y 4,85 en inglés, lo que permite generar subtítulos en tiempo casi real en plataformas de contenido.
- Transcripción de reuniones y actas: con un WER de 11,31 en AMI (reuniones en inglés), es adecuado para sistemas de actas automáticas en entornos corporativos, aunque requerirá revisión humana en audio con solapamiento de hablantes.
- Atención al cliente por voz: integrado en un pipeline ASR + NLU, el modelo puede transcribir llamadas entrantes en varios idiomas europeos y alimentar sistemas de enrutamiento o análisis de sentimiento.
- Accesibilidad y dictado en dispositivos de borde: su tamaño de 627 M de parámetros y la variante NPU2 permiten ejecutar transcripción local en portátiles, tablets o dispositivos IoT con NPU, sin enviar audio a la nube.
- Generación de subtítulos para contenido audiovisual en lenguas menos cubiertas: el modelo incluye búlgaro, croata, estonio, letón, lituano, maltés, esloveno y ucraniano, lo que lo hace útil para localización de contenido en mercados pequeños.
- Análisis de llamadas y compliance: transcripción de grabaciones de centros de contacto para auditoría, búsqueda de palabras clave y generación de informes regulatorios, aprovechando el soporte multilingüe y la licencia CC-BY-4.0.
- Pipeline de voz para asistentes locales: combinado con un LLM y un TTS, puede formar parte de asistentes de voz offline en entornos con requisitos de privacidad, ejecutándose en NPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (WER, menor es mejor):

| Dataset | Idioma | WER |
|---|---|---|
| LibriSpeech (clean) | en | 1,93 |
| LibriSpeech (other) | en | 3,59 |
| TED-LIUM v3 | en | 2,75 |
| SPGI Speech | en | 3,97 |
| Vox Populi | en | 6,14 |
| GigaSpeech | en | 9,59 |
| AMI (Meetings test) | en | 11,31 |
| Earnings-22 | en | 11,42 |
| FLEURS | es | 3,45 |
| FLEURS | en | 4,85 |
| FLEURS | de | 5,04 |
| FLEURS | fr | 5,15 |
| FLEURS | cs | 11,01 |
| FLEURS | bg | 12,64 |
| FLEURS | fi | 13,21 |
| FLEURS | et | 17,73 |
| FLEURS | da | 18,41 |
| FLEURS | el | 20,70 |

Los resultados de FLEURS para el resto de idiomas (hr, hu, it, lv, lt, mt, nl, pl, pt, ro, sk, sl, sv, ru, uk) no aparecen completos en la información proporcionada. Todos los valores están marcados como no verificados (verified: false) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,5 GB (627 M de parámetros × 4 bytes). En FP16/BF16: alrededor de 1,3 GB. En INT8: aproximadamente 0,7 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como NVIDIA RTX 3050, RTX 4060, T4 o superiores. Para despliegues de alto throughput, A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) en FP16.
- Variante NPU2: diseñada para ejecución en NPU mediante el runtime de FastFlowLM; los requisitos concretos de NPU no están disponibles en la información proporcionada.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), NeMo de NVIDIA, y el runtime de FastFlowLM para NPU. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / notas |
|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3-NPU2 | 627 M | 25 europeos | CC-BY-4.0 | Variante NPU2 de FastFlowLM |
| Whisper large-v3 (OpenAI) | 1.550 M | ~99 | MIT | Modelo encoder-decoder, más pesado |
| Whisper small (OpenAI) | 244 M | ~99 | MIT | Menor precisión, menor tamaño |
| Canary-1B (NVIDIA) | ~1.000 M | 4 (en, de, fr, es) | CC-BY-4.0 | ASR + traducción, menos idiomas |

No se dispone de comparativas oficiales publicadas en la información proporcionada entre Parakeet-TDT-0.6B-v3 y estos modelos; la tabla refleja únicamente datos públicos de sus fichas respectivas.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados en el model-index; conviene reproducirlos antes de usarlos en decisiones de producción.
- El WER en idiomas como griego (20,70), danés (18,41) y estonio (17,73) en FLEURS es notablemente superior al de inglés o español, por lo que la calidad no es uniforme entre los 25 idiomas.
- El rendimiento en audio con solapamiento de hablantes o ruido de fondo (AMI: 11,31; Earnings-22: 11,42) es sensiblemente peor que en audio limpio (LibriSpeech clean: 1,93), lo que limita su uso directo en reuniones sin diarización.
- No se dispone de información sobre sesgos demográficos, acentos o variedades dialectales; el modelo podría tener peor rendimiento en acentos no representados en los datos de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y no impone restricciones adicionales; conviene revisar los términos exactos antes de redistribuir.
- La variante NPU2 está atada al runtime de FastFlowLM; su portabilidad a otros backends no está garantizada.
- No se declara soporte de puntuación, diarización de hablantes ni marcas de tiempo; si se necesitan, habrá que añadir componentes externos.
- El tamaño del repositorio (1,3 GB) y la falta de información sobre cuantizaciones disponibles pueden complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Parakeet-TDT-0.6B-v3-NPU2
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper Parakeet (arXiv:2509.14128): https://arxiv.org/abs/2509.14128
- Paper relacionado (arXiv:2505.13404): https://arxiv.org/abs/2505.13404
- Dataset nvidia/Granary: https://huggingface.co/datasets/nvidia/Granary
- Dataset nemo/asr-set-3.0: https://huggingface.co/datasets/nemo/asr-set-3.0
