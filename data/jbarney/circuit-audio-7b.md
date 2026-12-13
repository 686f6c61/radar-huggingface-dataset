# jbarney/circuit-audio-7b

## Resumen

`circuit-audio-7b` es un adaptador LoRA sobre el modelo de lenguaje de Qwen2-Audio-7B-Instruct, desarrollado por el autor independiente jbarney dentro de la familia "circuit" (junto a circuit-1.7b, circuit-8b y circuit-vl-4b). No es un modelo generativo: es un clasificador de decisión de tipo "System One" que recibe un clip de audio (voz o sonido) y, opcionalmente, texto, junto con una pregunta de elección tipada, y devuelve una distribución de probabilidad calibrada sobre las opciones en un único forward pass, sin transcripción intermedia.

La arquitectura combina el encoder de audio congelado de Qwen2-Audio con un LoRA de rango 16 (alpha 32, unos 40M de parámetros) aplicado solo a las proyecciones de atención y MLP del modelo de lenguaje, más una cabeza de lectura por punteros ("pointer readout head") de dos mapas lineales de 4096x256. Cada opción se envuelve en tokens delimitadores y la secuencia termina en un token "decide"; la cabeza puntúa el delimitador de cierre de cada opción contra ese token y aplica softmax. Como el vocabulario de Qwen2-Audio carece de los tokens de caja que usan los modelos de texto de la familia, se reutilizan tres tokens de timestamp no usados como delimitadores.

