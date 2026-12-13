# HoppouAI/ACE-Music-v1-Flash-Latent-Encoder

## Resumen

ACE Music v1 Flash Latent Encoder es un modelo comunitario desarrollado por HoppouAI que actúa como puente entre audio real y el espacio latente del modelo generativo musical ACE Music v1 Flash. El problema que resuelve es concreto: Flash se publicó con un decodificador pero sin codificador, de modo que no existía una vía oficial para introducir una canción real en el espacio latente en el que opera su DiT. Este modelo cubre ese hueco mediante una red convolucional de 43 millones de parámetros que traduce los latentes del VAE de YuE2 (64 canales a 25 fotogramas por segundo) a los latentes de Flash (128 canales a la misma tasa de fotogramas).

El modelo no es un transformer generativo, sino un traductor latente a latente entrenado de forma supervisada sobre 195 canciones (8,4 horas) generadas por el propio Flash. Su relevancia es fundamentalmente experimental: demuestra que es posible llevar audio real al espacio latente de Flash y, con ello, habilitar tareas como la continuación de canciones existentes conservando su timbre y estructura. El autor lo describe explícitamente como un experimento temprano y no como una herramienta de calidad de producción.

El repositorio ocupa 0,2 GB e incluye el traductor en safetensors (171 MB), un script de codificación/decodificación y el registro de entrenamiento. La licencia es la ACE Music v1 Flash Community License, restringida a investigación, aprendizaje y proyectos personales, sin uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional traductora latente a latente (no transformer); depende del VAE de YuE2 como codificador y del decodificador/DiT de ACE Music v1 Flash |
| Parametros totales | 43 millones (traductor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en fragmentos de 40 segundos con solapamiento |
| Tipos de cuantizacion | no disponible (pesos en float32; el script emite latentes float32) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ACE Music v1 Flash Community License (solo investigación, aprendizaje y proyectos personales; sin uso comercial). La dependencia YuE2 VAE es CC BY-NC 4.0 |
| Formato de pesos | safetensors (`flash-latent-translator-v1.safetensors`, 171 MB) |

## Arquitectura y entrenamiento

El sistema completo consta de tres piezas encadenadas. Primero, la canción pasa por el codificador del VAE de YuE2, que produce 64 canales a 25 fotogramas por segundo sobre audio de 48 kHz. Después, el traductor (una red convolucional de 43M de parámetros) convierte esos latentes en 128 canales manteniendo la alineación fotograma a fotograma, ya que ambos VAE operan a la misma tasa. Finalmente, el decodificador propio de Flash reconstruye audio desde ese latente, o bien el DiT de Flash puede continuar la generación a partir de él.

El entrenamiento se realizó sobre 195 canciones (8,4 horas) compuestas íntegramente por Flash en el servidor del autor. Para cada canción se volvió a renderizar con el DiT guardando su latente y se codificó el mismo audio con el VAE de YuE2, de modo que ambas representaciones corresponden a la misma señal. La función de pérdida combina L1 y L2 sobre los latentes, con 6000 pasos de entrenamiento que requirieron aproximadamente 7,5 minutos en una única H100. Se reservaron 8 canciones de Flash para validación, nunca vistas durante el entrenamiento.

El autor probó dos variantes adicionales para agudizar el resultado (entrenamiento a través del decodificador de Flash sobre el espectro y sobre la forma de onda), pero ambas sonaban peor: granulosidad en el dominio espectral y apagamiento en el temporal, por lo que la versión publicada es la variante simple.

## Capacidades

- Extracción de características musicales: convierte una canción completa en un latente de forma `[frames, 128]` compatible con el espacio latente de ACE Music v1 Flash.
- Codificación y decodificación de ida y vuelta: el script `flash_encode.py` permite codificar un audio y decodificarlo de nuevo con el decodificador oficial de Flash para comprobar el resultado.
- Continuación de canciones: el latente obtenido puede alimentar el DiT de Flash para continuar una canción existente conservando su sonido en la parte nueva.
- Procesamiento de audio largo: las canciones se codifican en fragmentos de 40 segundos con solapamiento.
- Alineación temporal exacta: ambos VAE trabajan a 25 fotogramas por segundo, de modo que no hay estiramiento temporal entre espacios.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües de texto: es un modelo de audio puro de extracción de características.

## Casos de uso

- Continuación de canciones existentes: codificar una canción real con este traductor y entregar el latente al DiT de Flash permite generar una continuación que hereda el timbre y la instrumentación del original, algo imposible sin un codificador.
- Experimentación en investigación sobre espacios latentes musicales: comparar cómo se comporta el DiT de Flash cuando parte de latentes reales frente a latentes generados por él mismo.
- Prototipado de pipelines de generación musical aumentada: usar el latente como punto de partida para variaciones, remezclas o ediciones estructurales dentro del ecosistema Flash.
- Evaluación de la fidelidad de VAEs musicales: medir la pérdida de información entre el audio original y su reconstrucción tras pasar por YuE2, el traductor y el decodificador de Flash.
- Docencia y aprendizaje sobre modelos generativos de audio: el repositorio incluye el script, el registro de entrenamiento y las métricas de validación, lo que lo hace útil para estudiar el diseño de traductores latentes.
- Proyectos personales de música asistida: artistas que quieran explorar la continuación de sus propias grabaciones con Flash en un entorno no comercial.

## Benchmarks y rendimiento

El autor publica métricas sobre 8 canciones de Flash reservadas para validación:

| Metrica | Resultado |
|---|---|
| Coeficiente de determinación (R²) sobre la variación del latente real | 0,62 |
| Diferencia media log-mel entre la decodificación del latente traducido y la del latente real | 3,1 dB |
| Dispersión de los latentes traducidos frente a los reales | 97% |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros traductores latentes.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el traductor tiene 43M de parámetros (171 MB en float32), por lo que la inferencia cabe holgadamente en cualquier GPU consumer. El consumo real vendrá dominado por el VAE de YuE2 y, si se decodifica, por el decodificador de Flash.
- GPU recomendadas: cualquier GPU con suficiente memoria para el VAE de YuE2; el entrenamiento se completó en una sola H100 en 7,5 minutos, lo que indica que la inferencia es ligera.
- GPU consumer: sí, cabe en tarjetas consumer modernas (RTX 3060 en adelante) siempre que el VAE de YuE2 y el decodificador de Flash quepan en memoria.
- Opciones de despliegue: el autor proporciona un script de Python (`flash_encode.py`) que requiere torch, transformers 4.57.6, safetensors, soundfile, soxr y numpy. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el procesamiento se hace por fragmentos de 40 segundos con solapamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / tasa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash Latent Encoder (este) | Traductor latente convolucional | 43M | 25 fps, 128 canales | Community, solo investigación | Hugging Face |
| YuE2 VAE | VAE de audio | no disponible | 25 fps, 64 canales | CC BY-NC 4.0 | Hugging Face |
| ACE Music v1 Flash (decodificador/DiT) | Modelo generativo musical | no disponible | 25 fps, 128 canales | Community | Hugging Face y GitHub |

No se conocen otros traductores latentes públicos entre espacios de VAEs musicales, por lo que la comparativa directa no está disponible.

## Limitaciones y advertencias

- Calidad limitada: el propio autor indica que no es de alta calidad y que la diferencia con el original es audible; la decodificación suena algo apagada y pierde detalle fino.
- No es el codificador oficial de Flash: es una traducción aprendida a partir de canciones generadas por Flash, no una inversión exacta del espacio latente.
- Sesgo de dominio: todas las canciones de entrenamiento fueron generadas por Flash, por lo que las grabaciones reales quedan más lejos de la distribución vista.
- Niveles de audio: el modelo aprendió con los niveles bajos de Flash; las mezclas masterizadas altas vuelven unos dB más bajas y con clipping, y el autor recomienda `--gain-db -6` para atenuar la entrada.
- Dependencia externa: requiere el VAE de YuE2, con licencia CC BY-NC 4.0, que se descarga automáticamente la primera vez.
- Orden de los datos: los latentes deben guardarse en orden de filas; una matriz transpuesta se lee desordenada en las herramientas de Flash y decodifica como ruido.
- Restricción de licencia: uso exclusivo para investigación, aprendizaje y proyectos personales; el uso comercial está prohibido.
- Riesgo de alucinación: no aplica en el sentido textual, pero la reconstrucción puede introducir artefactos y perder información respecto al audio original.
- Integración incompleta: el código oficial de Flash todavía no permite entregarle un latente directamente; el autor lo consiguió en su propia compilación del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Latent-Encoder
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Código de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash
- VAE de YuE2: https://huggingface.co/m-a-p/YuE2-Vae
- Tokenizador de audio de Flash del mismo autor: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Sitio de ACE Music: https://acemusic.ai
