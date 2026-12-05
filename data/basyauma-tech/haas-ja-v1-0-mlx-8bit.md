# basyauma-tech/Haas-ja-v1.0-mlx-8bit

## Resumen

Haas-ja-v1.0-mlx-8bit es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) en japonés third-intelligence/Haas-ja-v1.0, cuantizado a 8 bits y empaquetado para MLX, el framework de Apple para ejecutar modelos sobre Apple Silicon. Lo publica el usuario independiente basyauma-tech y no tiene relación de afiliación, aprobación ni patrocinio con Third Intelligence, Inc., la empresa autora del modelo original.

El modelo resuelve transcripción de voz a texto en japonés sobre Macs con chip de la serie M, sin necesidad de CUDA, Triton ni PyTorch: la pila de inferencia es MLX puro con Python 3.12. La arquitectura subyacente es de tipo FastConformer con decodificación TDT (token-and-duration transducer), la misma familia que emplea NVIDIA NeMo para modelos de reconocimiento de voz, con 615.871.520 parámetros totales y un peso en disco de aproximadamente 0,73 GB.

Su relevancia es práctica: ofrece una alternativa de despliegue local en hardware de consumo Apple para ASR japonés con una pérdida de precisión mínima respecto al modelo bf16 de referencia (diferencias de 0,03 y 0,02 puntos de CER en los subconjuntos evaluados). El precio es un descenso del rendimiento: en la máquina de validación del autor, la mediana de RTFx cae alrededor de un 14 % frente a la versión bf16, es decir, la cuantización reduce memoria pero no acelera la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (token-and-duration transducer) |
| Parámetros totales | 615.871.520 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; no se especifica ventana de audio máxima) |
| Tipos de cuantización | 8 bits afín con tamaño de grupo 64 en todas las capas lineales; convoluciones, normalización y embeddings en bf16 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 (pesos y código de inferencia) |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 727.881.324 bytes |
| Librería | mlx 0.32.4 (verificado) |
| Plataforma | Apple Silicon (macOS), Python 3.12 |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de la familia FastConformer con decodificador TDT, una variante de transducer que predice conjuntamente tokens y duraciones, lo que permite alineamientos más eficientes que un CTC convencional. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de horas de audio, ni si hubo etapas de ajuste fino supervisado o preferencias; esa información correspondería al modelo original third-intelligence/Haas-ja-v1.0 y no se incluye en la información disponible.

La innovación técnica de esta ficha es la conversión a MLX: todas las capas lineales se cuantizan con `mlx.nn.quantize` en 8 bits afín con grupo de 64, mientras que convoluciones, capas de normalización y embeddings permanecen en bf16. En la carga, las `scales` y `biases` de cuantización se mantienen en bf16 en el encoder y en float32 en las redes de predicción y conjunta. El autor verificó el proceso de conversión y recarga con un modelo pequeño de pesos aleatorios (ida y vuelta, claves y formas, coincidencia de bits en valores no cuantizados) y comprobó que el texto generado coincide con el de la versión bf16 en el 88,8 % de las locuciones de FLEURS y el 84,9 % de JVNV; la coincidencia de la secuencia de tokens con la implementación PyTorch en float32 no se ha verificado.

## Capacidades

- Reconocimiento automático del habla en japonés a partir de audio, con salida de texto plano.
- Salida estructurada en JSON y marcas de tiempo mediante la opción `--json --timestamps` de la herramienta `haas-ja-local`.
- Ejecución local en Apple Silicon sin dependencias de CUDA, Triton ni PyTorch.
- Procesamiento por lotes de un solo audio (batch 1); el comportamiento con lotes mayores no está medido.
- Integración como biblioteca Python (`load_audio`, `load_model`, `transcribe`) o como interfaz de línea de comandos.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de entrada más allá de la transcripción ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés en local: el modelo procesa audio con una RTFx mediana de 223,3 sobre un M5 Max, de modo que una hora de audio se transcribe en torno a 16 segundos en ese equipo, sin enviar datos a la nube.
- Subtitulado con marcas de tiempo: la opción `--json --timestamps` permite generar subtítulos sincronizados para vídeo japonés, útil para creadores que trabajan con material en japonés en un Mac.
- Prototipado de aplicaciones de voz en macOS: al instalarse con `pip install "haas-ja-local[mlx]"`, se integra en scripts Python y permite validar un pipeline de ASR antes de invertir en infraestructura con GPU.
- Investigación en ASR japonés: sirve como referencia cuantizada para comparar el impacto de la cuantización 8 bits frente a bf16 en CER y en memoria, con procedimiento de evaluación reproducible documentado por el autor.
- Procesamiento por lotes de archivos de audio en un flujo de trabajo de escritorio: la CLI permite recorrer directorios de grabaciones y producir transcripciones en JSON de forma desatendida en un Mac.
- Anonimización o indexación de contenido hablado: transcribir grabaciones japonesas para buscar palabras clave o construir índices de texto sin salir del equipo local, con un pico de memoria de aproximadamente 1,09 GB de RSS.
- Evaluación de hardware Apple para cargas de ASR: con 1,09 GB de RSS pico y 1,23 GB de asignación máxima de MLX, el modelo cabe holgadamente en Macs con memoria unificada modesta, lo que permite medir latencia real antes de decidir una arquitectura de despliegue.

## Benchmarks y rendimiento

