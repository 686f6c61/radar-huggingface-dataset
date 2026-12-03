# Jay2500/whisper-small-ceb-lora

## Resumen

whisper-small-ceb-lora es un ajuste fino mediante LoRA del modelo openai/whisper-small, desarrollado por el usuario Jay2500, orientado al reconocimiento automatico del habla (ASR) en cebuano con mezcla de codigo (code-switching) hacia filipino e ingles. El problema que aborda es la ausencia de soporte nativo del cebuano en la familia Whisper: al no existir un token de idioma especifico, el autor reutiliza el token javanes (`jw`) como identificador fijo para entrenar y decodificar todo el contenido cebuano.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper small, con 241,7 millones de parametros totales, y se distribuye con los pesos fusionados (adaptador LoRA ya integrado en los pesos base), ademas del adaptador aislado y una conversion a formato ggml para whisper.cpp y whisper.rn. La licencia es Apache 2.0 y el repositorio ocupa 3,8 GB.

Su relevancia es acotada pero concreta: demuestra una reduccion drastica del WER en cebuano (de 65,7 % en zero-shot a 20,0 % tras el ajuste) manteniendo resultados razonables en filipino e ingles, lo que lo convierte en una pieza util para transcripcion de audio filipino multilingue en entornos con recursos limitados. No obstante, el propio autor advierte de que no se ha entrenado con datos reales de code-switching, sino con concatenaciones artificiales de clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con adaptador LoRA fusionado |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ggml; no se detallan variantes cuantizadas) |
| Idiomas soportados | ceb (cebuano), fil (filipino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados y adaptador LoRA), ggml (`ggml-small-ceb.bin`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper small: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con 241,7 millones de parametros en total. Sobre esta base se aplico un ajuste fino con LoRA (Low-Rank Adaptation), cuyos pesos se han fusionado posteriormente en los pesos principales, de modo que el repositorio principal ya contiene el modelo completo listo para inferencia sin necesidad de cargar el adaptador por separado.

El entrenamiento utilizo el dataset google/fleurs en sus subconjuntos ceb_ph, fil_ph y en_us, complementado con utterances mixtas construidas artificialmente mediante la concatenacion de clips de cebuano con clips de filipino o ingles, limitando el contenido no cebuano a un maximo del 40 %. El autor indica explicitamente que no se emplearon datos reales de code-switching. Una decision tecnica clave es el uso fijo del token de idioma javanes (`jw`) para todas las muestras, incluidos los clips de filipino e ingles, de forma que el modelo inserta esas palabras dentro de una oracion cebuana; la decodificacion debe realizarse siempre con `language="jw"` y nunca con deteccion automatica. No se documentan detalles sobre RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cebuano, con transcripcion de palabras filipinas e inglesas incrustadas en el discurso cebuano.
- Transcripcion de audio en filipino e ingles, aunque el token de idioma empleado sea siempre `jw`.
- Manejo de utterances con mezcla de codigo, entrenado sobre concatenaciones artificiales de clips.
- Generacion de transcripciones con marcas de tiempo propias de la familia Whisper (capacidad heredada del modelo base).
- Conversion a ggml para inferencia en whisper.cpp y whisper.rn, lo que permite despliegue en dispositivos moviles y entornos nativos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio mas alla del propio ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de entrevistas y encuestas en cebuano: el modelo reduce el WER al 20,0 % en cebuano frente al 65,7 % del Whisper small original, lo que lo hace viable para digitalizar grabaciones de campo en proyectos de investigacion social o linguistica en Filipinas.
- Subtitulado de contenido audiovisual regional: con un WER del 9,2 % en ingles y del 20,8 % en filipino, sirve para generar subtitulos de videos donde los hablantes alternan cebuano con terminos ingleses o filipinos.
- Atencion al cliente en centros de contacto filipinos: permite transcribir llamadas de soporte en las que el agente mezcla cebuano, filipino e ingles, alimentando sistemas de analisis de calidad o busqueda sobre transcripciones.
- Despliegue en dispositivos moviles: la conversion `ggml-small-ceb.bin` permite ejecutar el modelo con whisper.cpp o whisper.rn en telefonos y equipos sin GPU dedicada, util para aplicaciones de dictado o notas de voz offline.
- Investigacion linguistica sobre code-switching: al estar entrenado con un token fijo (`jw`), facilita experimentos controlados sobre como un modelo ASR monolingue maneja prestamos lexicos, aunque el autor advierte de la limitacion de los datos sinteticos.
- Archivado y busqueda de audio en bibliotecas digitales: la transcripcion de archivos de audio historicos o comunitarios en cebuano permite indexarlos y hacerlos consultables mediante busqueda textual.
- Prototipado rapido de pipelines ASR multilingues: al ser un modelo pequeno (241,7 M de parametros) con licencia Apache 2.0, se puede integrar en pruebas de concepto de transcripcion sin costes de licencia.

## Benchmarks y rendimiento

Resultados de WER (%) publicados en la model card, con 300 utterances de test por idioma:

| Conjunto de test | WER zero-shot (%) | WER con LoRA (%) |
|---|---|---|
| Cebuano | 65,7 | 20,0 |
| Filipino | 53,9 | 20,8 |
| Ingles | 50,8 | 9,2 |
| Mixto (concatenado) | 67,9 | 18,6 |

El zero-shot corresponde al Whisper small original decodificado con el token `jw`. El autor senala ademas una linea base con el token de tagalo en zero-shot para cebuano: 50,9 % de WER. El conjunto mixto se construye uniendo clips solo en sus fronteras, por lo que resulta mas facil que el code-switching real. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241,7 M de parametros, los pesos en fp32 ocupan aproximadamente 1 GB, por lo que la inferencia en GPU es viable con menos de 2 GB de VRAM en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU mediante whisper.cpp.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (pesos safetensors fusionados), whisper.cpp y whisper.rn mediante `ggml-small-ceb.bin`; no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER cebuano (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-ceb-lora | 241,7 M | ceb, fil, en | 20,0 (con LoRA) | apache-2.0 | Hugging Face, ggml |
| openai/whisper-small | 241,7 M | multilingue (sin cebuano nativo) | 65,7 (zero-shot con `jw`) | apache-2.0 | Hugging Face, whisper.cpp |
| Whisper small con token tagalo (zero-shot) | 241,7 M | multilingue | 50,9 | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de decodificacion con token tagalo, ya que no se dispone de informacion sobre otros ajustes especificos para cebuano en la documentacion proporcionada.

## Limitaciones y advertencias

- Ausencia de datos reales de code-switching: el entrenamiento uso concatenaciones artificiales de clips, por lo que el rendimiento en conversaciones con mezcla real de idiomas puede ser peor que el 18,6 % de WER reportado en el conjunto mixto sintetico.
- Dependencia del token `jw`: es obligatorio decodificar con `language="jw"`; el uso de deteccion automatica de idioma o de otros tokens produce resultados degradados.
- El cebuano no es un idioma nativo de Whisper, por lo que el modelo lo trata como si fuera javanes, lo que puede introducir sesgos en la tokenizacion y en palabras poco frecuentes.
- WER del 20 % en cebuano y filipino sigue siendo alto para aplicaciones de transcripcion literal que requieran precision casi perfecta.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de silencio o audio con ruido.
- El conjunto de test es reducido (300 utterances por idioma) y no se documenta la variabilidad estadistica de las metricas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a FLEURS.
- El repositorio tiene muy poca traccion (38 descargas, 0 likes) y no se documentan procesos de validacion externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jay2500/whisper-small-ceb-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio whisper.rn: https://github.com/mybigday/whisper.rn
