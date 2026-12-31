# medyas/Habibi-TTS-TUN

## Resumen

Habibi-TTS-TUN es un modelo de síntesis de voz (text-to-speech) especializado en derja tunecina, desarrollado por el usuario medyas y publicado en Hugging Face. Se trata de un ajuste fino de Habibi-TTS (modelo argelino de SWivid), orientado a resolver una carencia concreta: los sistemas TTS entrenados en árabe estándar pronuncian el dialecto tunecino como si fuera árabe fusha, perdiendo las particularidades fonéticas y el uso real del habla cotidiana, incluidas las mezclas con francés.

El modelo emplea la arquitectura F5-TTS v1 Base (transformer de difusión con flow matching, de 1.024 dimensiones, 22 capas y 16 cabezas de atención) y se ha entrenado sobre aproximadamente 32,5 horas de audio tunecino. Ofrece clonación de voz zero-shot a partir de un clip de 5 a 15 segundos, sin necesidad de entrenamiento adicional, y acepta texto mixto en escritura árabe y latina, lo cual encaja con la forma en que los hablantes de derja escriben realmente.

Su relevancia radica en cubrir un nicho lingüístico poco atendido por los TTS comerciales: el dialecto tunecino con code-switching árabe-francés-inglés, con pesos abiertos bajo licencia Apache 2.0 y en formato estándar que permite seguir entrenando o integrarse en aplicaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS v1 Base (transformer de difusion con flow matching, 1024 dimensiones, 22 capas, 16 cabezas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa) |
| Idiomas soportados | aeb (derja tunecina), ar (arabe), fr (frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model_final.safetensors), PyTorch checkpoint (model_last.pt) y vocab.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS v1 Base, un transformer de difusion con objetivo de flow matching, configurado con 1024 dimensiones de modelo, 22 capas y 16 cabezas de atencion. La frecuencia de muestreo de salida es de 24 kHz. Se trata de un ajuste fino del modelo Habibi-TTS de SWivid, orientado inicialmente al dialecto argelino, sobre el cual se ha especializado para derja tunecina.

El entrenamiento se realizo sobre aproximadamente 32,5 horas de audio tunecino durante 50 epocas con una tasa de aprendizaje de 1e-5. Las fuentes de datos incluyen TEDx en tunecino (Hediske/tedxtn-tunisian-segmented), los conjuntos Tunisian_dataset_STT-TTS y su version filtrada de 15 s (Arbi-Houssem), y Tunisian_MSA (deepdml). El repositorio incluye model_last.pt para continuar el entrenamiento con datos propios, y materials de benchmark y scripts de evaluacion.

## Capacidades

- Sintesis de voz (text-to-speech) en derja tunecina con escritura mixta arabe-latina (por ejemplo, mezclando arabe con palabras francesas o inglesas en la misma frase).
- Clonacion de voz zero-shot a partir de un clip de 5 a 15 segundos y su transcripcion exacta, sin entrenamiento adicional.
- Manejo de code-switching: acepta texto con caracteres arabes y latinos en la misma oracion.
- Salida de audio a 24 kHz controlable en velocidad (parametro speed) y con ajuste de pasos de generacion (nfe_step) y fuerza CFG (cfg_strength).
- Capacidad multilingue en los idiomas aeb, ar y fr.
- Reutilizacion para fine-tuning posterior gracias a la inclusion de pesosa y checkpoint intermedio.

## Casos de uso

- Asistentes de voz y agentes telefonicos en derja tunecina: el modelo permite generar respuestas habladas en el dialecto local a partir de texto, con una voz clonada de un locutor concreto, algo util para atencion al cliente o IVRs destinados a usuarios que hablan derja cotidianamente.
- Version en audio de articulos, noticias o lecciones: se puede leer contenido escrito en derja con una voz natural y clonable, manteniendo el registro dialectal y las palabras francesas presentes en el texto original.
- Voces para videojuegos, videos y contenido audiovisual: la clonacion zero-shot permite asignar voces distintas a personajes o narradores generando audio a partir de guiones con texto mixto arabe-latino.
- Ayudas a la lectura para personas con dificultades lectoras: el modelo puede convertir textos en derja a voz, empleando una voz clonada del propio usuario si se dispone de un clip de referencia.
- Localizacion de contenidos existentes: traduccion y doblaje al dialecto tunecino de guiones previamente en arabe estandar, con colocacion de voces y pronunciacion especifica.
- Investigacion linguistica y preservacion dialectal: generacion de muestras controladas de derja tunecina para estudios de pronunciacion, inteligibilidad o para construir corpus sinteticos de evaluacion.

