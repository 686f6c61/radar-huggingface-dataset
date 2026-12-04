# moonbox-dev/voice-isolator-MLX

## Resumen

Voice Isolator MLX es una conversión a MLX del modelo Inworld Voice Isolator, un sistema de aislamiento de voz y supresión de ruido de 64 millones de parámetros desarrollado originalmente por Inworld. La versión aquí descrita la publica moonbox-dev, que ha reempaquetado los pesos en distintos niveles de precisión (bf16, fp16, 8 bits, 6 bits y 4 bits) para su ejecución nativa en Apple Silicon mediante el framework MLX de Apple. El modelo procesa audio a 48 kHz en banda completa y separa la voz del hablante de ruido, música y otras voces, preservando el timbre original.

El interés de esta ficha radica en que ofrece una alternativa de inferencia local sin PyTorch: cada carpeta de precisión contiene el pipeline completo (pesos safetensors, `config.json` y un runtime `mlx_model.py` de un solo archivo que solo depende de mlx y numpy). La arquitectura subyacente combina componentes tipo Mamba en el eje temporal con cabezas de decodificación, según se desprende de las notas de cuantización del autor.

Se trata de una conversión de cuantización, no de un modelo nuevo: la relación declarada con el modelo base es `quantized`. Por tanto, su valor está en la fidelidad respecto al original (medida con PESQ, STOI y SI-SDR) y en la eficiencia de despliegue en Macs con chip Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con componentes Mamba en el eje temporal y cabezas de decodificación (detalle completo no disponible) |
| Parametros totales | 64 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | bf16, fp16, 8 bits, 6 bits, 4 bits |
| Idiomas soportados | No disponible (independiente del idioma; procesa señal de voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Frecuencia de muestreo | 48 kHz, banda completa |
| Tamano del repositorio | 0,4 GB |
| Pipeline | audio-to-audio |
| Modelo base | inworld/voice-isolator |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura completa del modelo original. Las notas del autor de la conversión mencionan explícitamente "decoder heads and time-axis Mamba" al describir la cuantización a 4 bits, lo que indica que el modelo incorpora bloques Mamba (modelos de espacio de estados) operando sobre el eje temporal, junto con cabezas de decodificación que probablemente reconstruyen la forma de onda o el espectrograma de salida. El modelo tiene 64 millones de parámetros y trabaja en banda completa a 48 kHz.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o ajuste fino por preferencias. Tampoco se documentan innovaciones de decodificación especulativa. La innovación relevante de esta publicación concreta es el reempaquetado: un runtime MLX autocontenido que no requiere PyTorch y que ofrece cinco niveles de precisión con métricas de degradación medidas frente al original. En fp16 se usa almacenamiento fp16 pero aritmética fp32, porque la aritmética fp16 desborda según el autor.

## Capacidades

- Aislamiento de voz: separa la voz del hablante principal de ruido de fondo, música y otras voces.
- Supresión de ruido y mejora de habla (speech enhancement) en banda completa a 48 kHz.
- Preservación del timbre del hablante durante la separación.
- Procesamiento audio-to-audio offline, sin dependencia de servicios en la nube.
- Ejecución nativa en Apple Silicon mediante MLX, con runtime de un solo archivo.
- Múltiples niveles de cuantización para ajustar calidad frente a uso de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de audio.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modelo elimina ruido de fondo y música de pistas grabadas a 48 kHz, manteniendo la voz del locutor intacta para su publicación o edición posterior.
- Preprocesado para transcripción automática: aplicar el aislamiento antes de un sistema ASR reduce el ruido y las voces superpuestas, lo que mejora la precisión de la transcripción en entornos ruidosos.
- Producción audiovisual en local: editores que trabajan en Mac pueden limpiar diálogos de rodajes sin subir material a servidores externos, gracias al pipeline offline y a la licencia Apache 2.0.
- Reuniones y videollamadas grabadas: separar la voz del ponente de teclados, notificaciones y ruido ambiente antes de archivar o transcribir la reunión.
- Creación de datasets de voz: aislar muestras limpias de hablantes a partir de grabaciones ruidosas para entrenar modelos TTS o de reconocimiento de hablante.
- Aplicaciones de accesibilidad: mejora de audio en tiempo casi real en dispositivos Apple Silicon para personas con dificultades auditivas, ejecutando la variante de 4 u 8 bits con bajo consumo de memoria.
- Investigación en separación de fuentes: la disponibilidad de cinco precisiones con métricas de degradación documentadas permite estudiar el compromiso entre cuantización y calidad perceptual (PESQ, STOI, SI-SDR).

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo original en PyTorch (PESQ, STOI, SI-SDR y distancia en dB respecto a la salida original). No son benchmarks de tareas estándar, sino medidas de cuánto se desvía cada cuantización del original.

| Precisión | PESQ | STOI | SI-SDR (dB) | Distancia media al original (dB) | Peor archivo (dB) |
|---|---|---|---|---|---|
| Original (PyTorch) | 3,207 | 0,9486 | 20,38 | — | — |
| bf16 | 3,226 | 0,9485 | 20,38 | 55,9 | 48,2 |
| fp16 (almacenamiento fp16, matemática fp32) | 3,207 | 0,9486 | 20,38 | 84,0 | 79,3 |
| 8 bits | 3,227 | 0,9487 | 20,38 | 52,2 | 39,9 |
| 6 bits | 3,235 | 0,9488 | 20,36 | 46,3 | 41,0 |
| 4 bits (cabezas y Mamba temporal a 8 bits) | 3,228 | 0,9483 | 20,37 | 44,5 | 30,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de texto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 130 MB para bf16 y fp16, 71 MB para 8 bits, 55 MB para 6 bits y 52 MB para 4 bits (tamaños de los archivos safetensors).
- Hardware objetivo: Macs con Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el runtime usa MLX.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- No se documenta soporte para GPU NVIDIA (CUDA), AMD ni CPU x86 en esta conversión; para esas plataformas habría que usar el modelo original de Inworld.
- Opciones de despliegue: MLX con el runtime incluido `mlx_model.py` (dependencias: mlx, numpy y soundfile para E/S de audio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voice Isolator MLX (esta ficha) | 64 M | 48 kHz | MLX (Apple Silicon) | Apache 2.0 | Hugging Face |
| inworld/voice-isolator (original) | 64 M | 48 kHz | PyTorch | Apache 2.0 | Hugging Face |
| Otros separadores de voz (Demucs, DeepFilterNet, etc.) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo original de Inworld, del que esta versión es una conversión cuantizada: misma arquitectura y mismos parámetros, pero con runtime MLX y cinco precisiones. No se dispone de datos en la información proporcionada para comparar con otras familias de separadores de voz.

## Limitaciones y advertencias

- Es una conversión de cuantización, no un modelo entrenado desde cero; su calidad está acotada por la del modelo base.
- Las precisiones bajas (4 y 6 bits) introducen desviaciones medibles: en 4 bits la peor distancia al original es de 30,8 dB frente a 79,3 dB en fp16.
- En fp16 debe usarse aritmética fp32, ya que la aritmética fp16 desborda según el autor; ignorar esto puede producir salidas incorrectas.
- Solo se ha validado en Apple Silicon con MLX; no hay soporte documentado para CUDA u otras plataformas en esta conversión.
- No se documentan sesgos específicos, pero como modelo de separación de voz puede comportarse peor con voces superpuestas del mismo timbre, acentos poco representados en su entrenamiento o audio con ruido extremo.
- Riesgo de artefactos o pérdida de detalle en la voz procesada, especialmente con cuantizaciones agresivas.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos demográficos o lingüísticos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Inworld antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/voice-isolator-MLX
- Modelo base original: https://huggingface.co/inworld/voice-isolator
- Archivos de precisión: https://huggingface.co/moonbox-dev/voice-isolator-MLX/tree/main/bf16, /fp16, /8bit, /6bit, /4bit
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
