# junkstage/kikiri-de

## Resumen

kikiri-de es un modelo de síntesis de voz (text-to-speech) en alemán, publicado por el autor junkstage, que sigue la arquitectura de Kokoro-82M y StyleTTS-2 y que, según la model card, se ha entrenado desde cero para alemán. El modelo cuenta con 81.126.738 parámetros y un repositorio de 0,7 GB en formato safetensors, y se distribuye con licencia Apache 2.0. Su pipeline declarado en el Hub es text-to-speech y su único idioma soportado es el alemán (código `de`).

El modelo resuelve la generación de voz sintética en alemán con un tamaño reducido, lo que facilita su despliegue en entornos con recursos limitados. Incluye dos voces empaquetadas, `Heinrich` y `Anna`, exportadas como vectores de estilo de 256 dimensiones (`voices/*.safetensors`) vinculados a un export concreto del modelo. La versión actual etiquetada como `v3.0` corresponde al export `epoch_0006` (paso 220.401) y se acompaña de un kit de inferencia propio, `kikiri-german-inference`, que aplica un marcado de agua inaudible con AudioSeal y etiqueta los WAV como generados por IA.

Su relevancia actual radica en dos factores: por un lado, es una alternativa ligera y de licencia permisiva para TTS en alemán, un idioma con menos oferta abierta de calidad que el inglés; por otro, incorpora de serie mecanismos de trazabilidad (marca de agua y metadatos) alineados con el artículo 50 del Reglamento de IA de la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M / StyleTTS-2 (según la model card) |
| Parametros totales | 81.126.738 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `voices/*.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de Kokoro-82M y StyleTTS-2, orientada a síntesis de voz con un codificador de estilo que condiciona la prosodia y el timbre mediante vectores de 256 dimensiones. Los pesos publicados en `model.safetensors` excluyen el codificador de estilo, de modo que no es posible crear voces nuevas a partir de este export; las voces disponibles (`Heinrich` y `Anna`) se distribuyen como ficheros independientes en `voices/` y están ligadas criptográficamente al export mediante el campo `source_model_sha256` de `info.json`. El `config.json` incluye además el `vocab_sha256` de la tabla de tokens de mideki.

Según la model card, el entrenamiento se realizó desde cero para alemán sobre el HUI-Audio-Corpus-German y datos sintéticos generados con Qwen-TTS. El modelo incorpora pesos de PL-BERT-de que se ajustaron durante el entrenamiento. No se especifican en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO. El export `v3.0` corresponde al checkpoint `epoch_0006`, en el paso 220.401, y el export anterior `v2.0` al `epoch_0004`, en el paso 120.120.

## Capacidades

- Síntesis de voz en alemán a partir de texto, con dos voces predefinidas (`Heinrich` y `Anna`).
- Condicionamiento de estilo mediante vectores de 256 dimensiones, lo que permite fijar timbre y prosodia por voz.
- Generación de audio con marca de agua inaudible AudioSeal cuando se utiliza el código de inferencia oficial `kikiri-german-inference`.
- Etiquetado automático de los ficheros WAV como generados por IA en los metadatos, conforme al artículo 50, apartado 2, del Reglamento de IA de la UE.
- Verificación de la marca de agua mediante el comando `kikiri detect`.
- Interfaz de línea de comandos (`kikiri say "texto" --voice Heinrich -o salida.wav`).
- No se documentan capacidades de clonación de voz, traducción, reconocimiento de emociones ni diálogo; el modelo es exclusivamente TTS.

## Casos de uso

- Locución de contenidos en alemán para vídeos, pódcast y audiolibros: el modelo genera voz a partir de texto con dos voces estables y un tamaño de 81 M de parámetros, adecuado para procesar guiones largos por lotes en hardware modesto.
- Atención al cliente y avisos automatizados: integrado en un sistema de mensajería o IVR, permite leer respuestas dinámicas en alemán con latencia baja gracias al reducido coste computacional del modelo.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para personas con discapacidad visual o dislexia, con la ventaja de que el marcado AudioSeal y los metadatos permiten distinguir el audio sintético del grabado.
- Generación de audios para formación y e-learning: creación de materiales narrados en alemán sin depender de servicios en la nube, lo que facilita el cumplimiento de requisitos de soberanía de datos.
- Prototipado de asistentes de voz y agentes conversacionales: el modelo sirve como capa TTS para pruebas de concepto en alemán antes de escalar a soluciones comerciales.
- Investigación en TTS y evaluación de marcas de agua: al ser un modelo pequeño, abierto y con AudioSeal integrado, resulta útil para estudiar detección de audio sintético y para comparar arquitecturas StyleTTS-2 en alemán.
- Doblaje y preproducción de contenidos audiovisuales: generación rápida de pistas de voz temporales para validar guiones antes de contratar locución humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 81 M de parámetros en safetensors (0,7 GB de repositorio), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo, cualquier GPU consumer con al menos 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna de gama media o baja, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: el autor proporciona el kit `kikiri-german-inference` (versión 0.9.0 con mideki 1.7.0 para `v3.0`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son el formato habitual para modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kikiri-de | 81.126.738 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (`junkstage/kikiri-de`) |
| Kokoro-82M | ~82 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (`hexgrad/Kokoro-82M`) |
| StyleTTS-2 | no disponible | no disponible | no disponible en esta ficha | MIT (según repositorio original) | GitHub / Hugging Face |
| Alternativas TTS en alemán | no disponible | no disponible | no disponible | variable | no disponible |

La comparación se limita a señalar que kikiri-de reutiliza la arquitectura de Kokoro-82M y StyleTTS-2, por lo que su tamaño es equivalente al de Kokoro-82M. No se dispone de datos de benchmarks que permitan comparar calidad subjetiva ni métricas objetivas (MOS, WER) frente a esas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con HUI-Audio-Corpus-German y datos sintéticos de Qwen-TTS, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: en TTS el riesgo se traduce en pronunciación incorrecta, prosodia anómala o artefactos en textos fuera del dominio de entrenamiento; no hay evaluación publicada.
- Limitaciones de contexto o idioma: el modelo solo soporta alemán (`de`); no se documenta comportamiento en otros idiomas ni en mezclas de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que quien utilice los pesos con código distinto al oficial es responsable de etiquetar la salida como generada por IA y de no eliminar ni eludir la marca de agua AudioSeal.
- Obligaciones regulatorias: quien publique voz generada debe identificarla como sintética, especialmente si imita a una persona real o un evento real (artículo 50, apartado 4, del Reglamento de IA de la UE).
- Uso responsable: la model card pide explícitamente no emplear el modelo para engañar, suplantar identidades o difundir desinformación.
- Caveat técnico: los pesos de `model.safetensors` no incluyen el codificador de estilo, por lo que no se pueden crear voces nuevas a partir de este export; las voces están ligadas a un export concreto y el código rechaza voces de otros exports.
- Versionado: los tags de versión (`v2.0`, `v3.0`) son inmutables y el código de inferencia carga siempre un tag fijo, lo que puede requerir actualizaciones manuales del código al cambiar de versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junkstage/kikiri-de
- Código de inferencia: https://github.com/ichDaheim/kikiri-german-inference
- AudioSeal (marca de agua): https://github.com/facebookresearch/audioseal
- Muestras de audio: https://huggingface.co/junkstage/kikiri-de/resolve/main/samples/heinrich.wav y https://huggingface.co/junkstage/kikiri-de/resolve/main/samples/anna.wav (y variantes `heinrich2.wav` a `heinrich7.wav`, `anna2.wav` a `anna7.wav` en la misma carpeta `samples/`)