Evaluación con asr-ja-bench v1.1, CER strict en porcentaje (menor es mejor), comparando la versión 8 bits con la bf16 y con los valores publicados del modelo original:

| Subconjunto | Locuciones | bf16 | 8 bits | Diferencia vs bf16 | Valor publicado | Diferencia vs publicado |
|---|---:|---:|---:|---:|---:|---:|
| FLEURS | 650 | 3,65 | 3,68 | +0,03 | 3,65–3,67 | +0,01 |
| JVNV | 1.375 | 4,51 | 4,49 | −0,02 | 4,50–4,53 | −0,01 |

El autor indica que la versión 8 bits cumple el criterio de aceptación de una diferencia máxima de 0,3 puntos y que no se realizó ningún ajuste de precisión. La versión de 4 bits no se publicó porque incumplía el criterio: CER strict de 3,70 % en FLEURS (+0,03 puntos) y 5,00 % en JVNV (+0,47 puntos).

Rendimiento y memoria en Apple M5 Max (128 GB), macOS 27.2, mlx 0.32.4, batch 1, reconocimiento secuencial, 647 locuciones de FLEURS tras descartar tres de calentamiento:

| Métrica | bf16 | 8 bits |
|---|---:|---:|
| RTFx (mediana por locución) | 260,1 | 223,3 |
| RTFx (audio total / tiempo total) | 263,4 | 226,6 |
| Tiempo por locución (mediana) | 0,048 s | 0,057 s |
| RSS pico | 1,57 GB | 1,09 GB |
| Asignación pico de MLX | 1,79 GB | 1,23 GB |
| Huella de memoria pico de macOS | 3,20 GB | 2,63 GB |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (Mac). No funciona en CUDA ni en CPU x86 con esta pila.
- Memoria: pico de RSS de 1,09 GB y asignación máxima de MLX de 1,23 GB en la máquina de validación; el peso en disco es de 0,73 GB, por lo que cabe en cualquier Mac con memoria unificada de 8 GB o superior.
- Equipo de referencia: Apple M5 Max de 128 GB. Otros modelos de chip no han sido medidos por el autor.
- Despliegue: biblioteca `haas-ja-local` con extra `[mlx]` (Python 3.12), instalable desde GitHub, y su CLI `haas-ja-local`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,057 s por locución en mediana y RTFx de 223,3 (mediana) en el M5 Max; el rendimiento en otros equipos es no disponible.
- Caché: el límite de caché por defecto es de 1 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | CER FLEURS (ja) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Haas-ja-v1.0-mlx-8bit (esta ficha) | 615,9 M | no disponible | 3,68 | Apache-2.0 | MLX, Apple Silicon |
| basyauma-tech/Haas-ja-v1.0-mlx (bf16) | 615,9 M | no disponible | 3,65 | Apache-2.0 | MLX, Apple Silicon |
| third-intelligence/Haas-ja-v1.0 (original) | no disponible | no disponible | 3,65–3,67 (publicado) | Apache-2.0 | Pesos originales; requiere pila de inferencia oficial |
| Sanami/haas-ja-onnx | no disponible | no disponible | no disponible | Apache-2.0 | ONNX float32; usado solo para comparación numérica |

La comparación con otros sistemas ASR japoneses de la misma categoría (por ejemplo, modelos de NVIDIA NeMo o Whisper) no está disponible en la información proporcionada; no se han incluido cifras de esos sistemas para no inventar datos.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, aprobada ni patrocinada por Third Intelligence, Inc.; la atribución se recoge en el fichero `NOTICE`.
- Solo japonés: no se ha evaluado ni se declara soporte para otros idiomas.
- Sesgos: la model card no documenta sesgos conocidos; al ser un modelo entrenado sobre corpus no especificados en esta ficha, el comportamiento ante acentos regionales, habla espontánea o audio ruidoso es incierto.
- Alucinación: en ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas en segmentos con ruido o silencio; el autor no ha medido el comportamiento con entradas de silencio o ruido en la versión cuantizada.
- Sin medir en la versión 8 bits: reconocimiento de audio largo mediante segmentación, entradas de silencio o ruido, los conjuntos JSUT, TEDxJP-10K y SpeechBSD, tamaños de grupo distintos de 64, equipos con poca memoria y lotes de 2 o más.
- Rendimiento inferior al bf16: la mediana de RTFx es aproximadamente un 14 % menor; la cuantización reduce memoria, no acelera la inferencia en el equipo probado.
- Verificación incompleta: la coincidencia de la secuencia de tokens con la implementación PyTorch en float32 no se ha comprobado para el modelo real.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de atribución del modelo original y del `NOTICE`; el autor no ofrece garantías sobre el comportamiento en producción.
- Dependencia de la pila `haas-ja-local` y de MLX 0.32.4: cambios de versión en MLX o en la biblioteca pueden alterar resultados; no hay soporte para CUDA ni para servidores Linux con GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx-8bit
- Modelo base original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Versión bf16 para MLX: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Repositorio de la herramienta de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Registro de verificación de la cuantización: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-mlx-quant.md
- Paquete oficial de inferencia de Third Intelligence: https://github.com/third-intelligence/Haas-ASR
- Implementación MLX de referencia: https://github.com/matsuurajun/haas-mlx
- Conversión ONNX de referencia: https://huggingface.co/Sanami/haas-ja-onnx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
