# geonmin-kim/GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100

## Resumen

GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100 es un paquete de artefactos compilados para el acelerador NPU Mobilint MLA100 (Aries), derivado del modelo de visión-lenguaje-acción (VLA) geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000, que a su vez parte de nvidia/GR00T-N1.7-3B. No se trata de un modelo entrenado de cero, sino de una conversión de los pesos a formato MXQ mediante el compilador qbcompiler 1.4.1, orientada a ejecutar inferencia de robótica sobre hardware NPU en lugar de GPU.

El modelo subyacente es un VLA de aproximadamente 3.000 millones de parámetros que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones (action head) entrenado para una tarea concreta de manipulación robótica: accionar un interruptor de asiento (seat switch) en una plataforma DUCO GCR7. En este repositorio, el VLM permanece congelado y solo el cabezal de acciones fue ajustado durante 13.000 pasos sobre el dataset geonmin-kim/chiron-seat-switch-duco-gcr7.

La relevancia de esta ficha es acotada pero técnica: ilustra el flujo completo de despliegue de un VLA de NVIDIA en una NPU de terceros, dividiendo el grafo en cuatro bloques (vision, language, encode y denoise_step) y cuantizándolos. El paquete no está verificado en hardware real (el manifiesto marca `verified: false`) y no se han medido latencias ni precisión tras la cuantización, por lo que debe tratarse como material de compilación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en GR00T N1.7: codificador visual + modelo de lenguaje + cabezal de difusion de acciones (denoise_step) |
| Parametros totales | aproximadamente 3.000 millones (heredados de nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; las entradas de lenguaje se manejan con eje de tokens dinamico (imagen + instruccion en coreano de 140-153 tokens en el caso de uso) |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint) con informes de error de cuantizacion por bloque; activaciones a 16 bits verificadas en compilacion |
| Idiomas soportados | no disponible (las instrucciones de ejemplo estan en coreano) |
| Licencia | nvidia-open-model-license (licencia `other` en Hugging Face) |
| Formato de pesos | MXQ (4 ficheros: vision 398 MB, language 781 MB, encode 196 MB, denoise_step 1.165 MB); repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo base GR00T N1.7 es un VLA que separa percepción y acción: un codificador visual procesa dos cámaras (muñeca en color y mapa de profundidad, cada una con rejilla 1×16×16 y 256 tokens), un modelo de lenguaje fusiona instrucciones con las características visuales, y un cabezal de acciones de tipo difusión genera trayectorias mediante pasos de denoising (Euler). En esta conversión el grafo se parte en cuatro bloques independientes para la NPU MLA100: vision ([1,1,256,1536]), language ([1,1,-1,2048] con cuatro entradas), encode ([1,1,-1,2048] y estado [1,1,1,132]) y denoise_step, que recibe acciones [1,1,40,132], embeddings [1,1,40,1536], tokens visuales y de lenguaje, y máscaras [1,32,1,-1].

El entrenamiento del cabezal de acciones se realizó sobre el dataset chiron-seat-switch-duco-gcr7 con 13.000 pasos, manteniendo el VLM congelado. La conversión de checkpoints va de LeRobot GrootPolicy a Isaac Gr00tN1d7 mediante `convert_ckpt.py`. La calibración para la cuantización usó 32 fotogramas por tarea y 320 observaciones en total (vision 640, language 320, encode 320, denoise_step 1.280 = 320 × 4 pasos Euler). La paridad entre el modelo Isaac convertido y la política LeRobot original, sobre 320 observaciones con el mismo ruido, reporta un coseno mínimo de 0,9780 en embeddings visión-lenguaje, 0,99978 en acciones y un error absoluto máximo de 0,055 en acciones.

## Capacidades

- Generación de acciones robóticas de 15 dimensiones (rellenadas a 132) en trozos de 40 pasos, para control de un brazo de 6 articulaciones en la tarea de conmutación de asiento.
- Percepción visual multimodal con dos cámaras (color de muñeca y profundidad), cada una con 256 tokens.
- Seguimiento de instrucciones en lenguaje natural (los ejemplos de la model card están en coreano, con 140-153 tokens de entrada).
- Razonamiento de múltiples pasos: inferencia en tres etapas (1, 2 y 3) para localizar y accionar el interruptor.
- Ejecución sobre NPU Mobilint MLA100 mediante los cuatro bloques MXQ compilados.
- No se documenta soporte de tool calling, function calling ni capacidades de agente conversacional; es un modelo específico de control robótico.

## Casos de uso

