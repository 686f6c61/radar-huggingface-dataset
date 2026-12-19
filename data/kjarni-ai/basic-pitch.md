# kjarni-ai/basic-pitch

## Resumen

Basic Pitch for Kjarni es una réplica sin modificaciones del modelo Basic Pitch de Spotify (ICASSP 2022), alojada en Hugging Face por kjarni-ai para su uso dentro del ecosistema Kjarni. Se trata de un modelo de transcripcion musical polifonica que, dada una grabacion de audio, estima que notas estan sonando en cada instante para las 88 teclas del piano (MIDI 21 a 108), generando probabilidades de nota, de ataque (onset) y contornos de tono.

El modelo es extremadamente ligero: aproximadamente 36.037 pesos en 102 tensores, lo que lo hace adecuado para inferencia en CPU y para ejecucion completamente offline. Acepta audio mono a 22.050 Hz en ventanas de 43.844 muestras y produce 172 fotogramas de salida, con 88 probabilidades de nota, 88 de onset y 264 bins de contorno de tono por fotograma.

Su relevancia actual radica en que permite transcripcion audio-a-MIDI de bajo coste computacional y sin dependencia de servicios en la nube, algo util para herramientas de practica musical, anotacion automatica y pipelines de analisis de audio. La licencia Apache-2.0 y la disponibilidad en formatos ONNX y safetensors facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para transcripcion musical polifonica (Basic Pitch, ICASSP 2022); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 36.037 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 43.844 muestras a 22.050 Hz (aproximadamente 1,99 s), con 172 fotogramas de salida |
| Tipos de cuantizacion | No disponible (pesos en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de audio); no disponibles |
| Licencia | Apache-2.0 (Copyright 2022 Spotify AB) |
| Formato de pesos | ONNX (`nmp.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Basic Pitch es un modelo de transcripcion musical polifonica presentado por Spotify en ICASSP 2022. La informacion disponible indica que procesa audio mono a 22.050 Hz en ventanas de 43.844 muestras y genera 172 fotogramas de salida con tres cabezas: probabilidades de nota para 88 teclas (MIDI 21 a 108), probabilidades de onset para esas mismas 88 teclas y 264 bins de contorno de tono. El modelo consta de 102 tensores y unos 36.037 pesos.

Esta copia alojada por kjarni-ai no modifica el modelo original: `nmp.onnx` es identico byte a byte al archivo `basic_pitch/saved_models/icassp_2022/nmp.onnx` del repositorio `spotify/basic-pitch`, y `model.safetensors` contiene los mismos 102 tensores bajo los nombres de ONNX, verificados como iguales. No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens o ejemplos, ni sobre si se emplearon tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Transcripcion musical polifonica audio-a-MIDI: estima notas activas por fotograma para las 88 teclas del piano.
- Deteccion de ataques (onsets): probabilidad de inicio de nota por tecla y fotograma.
- Estimacion de contorno de tono: 264 bins de pitch-contour por fotograma.
- Procesamiento de audio mono a 22.050 Hz en ventanas de 43.844 muestras.
- Ejecucion offline: no requiere servicios externos ni conexion a red.
- Compatibilidad con dos formatos de pesos: ONNX y safetensors.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de grabaciones de piano a MIDI: el modelo convierte una interpretacion grabada en eventos de nota y onset por tecla, lo que permite generar archivos MIDI editables para partituras o DAWs.
- Anotacion automatica de datasets musicales: al ser offline y ligero, puede ejecutarse en lote sobre colecciones de audio para etiquetar notas y ataques sin depender de APIs externas.
- Herramientas de practica musical: integrado en una aplicacion de escritorio o movil, puede mostrar en tiempo real que notas suenan en una grabacion para comparar con la partitura esperada.
- Analisis de interpretacion y pedagogia: las probabilidades de onset y los contornos de tono permiten estudiar timing, articulacion y afinacion en grabaciones de estudiantes.
- Extraccion de caracteristicas para sistemas de recuperacion musical: las salidas por fotograma pueden alimentar indices de similitud melodica o armonica.
- Prototipado de pipelines de audio en entornos sin GPU: con unos 36.000 pesos y formato ONNX, es viable ejecutarlo en CPU en aplicaciones de escritorio o servidores modestos.
- Verificacion de sincronizacion audio-MIDI: comparar las notas detectadas con un MIDI de referencia para detectar desalineaciones en produccion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 36.037 parametros, el modelo ocupa del orden de decenas o centenas de kilobytes en pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, series RTX 20/30/40) es mas que suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer.
- Opciones de despliegue: el modelo se distribuye en ONNX y safetensors; la libreria indicada es `kjarni`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basic Pitch for Kjarni (este modelo) | 36.037 | Ventana de 43.844 muestras a 22.050 Hz | Transcripcion musical polifonica audio-a-MIDI | Apache-2.0 | Hugging Face (ONNX y safetensors) |
| Basic Pitch original (spotify/basic-pitch) | 36.037 | Ventana de 43.844 muestras a 22.050 Hz | Transcripcion musical polifonica audio-a-MIDI | Apache-2.0 | GitHub de Spotify (`nmp.onnx`) |
| Otros modelos de transcripcion musical | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa comparable documentada en la informacion disponible es el modelo original de Spotify, del que esta copia es identica en pesos y configuracion; la diferencia es el empaquetado (safetensors con nombres ONNX y configuracion para Kjarni).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado para transcripcion musical, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: en transcripcion musical, pueden aparecer notas espurias o ausencias en pasajes densos o con ruido; no se aportan tasas de error en la informacion disponible.
- Limitaciones de contexto o idioma: la entrada esta restringida a audio mono a 22.050 Hz en ventanas de 43.844 muestras; no se documenta soporte para otros formatos o frecuencias de muestreo sin remuestreo previo.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; el copyright original es de Spotify AB (2022).
- Caveats para produccion: el soporte de Kjarni esta "en progreso" segun la model card, y los ejemplos de uso se publicaran con la version que lo incorpore; el repositorio figura con 0 descargas y 0 likes, por lo que no hay evidencia de adopcion.
- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/basic-pitch
- Repositorio original de Spotify: https://github.com/spotify/basic-pitch
- Sitio de Kjarni: https://kjarni.ai
- Paper de referencia: Basic Pitch, ICASSP 2022 (no se proporciona URL en la informacion disponible)
