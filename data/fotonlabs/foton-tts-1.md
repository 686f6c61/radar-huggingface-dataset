# fotonlabs/foton-tts-1

## Resumen

Foton TTS 1 es un modelo de síntesis de voz (text-to-speech) en ingles desarrollado por Foton Labs como un ajuste fino de Kyutai Pocket TTS (version `english_2026-04`). El modelo combina cuatro voces expresivas en un unico conjunto de pesos de aproximadamente 100 millones de parametros (modelo de lenguaje de flujo mas codec Mimi de Kyutai), pensado para ejecutarse en CPU y de forma totalmente offline una vez descargado.

Su rasgo diferencial es la interpretacion de etiquetas inline para sonidos no verbales (`[laugh]`, `[sigh]`, `[breath]`, `[cough]`, `[gasp]`, `[uhm]`, `[oh]`): mientras que el modelo base pronuncia la etiqueta como una palabra, Foton TTS 1 genera la vocalizacion real en la posicion indicada. En la evaluacion del autor, ejecuta correctamente 62/62 etiquetas en tres de las cuatro voces y 59/62 en la cuarta, con tasas de error de palabra entre 0,8 % y 1,4 % medidas con Whisper large-v3.

El modelo se distribuye en formato PyTorch (Windows, Linux, macOS) y MLX (Apple silicon), con un potenciador de audio ONNX de 7 millones de parametros que eleva la salida de 24 kHz a 48 kHz. Su licencia CC-BY-4.0 permite uso comercial con atribucion a Foton Labs y Kyutai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de flujo (flow language model) de Pocket TTS mas codec neuronal Mimi de Kyutai; potenciador AP-BWE de 7M en ONNX |
| Parametros totales | 100 millones (modelo principal); 7 millones adicionales en el potenciador de audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos PyTorch y MLX; el potenciador en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 (atribucion a Foton Labs y Kyutai) |
| Formato de pesos | Safetensors y PyTorch en `model/`; pesos MLX en `mlx/`; ONNX en `enhancer/` |
| Voces | 4 (Grace, Archer, Emma, Miles), todas en un unico modelo y con loudness equiparada |
| Frecuencia de muestreo | 24 kHz de salida del modelo; 48 kHz con el potenciador |
| Clonacion de voz | Deshabilitada |
| Libreria | `pocket-tts` |
| Tarea (pipeline) | Text-to-speech |
| Tamano del repositorio | 0,9 GB |
| Modelo base | kyutai/pocket-tts |

## Arquitectura y entrenamiento

Foton TTS 1 es un ajuste fino (finetune) de Kyutai Pocket TTS sobre el checkpoint `english_2026-04`. El componente principal es un modelo de lenguaje de flujo de 100 millones de parametros que genera tokens acusticos que posteriormente se descodifican con el codec Mimi de Kyutai, siguiendo el esquema propio de Pocket TTS. El repositorio incluye ademas un potenciador de muestreo de 7 millones de parametros basado en la arquitectura AP-BWE (licencia MIT), exportado a ONNX y con ajustes de tono por voz, que reconstruye la senal desde los 24 kHz del modelo base hasta 48 kHz.

El entrenamiento del ajuste fino emplea aproximadamente 6-7 horas de voz conversacional sintetica por cada una de las cuatro voces, con alrededor del 40 % de las lineas etiquetadas. Las voces no son grabaciones ni clones de personas reales: estan disenadas especificamente para el modelo. No hay informacion publicada sobre uso de RLHF o DPO. La inferencia es compatible con dos motores: PyTorch (Windows, Linux y macOS), y MLX para Apple silicon a traves de `mlx-audio` (MIT). Segun el autor, en un Apple M5 Max con el potenciador activado el modelo genera a 10x tiempo real en CPU con PyTorch y a 14x con MLX.

## Capacidades

- Sintesis de voz en ingles con cuatro voces diferenciadas (Grace, Archer, Emma y Miles) integradas en un unico modelo.
- Etiquetas inline para vocalizaciones expresivas: `[laugh]`, `[sigh]`, `[breath]`, `[cough]`, `[gasp]`, `[uhm]` y `[oh]`. En el modelo base la etiqueta se lee como palabra; en Foton TTS 1 se interpreta como sonido real.
- Ejecucion offline y en CPU, sin necesidad de GPU.
- Potenciador opcional a 48 kHz para calidad de audio superior.
- Soporte de dos motores: PyTorch multiplataforma y MLX en Apple silicon.
- Compatibilidad con Python mediante la libreria `foton_tts` y con la CLI `foton-tts`.
- No incluye clonacion de voz ni capacidades multilingues: solo ingles.

## Casos de uso

