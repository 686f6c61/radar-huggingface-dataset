# google/magenta-realtime-3

## Resumen

Magenta RealTime 3 es un modelo abierto de generación musical de Google DeepMind disenado para acompanamiento musical en tiempo real y en dispositivo. A diferencia de sus predecesores Magenta RealTime 1 y 2, que generaban flujos de audio musical a partir de indicaciones de estilo, esta tercera version se centra en producir acompanamiento musical sincronizado y reactivo, guiado por entrada de audio en vivo. El modelo esta publicado en Hugging Face bajo licencia CC-BY-4.0 para los pesos y Apache 2.0 para el codigo.

El sistema combina tres componentes: SpectroStream (codec de audio que codifica la pista de entrada en tokens y decodifica la salida a estereo de 48 kHz), MusicCoCa (que proyecta indicaciones de texto o audio en un espacio de embedding conjunto) y un transformer encoder-decoder de 2,3 mil millones de parametros con arquitectura de streaming. El modelo opera a 25 Hz de frame de codec y produce 12 tokens RVQ por frame, lo que equivale a 40 ms de audio estereo a 48 kHz tras la decodificacion.

Su relevancia actual radica en que aborda el acompanamiento musical interactivo en tiempo real con latencia baja, algo poco comun en modelos generativos de musica, y esta empaquetado en formato TFLite para inferencia en dispositivo. El campo receptivo maximo es de 40 segundos de contexto para entradas pasadas y 20 segundos de historial para salidas pasadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder en streaming (encoder de 10 capas y 3072 dims, decoder temporal de 10 capas y 3072 dims, decoder de profundidad de 6 capas y 1024 dims) |
| Parametros totales | 2,3 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40 s de contexto de entrada y 20 s de historial de salida; atencion con ventana de 50 frames (2 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 para pesos; Apache 2.0 para codigo |
| Formato de pesos | TFLite (tag tflite); repo de 13,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder orientado a streaming. El encoder (10 capas, 3072 dims) lee el flujo de condicionamiento compuesto por tokens de audio de entrada (8 niveles RVQ de SpectroStream), tokens de estilo MusicCoCa (12 tokens), el rol objetivo y los tokens de guia. El decoder temporal (10 capas, 3072 dims) atiende a su propia salida pasada y, mediante atencion cruzada, al encoder. El decoder de profundidad (6 capas, 1024 dims) genera los 12 tokens RVQ de cada frame de salida. Las capas de atencion (self y cross) del encoder y del decoder temporal miran hacia atras 50 frames, es decir, 2 segundos.

El condicionamiento incluye un rol objetivo seleccionable entre `bass`, `drums`, `other`, `bass+drums`, `bass+other`, `drums+other`, `bass+drums+other` o enmascarado, y tokens de guia con rangos concretos: estilo en [−1, 4] con pasos de 0,2, audio de entrada en [0, 2] con pasos de 0,1 y rol en [−1, 4] con pasos de 0,2. Los parametros de muestreo recomendados son temperatura 1,0, top-k 30 y guias de 1,4 (estilo), 0,6 (audio de entrada) y 3,6 (rol). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de audio musical en tiempo real: produce un flujo continuo de audio estereo a 48 kHz a 25 frames por segundo.
- Acompanamiento musical sincronizado y reactivo guiado por audio de entrada en vivo.
- Control por rol instrumental: permite seleccionar que instrumentos o combinaciones genera el acompanamiento.
- Condicionamiento por estilo mediante texto (por ejemplo, "flute") o mediante ejemplo de audio, a traves de MusicCoCa.
- Control fino mediante tokens de guia de estilo, de audio de entrada y de rol con rangos y pasos definidos.
- Conversion audio-a-audio y generacion texto-a-audio (tags del modelo).
- Inferencia en dispositivo mediante formato TFLite.
- Capacidades multilingues: no disponible (el modelo opera sobre audio, no sobre texto).

## Casos de uso

- Interpretacion musical en vivo: el modelo genera acompanamiento sincronizado en tiempo real a partir del audio del interprete, permitiendo improvisacion controlada mediante embeddings de estilo y audio en vivo.
- Creacion musical accesible y musicoterapia: personas con discapacidades o sin formacion instrumental pueden participar en sesiones de jam o crear musica en solitario con acompanamiento generado automaticamente.
- Aplicaciones de acompanamiento en dispositivo: al estar en formato TFLite, puede integrarse en apps moviles o de escritorio que generen acompanamiento sin depender de la nube, reduciendo latencia y preservando la privacidad del audio.
- Herramientas de practica musical: un estudiante toca un instrumento y el modelo genera bajo, bateria u otras partes sincronizadas, actuando como banda de practica personal.
- Prototipado rapido en produccion musical: compositores pueden generar pistas de acompanamiento condicionadas por estilo de texto o audio para iterar ideas antes de grabar instrumentos reales.
- Investigacion en transferencia de aprendizaje: los investigadores pueden reutilizar las representaciones de MusicCoCa y Magenta RealTime para tareas downstream de musica.
- Instalaciones interactivas y arte sonoro: el modelo puede responder en tiempo real a senales de audio del entorno, generando acompanamiento reactivo en instalaciones o performances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo de pesos ocupa 13,7 GB, lo que da una referencia del orden de magnitud del modelo en precision completa.
- GPU recomendadas: no disponible. El modelo se distribuye en TFLite, orientado a inferencia en dispositivo, por lo que el despliegue tipico no depende de GPU de centro de datos.
- Cabe en GPU de consumo: no disponible como dato confirmado; el formato TFLite sugiere despliegue en movil o edge, pero no se detallan requisitos de memoria.
- Opciones de despliegue: TFLite (formato publicado) y la libreria `magenta-realtime-3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput estimados: el modelo opera a 25 Hz de frame de codec (40 ms por frame de audio generado) en modo streaming, pero no se publican cifras de latencia extremo a extremo ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 3 | 2,3 B (LLM) | 40 s entrada / 20 s salida | Acompanamiento en tiempo real guiado por audio | CC-BY-4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face, TFLite |
| Magenta RealTime 1 | no disponible | no disponible | Generacion musical en tiempo real | no disponible en esta ficha | Hugging Face |
| Magenta RealTime 2 | no disponible | no disponible | Generacion musical en tiempo real | no disponible en esta ficha | Hugging Face |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni rendimiento de Magenta RealTime 1 y 2 mas alla de que son predecesores del modelo. No se identifican otros modelos comparables de acompanamiento musical en tiempo real en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo musical, puede reflejar sesgos de estilo y genero presentes en los datos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede generar audio musical incoherente o no sincronizado fuera de las condiciones de uso previstas.
- Limitaciones de contexto: la atencion mira solo 2 segundos hacia atras y el campo receptivo maximo es de 40 s de entrada y 20 s de salida, lo que limita la coherencia en piezas largas.
- Limitaciones de idioma: el modelo no procesa texto multilingue de forma general; el condicionamiento por texto se limita a indicaciones de estilo.
- Restricciones de licencia: los pesos son CC-BY-4.0 (requiere atribucion) y el codigo Apache 2.0; los terminos de uso prohiben generar contenido que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Responsabilidad sobre las salidas: Google no reclama derechos sobre las salidas, pero el usuario es el unico responsable de su uso y distribucion.
- Caveat para produccion: no se publican cifras de latencia, throughput ni requisitos de memoria, lo que dificulta dimensionar despliegues; el formato TFLite limita las opciones de servido en comparacion con pesos safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/google/magenta-realtime-3
- Pagina de inicio: https://magenta.withgoogle.com/mrt3
- Blog: https://magenta.withgoogle.com/magenta-realtime-3
- Repositorio: https://github.com/magenta/magenta-realtime
- Guia audio-a-audio: https://github.com/magenta/magenta-realtime/blob/main/docs/audio_to_audio.md
- Paper live music model: https://arxiv.org/abs/2508.04651
- Paper SpectroStream: https://arxiv.org/abs/2508.05207
- Paper MusicCoCa (Yu+ 22): https://arxiv.org/abs/2205.01917
- Paper MusicCoCa (Huang+ 22): https://arxiv.org/abs/2208.12415
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Licencia Apache 2.0: https://github.com/magenta/magenta-realtime/blob/main/LICENSE
