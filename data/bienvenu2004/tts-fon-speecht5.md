# Bienvenu2004/tts-fon-speecht5

## Resumen
Se trata de un modelo de síntesis de voz (text-to-speech) para el idioma fon, obtenido mediante ajuste fino de SpeechT5 de Microsoft sobre el corpus "J'aime Ma Langue" (JML). Lo desarrolla el usuario Bienvenu2004 y resuelve la conversión de texto en fon —incluyendo marcas tonales— a audio inteligible, una tarea con muy pocos recursos disponibles para lenguas de bajos recursos como el fon.

El modelo opera en dos etapas: la red SpeechT5 genera el espectrograma mel a partir del texto y el vocoder público `microsoft/speecht5_hifigan` lo convierte en audio. El ajuste fino se realizó durante 90 535 pasos sobre lecturas grabadas por voluntarios con transcripciones tonales. Su relevancia actual es la incorporación de letras específicas del fon y marcas de tono al vocabulario, algo indispensable en una lengua tonal.

Con 144 454 626 parámetros y un repositorio de 0,6 GB en formato safetensors, está pensado para I+D y docencia, y se integra como motor `speecht5` en el flujo de la etapa de voz del pipeline Travel Order Resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer para texto a espectrograma mel) + vocoder HiFi-GAN |
| Parametros totales | 144 454 626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión no especificada) |
| Idiomas soportados | fon |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El modelo parte de `microsoft/speecht5_tts`, un transformer encoder-decoder de SpeechT5 entrenado para predecir espectrogramas mel a partir de texto. Sobre esa base se ejecutó un ajuste fino de 90 535 pasos con texto en fon, añadiendo al vocabuario del tokenizador las letras propias del fon y las marcas tonales. La generación de audio se delega en el vocoder HiFi-GAN público `microsoft/speecht5_hifigan`, y la condición de hablante se aporta mediante el vector de embedding `xvector_locuteur.pt` (voz JML_S082 para la evaluación).

Los datos de entrenamiento proceden del corpus `JaimeMaLangue/JML-fon-speech-v1` (CC-BY-SA 4.0), formado por frases leídas grabadas con teléfonos por hablantes voluntarios y acompañadas de transcripciones tonales. No se documenta en la información disponible el número de tokens ni si hubo etapas de RLHF o DPO, que en un modelo TTS serían inusuales.

## Capacidades
- Conversión de texto a voz para el idioma fon con transcripciones tonales.
- Generación de espectrogramas mel a partir de texto mediante SpeechT5.
- Control de identidad de voz mediante embeddings de hablante (xvector).
- Salida de audio realista a través del vocoder HiFi-GAN externo.
- Integración con el ecosistema `transformers` (pipeline `text-to-speech`) y con endpoints compatibles.
- Uso previsto en el pipeline Travel Order Resolver (etapa 12, habla).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multilingüe.

## Casos de uso
- Procesamiento de voz en el pipeline Travel Order Resolver: el modelo se invoca como motor `speecht5` desde `pipeline/speech/configs/inference.toml` para convertir respuestas textuales en audio.
- Investigación lingüística sobre lenguas tonales: permite generar enunciados con marcas de tono para estudios de percepción y prosodia en fon.
- Docencia y divulgación de tecnología TTS para lenguas africanas de bajos recursos: sirve de ejemplo reproducible de ajuste fino sobre SpeechT5 con un corpus pequeño.
- Accesibilidad para hablantes de fon: lectura automática de textos escritos en fon con preservación de tonos.
- Prototipado de asistentes conversacionales en fon: junto con un ASR como `facebook/mms-1b-all` (adaptador fon) se puede construir un bucle de voz completo.
- Evaluación comparativa de vocoders: al separar el modelo TTS del vocoder HiFi-GAN, permite medir el efecto de distintos vocoders sobre la calidad final.
- Generación de datos sintéticos: producir audio fon etiquetado para ampliar corpus de ASR o TTS de forma controlada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar en la información disponible. El autor sí reporta una evaluación específica:

| Metrica | Valor | Notas |
|---|---|---|
| CER con tonos | 0,116 | Voz JML_S082, 30 frases reservadas, juez: `facebook/mms-1b-all` con adaptador fon |
| CER de voz real (referencia) | 0,113 | Referencias con puntuación |
| CER de grabaciones reales con el mismo juez | ~0,095 | Incertidumbre de ~0,02 por el tamaño de muestra (30 frases) |

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos, lo que ronda 1 GB de VRAM considerando activaciones; en fp16 o bf16 baja a la mitad.
- GPU recomendada: cualquier GPU moderna; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo, incluso en GPU de portátil con más de 2 GB de VRAM libres.
- Opciones de despliegue: `transformers` (pipeline `text-to-speech`), `text-generation-inference` no aplica por ser TTS; sí es compatible con endpoints de Hugging Face. Ollama y llama.cpp no soportan SpeechT5.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienvenu2004/tts-fon-speecht5 | 144 454 626 | fon | cc-by-sa-4.0 | Hugging Face, transformers |
| microsoft/speecht5_tts | no disponible en la ficha | multilingüe (inglés) | MIT | Hugging Face, transformers |
| microsoft/speecht5_hifigan (vocoder) | no disponible | dependiente del TTS | MIT | Hugging Face, transformers |
| facebook/mms-1b-all (ASR, no TTS) | no disponible | multilingüe con adaptadores, incluido fon | CC-BY-NC 4.0 | Hugging Face |

Las alternativas TTS específicas para fon no estaban disponibles en la información consultada.

## Limitaciones y advertencias
- Corpus de ajuste fino pequeño (frases leídas por voluntarios con teléfonos), lo que puede limitar la naturalidad y la cobertura prosódica fuera de los datos de entrenamiento.
- Sesgo potencial hacia la voz y condiciones de grabación del corpus JML, incluida la voz JML_S082 usada en la evaluación.
- Riesgo de artefactos y errores de pronunciación en palabras no vistas, especialmente en marcas tonales.
- La evaluación se ha hecho con solo 30 frases reservadas y un único juez ASR (MMS-1B con adaptador fon), con incertidumbre estimada de ±0,02 en CER.
- Licencia cc-by-sa-4.0: la licencia del modelo base es MIT, pero la del corpus de entrenamiento es CC-BY-SA 4.0; el uso comercial debe revisarse con cuidado por la cláusula share-alike y porque el autor indica explícitamente uso de investigación y docencia.
- No se especifican cuantizaciones ni datos de latencia/throughput, imprescindibles para planificar producción.
- Un solo idioma (fon); no es multilingüe ni soporta code-switching.

## Enlaces
- Hugging Face: https://huggingface.co/Bienvenu2004/tts-fon-speecht5
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Corpus de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Juez ASR usado en la evaluación: https://huggingface.co/facebook/mms-1b-all
- Otros enlaces (paper de SpeechT5, repositorio del pipeline Travel Order Resolver, demo): no disponibles en la información proporcionada.
