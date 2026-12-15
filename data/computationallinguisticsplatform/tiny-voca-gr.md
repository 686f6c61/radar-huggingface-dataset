# ComputationalLinguisticsPlatform/tiny-voca-gr

## Resumen

tiny-voca-gr es un modelo de síntesis de voz (text-to-speech) para griego moderno desarrollado por ComputationalLinguisticsPlatform. Adapta la arquitectura tiny-voca, un modelo de TTS de 4,5 millones de parámetros con dos voces fijas (masculina y femenina), y se ha entrenado desde inicialización aleatoria, sin partir de los pesos del modelo original en inglés. El checkpoint publicado corresponde al paso 104.000 de entrenamiento.

El modelo resuelve la conversión de texto griego a audio inteligible con una huella mínima (0,0045 mil millones de parámetros, es decir, 4,53 millones), lo que permite ejecutarlo en CPU y en dispositivos con recursos muy limitados. Utiliza el fonemizador griego de eSpeak NG como frontend y un backend neuronal para generar la forma de onda.

Es relevante porque el griego cuenta con pocos modelos TTS abiertos y de código abierto, y este se publica bajo licencia CC-BY-4.0 con pesos descargables, además de figurar en el Open TTS Leaderboard (versión 1.7.3) como tercer modelo de 10 en griego para voces fijas, con un WER de 14,26 y un RTFx de 49,3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (adaptación para griego; red neuronal de síntesis de voz con entrenamiento adversario de forma de onda) |
| Parametros totales | 4,53 millones (0,0045 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud de entrada está limitada por el número de tokens fonéticos; se excluyeron utterances con longitud excesiva) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (código `el`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`inference.pt`) |
| Voces | dos voces fijas: `M` (masculina) y `F` (femenina) |
| Frecuencia de muestreo | no disponible (accesible mediante `model.config.sample_rate`) |
| Frontend fonético | eSpeak NG 1.51 (fonemizador griego) |
| Librería | PyTorch |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo adapta la arquitectura tiny-voca, un sistema TTS neuronal de muy bajo parámetro count con dos voces fijas. A diferencia del modelo original en inglés, este checkpoint griego se entrenó desde inicialización aleatoria, sin transferencia de pesos. El frontend convierte el texto griego en fonemas mediante eSpeak NG 1.51 y el backend neuronal genera la forma de onda. El entrenamiento incluyó entrenamiento adversario sobre la forma de onda a partir del paso 8.000, hasta alcanzar los 104.000 pasos.

Los datos provienen del corpus STOMA (revisión `fcb947d49abd2736701d8ce3786136812bac85fa`), restringido a los hablantes principales `M` y `F`. Se excluyeron las utterances con fonemas no soportados o longitud de tokens excesiva. Los conjuntos anotados finales contienen 7.343 grabaciones de entrenamiento, 392 de validación y 407 de test. En la validación final con prosodia predicha por el modelo se obtuvieron: pérdida mel de 0,575, pérdida STFT de 1,315 y error de tono de 1,26 semitonos. El autor advierte de que son diagnósticos específicos de la receta, no puntuaciones de escucha humana, y no se ha publicado evaluación formal de escucha.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con dos voces fijas (`M` y `F`).
- Generación de audio en formato WAV mediante la API de inferencia incluida en el repositorio.
- Normalización de texto griego mediante `normalize_text` del adaptador.
- Ejecución en CPU (el ejemplo oficial carga el modelo con `device="cpu"`).
- No soporta clonación de voz: las voces son fijas.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes.
- No soporta otros idiomas distintos del griego.
- La pronunciación depende de las reglas griegas de eSpeak NG; texto mixto latino-griego, abreviaturas, números y grafías inusuales pueden pronunciarse incorrectamente.

## Casos de uso

- Lectura de contenidos en griego para accesibilidad: el modelo convierte artículos, avisos o correos en audio para personas con discapacidad visual o dislexia, aprovechando su ejecución en CPU y su huella mínima.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ocupar 4,53 millones de parámetros, puede integrarse en Raspberry Pi o dispositivos IoT para respuestas habladas en griego sin depender de la nube.
- Audiolibros y narración de textos largos: el pipeline permite dividir el texto en frases y sintetizar cada una con voz `F` o `M`, generando WAV por lotes.
- Sistemas de megafonía y avisos automatizados en transporte o comercio: frases predefinidas en griego sintetizadas localmente con baja latencia y sin conexión.
- Prototipado de interfaces conversacionales en griego: combinado con un LLM y un ASR, el modelo aporta la salida de voz en un pipeline de agente hablado, siempre que el texto se normalice previamente.
- Generación de material didáctico de pronunciación: creación de ejemplos de audio en griego moderno para aprendizaje de idiomas, con las dos voces disponibles para contrastar género.
- Evaluación comparativa de TTS en griego: al estar en el Open TTS Leaderboard, sirve como línea base ligera para comparar con modelos más grandes en tareas de inteligibilidad (WER) y velocidad (RTFx).

