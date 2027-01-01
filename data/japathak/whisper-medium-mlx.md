# japathak/whisper-medium-mlx

## Resumen

`japathak/whisper-medium-mlx` es una conversión a formato MLX del modelo Whisper `medium` original de OpenAI, orientada a la ejecución de reconocimiento automático del habla (ASR) en hardware Apple Silicon mediante la librería mlx-whisper. No se ha reentrenado, ajustado ni cuantizado: se trata de una conversión directa de los pesos oficiales de OpenAI a `safetensors` en precisión de 16 bits.

El modelo mantiene la arquitectura encoder-decoder transformer de Whisper y el tamaño `medium` de la familia original, con la misma funcionalidad de transcripción multilingüe y traducción de voz a texto que el checkpoint del que deriva. Su interés práctico radica en que permite ejecutar Whisper de forma local en equipos con chip M1/M2/M3 usando MLX como backend, sin depender de CUDA ni de PyTorch.

Al ser una conversión 1:1, el rendimiento en calidad de transcripción es equivalente al de `openai/whisper-medium`. La licencia MIT y el formato estándar `safetensors` facilitan su integración en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 769 M (según la familia Whisper `medium` de OpenAI; no confirmado explícitamente en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica estándar de Whisper; no detallada en la model card) |
| Tipos de cuantizacion | No aplica: pesos en 16 bits (FP16/BF16) sin cuantización |
| Idiomas soportados | No disponible en la model card (Whisper `medium` original es multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (`weights.safetensors`, 16-bit float); tamaño del repo 1.5 GB |

## Arquitectura y entrenamiento

El modelo es el checkpoint `medium` de Whisper de OpenAI convertido al formato de mlx-whisper. Whisper es un transformer encoder-decoder que toma espectrogramas mel de audio de 30 segundos y genera tokens de texto; soporta transcripción y traducción de voz. El modelo base `openai/whisper-medium` fue entrenado por OpenAI sobre datos de audio supervisados, aunque la model card de esta conversión no detalla la composición del dataset, el número de tokens ni si hubo etapas de RLHF o DPO.

La conversión se realizó con el script `whisper/convert.py` de `ml-explore/mlx-examples` (commit `796f5b53cab69a3d48a44233ce21aae889e94a08`), sin cambios, a partir del archivo `medium.pt` que descarga el paquete `openai-whisper` (SHA-256 `345ae4da62f9b3d59415adc60127b97c714f32e89e936602e85993674d08dcb1`). El resultado se guarda como `weights.safetensors` (SHA-256 `99124dd47fbc696d18fa706f107812b2b07faee830c00977d31b977c9b6e452f`) para compatibilidad con versiones antiguas de mlx-whisper. No se entrenó, ajustó ni cuantizó nada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con el ecosistema mlx-whisper: transcripción directa con una llamada a `mlx_whisper.transcribe`.
- Integración en Apple Silicon mediante MLX (sin CUDA).
- Capacidad multilingüe y de traducción de voz a texto heredada del modelo base `openai/whisper-medium`, aunque los idiomas concretos no se listan en la model card.
- Ejecución local en disco con pesos en formato `safetensors` de 16 bits.

## Casos de uso

- Transcripción de reuniones y notas de voz en equipos Mac con chip Apple Silicon: el modelo se ejecuta localmente con mlx-whisper, sin enviar audio a servicios externos.
- Subtitulado automático de vídeo y podcast: procesar audio en segmentos de 30 segundos y generar transcripciones o subtítulos SRT mediante scripts de mlx-whisper.
- Herramientas de accesibilidad para desarrolladores en macOS: generación de texto a partir de dictado local en aplicaciones de escritorio.
- Prototipado de pipelines ASR sin GPU NVIDIA: permite probar Whisper `medium` en un portátil Apple sin infraestructura CUDA ni PyTorch.
- Procesamiento de archivos de audio en batch en un servidor con Apple Silicon: transcripción secuencial o paralela de grabaciones mediante la API de mlx-whisper.
- Evaluación comparativa de calidad ASR: al ser una conversión 1:1 del modelo `medium` de OpenAI, sirve como referencia para medir rendimiento en hardware Apple frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: al operar sobre Apple Silicon, los pesos se cargan en memoria unificada. El repo ocupa 1.5 GB en disco; se espera un uso de memoria del orden de 1,5–2 GB en carga (estimación a partir del tamaño de los pesos en 16 bits, no documentada por el autor).
- GPU recomendadas: chips de Apple con soporte MLX (M1, M2, M3 y posteriores). No utiliza CUDA, por lo que no aplican A100, H100 ni RTX.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada, incluidos modelos con 8 GB.
- Otras opciones: no aplica vLLM, TGI ni llama.cpp para este formato MLX. La única ruta de despliegue documentada es la librería `mlx-whisper` (ejemplo en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Formato / runtime |
|---|---|---|---|---|
| `japathak/whisper-medium-mlx` | 769 M (familia medium) | 30 s por segmento | MIT | safetensors / mlx-whisper (Apple Silicon) |
| `openai/whisper-medium` | 769 M | 30 s por segmento | MIT | `.pt` / openai-whisper (PyTorch) |
| Whisper Large (familia OpenAI) | > 1 B (no detallado) | 30 s por segmento | MIT | PyTorch / obligaciones según versión |
| Faster-Whisper (conversión CTranslate2) | mismo que la familia base | 30 s por segmento | MIT | CTranslate2 (CPU/CUDA) |

La diferencia principal entre esta conversión y `openai/whisper-medium` es el runtime, no la calidad ni el tamaño: esta variante está pensada para MLX en Apple Silicon, mientras que el original se ejecuta con PyTorch.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos y errores de transcripción del checkpoint `openai/whisper-medium` original; la model card no documenta sesgos específicos.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio o audio degradado; aplica el riesgo estándar del modelo base.
- Idioma: la model card no lista los idiomas soportados; el nombre `medium` indica la variante multilingüe original, pero conviene verificar en la documentación de OpenAI.
- Longitud de contexto: ventana de 30 segundos por segmento; los audios largos requieren segmentación.
- Licencia: MIT, permisiva para uso comercial; se menciona que tanto los pesos de OpenAI como el conversor de Apple son MIT.
- Producción: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta y fue creado indicando fecha 2027-01-01; es una conversión sin mantenimiento documentado, por lo que conviene fijar un hash o una versión concreta de `mlx-whisper`.
- Compatibilidad: solo para Apple Silicon con MLX; no apta para despliegue CUDA ni en entornos Linux/Windows sin el runtime correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japathak/whisper-medium-mlx
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de mlx-whisper (mlx-examples): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Código y pesos de Whisper de OpenAI: https://github.com/openai/whisper
- Archivo de pesos original: https://openaipublic.azureedge.net/main/whisper/models/345ae4da62f9b3d59415adc60127b97c714f32e89e936602e85993674d08dcb1/medium.pt
