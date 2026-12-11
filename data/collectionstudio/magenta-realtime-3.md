# CollectionStudio/magenta-realtime-3

## Resumen

Magenta RealTime 3 es un modelo abierto de generacion musical de Google DeepMind disenado para acompanamiento musical sincronizado en tiempo real y en dispositivo. A diferencia de sus predecesores, el foco esta en generar acompanamiento responsivo guiado por entrada de audio en vivo, manteniendo la capacidad de generar un flujo continuo de audio musical. El modelo se distribuye bajo licencia CC-BY-4.0 para los pesos y Apache 2.0 para el codigo.

La arquitectura combina tres componentes: SpectroStream (codec neuron al que convierte audio estereo de 48 kHz en tokens RVQ y viceversa), MusicCoCa (que embebe prompts de texto o audio en un espacio latente conjunto) y un transformer encoder-decoder de 2,3 mil millones de parametros que genera los tokens de acompanamiento. El decoder temporal opera a 25 Hz y produce 12 tokens RVQ por frame, equivalentes a 40 ms de audio.

El modelo es relevante porque aborda el acompanamiento musical en vivo con control fino mediante tokens de estilo, rol y guia, y porque puede ejecutarse en dispositivo gracias a su formato TFLite. La ventana de contexto alcanza 40 segundos de entradas pasadas y 20 segundos de historial de salidas, con atencion que mira hacia atras 50 frames (2 segundos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con codec RVQ (SpectroStream) y embeddings multimodales (MusicCoCa) |
| Parametros totales | 2,3 mil millones (encoder 10 capas/3072 dims, decoder temporal 10 capas/3072 dims, decoder de profundidad 6 capas/1024 dims) |
| Parametros activos | no disponible |
| Longitud de contexto | 40 segundos de entradas pasadas y 20 segundos de historial de salidas; atencion local de 50 frames (2 s) |
| Tipos de cuantizacion | no disponible (formato TFLite) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 (pesos) y Apache 2.0 (codigo) |
| Formato de pesos | TFLite |

## Arquitectura y entrenamiento

Magenta RealTime 3 se compone de tres modulos. SpectroStream convierte la pista de entrada en tokens RVQ y decodifica los tokens generados a audio estereo de 48 kHz. MusicCoCa proyecta un prompt de texto o un ejemplo de audio en un espacio de embedding conjunto, construido sobre trabajos previos de representacion musical. El nucleo generativo es un transformer encoder-decoder de 2,3 mil millones de parametros: el encoder (10 capas, 3072 dimensiones) lee el flujo de condicionamiento compuesto por tokens de audio de entrada, estilo, rol y guia; el decoder temporal (10 capas, 3072 dimensiones) atiende a su propia salida pasada y, mediante atencion cruzada, al encoder; y el decoder de profundidad (6 capas, 1024 dimensiones) genera los 12 tokens RVQ de cada frame de salida.

En cada paso temporal (25 Hz), el modelo recibe 8 niveles RVQ de tokens SpectroStream de la pista de entrada, 12 tokens MusicCoCa de estilo, un token de rol (bass, drums, other, bass+drums, bass+other, drums+other, bass+drums+other o enmascarado) y tokens de guia con valores discretos: estilo en [−1, 4] con paso 0,2, guia de audio de entrada en [0, 2] con paso 0,1 y guia de rol en [−1, 4] con paso 0,2. La salida es un frame con 12 tokens RVQ que se decodifican a 40 ms de audio estereo. Los valores recomendados de muestreo son temperatura 1,0, top-k 30 y guias de 1,4 (estilo), 0,6 (audio de entrada) y 3,6 (rol). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de audio musical en tiempo real a 25 Hz de frames, con salida estereo de 48 kHz.
- Acompanamiento musical responsivo y sincronizado guiado por audio de entrada en vivo.
- Control de estilo mediante prompt de texto (por ejemplo, "flute") o ejemplo de audio.
- Seleccion de rol instrumental objetivo: bajo, bateria, otros, combinaciones de estos o enmascarado.
- Control fino mediante tokens de guia de estilo, de audio de entrada y de rol.
- Generacion de audio a audio (pipeline audio-to-audio) y de texto a audio (tag text-to-audio).
- Ejecucion en dispositivo mediante formato TFLite.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Improvisacion en vivo: el modelo recibe el audio del interprete y genera un acompanamiento sincronizado en tiempo real, permitiendo manipular el estilo y el rol instrumental durante la actuacion.
- Jam sessions accesibles: personas con discapacidades o sin formacion instrumental pueden participar en sesiones musicales colectivas generando partes de bajo, bateria u otros instrumentos con control de guia.
- Musicoterapia: sesiones guiadas donde el terapeuta ajusta el rol y el estilo del acompanamiento en respuesta al estado del paciente, con latencia compatible con la interaccion en tiempo real.
- Herramientas de produccion musical: integracion en DAWs o plugins que generan pistas de acompanamiento sincronizadas con una pista de referencia, usando el audio de entrada como condicionamiento.
- Prototipado rapido de arreglos: generacion de borradores de acompanamiento a partir de una melodia o pista existente para explorar arreglos antes de la grabacion final.
- Investigacion en representaciones musicales: uso de los embeddings de MusicCoCa y de las representaciones internas del modelo para transfer learning en tareas de analisis o generacion musical.
- Instalaciones interactivas y arte sonoro: sistemas que responden en tiempo real al audio ambiente o a la interaccion del publico generando acompanamiento musical continuo en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se distribuye en formato TFLite orientado a ejecucion en dispositivo, con un repositorio de 13,7 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el enfoque TFLite sugiere despliegue en dispositivos moviles o embebidos, pero no se detallan los requisitos concretos.
- Opciones de despliegue: libreria magenta-realtime-3 y formato TFLite; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el modelo opera a 25 Hz de frames (40 ms por frame de audio generado), lo que define su regimen de tiempo real, pero no se publican cifras de latencia extremo a extremo ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 3 | 2,3 mil millones | 40 s entrada / 20 s salida | Acompanamiento en tiempo real guiado por audio | CC-BY-4.0 (pesos), Apache 2.0 (codigo) | Hugging Face, GitHub |
| Magenta RealTime 2 | no disponible | no disponible | Generacion musical en tiempo real | no disponible | Hugging Face (google/magenta-realtime-2) |
| Magenta RealTime 1 | no disponible | no disponible | Generacion musical en tiempo real | no disponible | Hugging Face (google/magenta-realtime) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los predecesores en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de texto factual, pero el modelo puede generar acompanamientos musicalmente incoherentes o no deseados; se recomienda validacion auditiva en produccion.
- La ventana de contexto esta acotada a 40 segundos de entradas pasadas y 20 segundos de historial de salidas, lo que limita la coherencia en piezas de larga duracion.
- No se especifican los idiomas ni la cobertura linguistica de los prompts de texto.
- La licencia CC-BY-4.0 exige atribucion; el codigo Apache 2.0 permite uso comercial con las condiciones habituales, pero el autor advierte de no generar contenido que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Google no reclama derechos sobre las salidas generadas, pero el usuario es el unico responsable de su uso y distribucion.
- El modelo se ofrece "tal cual", sin garantias de ningun tipo.
- No se documentan limitaciones especificas de cuantizacion ni de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CollectionStudio/magenta-realtime-3
- Hugging Face (original): https://huggingface.co/google/magenta-realtime-3
- Get Started: https://magenta.withgoogle.com/mrt3
- Blog post: https://magenta.withgoogle.com/magenta-realtime-3
- Repositorio GitHub: https://github.com/magenta/magenta-realtime
- Guia audio-to-audio: https://github.com/magenta/magenta-realtime/blob/main/docs/audio_to_audio.md
- Licencia Apache 2.0: https://github.com/magenta/magenta-realtime/blob/main/LICENSE
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Paper live music model: https://arxiv.org/abs/2508.04651
- Paper SpectroStream: https://arxiv.org/abs/2508.05207
- Paper MusicCoCa (Yu+ 22): https://arxiv.org/abs/2205.01917
- Paper MusicCoCa (Huang+ 22): https://arxiv.org/abs/2208.12415