La relevancia del modelo está en su enfoque: sustituye la generación de texto libre por una decisión calibrada y verificable, con una mejora sustancial frente al modelo base en el grid de evaluación del autor (94,5% de accuracy y ECE 0,039 en clips decidibles, frente a 73,2% y 0,199 del base). La versión 1.2 (22 de septiembre de 2026) añade estabilidad al orden de las opciones, reduciendo del 11,7% al 2,9% las respuestas que cambian al reordenarlas. El modelo es solo para inglés y está pensado para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el LLM de Qwen2-Audio-7B-Instruct (encoder de audio congelado) + cabeza de lectura por punteros |
| Parametros totales | no disponible (el adaptador LoRA suma unos 40M; el modelo base Qwen2-Audio-7B es de 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó máximo 1.024 tokens) |
| Tipos de cuantizacion | no disponible (adaptador PEFT en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 (adaptador y cabeza); modelo base Apache 2.0 |
| Formato de pesos | PEFT/safetensors (`adapter/`) + `head.pt` (claves `q.weight`, `k.weight`) + `config.json` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de audio y el LLM de Qwen2-Audio-7B-Instruct, ambos congelados, y entrena únicamente un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y MLP del modelo de lenguaje, junto con la cabeza de punteros (dos lineales de 4096x256). La decisión se formula como una comparación entre el token delimitador de cierre de cada opción y un token "decide" al final de la secuencia, seguida de softmax; esto produce una distribución calibrada directamente, sin decodificación autoregresiva. En la versión 1.2 las opciones se codifican en paralelo (`"parallel_options": true` en `config.json`), lo que hace que la respuesta no dependa del orden en que se listan.

Los datos de entrenamiento son el "audio grid v2": 1.400 clips en 14 celdas, con aproximadamente un 8% de ítems ambiguos etiquetados de forma suave. Incluye voz sintética de Kokoro-82M (Apache 2.0), grabaciones reales de LibriSpeech dev-clean (CC BY 4.0) y el Free Spoken Digit Dataset (CC BY-SA 4.0), además de pitidos, ruido y silencio generados. No se usaron salidas de modelos profesor. El entrenamiento fue de una época, batch 2, máximo 1.024 tokens, learning rate 1e-4 para el LoRA y 1e-3 para la cabeza, en bf16, con entropía cruzada sobre objetivos suaves y parada temprana según el ECE de validación (mejor en el paso 300: ECE 0,052, accuracy 84,2%). Duró unos 55 minutos en la GPU de un portátil Apple, sin hardware alquilado.

## Capacidades

- Clasificación de audio con salida calibrada: devuelve una distribución de probabilidad sobre opciones tipadas, no texto libre.
- Preguntas de elección sobre el contenido del clip: clasificar llamadas y sonidos, contar elementos de una lista, verificar si el hablante dice una palabra concreta, identificar qué frase se ha leído, comparar dos cantidades habladas y manejar negaciones y consistencia.
- Entrada multimodal de estado: clip de audio (remuestreado a 16 kHz mono) más texto opcional.
- Estabilidad frente al orden de las opciones: solo el 2,9% de las respuestas cambian al reordenarlas (frente al 11,7% en v1.1).
- Calibración de la confianza: ECE de 0,039 en clips decidibles y 0,073 sobre el total de 420.
- Reconocimiento de casos ambiguos: en clips deliberadamente indecidibles la confianza media baja a 0,54 (el base queda en 0,69), aunque no llega a la distribución plana ideal.
- Sin transcripción: una sola pasada forward por clip.
- No soporta generación de texto, tool calling, agentes ni otras capacidades generativas; el modelo base las tiene, pero este adaptador está especializado en decisión.

## Casos de uso

- Enrutamiento de llamadas en atención al cliente: dado un clip de una llamada, decidir entre categorías (reclamación, consulta de saldo, cancelación) con una probabilidad calibrada que permita fijar umbrales de derivación a un humano.
- Verificación de lectura de datos numéricos: comprobar si un hablante ha leído correctamente un número de cuenta o un importe, comparando la cantidad hablada con la esperada, útil en validación de procesos de identificación por voz.
- Control de calidad de locuciones sintéticas: clasificar clips generados por TTS (por ejemplo, Kokoro) para detectar errores de pronunciación, silencios o ruido antes de publicar un lote de audios.
- Moderación y triaje de audio: distinguir voz de sonido ambiental, ruido o silencio, y decidir si un clip es apto para procesamiento posterior.
- Evaluación de sistemas ASR: usar preguntas de elección ("¿el hablante dice la palabra X?", "¿qué frase se ha leído?") para medir de forma automática la calidad de transcripciones sobre grabaciones reales.
- Investigación en calibración: banco de pruebas para estudiar ECE, abstención y estabilidad al reordenar opciones en modelos de decisión multimodales, con una receta reproducible y de bajo coste (55 minutos en portátil).
- Detección de ambigüedad en pipelines de voz: marcar clips con baja confianza (cortados, con ruido, con cantidades iguales) para revisión manual en lugar de forzar una decisión.

## Benchmarks y rendimiento

Grid de generalización de audio v2, 420 clips retenidos, accuracy / ECE (15 bins), según la model card del autor:

| Modelo | Clips decidibles (385) | Todos (420) | ms por clip (portátil M-series) |
|---|---|---|---|
| Qwen2-Audio-7B-Instruct, crudo, logits de letras | 73,2% / 0,199 | 68,1% / 0,232 | 1.260 |
| circuit-audio-7b | 94,5% / 0,039 | 88,8% / 0,073 | 1.220 |

Resultados por celda del fine-tune: 100% en clasificación de llamadas y sonidos, conteo de elementos listados, "¿dice el hablante la palabra X?", "¿qué frase se ha leído?" y todas las celdas de negación y consistencia; 96% en dígitos hablados reales; 89% en orden de palabras y en comparación de dos cantidades habladas. El modelo base queda entre el 39% y el 85% en la mayoría de esas celdas. La celda débil es el conteo de pitidos: 44% (base: 8%). En los 35 clips indecidibles, la confianza media del fine-tune es 0,54 frente a 0,69 del base. Estos datos proceden del grid del propio autor, con voz sintética y prosa de audiolibro, no llamadas telefónicas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen2-Audio-7B en bf16 requiere del orden de 16 GB, y el adaptador añade unos 40M de parámetros más la cabeza.
- GPU recomendadas: no especificadas por el autor; por tamaño del base, encajan GPU de 24 GB o más (RTX 4090, A100, H100). El entrenamiento se hizo en la GPU de un portátil Apple.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16; no hay datos publicados de cuantización para GPUs de 8-16 GB.
- Opciones de despliegue: el adaptador se sirve con el scorer del repositorio `circuit` (script `scripts/eval_audio.py`); también está disponible en `api.decisioncircuits.com` con `"model": "circuit-audio-7b"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1.220 ms por clip en un portátil Apple M-series, según la model card; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en el grid del autor | Licencia |
|---|---|---|---|---|---|
| circuit-audio-7b | Adaptador LoRA de decisión sobre Qwen2-Audio | ~40M de adaptador sobre base de 7B | no disponible | 94,5% / ECE 0,039 (decidibles) | Apache 2.0 |
| Qwen2-Audio-7B-Instruct (base) | LLM multimodal generativo | 7B | no disponible | 73,2% / ECE 0,199 (decidibles) | Apache 2.0 |
| circuit-vl-4b | Modelo de decisión de la misma familia, modalidad visión-lenguaje | no disponible | no disponible | no disponible en la información proporcionada | no disponible |
| circuit-8b | Modelo de decisión de la misma familia, texto | no disponible | no disponible | no disponible en la información proporcionada | no disponible |

La comparación con alternativas externas de clasificación de audio no está disponible en la información proporcionada; los únicos datos cuantitativos son los del grid del propio autor.

## Limitaciones y advertencias

- Solo inglés; no se ha evaluado en otros idiomas.
- El grid de evaluación es del propio autor, la voz sintética está generada y la voz real es prosa de audiolibro, no llamadas telefónicas; se espera una caída en audio de llamadas reales hasta que se incluyan en el entrenamiento.
- La calibración en clips ambiguos no es perfecta: confianza media de 0,54 frente a la distribución plana que sería deseable.
- El conteo de pitidos es la celda más débil (44%), muy por debajo del resto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de decisiones erróneas con confianza alta fuera de la distribución de entrenamiento.
- No es un sistema de producción para decisiones que afecten a personas, según el propio autor; su uso previsto es investigación y evaluación.
- Requiere servir el adaptador con el scorer del repositorio `circuit`, que aplica la máscara de opciones paralelas; un uso con herramientas genéricas de PEFT puede dar resultados incorrectos.
- Restricciones de licencia: adaptador y cabeza en Apache 2.0, base en Apache 2.0; los datos de entrenamiento incluyen LibriSpeech (CC BY 4.0) y FSDD (CC BY-SA 4.0), cuyas condiciones conviene revisar si se redistribuyen derivados.
- Sin datos publicados de cuantización, contexto máximo ni comportamiento en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbarney/circuit-audio-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct
- Familia circuit: https://huggingface.co/jbarney/circuit-1.7b, https://huggingface.co/jbarney/circuit-8b, https://huggingface.co/jbarney/circuit-vl-4b
- Repositorio de código: https://github.com/Barneyjm/circuit
- Sitio del proyecto: https://decisioncircuits.com
- API: https://api.decisioncircuits.com
- Kokoro-82M (datos de voz sintética): https://huggingface.co/hexgrad/Kokoro-82M
- LibriSpeech (CC BY 4.0): no disponible enlace directo en la información proporcionada
- Free Spoken Digit Dataset (CC BY-SA 4.0): no disponible enlace directo en la información proporcionada
