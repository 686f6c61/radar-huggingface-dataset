# FlashUniQ/Gemma-4-31B-it-FlashUniQ-GGUF

## Resumen

Gemma-4-31B-it-FlashUniQ-GGUF es una cuantización GGUF del modelo instructivo google/gemma-4-31B-it, publicada por FlashUniQ. El modelo base es un transformer denso de 30.697.345.596 parámetros (aproximadamente 31B) con arquitectura híbrida de atención de ventana deslizante (SWA) y atención completa, además de KV compartida y un vocabulario de 262k con softcapping. La cuantización FlashUniQ reduce el tamaño de los pesos de 35,02 GB (UD-Q8_K_XL) a 18,41 GB, lo que supone una reducción del 47,4%, y se convierte en unos 25 segundos en CPU sin datos de calibración ni imatrix.

La propuesta técnica de FlashUniQ es un códec vectorial universal 2D de 1 KB (VQ2D_K256 + H16, 4,25 bits por peso) combinado con una cabeza LM MIPS exacta de dos etapas invariante a escala. El resultado es un modelo que, según la model card, iguala la precisión de la cuantización UD-Q4_K_XL calibrada con imatrix de Unsloth (88,12% en la suite de 160 preguntas) y acelera la decodificación un 65,2% respecto al Q8 de origen en Apple M5 Pro. Es relevante ahora porque permite ejecutar un modelo de 31B en memoria unificada de 64 GB con velocidades de decodificación superiores a 12 tok/s y con una ventana de contexto verificada hasta 128k.

La principal advertencia es que el formato de pesos VQ2D_K256 no es legible por llama.cpp estándar: requiere el runtime Metal parcheado de FlashUniQ para Apple Silicon. La licencia declarada en el repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido SWA / atención completa + KV compartida (familia gemma4) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Verificada hasta 128k (--kv-unified); benchmarkeada a 2k-8k en flujo único y 15k-30k en batch |
| Tipos de cuantizacion | FlashUniQ VQ2D_K256 + H16 (4,25 bpw), conversión desde UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato wire VQ2D_K256, incompatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it emplea una arquitectura densa de tipo transformer con atención híbrida: combina atención de ventana deslizante (SWA) con atención completa y KV compartida, lo que reduce el coste de memoria de la caché KV en contextos largos. El vocabulario tiene 262.000 tokens con softcapping. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la model card del repositorio cuantizado no los documenta.

La innovación destacable está en el proceso de cuantización FlashUniQ: en lugar de emplear calibración con imatrix o un dataset de calibración, utiliza un único codebook 2D universal de 1 KB (VQ2D_K256 + H16) que codifica los pesos a 4,25 bits por parámetro. La conversión se completa en aproximadamente 25 segundos en CPU. Además, incorpora una cabeza LM MIPS exacta de dos etapas invariante a escala que, según los datos del autor, es bit-exacta en 4 de 4 casos y ahorra 1,09 GB por token en la cabeza LM cuando se activa MIPS=1. El modelo mantiene las etiquetas think del modelo base para el modo de razonamiento.

## Capacidades

- Generación de texto conversacional en modo instructivo (it), con soporte de etiquetas think para razonamiento explícito.
- Razonamiento matemático y de sentido común: la model card reporta resultados en GSM8K (95,0%) y MATH-500 (92,5%) con decodificación greedy.
- Evaluación de código y razonamiento sobre código: CRUXEval-O con 85,0% de acierto.
- Conocimiento general y profesional: MMLU-Pro con 80,0% de acierto.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card no lista idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo think del modelo base sugiere razonamiento extendido, pero no se detalla en la ficha.
- Contexto largo: verificado hasta 128k tokens con --kv-unified.
- Ejecución en Apple Silicon con Metal mediante el runtime parcheado de FlashUniQ.

## Casos de uso

- Asistente conversacional local en Mac de gama alta: con 18,41 GB de pesos y 64 GB de memoria unificada, el modelo cabe holgadamente en un Apple M5 Pro y permite conversaciones multi-turno con contexto largo (hasta 128k verificados), manteniendo velocidades de 12,14 tok/s en decodificación de flujo único.
- Razonamiento matemático asistido en local: los resultados de GSM8K (95,0%) y MATH-500 (92,5%) lo hacen adecuado para resolver problemas de matemáticas de nivel escolar y de competición en entornos sin conexión, con el modo think activado para problemas complejos.
- Revisión y explicación de código: el 85,0% en CRUXEval-O indica capacidad para predecir la salida de fragmentos de código; se puede usar como asistente de revisión en un IDE local sin enviar código a la nube.
- Evaluación de modelos y benchmarking en investigación: el repositorio incluye la suite de 4 benchmarks de Unsloth (MMLU-Pro, GSM8K, MATH-500, CRUXEval-O) y sirve como referencia reproducible para comparar cuantizaciones sin calibración frente a cuantizaciones con imatrix.
- Procesamiento de documentos largos en local: con 128k de contexto verificado y KV compartida, es viable resumir o extraer información de contratos, informes o libros completos en una máquina Apple Silicon, sin depender de APIs externas.
- Prototipado de aplicaciones de razonamiento con contexto extendido: gracias al modo think y a la ventana de 128k, se puede usar en pipelines de análisis de trazas o logs extensos donde se requiere razonamiento multi-paso sobre el contenido.
- Despliegue con endpoints compatibles: la etiqueta endpoints_compatible sugiere integración con servidores de inferencia compatibles con la API de OpenAI, útil para pruebas de integración en entornos de desarrollo.