## Benchmarks y rendimiento

Resultados en el Open TTS Leaderboard (versión 1.7.3, fecha 2026-11-24), categoría de voces fijas en griego. WER y RTFx son el compuesto de los benchmarks MiniMax y ZTTS2-Eval-Mini (clean):

| Rank | Modelo | WER ↓ | RTFx ↑ | Tamaño (B) |
|---:|---|---:|---:|---:|
| 1 | Supertone/supertonic-3 | 11,04 | 78,5 | 0,1 |
| 2 | k2-fsa/OmniVoice | 13,51 | 32,3 | 0,81 |
| 3 | ComputationalLinguisticsPlatform/tiny-voca-gr | 14,26 | 49,3 | 0,0045 |
| 4 | openbmb/VoxCPM2 | 15,29 | 1,9 | 2,38 |

Nota del leaderboard: generado en CPU (CPU del host H200); el RTFx no es directamente comparable con modelos generados en GPU.

Métricas de validación del entrenamiento (prosodia predicha por el modelo): pérdida mel 0,575, pérdida STFT 1,315, error de tono 1,26 semitonos. No son puntuaciones de escucha humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,53 millones de parámetros el modelo es muy pequeño y el ejemplo oficial funciona en CPU sin GPU.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) sería sobrada, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU; el ejemplo de la model card usa `device="cpu"`.
- Opciones de despliegue: inferencia local con PyTorch mediante el paquete del repositorio (`pip install "git+https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr"`), `huggingface_hub` para descargar `inference.pt`, y eSpeak NG 1.51 instalado en el sistema. La API de inferencia alojada de Hugging Face no sirve automáticamente este código personalizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: RTFx de 49,3 en el leaderboard (generado en CPU del host H200); no hay cifras de latencia por frase publicadas.
- Requisito de compatibilidad: el adaptador griego comprueba la salida completa de versión de eSpeak NG almacenada en el checkpoint, incluida la ruta de datos; una instalación distinta puede fallar la comprobación aunque informe de eSpeak NG 1.51. La versión usada en entrenamiento fue: `eSpeak NG text-to-speech: 1.51  Data at: /usr/lib/x86_64-linux-gnu/espeak-ng-data`.
- Entorno: Python 3.11 o 3.12.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (el, voces fijas) | RTFx | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca-gr | 4,53 M (0,0045 B) | no disponible | 14,26 | 49,3 | CC-BY-4.0 | Hugging Face, pesos PyTorch |
| Supertone/supertonic-3 | 0,1 B | no disponible | 11,04 | 78,5 | no disponible | Hugging Face |
| k2-fsa/OmniVoice | 0,81 B | no disponible | 13,51 | 32,3 | no disponible | Hugging Face |
| openbmb/VoxCPM2 | 2,38 B | no disponible | 15,29 | 1,9 | no disponible | Hugging Face |

tiny-voca-gr es el modelo más pequeño de la comparativa (unas 22 veces menor que supertonic-3 y unas 525 veces menor que VoxCPM2), con un WER intermedio y un RTFx superior al de OmniVoice y VoxCPM2 en la medición del leaderboard. Los datos de licencia y contexto de los modelos comparables no estaban disponibles en la información proporcionada.

## Limitaciones y advertencias

- Voces fijas: no permite clonación ni selección de hablante más allá de `M` y `F`.
- Pronunciación dependiente de eSpeak NG: texto mixto latino-griego, abreviaturas, números y grafías inusuales pueden pronunciarse mal.
- Sin evaluación formal de escucha humana publicada; las métricas de validación son diagnósticos de la receta de entrenamiento.
- Riesgo de artefactos o inteligibilidad degradada en frases largas o con fonemas no cubiertos por el corpus STOMA.
- Compatibilidad frágil con eSpeak NG: el adaptador verifica la versión completa y la ruta de datos del checkpoint; instalaciones distintas pueden fallar.
- La API de inferencia alojada de Hugging Face no sirve este modelo automáticamente; requiere ejecución local con el código del repositorio.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria; hay que citar los tres trabajos indicados por el autor (tiny-voca-gr, STOMA y tiny-voca).
- Entrenado solo con los hablantes principales `M` y `F` del corpus STOMA; la variabilidad de acentos y estilos queda limitada a esos datos.
- Sin datos publicados sobre sesgos, cuantizaciones soportadas ni latencia por frase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr
- Repositorio tiny-voca original: https://github.com/n4ze3m/tiny-voca
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Resultados griego (versión 1.7.3): https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?version=1.7.3&languages=el
- Muestras de audio: https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr/resolve/main/sample-f.wav, https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr/resolve/main/sample-f-2.wav, https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr/resolve/main/sample-m.wav, https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr/resolve/main/sample-m-2.wav