- Audiolibros y narracion conversacional: las cuatro voces y las etiquetas de respiracion, suspiro o risa permiten generar dialogos con naturalidad sin edicion manual del audio.
- Contenido para podcasts y videojuegos: el modelo puede generar lineas de personajes con vocalizaciones integradas (risa, tos, aspiracion) directamente desde el guion etiquetado, a partir de un unico checkpoint.
- Prototipado de asistentes de voz offline: al ejecutarse en CPU sin red, encaja en aplicaciones de escritorio o dispositivos con poca capacidad de computo que requieran privacidad de datos.
- Generacion de audio en pipelines de CI: con 10x-14x tiempo real y un unico comando, es viable generar los audios de prueba de una aplicacion como paso automatizado en un flujo de integracion continua.
- Educacion y accesibilidad: la sintesis de lineas en ingles con enfasis y pausas etiquetadas sirve para material didactico o lectores de texto con entonacion natural.
- Preproduccion y doblaje de demo: las cuatro voces integradas permiten crear borradores de locucion para presentaciones o videos antes de contratar voces humanas.

## Benchmarks y rendimiento

| Metrica | Grace | Archer | Emma | Miles |
|---|---|---|---|---|
| Etiquetas ejecutadas (test de 62 lineas) | 62 / 62 | 62 / 62 | 62 / 62 | 59 / 62 |
| Tasa de error de palabra (WER) | 0,9 % | 0,9 % | 0,8 % | 1,4 % |
| Reconocida como la voz correcta | 100 % | 100 % | 100 % | 100 % |

Datos publicados por el autor, medidos sobre su propio conjunto de lineas conversacionales con etiquetas y transcritos con Whisper large-v3. En el modelo base Kyutai Pocket TTS, sobre las mismas tres lineas de prueba, la etiqueta se pronuncia como palabra en 8 de 12 tomas; Foton TTS 1 no lo hace nunca. No se han publicado resultados de benchmarks de TTS estandar (como WER de referenciales publicos o MOS) en la informacion disponible.

Rendimiento declarado: 10x tiempo real en CPU con PyTorch y 14x con MLX en un Apple M5 Max, con el potenciador incluido.

## Requisitos de hardware

- Inferencia en CPU suficiente para el modelo base de 100M parametros; no se publica la VRAM minima, pero el modelo esta disenado para funcionar en CPU.
- En Apple silicon: motor MLX (via `mlx-audio`) sobre CPU/GPU unificada; 14x tiempo real medido en M5 Max.
- En Windows, Linux y macOS: motor PyTorch sobre CPU; 10x tiempo real medido en Apple M5 Max.
- GPU dedicada: no requerida; no hay especificaciones de VRAM publicadas.
- Despliegue: paquete `foton_tts` y CLI `foton-tts`; el repositorio incluye pesos PyTorch, MLX y ONNX. No se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Tamano en disco del repositorio completo: 0,9 GB, con descarga automatica de los ficheros en la primera ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Etiquetas expresivas | Licencia |
|---|---|---|---|---|---|
| Foton TTS 1 | 100M (+7M potenciador) | Ingles | 4 integradas | Si (laugh, sigh, breath, cough, gasp, uhm, oh) | CC-BY-4.0 |
| Kyutai Pocket TTS (`english_2026-04`) | ~100M | Ingles | No disponible | No: pronuncia la etiqueta como palabra | CC-BY-4.0 |
| Otros TTS ligeros en CPU | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es con el modelo base Kyutai Pocket TTS: el tamano es el mismo, la diferencia esta en el ajuste fino para interpretar etiquetas expresivas (62/62 en tres voces y 59/62 en Miles, frente a 8 de 12 tomas en las que el base lee la etiqueta como palabra). No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue.
- Cuatro voces predefinidas y clonacion de voz deshabilitada; no se pueden anadir voces nuevas sin reentrenar.
- Riesgo de alucinacion acustica y errores de pronunciacion en palabras raras o dominios tecnicos; los WER publicados (0,8 %-1,4 %) corresponden al conjunto de prueba del autor.
- En la voz Miles las etiquetas se ejecutan en 59/62 lineas, un 5 % inferior a las demas.
- No se han publicado evaluaciones independientes de MOS ni de calidad subjetiva.
- Uso responsable restringido: no impersonar personas, no presentar el audio como grabacion real ni usar en fraude o acoso; aunque la licencia es CC-BY, estas restricciones de uso estan explicitamente indicadas en la model card.
- Obligacion de atribucion: la licencia CC-BY-4.0 exige acreditar a Foton Labs y a Kyutai.
- Dependencia de la libreria `pocket-tts` y de `mlx-audio` para el motor MLX; el potenciador ONNX anade una dependencia de ejecucion extra.
- Modelo muy reciente (publicado el 18 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fotonlabs/foton-tts-1
- Codigo y documentacion: https://github.com/aaryansachdeva/foton-tts
- Modelo base (Kyutai Pocket TTS): https://huggingface.co/kyutai/pocket-tts
- Arquitectura del potenciador AP-BWE: https://github.com/yxlu-0102/AP-BWE
- Motor MLX: https://github.com/Blaizzy/mlx-audio
