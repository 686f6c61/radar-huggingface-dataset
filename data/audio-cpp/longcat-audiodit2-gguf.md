# audio-cpp/LongCat-AudioDiT2-GGUF

## Resumen

LongCat-AudioDiT2-GGUF es una distribucion en formato GGUF del checkpoint NAR 3.5B DMDR del modelo de sintesis de voz LongCat-AudioDiT2, desarrollado originalmente por Meituan LongCat y empaquetado por el proyecto audio-cpp para inferencia en C++ mediante la libreria audio.cpp. El modelo resuelve dos tareas: sintesis de voz (text-to-speech) en chino e ingles y clonacion de voz zero-shot a partir de una muestra de referencia. El paquete incluye el checkpoint DiT fusionado, el codificador de texto UMT5, el tokenizer y el VAE de forma de onda, todo autocontenido en un unico fichero GGUF sin necesidad de runtime Python ni ONNX.

La arquitectura combina un esquema de generacion en dos pasadas (NAR, no autorregresivo, con el checkpoint DMDR) sobre un Diffusion Transformer de 3.500 millones de parametros, con un VAE que produce audio mono a 24 kHz. Es relevante para desarrolladores porque permite ejecutar TTS y clonacion de voz de calidad en produccion desde C++, con backend CUDA, CPU o Vulkan, y con un rendimiento medido de hasta 138,5x en tiempo real (RTFx) en una RTX 5090.

