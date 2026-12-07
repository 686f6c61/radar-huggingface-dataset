# aloudreader/qwen3-tts-0.6b-uk-styles

## Resumen

Qwen3-TTS 0.6B Ukrainian es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base, desarrollado por el equipo de Alibaba Qwen y adaptado al ucraniano por el usuario aloudreader. Resuelve un problema concreto: el modelo base no dispone de identificador de idioma para ucraniano y su calidad en esa lengua es deficiente (19,4 % de WER), mientras que este ajuste reduce el error a 3,8 % segun la evaluacion del autor con Whisper large-v3-turbo.

El modelo anade tres capacidades sobre el base: clonacion de voz en contexto a partir de una referencia de 5-10 segundos junto con su transcripcion exacta, respeto de las marcas de acentuacion (U+0301 tras la vocal tonica) y control de estilo mediante un bloque de instrucciones con 40 estilos de habla (happy, sad, angry, whispering, laughing y variantes "slightly ").

Se trata de un modelo de sintesis de voz (text-to-speech) de 914,6 millones de parametros reales en safetensors, con licencia Apache 2.0 y un repositorio de 2,5 GB. Es relevante para desarrolladores que necesiten TTS ucraniano de calidad con control emocional y clonacion de voz, un nicho con pocas alternativas abiertas y de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de sintesis de voz basado en transformer, variante 12 Hz); detalles internos no disponibles |
| Parametros totales | 914.643.008 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (entrenado bajo el identificador de idioma "russian" porque Qwen3-TTS no tiene id de ucraniano); acepta referencias en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del Qwen3-TTS-12Hz-0.6B-Base, manteniendo el diseno de clonacion de voz en contexto: se concatenan el texto de referencia, los codigos de referencia y el texto objetivo, con identificador de idioma y modo no streaming. El estilo de habla se inyecta en el bloque de instrucciones del modelo. El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 2e-5.

