# madmaxbr5/phonon-2-webgpu

## Resumen

Phonon-2 para WebGPU es un paquete comunitario no oficial que permite ejecutar el modelo de reconocimiento automático del habla (ASR) Phonon-2 de Fermion Research íntegramente dentro de un navegador web, usando WebGPU y shaders WGSL escritos en JavaScript puro sin dependencias ni paso de compilación. El repositorio contiene dos componentes: los pesos del modelo en un único archivo de 164 MB (empaquetado comprimido) y un runtime propio que opera directamente sobre los pesos cuantizados (aproximadamente 3 bits por cada peso principal del encoder) sin necesidad de ONNX Runtime.

El modelo subyacente es Phonon-2, una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) orientada a transcripción de voz en inglés. La propuesta de este paquete es la inferencia completamente local en el dispositivo: el audio no sale del navegador, lo que elimina requisitos de privacidad y costes de servidor. Está pensado para desarrolladores que quieran integrar transcripción de voz en aplicaciones web sin infraestructura backend.

Es relevante ahora porque WebGPU ya está disponible de forma estable en navegadores basados en Chromium y permite aceleración por GPU en el cliente con un rendimiento medido muy superior al de ONNX Runtime Web con los mismos pesos (por ejemplo, 236 ms frente a 1574 ms para un clip de 28 segundos en un Apple M4 Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer), segun tags del modelo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana; los clips mas largos se trocean en el punto mas silencioso de los ultimos 5 segundos antes de cada marca de 30 s |
| Tipos de cuantizacion | Pesos comprimidos a aproximadamente 3 bits por peso principal del encoder (archivo .pack.gz de 164 MB, 188 MB descomprimido) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquete propio .pack.gz (no safetensors ni GGUF); modelo base en ONNX (Avifenesh/Phonon-2-ONNX) |

## Arquitectura y entrenamiento

El modelo base Phonon-2 emplea una arquitectura FastConformer (variante eficiente de Conformer para ASR) con decodificacion TDT, un esquema de transducer que predice conjuntamente tokens y duraciones, lo que permite transcripcion sin segmentacion externa. Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card de este paquete remite a la model card de Phonon-2 de Fermion Research para los resultados de benchmarks originales.

La innovacion tecnica de este paquete es el runtime: JavaScript puro con shaders WGSL que computan directamente sobre los pesos en formato compacto (aproximadamente 3 bits por peso del encoder), sin ONNX Runtime. Incluye una autocomprobacion (self-check) que, la primera vez que se ejecuta en una GPU y version de navegador concretas, procesa un segundo de ruido generado y compara los resultados con valores de referencia de ONNX Runtime; si la diferencia es excesiva, la carga falla para evitar transcripciones incorrectas silenciosas. El modelo descomprimido se almacena en la Cache API del navegador para cargas posteriores.

## Capacidades

- Transcripcion de voz a texto en ingles, con entrada de audio de 16 kHz mono en `Float32Array` (valores entre -1 y 1).
- Procesamiento de clips de hasta 30 segundos por ventana; los clips mas largos se dividen automaticamente en el punto mas silencioso de los ultimos 5 segundos antes de cada marca de 30 s.
- Ejecucion completamente local en el navegador mediante WebGPU; el audio no se envia a ningun servidor.
- Decodificacion de archivos de audio que el navegador pueda reproducir mediante `decodeAudio(arrayBuffer)`.
- API programatica: `loadPhonon2()`, `model.transcribe()`, `model.lost` (promesa que se resuelve si se pierde la GPU) y `model.destroy()` para liberar memoria.
- Ejecucion en module worker para todo excepto `decodeAudio`.
- Acceso a tokens en lugar de texto mediante `createEncoder` en `runtime/phonon-gpu.js`.
- No soporta marcas de tiempo por palabra, etiquetas de hablante ni streaming (solo texto).

## Casos de uso

- Transcripcion de notas de voz en aplicaciones web: el usuario graba desde el microfono y obtiene texto sin enviar el audio a ningun servidor, gracias a la API `decodeAudio` y `model.transcribe` con procesamiento local en WebGPU.
- Privacidad en entornos sanitarios o legales: al no salir el audio del navegador, se cumplen requisitos de confidencialidad para dictado de informes o actas sin necesidad de infraestructura backend.
- Subtitulado de clips cortos en herramientas de edicion web: clips de hasta 30 segundos se transcriben en decenas o cientos de milisegundos (236 ms para 28 s en M4 Pro), adecuado para previsualizacion rapida.
- Asistentes de voz en paginas web: integracion de dictado en formularios o buscadores con la API JavaScript sin dependencias, siempre que el navegador soporte WebGPU.
- Prototipado y demos sin servidor: el ejemplo incluido (`example/`) permite cargar el modelo y transcribir archivos o grabar desde el microfono sirviendo la carpeta con `python3 -m http.server`, sin build step.
- Procesamiento por lotes en el cliente: transcripcion de grabaciones almacenadas en el navegador (por ejemplo, notas de reuniones) aprovechando la Cache API para cargas posteriores de 174-181 ms.
- Aplicaciones educativas o de accesibilidad: dictado en ingles integrado en paginas web con fallback a ONNX Runtime Web en navegadores sin WebGPU.