El autor advierte explicitamente de que el modelo se incorporo principalmente por su arquitectura y bloques reutilizables, y recomienda escuchar las demos antes de decidir si encaja en cada caso de uso; no se compromete a anadir soporte para otras variantes ni a optimizar mas el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) no autorregresivo con esquema de dos pasadas (DMDR); codificador de texto UMT5; VAE de forma de onda |
| Parametros totales | 3.500 millones (3.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (troceado de texto por defecto de 200 puntos de codigo Unicode) |
| Tipos de cuantizacion | F16 (proyecciones F16, VAE y acondicionamiento numerico F32) y Q8_0 (proyecciones Q8_0, VAE y acondicionamiento F32) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT (checkpoint de Meituan); codificador y tokenizer UMT5 de Google bajo Apache-2.0 |
| Formato de pesos | GGUF (ficheros autocontenidos) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Tamano de los ficheros | 7,55 GiB (F16) y 4,43 GiB (Q8_0) |
| Libreria de inferencia | audio.cpp |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 3.500 millones de parametros que opera en modo no autorregresivo con un esquema de generacion entrenado en dos pasadas (checkpoint DMDR). El texto de entrada se procesa con un codificador UMT5 (licencia Apache-2.0) y un tokenizer incluidos en el paquete; la salida latente se decodifica a forma de onda mediante un VAE que genera audio mono a 24 kHz. El checkpoint incluido es la version NAR 3.5B DMDR fusionada; los checkpoints AR y NFT son modelos separados que no se incluyen en este repositorio.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es el empaquetado autocontenido en GGUF para inferencia en C++ sin dependencias de Python u ONNX, junto con el esquema de dos pasadas que permite sintesis de forma no autorregresiva. El texto largo se trocea automaticamente (por defecto, 200 puntos de codigo Unicode) para sintesis de formato largo, y la referencia de voz en clonacion se codifica una sola vez por peticion. La generacion es offline, no en streaming.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles y chino con salida mono a 24 kHz.
- Clonacion de voz zero-shot a partir de un fichero de referencia y su transcripcion.
- Sintesis de formato largo mediante troceado automatico del texto (verificado con una ejecucion de siete fragmentos que produjo 74,07 segundos de audio).
- Inferencia en C++ pura con backends CUDA, CPU y Vulkan, sin runtime Python ni ONNX.
- Reproducibilidad determinista: peticiones repetidas tras cambiar formas de texto y contexto producen WAV identicos con la misma semilla.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada mas alla de la referencia de clonacion.

## Casos de uso

- Narracion de audiolibros y contenido largo: el troceado automatico del texto (200 puntos de codigo Unicode por defecto) permite sintetizar parrafos extensos de forma desatendida, como demuestra la ejecucion de siete fragmentos con 74 segundos de audio.
- Clonacion de voz para doblaje y localizacion: con `--task clon` y un fichero de referencia mas su transcripcion, se puede generar voz consistente con un locutor para contenido en ingles o chino.
- Asistentes de voz embebidos en aplicaciones C++: al ser un GGUF autocontenido y sin runtime Python, se integra directamente en binarios nativos con backend CPU o Vulkan.
- Generacion de avisos y locuciones en produccion: con RTFx de 120-138x en una RTX 5090, el coste por segundo de audio es bajo para pipelines de generacion masiva de anuncios o mensajes.
- Prototipado de interfaces de voz en escritorio: el CLI `audiocpp_cli` con backend CUDA permite generar WAV de prueba con una sola orden para validar flujos de UX de voz.
- Investigacion en sintesis no autorregresiva: el modelo sirve como base reutilizable para estudiar bloques de DiT y esquemas de dos pasadas, tal como indica el autor del empaquetado.
- Accesibilidad: lectura en voz alta de contenido en ingles y chino en aplicaciones de escritorio o servidor con aceleracion GPU moderada (menos de 7 GiB de VRAM en Q8_0).

## Benchmarks y rendimiento

Resultados medidos el 10 de diciembre de 2026 en una RTX 5090 con Linux, ocho hilos de CPU y compilacion CUDA Debug. Las peticiones en caliente excluyen la carga del modelo. Audio en ingles de 10,581 segundos; audio de clonacion en chino de 11,520 segundos. Semilla 1024 en todas las implementaciones.

| Implementacion | Ingles RTF / RTFx | Clonacion RTF / RTFx | VRAM pico | VRAM retenida |
|---|---|---|---|---|
| Python oficial | 0,01026 / 97,47x | 0,01309 / 76,39x | 16.140 MiB | 16.140 MiB |
| audio.cpp F16 | 0,00722 / 138,50x | 0,00999 / 100,10x | 9.966 MiB | 9.966 MiB |
| audio.cpp Q8_0 | 0,00828 / 120,77x | 0,01040 / 96,15x | 6.774 MiB | 6.774 MiB |

Validacion adicional: las salidas en ingles y chino de F16 y Q8_0 transcriben el texto de entrada completo con Qwen3-ASR 1.7B Q8_0 (la puntuacion en chino difiere). Las comprobaciones de sintesis y clonacion en CPU y Vulkan finalizan y recuperan el texto mediante ASR.

## Requisitos de hardware

- VRAM estimada: 9.966 MiB en F16 y 6.774 MiB en Q8_0 (VRAM pico y retenida medidas en RTX 5090); la implementacion Python oficial requiere 16.140 MiB.
- GPU recomendadas: RTX 5090 para los datos medidos; cualquier GPU con al menos 7 GiB de VRAM para Q8_0 y 10 GiB para F16. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con Q8_0 en tarjetas de 8 GiB o mas y con F16 en tarjetas de 12 GiB o mas, segun las cifras medidas.
- Opciones de despliegue: audio.cpp mediante `audiocpp_cli` (backends CUDA, CPU y Vulkan); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 138,50x (F16) y 120,77x (Q8_0) en ingles, y de 100,10x (F16) y 96,15x (Q8_0) en clonacion, medidos en RTX 5090. La inferencia es offline, no en streaming.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de sintesis de voz. La unica referencia comparativa disponible es la implementacion Python oficial del mismo checkpoint:

| Implementacion | Parametros | Contexto | RTFx (ingles) | VRAM pico | Licencia |
|---|---|---|---|---|---|
| audio.cpp F16 | 3,5B | no disponible | 138,50x | 9.966 MiB | MIT |
| audio.cpp Q8_0 | 3,5B | no disponible | 120,77x | 6.774 MiB | MIT |
| Python oficial | 3,5B | no disponible | 97,47x | 16.140 MiB | MIT |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documentan otros idiomas.
- El autor advierte de que el modelo se anadio principalmente por su arquitectura y bloques reutilizables, y recomienda escuchar las demos antes de usarlo en produccion.
- No se compromete soporte para otras variantes del modelo ni optimizaciones adicionales de rendimiento.
- La generacion es offline, no en streaming, lo que limita casos de uso conversacionales en tiempo real.
- Solo se incluye el checkpoint NAR 3.5B DMDR; los checkpoints AR y NFT son modelos separados no incluidos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o fidelidad de la clonacion mas alla de la validacion por ASR.
- Riesgo de uso indebido de la clonacion de voz: el modelo permite replicar una voz a partir de una muestra; la licencia MIT no impone restricciones de uso, por lo que la responsabilidad etica y legal recae en el desplegador.
- La licencia MIT del checkpoint exige conservar LICENSE, LICENSE-APACHE-2.0 y THIRD_PARTY_NOTICES.txt por la inclusion del codificador y tokenizer UMT5 bajo Apache-2.0.
- Los datos de rendimiento proceden de una unica GPU (RTX 5090) y una compilacion CUDA Debug; el rendimiento en otros entornos puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF
- Fichero F16: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF/resolve/main/longcat-audiodit2-nar-3.5b-dmdr-f16.gguf
- Fichero Q8_0: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF/resolve/main/longcat-audiodit2-nar-3.5b-dmdr-q8_0.gguf
- Libreria audio.cpp: https://github.com/0xShug0/audio.cpp
- Codigo fuente original: https://github.com/meituan-longcat/LongCat-AudioDiT2
- Checkpoint original: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/tree/main/dmdr
