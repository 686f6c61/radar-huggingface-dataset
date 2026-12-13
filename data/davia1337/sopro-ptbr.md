# davia1337/Sopro-PTBR

## Resumen

Sopro-PTBR es un modelo compacto de síntesis de voz (text-to-speech) para portugués brasileño desarrollado por Vogal Lab (publicado por el usuario davia1337). Se construye como un ajuste del modelo base Kokoro-82M de hexgrad, cuya base acústica permanece congelada, y añade un pequeño controlador residual que modula la duración y la frecuencia fundamental antes de la generación de la onda. El objetivo es capturar diferencias de interpretación emocional (alegría, tristeza, calma, sorpresa) sin cambiar una sola palabra del texto.

El modelo se distribuye en formato ONNX (grafo de 327 MB) y funciona en CPU, con salida WAV mono a 24 kHz. Incluye dos voces sintéticas, Luma y Bento, y una calibración de interpretación externa al grafo que incorpora estadísticas de altura tonal del corpus emoUERJ. Es relevante ahora por su tamaño reducido, su licencia Apache 2.0 y su capacidad de correr en portátiles Apple Silicon con latencias bajas.

La propuesta técnica es inusual: en lugar de reentrenar un TTS completo, se preserva el motor acústico de Kokoro-82M y se aprende un controlador de apenas 3.682 parámetros sobre pares de habla leída y síntesis de la misma frase. Esto permite un despliegue ligero con un coste de entrenamiento mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Kokoro-82M con controlador residual de prosodia (3.682 parámetros) |
| Parametros totales | No disponible (base Kokoro-82M + controlador de 3.682 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX, grafo de 327 MB) |
| Idiomas soportados | Portugués brasileño (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sopro.onnx) y safetensors (contour.safetensors) |

## Arquitectura y entrenamiento

Sopro-PTBR adapta Kokoro-82M manteniendo congelada la base acústica. Sobre ella se entrena un controlador residual de 3.682 parámetros que ajusta la duración y la frecuencia fundamental antes de la generación de la onda. El entrenamiento se realizó sobre pares formados por habla leída del dataset FLEURS (google/fleurs) y la síntesis de la misma frase, usando 2.155 de las 2.672 grabaciones disponibles como conjunto de entrenamiento. El controlador aislado se guarda en `contour.safetensors`; la versión incorporada al grafo usa una fuerza de 0,70 para ambas voces.

La calibración de interpretación reside en `sopro/performance.json`, fuera del grafo, e incluye estadísticas de altura tonal del corpus emoUERJ para alegría y tristeza. El modelo expone cinco entradas ONNX: tokens (IDs fonéticos con relleno en los extremos), speaker (0 para Luma, 1 para Bento), features (ventanas de texto), speed y performance (ajuste de altura en semitones). El programa prepara fonemas y descriptores de texto antes de invocar el grafo; para consumir el ONNX directamente se documenta `engine.py`.

## Capacidades