El autor incorpora dos perdidas hinge contrafactuales: alterar la marca de acentuacion de una palabra o sustituir la instruccion de estilo debe reducir la verosimilitud del audio real en al menos 5 nats. Ademas, senala que el script upstream sft_12hz.py requiere dos correcciones (proyeccion de texto para 0.6B y alineacion de etiquetas, PR upstream #278). El corpus de entrenamiento consta de 17.100 clips recortados a voz: Basis Global Emotions uk-UA (hablantes reales, 38 estilos de direccion y dos intensidades, dos veces), skypro1111/ukrainian_emotional_dataset (dos voces sinteticas, 13 estilos, CC BY 4.0) y la voz OpenTTS "mykyta" (3.000 clips neutros con marcas de acentuacion, Apache 2.0).

## Capacidades

- Sintesis de voz en ucraniano con calidad medida de 3,8 % WER y UTMOS aproximado de 4,05.
- Clonacion de voz en contexto a partir de un clip de referencia de 5-10 segundos y su transcripcion exacta.
- Respeto de marcas de acentuacion (U+0301 tras la vocal tonica); las palabras sin marca reciben acentuacion inferida por el modelo.
- Control de 40 estilos de habla mediante bloque de instrucciones (happy, sad, angry, whispering, laughing, afraid, crying, screaming, entre otros) y variantes de intensidad "slightly ".
- Acepta referencias de audio en ingles con su transcripcion en ingles.
- Generacion en modo no streaming, que es el layout de entrenamiento.
- Sensibilidad al estilo verificada: el audio real se vuelve mucho menos probable sin instruccion (99 % de los clips) o con otro estilo (88 %).

## Casos de uso

- Audiolibros y narracion en ucraniano: el modelo permite asignar estilos emocionales por pasaje y clonar una voz de narrador concreta a partir de una muestra corta, manteniendo coherencia de timbre en textos largos.
- Doblaje y localizacion de contenido: clonacion de la voz del actor original con su transcripcion para generar versiones ucranianas de videos, con control de estilo para igualar la emocion de la escena.
- Asistentes de voz y agentes conversacionales: integracion en pipelines de TTS para respuestas habladas en ucraniano, con estilos como whispering para contextos nocturnos o happy para interacciones positivas.
- Accesibilidad y lectores de pantalla: sintesis de alta inteligibilidad (3,8 % WER) para convertir texto en audio para personas con discapacidad visual, respetando la acentuacion correcta del ucraniano.
- Prototipado de videojuegos y personajes: generacion de voces de personajes con estilos diferenciados (angry, sad, laughing) sin necesidad de grabaciones extensas, usando clips de referencia cortos.
- Investigacion en TTS y evaluacion de modelos: base para experimentos de clonacion de voz y control emocional en lenguas eslavas, con licencia Apache 2.0 que facilita la reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 24 frases de prueba en ucraniano, evaluados con Whisper large-v3-turbo:

| Modelo | WER | UTMOS |
|---|---|---|
| Este modelo (fine-tune ucraniano) | 3,8 % | ≈ 4,05 |
| Qwen3-TTS-0.6B-Base sin ajuste (texto ucraniano) | 19,4 % | 4,14 |

Sensibilidad al estilo (evaluacion teacher-forced sobre clips con estilo no vistos): el audio real se vuelve mucho menos probable sin instruccion (99 % de los clips) o con otro estilo (88 %). Los estilos raros (afraid, crying, screaming) terminan con el texto y su longitud de salida es de 0,86-1,43 veces la lectura sin estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 914,6 millones de parametros en bfloat16 el modelo ocupa aproximadamente 1,8 GB de pesos, por lo que se estima un consumo moderado (no confirmado por el autor).
- GPU recomendadas: el ejemplo de uso del autor emplea `device_map="cuda:0"` con `dtype=torch.bfloat16` y atencion SDPA; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B (clase de modelos que suele caber en tarjetas de 8-12 GB), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la libreria `qwen-tts` (`Qwen3TTSModel.from_pretrained`), con `attn_implementation="sdpa"` y modo no streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (ucraniano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (qwen3-tts-0.6b-uk-styles) | 914,6 M | no disponible | 3,8 % | Apache 2.0 | Hugging Face |
| Qwen3-TTS-0.6B-Base | 0,6 B (nominal) | no disponible | 19,4 % | Apache 2.0 | Hugging Face |
| Otros TTS ucranianos abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base. No se dispone de datos de benchmarks de alternativas TTS ucranianas para una comparativa completa.

## Limitaciones y advertencias

- El identificador de idioma debe ser `language="russian"` porque Qwen3-TTS no tiene id de ucraniano; usar otro valor puede degradar la salida.
- La transcripcion de referencia debe coincidir exactamente con el clip; una transcripcion erronea provoca que el modelo "arrastre" restos de la voz de referencia.
- El modo de entrenamiento es no streaming (`non_streaming_mode=True`); no se garantiza calidad en streaming.
- El UTMOS del modelo (≈ 4,05) es ligeramente inferior al del base (4,14), aunque el WER mejora drasticamente.
- Los estilos raros (afraid, crying, screaming) alteran la longitud de salida (0,86-1,43 veces), lo que puede complicar la sincronizacion en produccion.
- Riesgo de alucinacion y artefactos en textos fuera de dominio o con acentuacion ambigua; no hay evaluacion publicada fuera del conjunto de 24 frases.
- Restricciones de uso del autor: prohibido suplantar a personas o hacer clones identificables como participantes del dataset Basis Global Emotions; clonar solo voces sobre las que se tenga derecho.
- Sesgos: el corpus incluye voces sinteticas y un unico hablante OpenTTS ("mykyta"), lo que puede limitar la diversidad de timbres clonables.
- No hay datos publicados sobre cuantizacion, latencia ni consumo de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloudreader/qwen3-tts-0.6b-uk-styles
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset Basis Global Emotions: https://huggingface.co/datasets/basis-ai/basis-global-emotions
- Dataset skypro1111/ukrainian_emotional_dataset: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
- Libreria qwen-tts: pip install qwen-tts (no se proporciona URL adicional)
- PR upstream #278 de sft_12hz.py: no disponible como URL en la informacion proporcionada
