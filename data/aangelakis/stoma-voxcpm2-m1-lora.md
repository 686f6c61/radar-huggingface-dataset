# aangelakis/STOMA-VoxCPM2-M1-LoRA

## Resumen

STOMA-VoxCPM2-M1-LoRA es un adaptador LoRA para el modelo de síntesis de voz VoxCPM2 de OpenBMB, entrenado por el autor aangelakis para reproducir la voz del hablante M1 (masculino) del corpus griego STOMA. El adaptador no es un modelo independiente: contiene únicamente los pesos LoRA y requiere cargar el modelo base openbmb/VoxCPM2 para funcionar. Su propósito es adaptar un sistema TTS multilingüe genérico a una voz concreta en griego moderno con un coste de entrenamiento muy bajo (una única RTX 4070 Ti de 12 GB).

El adaptador se entrenó sobre 965 clips de audio leído en griego (aproximadamente 1,57 horas) con clips de 3 a 30 segundos, aplicando LoRA únicamente sobre el modelo de lenguaje y el diffusion transformer del pipeline VoxCPM2. La relevancia práctica es doble: por un lado, demuestra que es viable especializar un TTS de alta calidad a un idioma y una voz con recursos muy limitados; por otro, publica una evaluación de inteligibilidad reproducible usando Whisper large-v3-turbo como transcriptor automático.

El checkpoint publicado corresponde al paso 1500 de un entrenamiento planificado de 2000 pasos, y el repositorio tiene un tamaño de 0,0 GB (solo pesos del adaptador). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (modelo base TTS de OpenBMB con language model y diffusion transformer) |
| Parametros totales | No disponible (solo pesos LoRA; el modelo base no se detalla en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (el) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos LoRA compatibles con la librería voxcpm (no se especifica formato de fichero) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VoxCPM2 mediante LoRA con rango 8, alpha 16 y dropout 0,0, activando las capas del language model (`enable_lm: true`) y del diffusion transformer (`enable_dit: true`), pero no las de proyección (`enable_proj: false`). El entrenamiento usó el hablante M1 del corpus STOMA, con 965 clips de voz leída en griego de entre 3 y 30 segundos (unas 1,57 horas en total). El audio se remuestreó a 16 kHz para el encoder AudioVAE, mientras que la salida del modelo es a 48 kHz.

Hiperparámetros: learning rate 1e-4, weight decay 0,01, warm-up de 100 pasos, `max_batch_tokens: 4096`, entrenado en una sola RTX 4070 Ti de 12 GB. El checkpoint publicado es el paso 1500 de un plan de 2000 pasos. El preprocesado de texto normalizó espacios y mapeó letras latinas visualmente idénticas a letras griegas (por ejemplo "H" u "O") a sus equivalentes griegos, dejando intactos los extranjerismos y acrónimos reales. La validación usó sesiones de grabación completas reservadas (aproximadamente el 5 % de los grupos de sesión), de modo que ninguna frase de validación comparte sesión con el entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno con la voz del hablante masculino M1.
- Generación de audio a 48 kHz de frecuencia de muestreo de salida.
- Adaptación de voz mediante LoRA, con posibilidad de cargar y descargar el adaptador en tiempo de ejecución (`load_lora`, `unload_lora`, `set_lora_enabled`).
- Entrada de texto en griego con normalización previa de números y caracteres latinos visualmente similares.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Audiolibros y narración en griego: el adaptador permite generar capítulos completos con una voz masculina consistente a partir de texto griego, usando el modelo base VoxCPM2 para el resto del pipeline y el LoRA para fijar la voz de M1. Es adecuado porque la evaluación de inteligibilidad muestra un WER del 8,70 %, igual al de las grabaciones reales del mismo hablante.
- Locuciones para contenidos informativos o educativos: clips de 3 a 30 segundos de voz leída son el dominio de entrenamiento, por lo que noticias, resúmenes o avisos breves encajan directamente con la distribución de datos vista.
- Prototipado de asistentes de voz en griego: el adaptador se integra en la librería voxcpm y permite cambiar de voz en tiempo de ejecución entre distintos adaptadores, útil para probar varias voces en una misma aplicación.
- Accesibilidad y lectura de textos: conversión de documentos griegos a audio para personas con discapacidad visual, aprovechando la salida a 48 kHz del decodificador de VoxCPM2.
- Generación de material de evaluación para ASR: al sintetizar frases de validación en griego con una voz conocida, se pueden construir conjuntos de prueba controlados para sistemas de reconocimiento de voz.
- Demostraciones de adaptación de voz con recursos limitados: el caso sirve como referencia reproducible de fine-tuning LoRA de TTS en una GPU de consumo, útil para investigadores que quieran replicar el flujo con otros idiomas o hablantes.
- Doblaje y postproducción de audio en griego: generación de voces en off para vídeos o presentaciones, siempre etiquetando el audio como generado por IA.

## Benchmarks y rendimiento

Evaluación de inteligibilidad sobre 40 frases de validación del mismo hablante, sintetizadas y transcritas con `openai/whisper-large-v3-turbo` sin fine-tuning, con CER y WER calculados tras pasar a minúsculas y eliminar acentos y puntuación.

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del transcriptor) | 2,17 % | 8,70 % |
| Modelo base VoxCPM2 | 3,38 % | 12,32 % |
| Este adaptador (paso 1500) | 2,41 % | 8,70 % |

