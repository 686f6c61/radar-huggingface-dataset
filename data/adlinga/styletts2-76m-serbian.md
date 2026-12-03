# adlinga/styletts2-76m-serbian

## Resumen

StyleTTS2-76M-serbian es un modelo de sintesis de voz (text-to-speech) entrenado de forma independiente por el desarrollador adlinga para el idioma serbio. Se basa en la arquitectura StyleTTS2 y cuenta con 75.880.146 parametros, lo que lo situa en la gama compacta de modelos TTS. Su diseno esta inspirado en Kokoro-82M de hexgrad, adoptando un pipeline de inferencia ligero con presets de voz precalculados e intercambiables.

El modelo resuelve la generacion de audio monofonico a 24 kHz a partir de texto en serbio, aceptando tanto el alfabeto latino como el cirilico. Incluye nueve presets de voz: una voz grabada real (Dragana) y ocho voces sinteticas generadas mediante descripcion textual y transferencia de voz. Esta orientado a desarrolladores que necesitan un TTS local, ligero y con licencia permisiva para integrar en aplicaciones de habla en serbio.

Su relevancia radica en cubrir un idioma con poca representacion en el ecosistema TTS open source, con un tamano de repositorio de solo 0,3 GB y licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados, incluida CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal con modelado de estilo) |
| Parametros totales | 75.880.146 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | serbio (sr) |
| Licencia | Apache 2.0 (pesos y presets); codigo derivado de StyleTTS2 bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema TTS neuronal que combina un encoder de texto, un modelo de estilo y un decoder acustico con un vocoder integrado para generar audio a 24 kHz. La inferencia es compacta y utiliza presets de voz precalculados e intercambiables, un enfoque adoptado directamente de Kokoro-82M, lo que reduce el coste computacional en tiempo de ejecucion al evitar el calculo del estilo desde cero en cada sintesis.

El entrenamiento se realizo desde cero sobre la voz Dragana y ocho voces sinteticas. Las grabaciones y transcripciones de Dragana provienen del Serbian Common Voice Style TTS Dataset de daremc86 (CC BY 4.0); el autor filtro las grabaciones y normalizo y fonemizo las transcripciones. Las ocho voces sinteticas se generaron a partir de descripciones textuales con Qwen3-TTS VoiceDesign (Apache 2.0) y posteriormente se transfirieron sobre las grabaciones serbias de Dragana mediante Seed-VC. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz a partir de texto en serbio, con salida de audio monofonico a 24 kHz.
- Soporte de entrada en alfabeto latino y cirilico serbio.
- Nueve presets de voz intercambiables: dragana (voz grabada), fisherman, businessman, student, vendor, librarian, girl, instructor y presenter.
- Entrada alternativa mediante codigos de fonema a nivel de caracter (opcion `--phonemes`), util para experimentos de pronunciacion.
- Ejecucion en CPU o GPU CUDA.
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de articulos y noticias en serbio: el modelo convierte texto latino o cirilico en audio a 24 kHz, adecuado para servicios de lectura por voz en webs y aplicaciones moviles.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla para contenido en serbio, con la ventaja de ejecutarse en CPU y no requerir GPU dedicada.
- Asistentes de voz y chatbots telefonicos: los presets de voz permiten asignar timbres distintos (por ejemplo, businessman o instructor) segun el contexto de la conversacion.
- Audiolibros y contenido educativo: la voz grabada dragana ofrece una calidad natural para narracion larga, y el modelo compacto permite procesar lotes de texto en servidores modestos.
- Prototipado de interfaces de voz en serbio: el repositorio de 0,3 GB y la licencia Apache 2.0 facilitan la experimentacion rapida en entornos de desarrollo.
- Generacion de avisos y anuncios automatizados: sintesis de mensajes dinamicos (transporte, comercio, administracion) con salida WAV lista para su difusion.
- Investigacion en TTS de bajos recursos: el modelo sirve como base para experimentos de fonemizacion y transferencia de voz en idiomas eslavos del sur.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa, dado el tamano de 75,9 M de parametros y un repositorio de 0,3 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, entre otras), asi como en CPU.
- Opciones de despliegue: script propio `serbian_tts.py` con Python 3.11 y PyTorch; ejecucion forzada en CPU con `--device cpu`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adlinga/styletts2-76m-serbian | 75,9 M | serbio | no disponible | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M | 82 M | ingles (principalmente) | no disponible | Apache 2.0 | Hugging Face |
| StyleTTS2 (original, yl4579) | no disponible | ingles (principalmente) | no disponible | MIT | GitHub |

La comparacion con Kokoro-82M y StyleTTS2 se basa en la relacion declarada por el autor en la model card; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza serbio; no soporta otros idiomas.
- Ocho de las nueve voces son sinteticas, generadas mediante Qwen3-TTS VoiceDesign y transferidas con Seed-VC, por lo que su naturalidad puede diferir de la voz grabada dragana.
- La voz dragana deriva del Serbian Common Voice Style TTS Dataset (CC BY 4.0); el uso comercial debe respetar la atribucion indicada en el fichero NOTICE.
- El codigo derivado de StyleTTS2 esta bajo licencia MIT, distinta de la Apache 2.0 de los pesos; conviene revisar ambas al redistribuir.
- No se documentan sesgos especificos, tasas de alucinacion ni limites de longitud de texto; al ser un modelo TTS, el riesgo principal es la pronunciacion incorrecta de terminos fuera del dominio de entrenamiento.
- El modelo tiene muy poca adopcion (37 descargas y 1 like en el momento de la consulta), por lo que no cuenta con validacion externa extensa.
- No se especifican requisitos de cuantizacion ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/adlinga/styletts2-76m-serbian
- Kokoro-82M (inspiracion): https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Kokoro: https://github.com/hexgrad/kokoro
- StyleTTS2 (arquitectura original): https://github.com/yl4579/StyleTTS2
- Dataset Serbian Common Voice Style TTS: https://huggingface.co/datasets/daremc86/serbian_common_voice
- Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Seed-VC: https://github.com/Plachtaa/seed-vc
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