## Benchmarks y rendimiento

Evaluado sobre 21 frases de prueba. La metrica de error se calcula transcribiendo el audio con reconocedores Whisper (uno para derja pura, uno para code-switching con ingles, Whisper large-v3 para frances) y comparando con el texto original. La similitud de voz es la similitud coseno entre embeddings de hablante WavLM del clip de referencia y la salida.

| Frases | n | Error de caracteres ↓ | Error de palabra ↓ | Similitud de voz ↑ |
|---|---:|---:|---:|---:|
| Derja pura | 6 | 0.155 | 0.501 | 0.921 |
| Derja + frances | 6 | 0.441 | 0.621 | 0.910 |
| Derja + ingles | 5 | 0.509 | 0.714 | 0.895 |
| Derja + frances + ingles | 4 | 0.639 | 0.845 | 0.904 |

Nota del autor: las cifras de error de palabra deben leerse con cautela porque la derja no tiene ortografia fija y los reconocedores suelen responder en arabe estandar; la prueba es pequena y no se ha realizado panel de escucha humano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se sirve en precision completa (safetensors sin cuantizar) y el tamano del repositorio es de 4,8 GB.
- GPU recomendadas: el autor indica que el codigo de ejemplo se ejecuto en una unica GPU, pero no especifica el modelo exacto.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; con un peso de ~4,8 GB en precision completa, es probable que quepa en GPUs de consumo con VRAM suficiente para F5-TTS v1 Base, pero el dato no esta confirmado en la informacion facilitada.
- Opciones de despliegue: libreria f5-tts (version 1.1.20 en el ejemplo), con inferencia via `F5TTS.infer()`. No se mencionan opciones como vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en derja | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Habibi-TTS-TUN | TTS F5-TTS v1 Base | no disponible | no disponible | 0.155 CER derja pura, 0.921 similitud de voz | Apache 2.0 | Hugging Face |
| SWivid/Habibi-TTS (base argelino) | TTS F5-TTS | no disponible | no disponible | no disponible (dialecto argelino) | no disponible | Hugging Face |
| Otros modelos TTS en arabe estandar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos del modelo base Habibi-TTS, del cual parte este ajuste. No hay benchmarks de otros TTS en derja tunecina en la informacion proporcionada.

## Limitaciones y advertencias

- La derja pura funciona claramente mejor que las frases con code-switching; a medida que aumenta el frances o el ingles en el texto, aumentan los errores (CER llega a 0.639 en mezcla de los tres idiomas).
- El modelo a veces cae en arabe estandar en lugar de mantener la derja.
- Los errores de palabra medidos son altos porque la ortografia de la derja no esta normalizada y los reconocedores puntuan contra arabe estandar; la calidad percibida puede ser mejor que las cifras sugieren.
- La evaluacion se limito a 21 frases y no se realizo validacion con oyentes humanos, por lo que los resultados deben considerarse preliminares.
- Se recomienda escribir numeros y abreviaturas como palabras completas.
- La pronunciacion tiende a contagiarse del acento del audio de referencia: si la referencia es de un hablante no tunecino, el resultado puede perder autenticidad.
- El modelo depende de f5-tts 1.1.20 y de cargar explicitamente `model="F5TTS_v1_Base"`; usar versiones antiguas o F5TTS_Base no da errores visibles pero la salida no es aún audible.
- Licencia Apache 2.0: uso comercial permitido con atribucion. El autor recomienda solo clonar voces con consentimiento de la persona y declarar que el audio es generado.

## Enlaces

- Hugging Face: https://huggingface.co/medyas/Habibi-TTS-TUN
- Modelo base: https://huggingface.co/SWivid/Habibi-TTS
- Dataset TEDx en tunecino: https://huggingface.co/datasets/Hediske/tedxtn-tunisian-segmented
- Dataset Tunisian_dataset_STT-TTS: https://huggingface.co/datasets/Arbi-Houssem/Tunisian_dataset_STT-TTS
- Dataset Tunisian_dataset_STT-TTS15s_filtred1.0: https://huggingface.co/datasets/Arbi-Houssem/Tunisian_dataset_STT-TTS15s_filtred1.0
- Dataset Tunisian_MSA: https://huggingface.co/datasets/deepdml/Tunisian_MSA
- Repositorio de la libreria f5-tts en PyPI: f5-tts==1.1.20 (no se proporciona URL en la informacion disponible)