## Benchmarks y rendimiento

Tiempos de transcripcion medidos el 18 de diciembre de 2026 en un Apple M4 Pro con 48 GB, Chrome 159 (headless, `--enable-unsafe-webgpu`), medianas con rango entre parentesis, 5 rondas de 5 ejecuciones:

| Clip | Este runtime | ONNX Runtime Web |
|---|---:|---:|
| 3.1 s | 39.7 ms (39.4-40.7) | 190.8 ms (188.8-202.2) |
| 8.7 s | 80.0 ms (79.6-80.8) | 501.3 ms (491.3-518.0) |
| 28.0 s | 236.2 ms (235.2-248.2) | 1574.5 ms (1561.8-1639.1) |

Tiempo hasta que el modelo esta listo, una vez almacenado en el navegador:

| | Este runtime (3 rondas) | ONNX Runtime Web (5 rondas) |
|---|---:|---:|
| Carga de nuevo en la misma sesion | 174 ms (171-197) | 3465 ms (3434-3471) |
| Tras reiniciar el navegador | 181 ms (181-185) | 3495 ms (3418-3516) |

Memoria tras transcribir el clip de 28 s: 675-680 MB en el proceso GPU de Chrome y 97-100 MB en el proceso de la pagina; picos de 817-822 MB y 782-928 MB respectivamente.

Precision: sobre 18 clips de prueba de 0.5 a 30 segundos (voces generadas por ordenador, silencio digital y ruido), el texto coincidio con el de ONNX Runtime en los 18. No se ha medido la tasa de error de palabras (WER) de este runtime ni se han probado grabaciones reales, ruido de fondo o musica. Para los resultados de benchmarks de Phonon-2, la model card remite a la de Fermion Research.

## Requisitos de hardware

- Navegador con WebGPU, `DecompressionStream` y modulos JavaScript; la pagina debe servirse por HTTPS o desde localhost.
- El runtime solicita los limites por defecto de WebGPU y ninguna caracteristica opcional.
- Probado unicamente en Chrome 159 en un Mac con Apple M4 Pro; no se han probado telefonos, Windows, Linux, Firefox, Safari, graficas Intel, AMD ni NVIDIA, ni GPUs con menos memoria.
- Memoria observada: 675-680 MB en el proceso GPU de Chrome y 97-100 MB en el proceso de la pagina tras transcribir 28 s; picos de hasta 822 MB y 928 MB.
- No hay fallback para navegadores sin WebGPU; se debe proporcionar uno, por ejemplo ONNX Runtime Web con la conversion ONNX.
- Opciones de despliegue: servir la carpeta `runtime/` y el archivo `.pack.gz` junto con el sitio web manteniendo sus rutas relativas; el modelo se descarga la primera vez y se guarda en la Cache API.
- No se dispone de datos de latencia o throughput en otras GPUs ni en hardware consumer distinto del M4 Pro citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| madmaxbr5/phonon-2-webgpu | no disponible | 30 s de audio por ventana | 236 ms para 28 s (M4 Pro, Chrome 159) | CC-BY-4.0 | Hugging Face, runtime JS propio |
| Avifenesh/Phonon-2-ONNX | no disponible | no disponible | 1574 ms para 28 s (misma maquina) | no disponible en la informacion | Hugging Face, ONNX Runtime |
| FermionResearch/Phonon-2 | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (como Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete comunitario no oficial: no esta hecho, revisado ni respaldado por Fermion Research, NVIDIA ni el autor de la conversion ONNX.
- Solo ingles; no soporta otros idiomas.
- Solo texto: sin marcas de tiempo por palabra, sin etiquetas de hablante y sin streaming.
- Limite de 30 segundos por ventana; los clips mas largos se trocean en el punto mas silencioso de los ultimos 5 segundos antes de cada marca de 30 s.
- Probado unicamente en Chrome 159 sobre Apple M4 Pro; el resto de plataformas y GPUs no estan verificados.
- Sin fallback para navegadores sin WebGPU; hay que implementarlo aparte.
- La precision solo se ha verificado en 18 clips con voces generadas, silencio y ruido; no se ha medido el WER ni probado con grabaciones reales, ruido de fondo o musica.
- La autocomprobacion inicial puede hacer fallar la carga si el driver grafico calcula de forma imprecisa.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indica ninguna restriccion adicional en la informacion disponible.
- Riesgo de alucinacion o transcripcion erronea no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/madmaxbr5/phonon-2-webgpu
- Modelo base ONNX: https://huggingface.co/Avifenesh/Phonon-2-ONNX
- Modelo original Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
