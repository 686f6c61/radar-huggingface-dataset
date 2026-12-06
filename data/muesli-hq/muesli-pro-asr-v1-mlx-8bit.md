# Muesli-HQ/muesli-pro-asr-v1-mlx-8bit

## Resumen

Muesli Pro ASR v1 (MLX 8-bit) es un decodificador de reconocimiento automatico del habla (ASR) especializado en dictado en ingles, desarrollado por Muesli-HQ para ejecutarse en Apple Silicon mediante el framework MLX. Se trata de un derivado cuantizado del modelo LiquidAI/LFM3-Audio-2B, concretamente de la clase `Lfm3ForCausalLM`, que actua como decodificador de una sola pasada con limpieza automatica del texto transcrito. El bundle esta pensado para integrarse en la aplicacion Muesli, un proyecto de dictado del mismo autor.

El modelo no es autonomo: el decodificador MLX de este repositorio se empareja en tiempo de ejecucion con un codificador de audio CoreML en fp16 publicado por separado (FluidInference/lfm3-audio-2b-coreml). Esto significa que la inferencia completa requiere descargar ambos componentes. El decodificador contiene 1.728.801.536 parametros almacenados en safetensors con cuantizacion afin de 8 bits y tamano de grupo 64, lo que resulta en un archivo de unos 1,84 GB.

Su relevancia radica en el nicho: dictado local en ingles sobre hardware Apple, con un unico paso que combina transcripcion y limpieza (eliminacion de muletillas, puntuacion, normalizacion), sin depender de servicios en la nube. La licencia LFM Open License v1.0 impone condiciones especificas que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Lfm3ForCausalLM`) con codificador de audio externo CoreML |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin, group_size 64 (MLX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors (MLX), codificador CoreML fp16 aparte |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer causal (`Lfm3ForCausalLM`) derivado de LiquidAI/LFM3-Audio-2B, cuantizado a 8 bits con esquema afin y grupo de 64 en MLX. La parte de audio no forma parte de este repositorio: se aporta mediante un codificador CoreML en fp16 que se empareja en tiempo de ejecucion. El conjunto funciona como un sistema ASR de una sola pasada que transcribe y limpia el texto simultaneamente.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion MLX y la separacion encoder/decoder para despliegue en Apple Silicon.

## Capacidades

- Reconocimiento automatico del habla en ingles (dictado).
- Limpieza del texto en una sola pasada: se infiere que elimina muletillas y aplica normalizacion, segun la descripcion del autor.
- Decodificacion de texto causal propia de un modelo `ForCausalLM`.
- Ejecucion local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: limitado a ingles.
- No se documentan modos especiales (thinking, vision, audio bidireccional mas alla del encoder emparejado).

## Casos de uso

- Dictado en escritorio macOS: el modelo transcribe voz a texto en local, sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad.
- Notas de reunion en ingles: con el encoder CoreML emparejado, permite convertir grabaciones en texto limpio en una sola pasada.
- Accesibilidad: entrada por voz para usuarios con dificultades de tecleado, ejecutandose en el propio equipo.
- Transcripcion de apuntes rapidos: la limpieza integrada reduce el postprocesado manual de muletillas y puntuacion.
- Prototipado de asistentes de voz: al ser un bundle MLX pequeno (~1,9 GB de repo), sirve para validar pipelines ASR en Apple Silicon antes de escalar.
- Automatizacion de subtitulos en ingles para contenido interno, siempre que se acepten las condiciones de la licencia LFM v1.0.
- Integracion en herramientas de productividad del ecosistema Muesli para dictado continuo en primer plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el decodificador pesa unos 1,84 GB en 8 bits; el encoder CoreML fp16 anade carga adicional no cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no aplica a GPU NVIDIA por el uso de MLX y CoreML.
- Opciones de despliegue: MLX (libreria `mlx`) para el decodificador y CoreML para el encoder; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Muesli Pro ASR v1 MLX 8-bit | 1.728.801.536 | no disponible | en | LFM v1.0 | safetensors MLX + CoreML |
| LiquidAI/LFM3-Audio-2B (base) | no disponible en la informacion | no disponible | no disponible | no disponible | safetensors |
| FluidInference/lfm3-audio-2b-coreml (encoder) | no disponible | no disponible | no disponible | no disponible | CoreML fp16 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para dictado en castellano ni otros idiomas.
- Requiere emparejar un encoder CoreML externo; sin el, el decodificador por si solo no realiza ASR.
- Dependencia de Apple Silicon y del ecosistema MLX/CoreML; no es portable a CUDA sin conversion.
- Licencia LFM Open License v1.0: revisar condiciones de uso comercial y obligaciones de atribucion antes de produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; en ASR puede manifestarse como texto inventado en audio ruidoso o silencios.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision (WER) en la informacion disponible.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan sesgos especificos, pero al entrenarse presumiblemente en ingles puede degradarse con acentos no nativos.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v1-mlx-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Encoder CoreML emparejado: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Repositorio Muesli: https://github.com/Muesli-HQ
- Licencia LFM Open License v1.0: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v1-mlx-8bit/blob/main/LICENSE
