# brunodbarros/piper-tts-pt_BR-helena-medium

## Resumen

Piper TTS Helena es un modelo de síntesis de voz (text-to-speech) para portugués de Brasil con voz femenina, entrenado específicamente para el motor Piper de Rhasspy. Lo publica el usuario brunodbarros en Hugging Face bajo licencia MIT y está pensado para inferencia local ligera: el repositorio ocupa apenas 0,1 GB y los pesos se distribuyen en formato ONNX, lo que permite ejecutarlo en CPU sin dependencias pesadas de GPU.

El modelo resuelve el problema de generar voz sintética en portugués brasileño de forma offline y de baja latencia, algo relevante para asistentes domésticos, sistemas de accesibilidad, generación de audiolibros o integración en pipelines de automatización que no pueden depender de APIs en la nube. Se apoya en la arquitectura VITS exportada a ONNX y se ha entrenado durante 1093 epochs (21 880 pasos) a una calidad "medium" con frecuencia de muestreo de 22 050 Hz.

Es relevante ahora porque Piper se ha consolidado como una de las opciones de referencia para TTS embebido y self-hosted, y este checkpoint concreto añade una voz femenina pt-BR adicional al ecosistema. La información pública disponible es limitada: no se detallan el dataset de entrenamiento, los parámetros totales ni los idiomas exactos más allá del portugués brasileño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; Piper suele emplear pesos en FP32/FP16 según exportación) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un esquema end-to-end que combina un codificador de texto, un prior variacional, un decoder generativo y un discriminador adversarial durante el entrenamiento. Para el despliegue se ha exportado a ONNX, lo que permite ejecutarlo con el runtime de Piper en CPU y con un grafo estático optimizado para inferencia de baja latencia.

El entrenamiento se realizó durante 1093 epochs, equivalentes a 21 880 pasos, sobre un corpus de voz femenina en portugués brasileño cuya composición, tamaño y procedencia no se detallan en la model card. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo TTS. La calidad declarada es "medium" con muestreo a 22 050 Hz, lo que sitúa al modelo en el rango habitual de Piper para voces de calidad media: suficiente para lectura de texto y asistentes, pero por debajo de los 44 100 Hz de las voces "high".

## Capacidades

- Síntesis de voz femenina en portugués brasileño a partir de texto plano.
- Generación de audio a 22 050 Hz en formato WAV mediante la CLI de Piper.
- Inferencia local en CPU sin necesidad de GPU, gracias a la exportación ONNX.
- Integración con el ecosistema Piper (CLI, librerías Python y bindings de terceros).
- Salida determinista y de baja latencia, adecuada para aplicaciones en tiempo real.
- No soporta clonación de voz, control de emoción ni SSML avanzado más allá de lo que permite Piper.
- No es un modelo multimodal: no procesa audio de entrada ni genera texto.

## Casos de uso

- Asistentes de voz domésticos autoalojados: el modelo puede integrarse en Home Assistant u otros sistemas basados en Rhasspy para responder en portugués brasileño sin enviar datos a la nube, aprovechando su ejecución en CPU.
- Lectura de textos largos y audiolibros: la CLI de Piper permite convertir documentos de texto a WAV por lotes, y el tamaño reducido del modelo (0,1 GB) facilita el despliegue en servidores modestos.
- Accesibilidad web: generar locuciones pregrabadas o bajo demanda para sitios y aplicaciones dirigidos a usuarios con discapacidad visual en Brasil.
- Sistemas de anuncios y megafonía: síntesis de avisos dinámicos en comercios, transporte o aeropuertos donde se requiere una voz femenina clara y consistente.
- Generación de contenido multimedia: narración de vídeos, pódcast o tutoriales en portugués brasileño dentro de pipelines automatizados de edición.
- Pruebas y prototipado de productos de voz: al tener licencia MIT y pesos ONNX, es sencillo incorporarlo a entornos de desarrollo y CI para validar flujos de TTS antes de pasar a una voz de mayor calidad.
- Educación y aprendizaje de idiomas: producir material de escucha en portugués brasileño con una voz natural y reproducible localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU. En GPU, el consumo sería inferior a 1 GB, pero no es el escenario recomendado por Piper.
- GPU recomendadas: no necesarias. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventajas significativas frente a CPU para este tamaño.
- Cabe en cualquier equipo consumer: el repositorio pesa 0,1 GB y el modelo ONNX se ejecuta en CPU de portátiles y Raspberry Pi.
- Opciones de despliegue: CLI oficial de Piper, librería `piper-tts` de Python, integraciones con Home Assistant y Rhasspy, y cualquier runtime compatible con ONNX (ONNX Runtime, etc.).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en la práctica, Piper con voces medium suele generar audio más rápido que tiempo real en CPU moderna, pero no se aportan cifras oficiales para este checkpoint.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Frecuencia | Licencia | Formato |
|---|---|---|---|---|---|
| Piper Helena (este modelo) | pt-BR | VITS + ONNX | 22 050 Hz | MIT | ONNX |
| Piper voces pt-BR oficiales (p. ej. `pt_BR-faber-medium`) | pt-BR | VITS + ONNX | 22 050 Hz | MIT | ONNX |
| Coqui TTS (voces pt) | pt / multi | VITS / Tacotron | variable | MPL-2.0 / otras | PyTorch |
| XTTS v2 (Coqui) | multi (incluye pt) | GPT-based TTS | 24 000 Hz | Coqui Public Model License | PyTorch |

La comparación con voces oficiales de Piper es la más directa: mismo motor, misma arquitectura y misma licencia, con la diferencia de que este checkpoint añade una voz femenina concreta (Helena) entrenada por un tercero. Frente a Coqui TTS o XTTS v2, Piper sacrifica clonación de voz y expresividad a cambio de un despliegue mucho más ligero y una latencia inferior en CPU. No se dispone de métricas objetivas (MOS, WER) para comparar la calidad de forma cuantitativa.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconocen los sesgos de prosodia, acento regional o registro que pueda arrastrar la voz.
- Al ser un modelo TTS, puede generar pronunciaciones incorrectas en nombres propios, siglas, números o palabras poco frecuentes; no hay mecanismo de corrección más allá de la normalización de texto de Piper.
- Solo cubre portugués brasileño; no se ha validado su comportamiento con otras variantes del portugués ni con texto mixto en otros idiomas.
- La licencia MIT permite uso comercial, pero conviene verificar que la voz no reproduzca identidad de una persona real sin consentimiento, ya que no se especifica el origen de los datos de entrenamiento.
- La calidad "medium" a 22 050 Hz puede resultar insuficiente para producción de audiolibros o doblaje profesional; para esos casos conviene evaluar voces "high" o modelos neuronales más grandes.
- No se han publicado evaluaciones subjetivas (MOS) ni comparativas oficiales, por lo que la calidad percibida debe validarse en el caso de uso concreto.
- El repositorio tiene pocas descargas y likes, lo que sugiere poca validación comunitaria; conviene probar el modelo antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brunodbarros/piper-tts-pt_BR-helena-medium
- Repositorio de Piper (motor): https://github.com/rhasspy/piper
- Muestra de audio: https://huggingface.co/brunodbarros/piper-tts-pt_BR-helena-medium/resolve/main/sample.wav