La muestra es pequeña (40 frases), por lo que diferencias de unas décimas de punto están dentro del ruido. El autor advierte que igualar el suelo de las grabaciones reales no implica que la salida supere a una voz humana, y que no se realizó ninguna prueba formal de escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el entrenamiento se realizó en una RTX 4070 Ti de 12 GB con `max_batch_tokens: 4096`.
- GPU recomendadas: no disponibles; el único dato es la RTX 4070 Ti usada para entrenar.
- Cabe en GPU de consumo: sí, al menos para entrenamiento según el dato anterior; para inferencia no se especifica.
- Opciones de despliegue: librería `voxcpm` (Python), con `VoxCPM.from_pretrained` y carga del adaptador mediante `lora_weights_path` o `load_lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: en Windows pueden aparecer errores de `torch.compile` o Triton; el autor recomienda pasar `optimize=False`.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores LoRA de TTS en la información disponible. La única comparación cuantitativa es con el modelo base VoxCPM2 y con las grabaciones reales del hablante, recogida en la sección de benchmarks.

| Modelo | Tipo | Idioma | CER | WER | Licencia |
|---|---|---|---|---|---|
| VoxCPM2 base | TTS completo | Multilingüe (no detallado) | 3,38 % | 12,32 % | Apache-2.0 |
| STOMA-VoxCPM2-M1-LoRA | Adaptador LoRA | Griego | 2,41 % | 8,70 % | Apache-2.0 |
| Grabaciones reales (referencia) | Audio humano | Griego | 2,17 % | 8,70 % | CC-BY-4.0 (corpus STOMA) |

## Limitaciones y advertencias

- Entrenado solo con voz leída de un único hablante y una única configuración de grabación; no se ha probado con otros estilos, emociones ni condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable; el autor recomienda escribir los números como palabras.
- Los clips de entrenamiento duraron entre 3 y 30 segundos, por lo que entradas muy cortas (una sola palabra) no se vieron en entrenamiento y pueden ser inestables.
- La calidad y el ancho de banda del audio dependen en gran medida del decodificador preentrenado de VoxCPM2; el adaptador solo modifica el language model y el diffusion transformer.
- Riesgo de uso indebido: reproduce la voz de una persona real grabada para el corpus STOMA. El autor pide etiquetar el audio como generado por IA y prohíbe su uso para suplantación, fraude o desinformación.
- La licencia Apache-2.0 cubre los pesos del adaptador, pero el corpus STOMA está bajo CC-BY-4.0 y requiere atribución.
- El checkpoint publicado es el paso 1500 de un plan de 2000 pasos, por lo que no es la versión final prevista.
- No se realizó ninguna prueba formal de escucha; la evaluación es solo de inteligibilidad automática con Whisper.
- No se documentan sesgos específicos más allá de los propios de un modelo entrenado con un único hablante y un único corpus.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aangelakis/STOMA-VoxCPM2-M1-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo del corpus STOMA (referencia bibliográfica citada en la model card): Raptakis et al., "STOMA: a multi-speaker Greek speech corpus", Language Resources and Evaluation, 2026, vol. 61, n.º 1, p. 11, DOI 10.1007/s10579-026-09973 (el DOI aparece truncado en la información proporcionada)
- Muestras de audio del adaptador: carpeta `samples/` dentro del repositorio (001.wav a 005.wav)