- Automatización de accionamiento de interruptores en líneas de montaje: el modelo recibe la imagen de muñeca y el mapa de profundidad y emite una trayectoria de 40 pasos para pulsar el interruptor de asiento, con una tasa de acierto del 100 % y una precisión de dirección del 99 % en la evaluación en GPU bf16.
- Despliegue en hardware de bajo consumo: al estar compilado para NPU MLA100 en formato MXQ, permite ejecutar el VLA en un acelerador dedicado en lugar de una GPU, reduciendo el coste energético en estaciones robotizadas fijas.
- Validación de pipelines de compilación VLA: sirve como referencia para equipos que quieran portar GR00T N1.7 a NPU, ya que incluye scripts de extracción de observaciones (`export_obs.py`), conversión de checkpoints (`convert_ckpt.py`) y compilación (`chiron_compile.py`).
- Investigación en cuantización de políticas robóticas: los informes de error de cuantización por bloque (`*_quant_error_report.pdf`) y las matrices de rotación del bloque language permiten estudiar el impacto de MXQ en la fidelidad de las acciones.
- Reproducción de experimentos de ajuste fino con VLM congelado: el par (frozenVLM-step13000, A0-mxq) permite comparar el rendimiento del cabezal de acciones antes y después de la cuantización.
- Prototipado de tareas de manipulación con instrucciones en lenguaje: el modelo acepta una instrucción textual junto a las observaciones, por lo que puede adaptarse a variantes de la tarea cambiando el texto de entrada.

## Benchmarks y rendimiento

Los únicos datos disponibles corresponden al modelo bf16 original ejecutado en GPU B300 (hold-out de 102 episodios × 20 fotogramas, inferencia en 3 etapas). No son resultados del modelo MXQ cuantizado.

| Metrica | Valor |
|---|---|
| Error mediano / medio de posición en 3 etapas | 4,13 / 4,98 mm |
| Aciertos dentro de 5 mm / 10 mm | 66,8 % / 97,1 % |
| Tasa de acierto del interruptor objetivo | 100,0 % |
| Tasa de acierto de dirección | 99,0 % |

En paridad de conversión (320 observaciones, mismo ruido): coseno mínimo de embeddings VL 0,9780, coseno mínimo de acciones 0,99978, error absoluto máximo de acciones 0,055. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput en MLA100.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 (Aries, `target_device: aries-rb`, un solo núcleo), no GPU.
- Huella de los artefactos: 2,54 GB en total (vision 398 MB, language 781 MB, encode 196 MB, denoise_step 1.165 MB), más ficheros auxiliares hasta 2,8 GB de repositorio.
- GPU utilizada solo para compilación: B300, con tiempos de compilación de 11m46s (vision), 10m56s (language), 3m4s (encode) y 41m53s (denoise_step).
- No cabe en GPU de consumo en formato MXQ, ya que el formato está pensado para la NPU; para ejecución en GPU habría que usar los pesos bf16 del modelo base.
- Opciones de despliegue: runtime de Mobilint para MLA100 con los ficheros MXQ y el manifiesto `GR00T-N1.7-chiron-seatswitch-A0.manifest.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en MLA100: no disponibles; la verificación en NPU no se ha realizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100 (este) | ~3.000 M | no disponible | MXQ / NPU MLA100 | nvidia-open-model-license | Hugging Face, sin verificar en NPU |
| geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000 | ~3.000 M | no disponible | safetensors (LeRobot/Isaac) / GPU | nvidia-open-model-license | Hugging Face |
| nvidia/GR00T-N1.7-3B | ~3.000 M | no disponible | pesos originales / GPU | NVIDIA Open Model License | Hugging Face (NVIDIA) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El paquete no está verificado en hardware: el manifiesto marca `verified: false` y el paso de verificación en MLA100 (ejecución en NPU y comprobación de cosenos por bloque) no se ha ejecutado.
- Las métricas de precisión (4,13 mm de error mediano, 100 % de acierto) corresponden al modelo bf16 en GPU B300, no al modelo cuantizado MXQ; el impacto de la cuantización en la precisión de las acciones es desconocido.
- No hay mediciones de latencia ni throughput en MLA100, requisito imprescindible para uso en control robótico en tiempo real.
- El modelo está especializado en una única tarea (accionamiento de interruptor de asiento en DUCO GCR7) y un único embodiment (`new_embodiment`, id 10); no es un modelo general.
- Las instrucciones de ejemplo están en coreano y no se declaran idiomas soportados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de acción, el fallo se manifestaría como trayectorias incorrectas más que como texto inventado.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial, ya que impone condiciones sobre los pesos derivados y su redistribución.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-A0-mxq-mla100
- Modelo base (frozenVLM-step13000): https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000
- Modelo original de NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Guía de compilación para MLA100 (LIBERO): https://github.com/nota-github/xpu-vla-for-mla100
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
