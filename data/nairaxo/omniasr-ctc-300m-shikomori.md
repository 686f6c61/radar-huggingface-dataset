# nairaxo/omniasr-ctc-300m-shikomori

## Resumen

`nairaxo/omniasr-ctc-300m-shikomori` es un modelo de reconocimiento automático del habla (ASR) especializado en shikomori, la lengua bantú hablada en las islas Comoras, y derivado por ajuste fino de `aadel4/omniASR-CTC-300M-v2`, un modelo de la familia OmniASR presentada en el paper arXiv:2511.09690. Lo publica el usuario `nairaxo` en Hugging Face y está orientado a la transcripción de audio en una lengua de bajos recursos que apenas cuenta con modelos ASR públicos.

Técnicamente es un modelo wav2vec2 con cabeza de clasificación CTC y 315.474.595 parámetros (aproximadamente 300M, como indica su nombre), empaquetado en `safetensors` dentro de la librería `transformers` con pipeline `automatic-speech-recognition`. Los códigos de idioma declarados son `wni` y `zdj`, correspondientes a variedades de la lengua comorense.

Su relevancia es doble: por un lado, cubre una lengua infrarrepresentada en el ecosistema ASR; por otro, ejemplifica el patrón de adaptación de modelos multilingües grandes tipo OmniASR a variedades concretas mediante ajuste fino. El acceso al repositorio está restringido (gated) y el repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabeza CTC (modelo base OmniASR-CTC-300M-v2) |
| Parametros totales | 315.474.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; ventana no especificada en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `wni`, `zdj` (shikomori / comorense) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: un extractor de características convolucional sobre la señal de audio cruda, seguido de un codificador transformer que produce representaciones contextualizadas que se proyectan a una cabeza CTC para emitir la transcripción sin necesidad de un decodificador autoregresivo. Esta configuración es la empleada por la familia OmniASR (referenciada en el paper arXiv:2511.09690), orientada a cobertura multilingüe de lenguas del mundo, y en el repositorio aparece etiquetada como `omniilingual-asr` y `ctc`.

Es un ajuste fino del checkpoint `aadel4/omniASR-CTC-300M-v2` sobre datos de shikomori, aunque no se proporciona información sobre el número de horas de audio, la composición del conjunto de entrenamiento ni si se aplicaron técnicas como RLHF o DPO (en un modelo CTC puro no sería esperable). Tampoco consta la duración del entrenamiento, la tasa de aprendizaje ni los hiperparámetros. No se documentan innovaciones técnicas propias del ajuste fino más allá del cambio de cabeza/adaptación a los idiomas `wni` y `zdj`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) para shikomori en sus variedades `wni` y `zdj`.
- Salida directa por CTC, lo que permite inferencia sin decodificación autoregresiva y con menor coste computacional que modelos encoder-decoder.
- Integración nativa con `transformers` mediante el pipeline `automatic-speech-recognition`, y compatibilidad con endpoint de Hugging Face (etiqueta `endpoints_compatible`).
- Capacidad multilingüe limitada a las dos variedades etiquetadas; el model card no documenta comportamiento en otros idiomas ni transferencia cero a otras lenguas bantúes o al suajili.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni agentes: el modelo es exclusivamente ASR discriminativo.

## Casos de uso