## Benchmarks y rendimiento

Datos publicados en la model card (suite de 4 benchmarks de Unsloth, decodificación greedy, 160 preguntas):

| Modelo | MMLU-Pro | GSM8K | MATH-500 | CRUXEval-O | Overall (160 Q) | Delta vs UD-Q8 |
|---|---:|---:|---:|---:|---:|---:|
| UD-Q8_K_XL (origen) | 82,5% | 97,5% | 92,5% | 85,0% | 89,38% | Baseline |
| FlashUniQ | 80,0% | 95,0% | 92,5% | 85,0% | 88,12% | -1,25 pp |

Velocidad de decodificación en Apple M5 Pro (64 GB de memoria unificada, Metal):

| Modelo | Tamano | Velocidad flujo unico | Notas |
|---|---:|---:|---|
| UD-Q8_K_XL (origen) | 35,02 GB | 7,35 tok/s | Baseline |
| FlashUniQ (MIPS=0) | 18,41 GB | 12,14 tok/s | +65,2% (1,65x), ~237 GB/s |
| FlashUniQ (MIPS=1) | 18,41 GB | +3,5% sobre MIPS=0 (~1,71x total) | 4/4 bit-exact; ahorra 1,09 GB/tok en LM head |

La model card indica que FlashUniQ iguala la precisión de UD-Q4_K_XL calibrada con imatrix de Unsloth (88,12%) sin usar datos de calibración, y que reduce el tamaño un 47,4% respecto a UD-Q8_K_XL.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 18,41 GB de pesos en el formato FlashUniQ; con KV-cache para contexto largo hay que añadir memoria adicional (la model card no da cifras exactas de KV-cache, pero menciona que el ancho de banda de atención crece con la longitud de contexto).
- GPU recomendadas: Apple M5 Pro con 64 GB de memoria unificada es el hardware donde se han publicado los benchmarks; no se han publicado datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el runtime Metal de FlashUniQ está orientado a Apple Silicon.
- Cabe en GPU de consumo: en Apple Silicon, sí; en tarjetas gráficas de consumo con 24 GB (RTX 4090) cabría en teoría por tamaño, pero la model card no documenta soporte CUDA para el formato VQ2D_K256.
- Opciones de despliegue: runtime Metal parcheado de FlashUniQ (repositorio github.com/mohdyaser/FlashUniQ) sobre llama.cpp; llama.cpp estándar NO puede leer el formato VQ2D_K256; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 12,14 tok/s en flujo único con MIPS=0 y ~1,71x respecto al baseline con MIPS=1 en M5 Pro; en modo batch (15k-30k) no se publican cifras concretas de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (suite 160 Q) | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Gemma-4-31B-it-FlashUniQ | ~31B | 128k verificado | 88,12% | 18,41 GB | Apache 2.0 | GGUF con runtime FlashUniQ |
| Gemma-4-31B-it UD-Q8_K_XL | ~31B | 128k verificado | 89,38% | 35,02 GB | Apache 2.0 | GGUF estándar (llama.cpp) |
| Gemma-4-31B-it UD-Q4_K_XL (imatrix) | ~31B | 128k verificado | 88,12% | no disponible en la info | Apache 2.0 | GGUF estándar (llama.cpp) |

La comparativa directa es con las cuantizaciones de Unsloth del mismo modelo base: FlashUniQ iguala en precisión a UD-Q4_K_XL con imatrix y supera en velocidad de decodificación a UD-Q8_K_XL en un 65,2% en M5 Pro, con la contrapartida de requerir un runtime parcheado. No se dispone de datos comparativos con otros modelos de 30B de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: el formato wire VQ2D_K256 solo lo lee el runtime Metal parcheado de FlashUniQ; sin él, el modelo no se puede cargar.
- Restricción de plataforma: los benchmarks y el runtime documentados son para Apple Silicon (Metal); no hay soporte CUDA, ROCm ni CPU documentado.
- Pérdida de precisión: -1,25 puntos porcentuales en la suite de 160 preguntas respecto a UD-Q8_K_XL, con caídas de 2,5 pp en MMLU-Pro y GSM8K.
- Riesgo de alucinación: como cualquier modelo de 31B, puede generar contenido incorrecto; no hay datos específicos de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible en la model card; no se documentan análisis de sesgo del modelo base ni de la cuantización.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe del modelo cuantizado.
- Licencia: Apache 2.0 declarada en el repositorio; conviene verificar que el modelo base google/gemma-4-31B-it tenga compatibilidad de licencia para uso comercial, ya que la familia Gemma suele usar licencias propias con condiciones de uso.
- Contexto: la ventana de 128k está verificada con --kv-unified, pero el porcentaje de aceleración relativa cambia con la longitud de contexto porque el ancho de banda de la atención KV crece.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; el runtime y el formato son recientes y poco validados por la comunidad.
- Sin datos de tool calling ni de agentes: no se puede asumir soporte de function calling en producción sin verificarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlashUniQ/Gemma-4-31B-it-FlashUniQ-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio del runtime FlashUniQ: https://github.com/mohdyaser/FlashUniQ
