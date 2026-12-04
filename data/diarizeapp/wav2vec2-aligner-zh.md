# diarizeapp/wav2vec2-aligner-zh

## Resumen

`diarizeapp/wav2vec2-aligner-zh` es un export ONNX de un modelo wav2vec2 especializado en alineamiento forzado (forced alignment) para chino mandarín. Lo publica el proyecto `diarizeapp` y deriva del modelo `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`, un wav2vec2-large fine-tuneado sobre XLSR-53 para reconocimiento de voz en chino. El modelo no genera texto libre: su función es alinear una transcripción conocida con el audio para obtener marcas temporales a nivel de token o palabra, lo que resulta útil en pipelines de diarización, subtitulado y anotación fonética.

El bundle incluye un único fichero de pesos ONNX cuantizado a INT8 (370,9 MB), el vocabulario (3503 tokens) y un `metadata.json` con el contrato de ejecución y las métricas de paridad. La cuantización INT8 afecta solo a las operaciones MatMul, lo que permite reducir el tamaño y acelerar la inferencia en CPU manteniendo una paridad alta con la referencia PyTorch FP32.

Es relevante porque ofrece una alternativa desplegable en CPU (incluida ARM64) para alineamiento forzado en chino sin depender de PyTorch ni de GPU. Según el autor, en una prueba de 5 segundos sobre ARM64 CPU el modelo INT8 alcanza una latencia p50 de 2952,5 ms frente a 8238,8 ms del FP32, con coincidencia de argmax del 100 % y coseno de logits de 0,99902.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder; CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; sin ventana de tokens declarada) |
| Tipos de cuantizacion | INT8 (solo operaciones MatMul); referencia FP32 |
| Idiomas soportados | chino mandarín (`zh-cn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base es `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`, un wav2vec2-large preentrenado con XLSR-53 (multilingüe) y posteriormente fine-tuneado para reconocimiento de voz en chino mandarín. La arquitectura es un encoder transformer sobre representaciones convolucionales del audio, con una cabeza CTC para la clasificación de tokens. El export aquí publicado no reentrena el modelo: convierte los pesos a ONNX, aplica cuantización INT8 a las MatMul y valida la paridad frente a la referencia PyTorch FP32.

El vocabulario contiene 3503 tokens con `blank_id=0` y `word_sep_id=4`, lo que permite segmentar a nivel de palabra durante el alineamiento forzado. El bundle incluye `metadata.json` con el contrato de ejecución y las métricas de paridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se detallan en la model card de este export.

## Capacidades

- Alineamiento forzado (forced alignment) entre audio y transcripción en chino mandarín.
- Salida CTC con marcas temporales a nivel de token y de palabra (gracias a `word_sep_id=4`).
- Ejecución en ONNX Runtime, incluida CPU ARM64.
- Cuantización INT8 con paridad alta respecto a FP32 (coseno de logits 0,99902, argmax match 100 % en la prueba de 5 s).
- No es un modelo generativo: no produce transcripciones libres ni razonamiento.
- No soporta tool calling, agentes, visión, audio de entrada más allá del alineamiento ni modo thinking.
- Capacidad multilingüe limitada al chino mandarín (`zh-cn`); no se declaran otros idiomas.

## Casos de uso

- Diarización de hablantes: alinear cada segmento de audio con su transcripción para obtener marcas temporales precisas por palabra, lo que permite atribuir turnos de habla con exactitud en reuniones y llamadas en chino.
- Subtitulado automático: generar subtítulos sincronizados a nivel de palabra a partir de una transcripción existente, usando el alineador para calcular los tiempos de entrada y salida de cada token.
- Anotación fonética y lingüística: obtener alineamientos a nivel de token para corpus de investigación en chino, facilitando el análisis de duración de fonemas y sílabas.
- Verificación de calidad de ASR: comparar la transcripción de un sistema ASR con el audio alineado para detectar omisiones, inserciones o desajustes temporales.
- Búsqueda y recuperación en archivos de audio: indexar palabras con sus tiempos para permitir búsquedas por término dentro de grabaciones largas en chino.
- Despliegue en entornos sin GPU: al ser un export ONNX INT8 con latencia p50 de 2952,5 ms en una prueba de 5 s sobre ARM64 CPU, encaja en servidores de bajo coste o dispositivos edge.
- Pipelines de accesibilidad: sincronizar transcripciones con audio para lectores de pantalla o herramientas de accesibilidad en chino.

## Benchmarks y rendimiento

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | Latencia p50 ARM64 CPU (prueba 5 s) | Tamano |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 8238,8 ms | no disponible |
| INT8 MatMul-only (`wav2vec2_aligner_int8.onnx`) | 0,99902 | 100,00 % | 2952,5 ms | 370,9 MB |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible; los únicos datos son las métricas de paridad y latencia del export.

## Requisitos de hardware

- VRAM estimada: no aplica para el export ONNX INT8, que está pensado para CPU; el modelo base FP32 requeriría aproximadamente 1,2 GB de VRAM si se ejecutara en GPU, pero no se declara en la model card.
- GPU recomendadas: no disponibles; el export está optimizado para CPU, incluida ARM64.
- Cabe en GPU consumer: el modelo base wav2vec2-large es pequeño y cabría en cualquier GPU consumer, pero este bundle no declara soporte GPU.
- Opciones de despliegue: ONNX Runtime (CPU x86-64 y ARM64); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 2952,5 ms para una prueba de 5 s en ARM64 CPU con INT8; el FP32 tarda 8238,8 ms en la misma prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-zh` | no disponible | no disponible | Paridad INT8: coseno 0,99902, argmax 100 %; p50 2952,5 ms ARM64 (5 s) | Apache 2.0 | ONNX en Hugging Face |
| `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn` | no disponible | no disponible | Modelo base FP32; sin métricas de alineamiento publicadas aquí | Apache 2.0 | PyTorch en Hugging Face |
| Otros alineadores wav2vec2 CTC para chino | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la comparación con el modelo base es la única referencia directa.

## Limitaciones y advertencias

- El modelo está limitado al chino mandarín; no se declaran otros idiomas.
- No es un modelo generativo: no produce transcripciones ni respuestas; solo alinea audio con transcripción.
- La cuantización INT8 introduce una pequeña desviación respecto a FP32 (coseno 0,99902), aunque el argmax coincide al 100 % en la prueba de 5 s.
- No se han publicado evaluaciones de sesgo, robustez ante ruido o acentos; se desconoce su comportamiento en audio degradado.
- La latencia de 2952,5 ms para 5 s de audio en ARM64 CPU puede ser insuficiente para aplicaciones en tiempo real estricto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-zh
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