- Transcripción de medios comorenses en radio y televisión: el modelo puede procesar audio emitido en shikomori y generar subtítulos o transcripciones para archivos de radiodifusión pública en Comoras, aprovechando que es uno de los pocos modelos específicos para `wni`/`zdj`.
- Subtitulado de vídeo de bajo presupuesto para creadores locales: con 300M parámetros y salida CTC, la inferencia puede ejecutarse en GPU de gama media o incluso CPU en modo offline, lo que permite generar subtítulos en castellano-comorense (transcripción directa) sin depender de servicios en la nube.
- Preservación lingüística y documentación académica: lingüistas que documentan el shikomori pueden transcribir grabaciones de campo de forma semiautomática y corregir después el resultado, reduciendo el coste manual de mantener corpus.
- Sistemas de atención ciudadana con reconocimiento de voz: un servicio público en Comoras podría transcribir llamadas o consultas de voz en shikomori para derivarlas a un gestor textual; el modelo encaja al estar entrenado en la lengua local y no en un multilingüe general.
- Investigación sobre ASR de bajos recursos: como punto de partida y línea base para comparar con otros modelos en benchmarks sobre shikomori, o para continuar ajuste fino con datos propios.
- Trabajo con mix de variedades `wni` y `zdj`: aplicaciones que deban cubrir distintas variantes del comorense en un mismo sistema, ya que el modelo declara ambas etiquetas de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de WER/CER, comparaciones con otros modelos ni evaluaciones sobre conjuntos de test de shikomori.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,26 GB solo para pesos, a lo que hay que sumar activaciones y memoria del feature extractor; en la práctica se recomienda reservar al menos 2 GB.
- En fp16/bf16 la huella de pesos ronda los 630 MB; con cuantización dinámica en int8 podría situarse en el entorno de 315 MB, aunque el repositorio no ofrece checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM es suficiente (RTX 3050, GTX 1660, RTX 3060, RTX 4090, A100/H100 sobran). Cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) y, con fp16 o int8, también en GPUs integradas con 2-4 GB.
- Puede ejecutarse en CPU con `transformers` para transcripciones de audio corto; para lotes grandes conviene GPU.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition`, Hugging Face Inference Endpoints (el repositorio es `endpoints_compatible`), y en general cualquier runtime ONNX/PyTorch para wav2vec2. No se ha confirmado compatibilidad específica con llama.cpp, vLLM, TGI u Ollama (habitualmente orientados a LLM).
- Latencia y throughput: no disponibles. A modo orientativo, un wav2vec2 de ~300M en una GPU moderna suele transcribir audio de un minuto en pocos segundos, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `nairaxo/omniasr-ctc-300m-shikomori` | 315M | `wni`, `zdj` | ASR CTC | no disponible | gated, publicado diciembre 2026 |
| `aadel4/omniASR-CTC-300M-v2` (base) | ~300M | multilingüe (no detallado) | ASR CTC | no disponible | no disponible |
| Familia OmniASR (paper arXiv:2511.09690) | 300M–7B según variante | cobertura multilingüe amplia | ASR | no disponible | publicación 2025 |

Como el modelo es un ajuste fino del checkpoint de `aadel4`, la comparación natural es con su versión base: el ajuste añade cobertura específica para `wni`/`zdj` a cambio de probablemente degradar ligeramente el rendimiento en otras lenguas. No hay datos públicos del WER de ninguna de las dos versiones en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está en modo gated y exige aceptar las condiciones en Hugging Face antes de descargarlo; no se puede usar sin cumplir ese requisito.
- Licencia no especificada en la información disponible: no se puede determinar si permite uso comercial, redistribución o modificación; antes de integrarlo hay que consultar la licencia del repositorio y la del modelo base `aadel4/omniASR-CTC-300M-v2`.
- Cobertura lingüística muy acotada: entrenado para `wni` y `zdj`, sin garantías de funcionamiento en suajili, francés, inglés u otras lenguas bantúes.
- Sin benchmarks públicos: no hay evidencia cuantificada de WER/CER ni de robustez frente a ruido de fondo, acentos o variedades dialectales del shikomori.
- Sesgos y datos de entrenamiento desconocidos: al no documentarse la composición del dataset, no se puede evaluar el sesgo de género, edad, acento ni el posible sobreajuste a un único locutor o dominio.
- Riesgo de alucinación del texto: los modelos CTC pueden producir transcripciones plausibles aunque inexactas cuando la señal no coincide con el dominio de entrenamiento; en ASR conviene aplicar umbrales de confianza y revisión humana.
- Repositorio sin métricas ni documentación extendida; la información disponible es únicamente metadatos y el pipeline `automatic-speech-recognition`.
- Sin cuantizaciones publicadas (GGUF, ONNX, int8) en el repositorio, lo que obliga a generarlas localmente si se necesitan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nairaxo/omniasr-ctc-300m-shikomori
- Modelo base: https://huggingface.co/aadel4/omniASR-CTC-300M-v2
- Paper de referencia (OmniASR): https://arxiv.org/abs/2511.09690
- Pipeline `automatic-speech-recognition` de `transformers`: https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
