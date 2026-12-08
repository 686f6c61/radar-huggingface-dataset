# Izahat2/MakoraTTS-18M-Small

## Resumen

MakoraTTS 18M Small es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario Izahat2, publicado en Hugging Face bajo licencia CC BY 4.0. Se trata de una adaptación del proyecto Kyutai Pocket-TTS, reorientada específicamente al inglés y ampliada con un sistema de etiquetas inline que permite controlar la expresividad: 21 emociones, 9 eventos vocales y 3 estilos de habla. Con 26,4 millones de parámetros reales (18,2M según la model card), es un modelo deliberadamente compacto pensado para inferencia en CPU y GPU de consumo.

El modelo genera audio a 24 kHz a partir de texto en inglés, admite clonación de voz mediante un fichero WAV de referencia y soporta generación en streaming por chunks. Su relevancia actual reside en la combinación de tamaño reducido, control emocional fino mediante etiquetas y un factor de tiempo real (RTF) de 0,134 en CPU, lo que lo hace viable para aplicaciones interactivas sin infraestructura GPU dedicada.

La arquitectura subyacente es la de Pocket-TTS de Kyutai, con un codec Mimi integrado en el fichero de pesos, y el modelo se distribuye en formato safetensors junto con el tokenizador y la configuración de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket-TTS (Kyutai), adaptada a ingles; codec Mimi integrado |
| Parametros totales | 26.418.290 (segun safetensors); 18,2M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors), tokenizer.model, config.yaml |

## Arquitectura y entrenamiento

El modelo parte del proyecto Kyutai Pocket-TTS y se ha adaptado para inglés. La model card indica que `model.safetensors` contiene el modelo EMA fusionado junto con el codec Mimi, lo que implica que la decodificacion de audio emplea el codec neuronal Mimi de Kyutai. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el sistema de etiquetas inline integrado en el tokenizador ingles: 33 etiquetas en total (21 emociones, 9 eventos vocales y 3 estilos de habla) que condicionan la prosodia y la expresividad de la salida. Ademas, el modelo soporta generacion en streaming por chunks y clonacion de voz mediante un prompt de audio de referencia.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto.
- Clonacion de voz mediante un fichero WAV de referencia (`--voice-prompt`).
- Control emocional con 21 etiquetas: `[elation]`, `[amusement]`, `[enthusiasm]`, `[determination]`, `[pride]`, `[contentment]`, `[affection]`, `[relief]`, `[contemplation]`, `[confusion]`, `[surprise]`, `[awe]`, `[longing]`, `[arousal]`, `[anger]`, `[fear]`, `[disgust]`, `[bitterness]`, `[sadness]`, `[shame]`, `[helplessness]`.
- Eventos vocales con 9 etiquetas: `<cough>`, `<laughter>`, `<crying>`, `<screaming>`, `<burping>`, `<humming>`, `<sigh>`, `<sniff>`, `<sneeze>`.
- Estilos de habla con 3 etiquetas: `|singing|`, `|shouting|`, `|whispering|`.
- Generacion en streaming por chunks mediante API Python (`tts.stream(...)`) y CLI (`--stream`).
- Inferencia en CPU y CUDA.
- Semilla configurable (`--seed`, por defecto 42) para reproducibilidad.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Audiolibros y narracion expresiva: las 21 etiquetas emocionales permiten modular el tono por parrafo, asignando `[sadness]`, `[enthusiasm]` o `[contemplation]` segun el contenido narrativo, con generacion en streaming para empezar a reproducir antes de completar el texto.
- Asistentes de voz interactivos: con RTF de 0,134 en CPU (aproximadamente 7,5x tiempo real), el modelo puede generar respuestas habladas en tiempo real en un servidor sin GPU, integrado en un pipeline de STT + LLM + TTS.
- Clonacion de voz para contenido personalizado: usando `--voice-prompt` con una grabacion de referencia, se puede generar contenido con la voz de un locutor concreto para podcasts o formación.
- Accesibilidad y lectura de pantalla: sintesis de textos largos en ingles con control de estilo (`|whispering|` para entornos silenciosos) y bajo coste computacional en equipos de escritorio.
- Videojuegos y experiencias interactivas: los eventos vocales (`<laughter>`, `<sigh>`, `<cough>`) permiten generar reacciones vocales no verbales de personajes sin grabar actores, con latencia baja en CPU.
- Prototipado rapido de interfaces de voz: el tamano del repo (0,1 GB) y la ausencia de requisitos GPU permiten desplegar el modelo en portatiles y entornos de desarrollo para validar experiencias conversacionales antes de escalar a un TTS mayor.
- Generacion de contenido para redes y demos: estilos `|singing|` y `|shouting|` habilitan pruebas creativas de locucion sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo TTS. El unico dato de rendimiento publicado es la medicion en CPU:

| Metrica | Valor |
|---|---|
| Hardware | Intel Core i7-13650HX, 4 hilos PyTorch |
| Duracion del audio generado | 3,20 s |
| Tiempo de generacion | 0,427 s |
| RTF | 0,134 (aprox. 7,5x tiempo real) |
| Frecuencia de muestreo | 24 kHz |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 26,4M parametros en safetensors, el modelo ocupa del orden de decenas de MB en memoria, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU CUDA moderna (RTX 3060, RTX 4090, A100, H100); el modelo no necesita VRAM significativa, por lo que la eleccion depende del throughput agregado, no del modelo.
- CPU: funciona en CPU sin GPU; la model card reporta RTF 0,134 con 4 hilos en un Intel Core i7-13650HX.
- Despliegue: script propio `run_tts.py` con soporte CPU/CUDA; API Python (`MakoraTTS`) y CLI con opciones `--device`, `--threads`, `--stream`, `--voice-prompt`, `--seed`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 0,427 s para 3,20 s de audio en CPU (generacion unicamente); no se publican datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MakoraTTS 18M Small | 26,4M (18,2M segun card) | no disponible | en | CC BY 4.0 | Etiquetas emocionales, clonacion, streaming, CPU-friendly |
| Kyutai Pocket-TTS | no disponible | no disponible | no disponible | CC BY 4.0 | Modelo base del que deriva; MakoraTTS lo adapta al ingles |
| Otros TTS open source (p. ej. Piper, Coqui XTTS) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; el tokenizador y los ejemplos estan disenados para texto en ingles.
- El resultado audible de las etiquetas "puede variar" segun advierte la propia model card: el control emocional es una sugerencia al modelo, no una garantia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni evidencia de uso en produccion.
- No se documentan sesgos de generacion de voz (acento, genero, edad) ni evaluaciones de robustez.
- Riesgo de artefactos y alucinaciones acusticas en textos largos o fuera de dominio; no se publican evaluaciones de calidad (MOS, WER) en la informacion disponible.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; la licencia CC BY 4.0 permite uso comercial con atribucion, pero no exime de las obligaciones legales sobre derechos de imagen y voz.
- El modelo se distribuye como repo de 0,1 GB con scripts de inferencia propios; requiere instalar dependencias desde `requirements.txt` y ejecutar con `PYTHONPATH` configurado.
- No hay soporte documentado de cuantizacion ni de despliegue en servidores de inferencia estandar (vLLM, TGI), lo que limita el escalado horizontal sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Izahat2/MakoraTTS-18M-Small
- Proyecto base Kyutai Pocket-TTS: https://huggingface.co/kyutai/pocket-tts
