# iBinh/whisper-base-GGUF

## Resumen

`iBinh/whisper-base-GGUF` es una réplica en formato GGUF (f16, ggml) del modelo de reconocimiento automático del habla `openai/whisper-base`, publicada por el usuario iBinh para su uso con la librería `whisper.cpp` y con un bot interno denominado FEIT Bot. No se trata de un entrenamiento ni de un fine-tuning propio: la model card indica explícitamente que el autor no ha entrenado ni cuantizado el modelo y que los ficheros provienen de repositorios públicos de Hugging Face. Es, por tanto, un reempaquetado de pesos en un formato optimizado para inferencia en CPU.

El modelo subyacente, Whisper base de OpenAI, resuelve la transcripción de voz a texto con un encoder-decoder transformer de unos 74 millones de parámetros y una ventana de audio de 30 segundos por segmento. Su interés radica en que el formato GGUF/whisper.cpp permite ejecutar la transcripción en portátiles y equipos sin GPU, algo que las variantes en PyTorch no ofrecen con la misma facilidad. El repositorio ocupa unos 0,1 GB, coherente con un f16 de un modelo de 74 M de parámetros.

El valor de esta publicación concreta es limitado: tiene 0 descargas y 0 likes, no incluye benchmarks propios ni especificaciones adicionales, y sus metadatos de idioma están vacíos. Para desarrolladores, puede servir como punto de descarga cómodo de los pesos GGUF de `whisper-base` para `whisper.cpp`, pero conviene validar la integridad del fichero frente al repositorio oficial antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper), convertida a ggml/GGUF |
| Parametros totales | 74 M (heredados de `openai/whisper-base`; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (datos del modelo base; no detallado en la model card) |
| Tipos de cuantizacion | f16 (etiqueta del repositorio); no se detallan otras variantes |
| Idiomas soportados | no disponible en los metadatos del repositorio |
| Licencia | apache-2.0 |
| Formato de pesos | ggml/GGUF (`library_name: whisper.cpp`) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `openai/whisper-base` |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo original `openai/whisper-base` es un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático del habla y traducción de voz. El encoder procesa espectrogramas mel de audio de hasta 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Whisper base dispone de 6 capas en el encoder y 6 en el decoder, con dimensiones de modelo de 512, y 74 millones de parámetros totales.

Según la model card de esta réplica, el autor no entrenó ni comprimió el modelo: solo redistribuye ficheros GGUF obtenidos de repositorios públicos de Hugging Face. No se documentan datos de entrenamiento propios, número de tokens, composición del dataset, ni uso de RLHF o DPO. Tampoco se detalla si se aplicó alguna optimización técnica adicional en la conversión a ggml más allá del paso a f16.

## Capacidades

- Transcripción de voz a texto en audio de hasta 30 segundos por segmento.
- Detección de idioma y transcripción multilingüe (capacidades heredadas de Whisper base; la lista concreta de idiomas no aparece en los metadatos de este repositorio).
- Traducción de audio a inglés (capacidad estándar de la familia Whisper; no documentada específicamente en la model card).
- Segmentación automática de audio largo mediante procesamiento por ventanas de 30 s en `whisper.cpp`.
- Ejecución en CPU sin GPU gracias al formato ggml/GGUF.
- No se documentan tool calling, uso de agentes, modo de razonamiento extendido, visión, audio generativo ni otras capacidades especiales.

## Casos de uso

- Transcripción de notas de voz en portátiles: integración de `whisper.cpp` con este GGUF para convertir grabaciones cortas en texto sin GPU, adecuado para aplicaciones personales o scripts de línea de comandos.
- Subtitulado automático de vídeos breves: generación de archivos SRT a partir de audio de hasta 30 s por segmento, útil en herramientas de edición ligeras.
- Prototipado de asistentes de voz en local: uso como primer modelo de ASR en pruebas de concepto antes de escalar a variantes mayores de Whisper.
- Diccionario de comandos por voz en escritorio: transcripción de grabaciones cortas para lanzar comandos en scripts de automatización doméstica.
- Pipeline de transcripción en servidores sin GPU: procesamiento por lotes de archivos de audio en máquinas con CPU donde no sea viable cargar un modelo en VRAM.
- Evaluación comparativa de formatos GGUF: referencia de f16 para medir latencia y calidad en `whisper.cpp` frente a otras cuantizaciones.
- Bot conversacional interno: el propio autor cita su uso en el FEIT Bot, lo que sugiere un caso de transcripción en un asistente concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de 74 M de parámetros en f16 ocupa aproximadamente 0,15 GB de pesos, por lo que cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM libre; no hay dependencia de GPU porque `whisper.cpp` ejecuta en CPU.
- GPU consumer: cabe en todas las GPUs consumer actuales y en Raspberry Pi o portátiles sin GPU dedicada.
- Opciones de despliegue: `whisper.cpp` (librería indicada), potencialmente vLLM, Ollama o TGI no están documentados para este repositorio; no hay soporte estándar de GGUF de Whisper en esos servidores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `iBinh/whisper-base-GGUF` | 74 M (heredados) | 30 s por segmento | apache-2.0 | GGUF/ggml (f16) | Repositorio con 0 descargas |
| `openai/whisper-base` | 74 M | 30 s por segmento | apache-2.0 | PyTorch/safetensors | Repositorio oficial de OpenAI |
| `openai/whisper-small` | 244 M | 30 s por segmento | apache-2.0 | PyTorch/safetensors | Repositorio oficial de OpenAI |
| `openai/whisper-tiny` | 39 M | 30 s por segmento | apache-2.0 | PyTorch/safetensors | Repositorio oficial de OpenAI |

Datos de parámetros y ventana de audio heredados de la familia Whisper base; no se han confirmado en la model card de esta réplica.

## Limitaciones y advertencias

- Metadatos incompletos: los idiomas soportados figuran como no disponibles y 0 descargas/0 likes no permiten evaluar la calidad de la conversión.
- La model card del autor está en vietnamita y es muy breve; no documenta integridad de los ficheros ni proceso de conversión.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Como réplica de terceros, no hay garantía de que los pesos coincidan bit a bit con `openai/whisper-base`; conviene verificar el hash del fichero contra el repositorio oficial.
- Riesgo de alucinación y errores de transcripción inherentes a Whisper base: en audios con ruido, acentos marcados o audio musical, el modelo puede generar texto no presente en la fuente.
- Ventana de audio de 30 s por segmento: audios más largos requieren segmentación previa, con posibles errores en las fronteras.
- No hay soporte documentado en servidores de inferencia estándar como vLLM o TGI; el despliegue debe hacerse con `whisper.cpp` o llama.cpp con soporte específico de Whisper.
- El repositorio parece orientado a un uso interno del autor (FEIT Bot), por lo que no hay garantía de mantenimiento ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iBinh/whisper-base-GGUF
- Modelo base: https://huggingface.co/openai/whisper-base
- Librería whisper.cpp: https://github.com/ggerganov/whisper.cpp