- Síntesis de voz en portugués brasileño con salida WAV mono a 24 kHz.
- Dos voces sintéticas: Luma y Bento.
- Control de emoción e interpretación: modo explícito con seis interpretaciones seleccionables manualmente (alegre, triste, calma, sorpresa, empolgada, entre otras) y modo automático que estima la intención del texto mediante un MiniLM multilingüe descargable aparte.
- Control de velocidad de habla mediante el parámetro `speed`.
- Ajuste fino de altura tonal en semitones mediante el parámetro `performance`.
- Ejecución en CPU con un grafo ONNX de 327 MB.
- Integración opcional con motores externos en Apple Silicon: Expressivo (Qwen3-TTS-12Hz-1.7B-CustomVoice) y Conversa (VoxCPM2), con pesos congelados y descargas propias.
- Interfaz de estudio local (Gradio en 127.0.0.1:7860) para editar texto, cambiar velocidad y descargar audio.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración con matiz emocional: el controlador de prosodia permite alternar entre interpretaciones (alegre, triste, calma) sobre el mismo texto, lo que resulta adecuado para narración literaria donde el tono cambia por pasaje.
- Locución para vídeo y pódcast en portugués brasileño: la generación rápida (0,175 s por segundo de audio en Apple M4 Pro) y la salida a 24 kHz permiten iterar guiones y regenerar tomas con distinta emoción sin reentrenar nada.
- Prototipado de asistentes de voz en portugués: el grafo ONNX corre en CPU con un pico de 671 MiB, lo que facilita desplegarlo en portátiles o servidores sin GPU para demos y pruebas de concepto.
- Accesibilidad y lectura de textos: la velocidad ajustable y el control de altura tonal permiten adaptar la locución a preferencias de usuarios con dificultades de lectura.
- Doblaje y localización de contenido breve: la posibilidad de elegir voz (Luma o Bento) y emoción explícita sirve para generar versiones de un mismo guion en distintos registros.
- Investigación en prosodia y TTS de bajo coste: el controlador de 3.682 parámetros y los pares FLEURS permiten estudiar el efecto de ajustes residuales sobre duración y F0 con un coste computacional mínimo.
- Integración en el estudio local: el modo automático con MiniLM multilingüe estima la intención del texto y selecciona la interpretación, útil para pipelines de generación por lotes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad de síntesis (Apple M4 Pro, 24 GB, compacta en caliente) | 0,175 s por segundo de habla |
| Pico de memoria del proceso | 671 MiB |
| Tasa de error de palabras (Whisper Small, 40 lecturas de 20 textos) | 1,69 % (base: 1,91 %) |
| Reducción del error de contorno de altura (174 pares) | 6,7 % frente a la base |
| Reducción del error del logaritmo de duración (174 pares) | 33,2 % frente a la base |
| Diferencia mediana alegría-tristeza en Bento (6 frases reservadas) | 3,65 semitones (calibración previa: 0,68) |
| Tasa de error de palabras en la comparación de calibración | 2,50 % en 36 lecturas por versión |

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX de 327 MB está diseñado para ejecutarse sin GPU; pico de memoria de 671 MiB en el proceso medido.
- GPU: no se documentan requisitos de GPU para el modelo compacto; las GPU no son necesarias para su uso básico.
- Cabe en cualquier equipo consumer: se ha medido en un Apple M4 Pro de 24 GB; por tamaño de grafo y memoria, es viable en portátiles convencionales.
- Despliegue: ONNX Runtime a través del paquete `sopro` (Python 3.12, gestionado con uv); interfaz de estudio con Gradio en local.
- Motores opcionales en Apple Silicon: Expressivo (Qwen3-TTS-12Hz-1.7B-CustomVoice) y Conversa (VoxCPM2) requieren descargas propias de pesos y habilitan funciones adicionales del estudio.
- Latencia: 0,175 s de cómputo por segundo de audio en caliente en Apple M4 Pro; no se documenta throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sopro-PTBR | Base Kokoro-82M + controlador de 3.682 | No aplica (TTS) | WER 1,69 % (Whisper Small); 0,175 s/s de audio en M4 Pro | Apache 2.0 | Hugging Face y GitHub |
| Kokoro-82M (hexgrad) | 82M | No aplica (TTS) | WER base 1,91 % en el mismo protocolo | No disponible en la información | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.7B | No aplica (TTS) | No disponible | No disponible en la información | Hugging Face (integración opcional) |
| VoxCPM2 (openbmb) | No disponible | No aplica (TTS) | No disponible | No disponible en la información | Hugging Face (integración opcional) |

## Limitaciones y advertencias

- Las voces pueden errar una palabra, acentuar la sílaba equivocada o sonar como lectura; el autor lo reconoce explícitamente.
- En un test ciego exploratorio realizado por IA, el evaluador identificó las grabaciones humanas en los 12 pares; no hubo oyentes humanos en esa ronda, por lo que la naturalidad percibida no está validada con personas.
- La diferencia de WER frente a la base (1,69 % vs 1,91 %) se concentra en una sola frase y el intervalo de confianza incluye cero; no debe interpretarse como una mejora robusta de inteligibilidad.
- Solo soporta portugués brasileño; no hay capacidades multilingües documentadas.
- El modo automático de interpretación depende de un MiniLM multilingüe que se descarga aparte, lo que añade una dependencia externa.
- La calibración emocional se apoya en estadísticas del corpus emoUERJ y en seis frases reservadas; la cobertura emocional es limitada y no se documentan sesgos por hablante, género o edad.
- Los motores opcionales Expressivo y Conversa tienen pesos congelados y descargas propias; los timbres varían entre motores y no forman parte del grafo compacto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda identificar la fala sintética cuando exista riesgo de confusión.
- No se documentan benchmarks estándar (MMLU, HumanEval, etc.) por tratarse de un modelo TTS; los datos disponibles son métricas de prosodia e inteligibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Sopro-PTBR
- Repositorio GitHub: https://github.com/davi-1337/sopro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Corpus emoUERJ: https://doi.org/10.5281/zenodo.5427549
- Qwen3-TTS-12Hz-1.7B-CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Protocolo de benchmarks: https://github.com/davi-1337/sopro/blob/main/bench/README.md
- Resultados por archivo: results/final.json (en el repositorio)
- Resultados por pares: results/paired.json (en el repositorio)
- Intervalos de incerteza: results/paired-interval.json (en el repositorio)
