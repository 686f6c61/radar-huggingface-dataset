# davim0/Sopro-PTBR

## Resumen

Sopro PTBR es un modelo compacto de síntesis de voz (text-to-speech) especializado en portugués brasileño, desarrollado por Vogal Lab y publicado por el usuario davim0. Se trata de una adaptación del modelo Kokoro-82M de hexgrad, en la que la base acústica permanece congelada y se añade un controlador residual de tan solo 3.682 parámetros que ajusta la duración y la frecuencia fundamental antes de la generación de la onda. El objetivo es permitir interpretaciones expresivas (alegría, tristeza, calma, sorpresa) sin modificar el texto de entrada.

El modelo se distribuye en formato ONNX (un grafo de 327 MB) y está pensado para ejecutarse en CPU, con un rendimiento medido de 0,175 segundos de cómputo por segundo de audio en un Apple M4 Pro de 24 GB. Incluye dos voces sintéticas, Luma y Bento, y genera audio WAV mono a 24 kHz. La calibración de interpretación es externa al grafo y se apoya en estadísticas de altura tonal del corpus emoUERJ para las emociones de alegría y tristeza.

Su relevancia radica en que demuestra que es posible añadir control prosódico expresivo a un modelo TTS ya entrenado con un coste computacional y de parámetros mínimo, manteniendo una tasa de error de palabras baja (1,69% medido con Whisper Small) y una licencia permisiva Apache 2.0 que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación de Kokoro-82M (base acústica congelada) con controlador residual de 3.682 parámetros |
| Parametros totales | 82M (base Kokoro) + 3.682 (controlador residual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el grafo ocupa 327 MB) |
| Idiomas soportados | Portugués brasileño (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sopro.onnx) y safetensors (contour.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, cuya base acústica se mantiene congelada durante todo el proceso. Sobre ella se entrena un controlador residual de 3.682 parámetros que actúa antes de la generación de la onda, ajustando la duración y la frecuencia fundamental (pitch). Este controlador se entrenó con pares de habla leída del dataset FLEURS (google/fleurs) y síntesis de la misma frase generada por el modelo base. Del total de 2.672 grabaciones, 2.155 se destinaron al conjunto de entrenamiento.

El controlador aislado se distribuye en el archivo `contour.safetensors`; la versión incorporada al grafo ONNX aplica una fuerza de 0,70 para ambas voces. La calibración de interpretación, almacenada en `sopro/performance.json`, es externa al grafo e incorpora estadísticas de altura tonal del corpus emoUERJ para las emociones de alegría y tristeza. El programa asociado prepara los fonemas y los descriptores de texto; para consumir el ONNX directamente se proporciona `engine.py`. Las entradas del grafo son tokens (int64 [1,T]), speaker (int64 [1], 0 para Luma y 1 para Bento), features (float32 [8,15]), speed (float32 [1]) y performance (float32 [8,1], ajuste de altura en semitonos).

## Capacidades

- Síntesis de voz en portugués brasileño con salida WAV mono a 24 kHz.
- Dos voces sintéticas: Luma y Bento.
- Control de interpretación emocional con seis interpretaciones seleccionables manualmente (incluyendo alegría y tristeza) y un modo automático que estima la intención a partir del texto mediante un MiniLM multilingüe descargable aparte.
- Ajuste de velocidad de habla mediante el parámetro `speed`.
- Ajuste de altura tonal en semitonos mediante el parámetro `performance`.
- Modo "Expressivo" opcional en Apple Silicon que habilita Qwen3-TTS (Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) y "Conversa" con VoxCPM2 (openbmb/VoxCPM2), con descargas y pesos propios.
- Interfaz de estudio local accesible en http://127.0.0.1:7860 para editar texto, cambiar velocidad y descargar audio.
- Ejecución en CPU sin necesidad de GPU.
- No se menciona soporte de tool calling, function calling, agentes ni multi-step reasoning (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración expresiva: el modelo permite asignar interpretaciones de alegría, tristeza o calma a distintos pasajes sin cambiar el texto, gracias al controlador residual que ajusta duración y pitch, lo que resulta adecuado para ficción y contenido narrativo en portugués brasileño.
- Asistentes de voz y atención al cliente: la síntesis en CPU con latencia de 0,175 s por segundo de audio en Apple M4 Pro permite integrar respuestas habladas en sistemas conversacionales sin depender de GPU, manteniendo una tasa de error de palabras del 1,69%.
- Generación de contenido para redes y publicidad: el modo automático que estima la intención del texto mediante MiniLM facilita producir locuciones con tono adecuado de forma desatendida en pipelines de generación de vídeo o pódcast.
- Accesibilidad y lectura de pantalla: la licencia Apache 2.0 y la ejecución en CPU permiten incorporar el modelo en aplicaciones de lectura asistida para usuarios con discapacidad visual, con dos voces diferenciadas (Luma y Bento).
- Prototipado rápido de interfaces de voz: el estudio local en http://127.0.0.1:7860 y los comandos `uv run` permiten a desarrolladores iterar sobre texto, velocidad y emoción sin infraestructura adicional.
- Dooblaje y localización de contenido al portugués brasileño: la capacidad de controlar prosodia y velocidad facilita ajustar la duración de las locuciones a segmentos de vídeo existentes, con salida WAV a 24 kHz apta para postproducción.
- Investigación en prosodia y emoción: la separación entre el controlador (`contour.safetensors`) y el grafo, junto con la calibración externa en `performance.json`, permite experimentar con nuevas interpretaciones sin reentrenar la base acústica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad de síntesis (Apple M4 Pro 24 GB, compacta en caliente) | 0,175 s por segundo de audio |
| Pico de memoria del proceso | 671 MiB |
| Tasa de error de palabras (Whisper Small, 40 lecturas de 20 textos) | 1,69% (base: 1,91%) |
| Reducción del error de contorno de altura (174 pares de grupos de lectura) | 6,7% frente a la base |
| Reducción del error del logaritmo de duración (174 pares) | 33,2% frente a la base |
| Diferencia mediana alegría-tristeza en Bento (6 frases reservadas) | 3,65 semitonos (calibración anterior: 0,68) |
| Tasa de error de palabras en la comparación de calibración (36 lecturas por versión) | 2,50% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el grafo ONNX ocupa 327 MB y el pico de memoria del proceso medido es de 671 MiB.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: no se proporcionan datos de ejecución en GPU; el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime mediante `engine.py`, CLI `python -m sopro say` y estudio local con Gradio en el puerto 7860; requiere Python 3.12 y uv.
- Latencia y throughput: 0,175 s de cómputo por segundo de audio en Apple M4 Pro de 24 GB (síntesis compacta en caliente).
- En Apple Silicon, el extra `expressivo` habilita Qwen3-TTS y VoxCPM2, con descargas y pesos propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sopro PTBR | 82M + 3.682 | No disponible | pt-BR | Apache 2.0 | ONNX, safetensors | Control prosódico expresivo, ejecución en CPU |
| Kokoro-82M (hexgrad) | 82M | No disponible | Multilingüe | Apache 2.0 | No disponible en la información | Modelo base; sin controlador residual ni calibración emocional |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.7B | No disponible | No disponible | No disponible | No disponible | Motor opcional "Expressivo" en Apple Silicon; pesos congelados y descarga propia |
| VoxCPM2 (openbmb) | No disponible | No disponible | No disponible | No disponible | No disponible | Motor opcional "Conversa" en Apple Silicon; pesos congelados y descarga propia |

## Limitaciones y advertencias

- Las voces pueden errar una palabra, acentuar la sílaba equivocada o sonar como lectura; la tasa de error de palabras medida es del 1,69% y del 2,50% en la comparación de calibración.
- En un test ciego exploratorio realizado por IA, el evaluador identificó las grabaciones humanas en los 12 pares; no hubo oyentes humanos en esa ronda.
- Se recomienda identificar la fala sintética cuando exista riesgo de confusión.
- La diferencia de error de palabras frente a la base (1,69% frente a 1,91%) se concentra en una sola frase y el intervalo de confianza incluye cero, por lo que la mejora no es concluyente.
- El modelo solo soporta portugués brasileño; no se documentan otros idiomas.
- La calibración emocional se apoya en estadísticas de emoUERJ para alegría y tristeza y en seis interpretaciones manuales; no se documentan sesgos específicos.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia y transformaciones de los datos se detallan en el archivo NOTICE, que conviene revisar.
- El modo automático de estimación de intención requiere descargar aparte el MiniLM multilingüe.
- Los modos "Expressivo" y "Conversa" dependen de modelos de terceros con sus propias licencias y pesos congelados, y los timbres varían entre motores.

## Enlaces

- Hugging Face: https://huggingface.co/davim0/Sopro-PTBR
- Repositorio GitHub: https://github.com/davi-1337/sopro
- Informe técnico: ./sopro.pdf (en el repositorio)
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Corpus emoUERJ: https://doi.org/10.5281/zenodo.5427549
- Protocolo de benchmarks: https://github.com/davi-1337/sopro/blob/main/bench/README.md
- Resultados por archivo: ./results/final.json
- Resultados por pares: ./results/paired.json
- Intervalos de incertidumbre: ./results/paired-interval.json
- uv: https://docs.astral.sh/uv/
