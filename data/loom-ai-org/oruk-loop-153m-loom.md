# loom-ai-org/oruk-loop-153m-loom

## Resumen

Oruk-loop-153M es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por Oruk AI, distribuido en formato GGUF especificamente para el runtime loom.cpp. Se trata de una destilacion del modelo Qwen3-ASR-1.7B en una arquitectura de bloques recurrentes: un unico bloque de encoder ejecutado 24 veces y un unico bloque de decoder ejecutado 28 veces, cada profundidad con su propio adaptador de bajo rango. Esta publicacion concreta, alojada bajo la organizacion loom-ai-org, es una exportacion de los pesos originales al formato autodescriptivo de loom.cpp, que incluye topologias de grafo, tokenizador y script de control embebidos.

El modelo resuelve el problema de ejecutar ASR de calidad cercana a un modelo de 1.7B con una huella de parametros mucho menor (200 millones en el fichero exportado, frente a los 153 millones del checkpoint original), manteniendo el coste aritmetico del profesor por el esquema de reutilizacion de capas. Es relevante para desarrolladores que quieran desplegar transcripcion en ingles con un solo fichero GGUF y la libreria loom-py, sin depender de stacks de transformers.

La informacion disponible es limitada: la model card documenta el uso, las limitaciones y los ficheros, pero no incluye datos de entrenamiento detallados ni benchmarks comparativos mas alla del WER reportado sobre 73 clips de LibriSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques recurrentes (1 bloque encoder x 24 ejecuciones, 1 bloque decoder x 28 ejecuciones, adaptadores de bajo rango por profundidad) |
| Parametros totales | 200.032.479 (fichero exportado; el checkpoint base declara 153M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentacion de audio en piezas de maximo 30 s) |
| Tipos de cuantizacion | F32 y Q8_0 |
| Idiomas soportados | Ingles (unico idioma, forzado en el prompt) |
| Licencia | PolyForm Small Business 1.0.0 o PolyForm Noncommercial 1.0.0 (a eleccion) |
| Formato de pesos | GGUF (autodescriptivo, con grafo, tokenizador y driver embebidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B y se destila en una estructura de bucle: una sola capa de encoder se aplica 24 veces y una sola capa de decoder 28 veces, cada iteracion con un adaptador de bajo rango propio que diferencia el comportamiento por profundidad. Este esquema reduce el numero de matrices unicas almacenadas sin reducir el numero de operaciones por fotograma, ya que cada frame atraviesa las 24 capas de encoder y las 28 de decoder a la anchura del profesor. El resultado es un modelo pequeno en disco pero con coste aritmetico proximo al de Qwen3-ASR-1.7B.

El fichero exportado contiene 200 millones de parametros frente a los 153 millones del checkpoint original porque la tabla de tokens, factorizada en el checkpoint, se almacena como las 36.974 filas que produce al multiplicarse, y los identificadores de token se renumeran a esas filas. El vocabulario del fichero es por tanto de 36.974 tokens, no los 151.936 de Qwen. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La decodificacion es greedy y el modelo conserva mayusculas y puntuacion del profesor.

## Capacidades

- Transcripcion de voz a texto en ingles, con salida que incluye mayusculas y puntuacion.
- Procesamiento de audio mono a 16 kHz como lista de floats.
- Streaming: permite empujar audio por fragmentos y leer la transcripcion a medida que crece, con indicacion de si el texto previo se ha revisado.
- Segmentacion automatica de audio largo en piezas de maximo 30 s, cada una terminada en los 100 ms mas silenciosos de sus ultimos 5 s, decodificadas una a una y unidas con espacios.
- Limite de tokens por pieza: min(448, 10 por segundo + 24).
- Sin soporte de argumento de idioma: el prompt fija "language English" y cualquier parametro de idioma se ignora.
- Sin marcas de tiempo: el campo de segmentos devuelve un unico tramo que cubre todo el clip.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo procesa audio mono a 16 kHz y segmenta clips largos en piezas de 30 s, lo que permite transcribir grabaciones de duracion media con un solo fichero GGUF y la API de alto nivel de loom-py.
- Subtitulado por lotes de contenido en ingles: al conservar mayusculas y puntuacion del profesor, la salida requiere menos postprocesado para generar subtitulos legibles, aunque sin marcas de tiempo por segmento.
- Dictado en aplicaciones de escritorio: con el fichero Q8_0 de 243 MB y un pico de memoria de 669 MB en un clip de 11 s, cabe en equipos de gama consumer y puede integrarse en herramientas de escritorio que transcriban en local.
- Prototipado de asistentes de voz: la API de streaming permite alimentar audio desde un microfono segundo a segundo y mostrar la transcripcion en crecimiento, util para interfaces conversacionales en tiempo real.
- Investigacion en destilacion y arquitecturas recurrentes: el modelo sirve como caso de estudio de un esquema de bucle con adaptadores de bajo rango aplicado a ASR, con dos precisiones comparables y WER documentado.
- Evaluacion de runtimes alternativos: al ser una exportacion autodescriptiva de loom.cpp, permite probar el motor y su driver embebido frente a stacks basados en transformers en tareas de ASR en ingles.
- Procesamiento de audio en entornos con recursos limitados: la version Q8_0 reduce el peso a 243 MB y aproximadamente la mitad de memoria frente a F32, adecuada para dispositivos con poca RAM.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son el WER sobre 73 clips de LibriSpeech y el rendimiento medido en CPU:

| Metrica | F32 | Q8_0 |
|---|---|---|
| WER en 73 clips de LibriSpeech | 5,13 % | 5,39 % |
| Transcripciones identicas a F32 | referencia | 69 de 73 |
| Tamano del fichero | 802 MB | 243 MB |
| Memoria pico en clip de 11 s | 1,35 GB | 669 MB |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/RAM estimada: 1,35 GB de pico en F32 y 669 MB en Q8_0 para un clip de 11 s.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU.
- Cabe en GPU consumer: no hay datos especificos, pero por huella de memoria (menos de 1,5 GB en F32) es compatible con GPUs de gama baja y con CPU.
- Opciones de despliegue: loom-py (paquete `loom-py-rt` en PyPI, version 1.0.0-rc20 o superior para audio largo) sobre el motor loom.cpp; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en una CPU de portatil con 4 hilos, 11 s de audio tardaron aproximadamente 20 s en transcribirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oruk-loop-153M (este) | 200M en fichero (153M en checkpoint) | piezas de 30 s | WER 5,13 % (F32) en 73 clips de LibriSpeech | PolyForm Small Business 1.0.0 / Noncommercial 1.0.0 | GGUF para loom.cpp |
| Qwen3-ASR-1.7B (profesor) | 1,7B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | transformers |
| Otros modelos ASR en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye datos de rendimiento del modelo profesor ni de alternativas ASR comparables, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son gratuitos para uso personal, investigacion, educativo y otros usos no comerciales, y para pequenas empresas (menos de 100 personas y menos de 1 millon de dolares de ingresos); cualquier otro uso comercial requiere licencia de Oruk AI. Algunos corpus de entrenamiento tienen terminos no comerciales propios.
- Solo ingles, con el idioma forzado en el prompt; no acepta el argumento `language=` y lo ignora con aviso.
- Riesgo de alucinacion inherente a modelos ASR destilados; no se documenta una evaluacion especifica de este riesgo.
- Sin marcas de tiempo: el campo de segmentos devuelve un unico tramo para todo el clip.
- Audio largo limitado por el motor: con versiones anteriores a loom 1.0.0-rc20, que decodifican en una sola pasada, se rechazan clips de mas de unos 55 s.
- Coste aritmetico proximo al del profesor pese al menor tamano en disco: cada frame atraviesa 24 capas de encoder y 28 de decoder a la anchura de Qwen3-ASR-1.7B.
- Requiere audio mono a 16 kHz; no se documenta soporte de otros formatos o frecuencias.
- Dependencia de un runtime especifico (loom-py / loom.cpp); no hay soporte documentado en ecosistemas como transformers o llama.cpp.
- Vocabulario reducido a 36.974 tokens, distinto del de Qwen, lo que puede afectar a la compatibilidad con herramientas que asuman el tokenizador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/oruk-loop-153m-loom
- Modelo base: https://huggingface.co/oruk/oruk-loop-153M
- Licencia de pesos: https://huggingface.co/oruk/oruk-loop-153M/blob/main/LICENSE-WEIGHTS.md
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Sitio de Oruk AI: https://oruk.ai
