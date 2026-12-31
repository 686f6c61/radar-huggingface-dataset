# dubmotion/dubmotion-models

## Resumen
Dubmotion es una coleccion de modelos ONNX empaquetados para funcionar como extension de navegador que dobla videos de YouTube al turco en el propio equipo del usuario. La desarrolla el proyecto Dubmotion y NO entrena ningun modelo propio: agrupa implementaciones existentes (Supertonic 3 para sintesis de voz, tinyasr para reconocimiento de voz, Silero VAD, WeSpeaker para diarizacion, QuickMT y Whisper small.en para traduccion y transcripcion opcionales) y las redistribuye en formato ONNX junto con scripts de licencia.

La relevancia del repositorio no radica en una innovacion arquitectonica propia, sino en la ingenieria de empaquetado: convierte grafos de 32 bits a 16 bits, separa pesos en ficheros `.data`, trocea ficheros mayores de 16 MB y adapta los modelos para ejecutarse localmente en navegador o en un motor inferior sin dependencias en la nube. El pipeline declarado en Hugging Face es de traduccion y los idiomas cubiertos son turco, ingles, ruso y ucraniano. El tamano total del repositorio es de 0,8 GB y cada componente conserva su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caja de modelos ONNX heterogenea (TTS Supertonic 3, ASR tinyasr/Whisper, VAD Silero, diarizacion WeSpeaker ResNet34-LM, traduccion QuickMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX en 16 bits para Supertonic 3; int8 para QuickMT en tr y para WeSpeaker; el resto sin cuantizacion indicada |
| Idiomas soportados | tr, en, ru, uk |
| Licencia | each-model-keeps-its-own-license (cada componente mantiene la suya; Supertonic 3 bajo BigScience Open RAIL-M con restricciones) |
| Formato de pesos | ONNX (grafos troceados en `.000`, `.001`, etc. y pesos separados en `.data` para ficheros mayores de 16 MB) |

Packs incluidos en el repositorio:

| Pack | Descarga | Tamano | Ficheros |
|---|---|---|---|
| `ses` | Siempre | 205 MB | 30 |
| `yardimci` | Siempre | 12 MB | 7 |
| `dinleme-en` | Siempre | 39 MB | 6 |
| `ceviri` | Navegadores sin traductor propio | 199 MB | 6 |
| `whisper-en` | Opcional, activado en ajustes | 327 MB | 13 |

## Arquitectura y entrenamiento
El repositorio no entrena modelos: es un agregado de seis componentes distintos, todos exportados a ONNX. Supertonic 3 aporta la voz turca con diez estilos vocales; los grafos originales de 32 bits se han reconvertido a 16 bits y sus pesos se han movido a ficheros `.data` independientes, anadiendo grafos para tarjetas graficas que exigen 32 bits. tinyasr y tinylid cubren reconocimiento y deteccion de idioma hablado en en, ru y uk, entrenados principalmente sobre YODAS v3 (ESPnet, CC BY 3.0). Silero VAD detecta segmentos de habla; WeSpeaker ResNet34-LM de onnx-community (8 bits) separa hablantes; QuickMT en-tr traduce ingles a turco con pesos int8 y tabla de posiciones recortada a 288 entradas; Whisper small.en timestamped es opcional para alineacion temporal.

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, porque el autor no entrena ningun componente. La innovacion tecnica se limita al empaquetado: remapeo de direcciones de pesos, escalas por fila almacenadas como reciprocas, ensanchado de tablas pequenas a 32 bits y troceado de ficheros para entrega incremental al navegador.

## Capacidades
- Sintesis de voz (TTS) en turco con diez estilos vocales mediante Supertonic 3.
- Reconocimiento automatico del habla en ingles, ruso y ucraniano con tinyasr.
- Deteccion de actividad de voz (VAD) con Silero VAD.
- Diarizacion de hablantes con WeSpeaker ResNet34-LM.
- Traduccion ingles a turco con QuickMT (int8) para navegadores sin traductor integrado.
- Transcripcion con marcas de tiempo opcional con Whisper small.en timestamped.
- Conversion de nombres propios ingleses a pronunciacion turca mediante un lexicon derivado de CMUdict.
- Ejecucion completamente local dentro de una extension de navegador, sin llamadas a servicios en la nube.

## Casos de uso
- Doblaje de videos de YouTube al turco en local: la extension encadena Whisper o tinyasr para transcribir, QuickMT para traducir y Supertonic 3 para sintetizar voz por hablante detectado con WeSpeaker, sin enviar audio a la nube.
- Accesibilidad para hablantes de turco: la combinacion de ASR, traduccion y TTS permite consumir contenido en ingles o ruso convertido a voz turca en tiempo de reproduccion.
- Subtitulado con marcas de tiempo: Whisper small.en timestamped, activado de forma opcional, genera segmentos alineados temporalmente que se usan para sincronizar el doblaje.
- Extensiones de navegador sin servidor: la firma ONNX y el reparto en packs de 12 a 327 MB permiten descargar cada componente solo cuando se necesita, encajando con el modelo de permisos de un navegador.
- Investigacion sobre pipelines de voz on-device: el repositorio documenta exactamente que conversiones (32 a 16 bits, int8, remapeo de pesos) se aplicaron, lo que sirve como referencia reproducible para portar modelos similares a entornos inferidos localmente.
- Diarizacion de reuniones o podcast en local: WeSpeaker ResNet34-LM etiqueta hablantes en segmentos detectados previamente por Silero VAD, sin procesar el audio fuera del dispositivo.
- Evaluacion de licencias en pipelines de terceros: la extension incluye `models__NOTICE.txt` con autor, origen y cambios por modelo, util en revisiones de cumplimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: 0,8 GB para el repositorio completo; packs individuales entre 12 MB (yardimci) y 327 MB (whisper-en opcional).
- VRAM: no disponible como cifra publicada; dada la cuantizacion a 16 bits e int8 y el hecho de que corre dentro de un navegador, la carga se realiza en memoria del navegador o backends como WebGPU/WebAssembly.
- GPU recomendadas: no disponible; el repo menciona explicitamente grafos especificos para "tarjetas graficas que necesitan 32 bits" para Supertonic 3.
- Encaje en GPU de consumo: no confirmado con datos numericos; los tamanos de pack (205 MB para el TTS) son compatibles con modelos ONNX ejecutados en equipos de gama media.
- Opciones de despliegue: inferencia via ONNX Runtime (el repo declara `inference: false` en Hugging Face, el consumo previsto es la extension Dubmotion); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
El repositorio no es un modelo aislado, sino un pipeline. Comparativa por componentes frente a alternativas razonables:

| Componente | Rango | Alternativas comparables | Comentario |
|---|---|---|---|
| TTS turco | Supertonic 3 (ONNX 16 bits) | Otros TTS ONNX multilingues | La licencia Open RAIL-M impone restricciones; los detalles exactos de calidad no estan publicados |
| ASR en, ru, uk | tinyasr | Whisper (tambien incluido en el pack opcional) | Whisper se incluye solo en ingles con timestamps |
| VAD | Silero VAD | modelos VAD de produccion como WebRTC VAD | Silero VAD licencia MIT, ampliamente adoptado |
| Traduccion en-tr | QuickMT int8 | traductores nativos del navegador | Se descarga solo cuando el navegador no aporta traductor propio |
| Diarizacion | WeSpeaker ResNet34-LM | otros embeddings de hablante | ResNet34-LM con cuantizacion int8 |

No se publican cifras comparativas de rendimiento; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias
- Supertonic 3 esta bajo BigScience Open RAIL-M, con restricciones de uso: no se permite vulnerar la ley, perjudicar o explotar personas, difundir desinformacion lesiva, imitar a una persona sin consentimiento, acosar, discriminar, dar consejo medico, tomar decisiones sobre derechos legales, aplicarse a fuerzas de seguridad ni publicar voz sintetica sin indicar que procede de una maquina.
- El repositorio redistribuye modelos de terceros, por lo que el uso comercial depende del componente: Supertonic 3 con RAIL-M restrictiva; QuickMT y WeSpeaker CC BY 4.0; Silero VAD MIT; tinyasr y Whisper Apache-2.0; el lexicon derivado de CMUdict con licencia estilo BSD.
- El autor no es afiliado a los creadores originales; para uso propio recomienda acudir a los repositorios fuente.
- El campo `inference: false` en Hugging Face indica que no hay endpooints de inferencia habilitados en Hub.
- No existen benchmarks publicados para el conjunto ni por componente en la informacion disponible.
- La tabla de posiciones de QuickMT se recorta a 288 entradas, lo que limita la longitud de entrada para traducir.
- Whisper small.en solo cubre ingles; para ru o ucraniano hay que confiar en tinyasr.
- El idioma de salida de TTS es turco; no se documenta soporte de sintesis en otros idiomas.
- El repositorio se actualiza a fecha 2026-12-30 y no tiene descargas ni likes registrados en Hugging Face, lo que limita la evidencia empirica de uso en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/dubmotion/dubmotion-models
- Web del proyecto: https://cebersaban44-rgb.github.io/dubmotion/en/
- Codigo fuente de la extension: https://github.com/cebersaban44-rgb/dubmotion
- Avisos y atribuciones: https://huggingface.co/dubmotion/dubmotion-models/blob/main/models__NOTICE.txt
- Licencias empaquetadas: https://huggingface.co/dubmotion/dubmotion-models/tree/main/licenses
- Licencia Supertonic 3 (Open RAIL-M): https://huggingface.co/dubmotion/dubmotion-models/blob/main/licenses/supertonic-3-OpenRAIL-M.txt
- Licencia Silero VAD (MIT): https://huggingface.co/dubmotion/dubmotion-models/blob/main/licenses/silero-vad-MIT.txt
- Licencia CMUdict (BSD): https://huggingface.co/dubmotion/dubmotion-models/blob/main/licenses/cmudict-BSD.txt
- Modelo base Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- tinyasr (fuente): https://github.com/dkaraush/tinyasr
- Silero VAD (fuente): https://github.com/snakers4/silero-vad
- Silero VAD en Hugging Face: https://huggingface.co/onnx-community/silero-vad
- WeSpeaker ResNet34-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- WeSpeaker en onnx-community: https://huggingface.co/onnx-community/wespeaker-voxceleb-resnet34-LM
- QuickMT en-tr: https://huggingface.co/quickmt/quickmt-en-tr
- QuickMT int8: https://huggingface.co/value-productions/quickmt-en-tr-int8
- Whisper small.en: https://huggingface.co/openai/whisper-small.en
- Whisper small.en ONNX timestamped: https://huggingface.co/onnx-community/whisper-small.en_timestamped
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
