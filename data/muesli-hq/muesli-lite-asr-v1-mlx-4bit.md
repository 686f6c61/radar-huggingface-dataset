# Muesli-HQ/muesli-lite-asr-v1-mlx-4bit

## Resumen

Muesli Lite ASR v1 (MLX 4-bit) es un modelo de reconocimiento automatico del habla (ASR) en ingles, derivado del modelo multimodal LiquidAI/LFM3-Audio-2B y empaquetado especificamente para Apple Silicon mediante la libreria MLX. Lo desarrolla Muesli-HQ como componente de su aplicacion de dictado, y su funcion es transcribir audio a texto y aplicar una limpieza o normalizacion del texto en una sola pasada, sin pipeline de dos etapas.

El modelo es un decoder-only cuantizado a 4 bits (afinado, grupo de 64) que se empareja en tiempo de ejecucion con un encoder de audio CoreML en fp16 distribuido por separado. Esta separacion permite mantener el decoder ligero en memoria mientras el encoder se ejecuta con aceleracion nativa en el Neural Engine de los chips Apple.

Su relevancia practica es acotada: es un componente de inferencia local para dictado en ingles, no un modelo general. No publica benchmarks, no soporta otros idiomas y su licencia derivada (LFM Open License v1.0) impone condiciones que conviene revisar antes de integrarlo en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (`Lfm3ForCausalLM`), derivado de LiquidAI/LFM3-Audio-2B |
| Parametros totales | 1.728.801.536 (decoder en safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, `group_size: 64` (MLX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (MLX, ~0.97 GB); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El bundle contiene unicamente el decoder cuantizado de LFM3-Audio-2B, un transformer causal (`Lfm3ForCausalLM`) que se empareja en runtime con el encoder de audio CoreML `AudioEncoder-fp16` del repositorio FluidInference/lfm3-audio-2b-coreml. El flujo es de una sola pasada: el encoder convierte el audio en representaciones y el decoder genera la transcripcion ya limpia, evitando una etapa separada de post-procesado de texto.

La cuantizacion es affine de 4 bits con grupo de 64, aplicada con las herramientas de MLX, lo que reduce el decoder a aproximadamente 0,97 GB. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO especificas para este derivado; el modelo base es de LiquidAI y Muesli-HQ solo publica el bundle cuantizado y su configuracion.

## Capacidades

- Transcripcion de voz a texto en ingles (ASR) en una sola pasada.
- Limpieza y normalizacion del texto dictado integrada en la misma generacion (puntuacion, formato, eliminacion de muletillas segun la descripcion del autor).
- Ejecucion local en Apple Silicon mediante MLX, con encoder CoreML en fp16.
- Bajo consumo de memoria por la cuantizacion a 4 bits del decoder.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan capacidades de vision ni audio mas alla del ASR.

## Casos de uso

- Dictado en aplicaciones de escritorio macOS: el decoder de ~0,97 GB y el encoder CoreML permiten transcripcion local sin enviar audio a la nube, adecuado para herramientas de productividad en Apple Silicon.
- Notas de voz a texto en apps moviles o de escritorio: la limpieza en una sola pasada reduce la latencia frente a pipelines ASR + modelo de correccion separados.
- Subtitulado de reuniones en ingles: al ser un modelo compacto, puede ejecutarse en segundo plano en un Mac mientras el usuario trabaja, aunque no se documenta la longitud de contexto para audios largos.
- Accesibilidad: dictado para usuarios con movilidad reducida en entornos donde la privacidad del audio es prioritaria.
- Prototipado de asistentes de voz en ingles: integracion rapida en proyectos MLX sin depender de APIs externas.
- Transcripcion de apuntes y entrevistas cortas en ingles: el modelo esta pensado para dictado, por lo que encaja en fragmentos de audio acotados mas que en horas de grabacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el decoder ocupa ~0,97 GB en 4 bits; el encoder CoreML en fp16 se suma en runtime (tamano no disponible en la informacion).
- Hardware objetivo: Apple Silicon (chips M-series) con MLX y CoreML; no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior, segun el tamano del decoder; el requisito real depende del encoder y del runtime.
- Opciones de despliegue: MLX (libreria indicada en la model card) y CoreML para el encoder; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Muesli Lite ASR v1 MLX 4-bit | 1.728.801.536 | no disponible | en | LFM Open License v1.0 | safetensors MLX 4-bit |
| LiquidAI/LFM3-Audio-2B (base) | ~2B (nominal) | no disponible | no disponible | LFM Open License v1.0 | safetensors |
| Whisper (variantes pequenas) | no disponible en esta ficha | no disponible | multilingue | MIT (segun conocimiento general, verificar) | safetensors, GGUF, CoreML |

La comparacion con alternativas ASR queda limitada porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones completas de los competidores; se recomienda verificar cada alternativa en su model card antes de decidir.

## Limitaciones y advertencias

- Solo soporta ingles; no es util para dictado en castellano ni otros idiomas.
- No hay benchmarks publicados: el rendimiento real en precision (WER) es desconocido.
- Es un derivado cuantizado a 4 bits; la cuantizacion puede degradar la calidad frente al modelo base en dominios ruidosos o con acentos marcados.
- Depende de un encoder CoreML alojado en otro repositorio, lo que anade una dependencia externa y posibles desajustes de version.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse; la etiqueta `other` en Hugging Face exige leer el archivo LICENSE.
- Riesgo de alucinacion y de "limpieza" excesiva del texto: al integrar normalizacion en la misma generacion, puede alterar el contenido dictado.
- Sin datos sobre sesgos, robustez ante ruido o longitud maxima de audio soportada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-mlx-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Encoder CoreML emparejado: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Repositorio del proyecto: https://github.com/Muesli-HQ
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
