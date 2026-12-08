# drmhse/nano-edge-tts-standalone

## Resumen

nano-edge-tts-standalone es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario drmhse, destilado a partir de Kokoro-82M. Su rasgo definitorio es el tamaño: 3,27 millones de parámetros aprendidos, frente a los 81,8 millones de Kokoro, lo que lo convierte en uno de los modelos TTS más pequeños publicados con calidad competitiva. No reutiliza ninguna red de Kokoro: solo conserva datos suyos (el vocabulario de fonemas, los 28 vectores de voz en inglés y el front-end de texto), y todo lo aprendido es nuevo.

El modelo sustituye por completo el decodificador y el lado de texto de Kokoro por una arquitectura propia basada en harmonic-plus-noise y DDSP: un lado de texto (1,52 M de parámetros) que convierte fonemas, etiquetas de categoría gramatical y la voz en características, duraciones, tono y energía; un mapper (0,96 M, 80 tramas/s) y un renderer (0,79 M, 160 tramas/s) que fijan ganancias por frecuencia sobre un tren de pulsos y ruido blanco. Dos STFT inversas generan el audio, de modo que ninguna red se ejecuta a la frecuencia de muestreo del audio.

Es relevante ahora porque demuestra que un TTS de calidad aceptable cabe en 13 MB de pesos y corre en tiempo real (factor de tiempo real de 0,0050, unas 28 veces más rápido que Kokoro en el mismo hardware) en un solo hilo de CPU, sin instalar misaki, spaCy ni espeak-ng. La versión actual es la 2.4, que añade una mejora de naturalidad mediante un micro-ajuste de F0 de 513 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Harmonic-plus-noise / DDSP con lado de texto propio, mapper y renderer; dos STFT inversas |
| Parametros totales | 3,27 M (lado de texto 1,52 M, mapper 0,96 M, renderer 0,79 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no genera texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch y ONNX (repo de 0,8 GB; pesos en disco 13 MB) |

## Arquitectura y entrenamiento

El modelo es una destilación de Kokoro-82M en dos etapas. La primera (nano-edge-tts v1) sustituyó el decodificador de Kokoro manteniendo su lado de texto de 28,5 M de parámetros; la v2, que es esta, reemplaza también el lado de texto. La arquitectura resultante no es un transformer generativo de audio: el lado de texto produce características, duraciones, tono y energía a partir de fonemas, etiquetas POS y el vector de voz; el mapper y el renderer actúan sobre un tren de pulsos y ruido blanco fijando ganancias por frecuencia, y el audio se obtiene con dos STFT inversas. Ninguna red se ejecuta a la tasa de muestreo del audio, lo que explica el bajo coste computacional.

El entrenamiento se documenta de forma reproducible: el repositorio incluye la cadena completa de checkpoints con argumentos y logs (`chain/`), el código exacto y un script que va de libros públicos a los pesos finales (`code/`). La versión 2.4 incorpora un ajuste del renderer con aspiración de banda media (1–4 kHz) reforzada, ventanas ponderadas por voces expresivas y un micro-ajuste de F0 (`f0_bend`, 513 parámetros, suavizado sobre 62 ms) supervisado contra el espaciado armónico de Kokoro antes del tren de pulsos. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con 28 voces predefinidas heredadas de Kokoro.
- Control de prosodia implícito: el lado de texto predice duraciones, tono y energía por fonema.
- Generación de audio por bloques en streaming mediante `tts.stream()`, con el primer bloque de una frase de 4 s en unos 12 ms en un hilo de CPU.
- Síntesis por lotes (batched synthesis) y wrapper compatible con `transformers`.
- Exportación a ONNX Runtime además de PyTorch.
- Reproducibilidad determinista: la misma semilla produce el mismo audio en todos los dispositivos.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo sintetiza texto en inglés en tiempo real en CPU, sin dependencias externas, lo que permite integrarlo en lectores de pantalla o extensiones de navegador sin GPU.
- Asistentes de voz embebidos en dispositivos de borde: con 13 MB de pesos y 0,60 GB de memoria pico en ONNX Runtime, cabe en Raspberry Pi o dispositivos móviles para respuestas habladas en inglés.
- Generación de audiolibros y pódcast automatizados: el streaming por bloques permite empezar a reproducir antes de terminar la síntesis, adecuado para textos largos procesados por lotes.
- Pruebas de regresión en pipelines de CI/CD: la reproducibilidad determinista por semilla y la cadena de entrenamiento documentada permiten verificar que una actualización del modelo no altera el audio de referencia.
- Investigación en destilación de modelos de voz: sirve como caso de estudio reproducible para comparar técnicas de compresión de TTS (de 81,8 M a 3,27 M de parámetros) con métricas públicas en el Open TTS Leaderboard.
- Prototipado rápido de interfaces de voz: al no requerir misaki, spaCy ni espeak-ng, se puede desplegar en un contenedor mínimo para demos y pruebas de concepto en inglés.
- Generación de avisos y notificaciones habladas en sistemas de automatización del hogar, donde el coste computacional en CPU es determinante.

## Benchmarks y rendimiento

| Metrica | Kokoro-82M | nano-edge-tts v2.0 | v2.4 (este) |
|---|---|---|---|
| Parametros aprendidos | 81,8 M | 3,27 M | 3,27 M |
| Pesos en disco | 327 MB | 13 MB | 13 MB |
| Factor de tiempo real, 1 hilo CPU (PyTorch) | 0,1415 | 0,0048 | 0,0050 |
| Factor de tiempo real, 1 hilo CPU (ONNX Runtime) | no disponible | no disponible | 0,0045 |
| Memoria pico con front-end (PyTorch) | 1,78 GB | 0,60 GB | 0,71 GB |
| Memoria pico con front-end (ONNX Runtime) | no disponible | no disponible | 0,60 GB |
| Errores de palabra Whisper small.en, 60 frases no vistas | 36 | 39 | 35 |
| Palabras objetivo difíciles pronunciadas (2 reconocedores, 27 voces) | 81,8 % | 59,3 % | 78,9 % |
| Open TTS Leaderboard, word error / UTMOS | 0,66 % / 4,51 | 0,77 % / 4,441 | 0,68 % / 4,487 |

Los datos de Kokoro en el leaderboard corresponden a la versión 1.7.0 medida en otro hardware; los de este modelo se ejecutan en un hilo de CPU local. La versión 2.4 alcanza 175,8× tiempo real según el autor.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia puede ejecutarse íntegramente en CPU con 0,60–0,71 GB de memoria pico incluyendo el front-end.
- GPU recomendadas: cualquier GPU moderna sirve para acelerar; el autor menciona CUDA y Apple MPS (restaurado en la 2.3). Una RTX 4090 o A100 no son necesarias para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el modelo está pensado para borde.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, wrapper de `transformers`. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia: primer bloque de una frase de 4 s en unos 12 ms en un hilo de CPU y unos 20 ms en GPU CUDA; frase completa en 23 ms en CPU. Throughput de 175,8× tiempo real en la 2.4.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Calidad (word error / UTMOS) | Dependencias |
|---|---|---|---|---|---|
| nano-edge-tts-standalone v2.4 | 3,27 M | en | apache-2.0 | 0,68 % / 4,487 | ninguna |
| Kokoro-82M | 81,8 M | en (multi-voz) | apache-2.0 | 0,66 % / 4,51 | misaki, spaCy, espeak-ng |
| nano-edge-tts v1 | 30,2 M | en | no disponible en la información | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos TTS comparables (por ejemplo, VITS o Piper) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La calidad en palabras difíciles (78,9 %) sigue por debajo de Kokoro (81,8 %), aunque muy por encima de la v1 (59,3 %).
- El word error en el leaderboard (0,68 %) es ligeramente superior al de Kokoro (0,66 %), y el UTMOS también algo inferior (4,487 frente a 4,51).
- No se documentan sesgos de género, acento o prosodia en la información disponible; las 28 voces provienen de Kokoro y heredan sus características.
- Riesgo de alucinación acústica: como todo TTS, puede omitir o distorsionar palabras, especialmente en textos con vocabulario poco frecuente o símbolos.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales de Kokoro, no detalladas aquí.
- El modelo base Kokoro-82M está referenciado como cuantizado en los tags; no se especifican los tipos de cuantización disponibles para este modelo.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-standalone
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Versión anterior nano-edge-tts v1: https://huggingface.co/drmhse/nano-edge-tts
- Paper (PDF en el repo): paper/paper.pdf
- Cadena de entrenamiento reproducible: chain/
- Código: code/
- Resultados crudos: results/
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Etiquetas de versión: v2.0, v2.1, v2.1-g2, v2.2, v2.3 en el árbol de tags del repositorio
