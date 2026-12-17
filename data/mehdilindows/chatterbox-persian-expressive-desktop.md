# mehdilindows/Chatterbox-Persian-Expressive-Desktop

## Resumen

Chatterbox Persian Expressive Desktop es una distribucion portable para Windows x64 del modelo de sintesis de voz Chatterbox Persian Expressive, una adaptacion al persa (farsi) del modelo Chatterbox de Resemble AI realizada por Ramin Mahmoodi. El paquete, mantenido por mehdilindows, no entrena pesos nuevos: empaqueta los pesos existentes junto con un entorno Python, las dependencias y una interfaz web local en persa con direccion de texto derecha-a-izquierda (RTL).

El objetivo es facilitar la generacion local de voz en persa con control de pronunciacion, seleccion de voz de referencia (subida o grabada desde la propia aplicacion) y herramientas de salida (WAV y MP3). La version 1.0.1 anade correcciones de runtime, generacion de candidato unico, modelo residente en memoria tras la primera inferencia y optimizaciones de atencion con SDPA, aunque el autor no reclama ninguna mejora numerica de velocidad.

Es relevante porque cubre un nicho poco atendido: TTS expresivo en persa ejecutado completamente en local sobre GPU NVIDIA en Windows, sin necesidad de instalar Python, pip ni CUDA Toolkit, y con una interfaz utilizable por usuarios no tecnicos. El repositorio ocupa 5,9 GB y el paquete extraido aproximadamente 8,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Chatterbox de Resemble AI; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa); interfaz bilingue persa/ingles |
| Licencia | other (mixed-component-licenses, con enlace a LICENSING.md) |
| Formato de pesos | no disponible (pesos incluidos en el paquete ZIP portable; no se detalla el formato) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo de salida | 24 kHz (WAV) |
| Formato de salida | WAV y MP3 |
| Plataforma soportada | Windows 10/11 x64, GPU NVIDIA con CUDA 12.4 |
| Libreria | chatterbox |
| Modelo base | ramin-mahmoodi/Chatterbox-Persian-Expressive |
| Tamano del repo | 5,9 GB |
| Tamano extraido | ~8,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es Chatterbox, desarrollado por Resemble AI, y la adaptacion al persa Persian Expressive fue realizada por Ramin Mahmoodi. El trabajo de mehdilindows se limita a la interfaz de usuario, las correcciones de runtime y el empaquetado de escritorio; segun la model card, los pesos del modelo de voz no han sido modificados y este lanzamiento no es resultado de un entrenamiento nuevo.

Las mejoras tecnicas documentadas son de runtime, no de arquitectura: generacion de candidato unico, mantenimiento del modelo en memoria tras la primera generacion, optimizacion de la ruta de atencion con SDPA para reducir trabajo repetido, y validacion de tokens y de la salida generada para reducir audio no deseado. El autor indica explicitamente que no se reclama ninguna mejora numerica de velocidad y que la calidad del resultado depende del texto de entrada y de la grabacion de referencia. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en persa a partir de texto con escritura persa.
- Clonacion de voz mediante audio de referencia: carga de un archivo de muestra o grabacion directa dentro de la aplicacion, seleccion del hablante y generacion con esa voz.
- Control de tono y velocidad de lectura.
- Diccionario de pronunciacion personal con persistencia en el navegador.
- Division del texto en fragmentos y configuracion de pausas entre ellos.
- Interfaz RTL en persa, con diseno adaptable a escritorio y movil.
- Reproduccion integrada y exportacion a WAV y MP3.
- Parada segura y reanudacion del procesamiento.
- Ejecucion completamente local: la generacion no requiere internet tras la extraccion; la aplicacion sirve en 127.0.0.1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada mas alla de la voz de referencia.

## Casos de uso

- Locucion de contenidos en persa para medios y creadores: el modelo permite generar narraciones con una voz de referencia propia, ajustando tono y velocidad, y exportar directamente a WAV o MP3 para su publicacion.
- Audiolibros y lectura de documentos: el diccionario de pronunciacion personal y la division en fragmentos con pausas configurables permiten corregir terminos concretos y mantener un ritmo consistente en textos largos.
- Accesibilidad para personas con discapacidad visual: conversion de textos persas en voz local sin depender de servicios en la nube, lo que preserva la privacidad del contenido.
- Prototipado de asistentes de voz en persa: el paquete ofrece un backend TTS local y reproducible sobre el que construir interfaces conversacionales o integrar sintesis en aplicaciones de escritorio.
- Doblaje y preproduccion audiovisual: generacion de borradores de voz en off con distintas voces de referencia para evaluar guiones antes de la grabacion definitiva.
- Educacion y aprendizaje de idiomas: produccion de materiales de escucha en persa con pronunciacion controlada mediante el diccionario personal.
- Pruebas de calidad de TTS en investigacion: al ser un paquete autocontenido con pesos fijos, sirve como referencia reproducible para comparar variantes del modelo base o de las correcciones de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la conversion real de la version 1.0.1 se verifico con la insercion automatica de kasra activada y desactivada en el sistema anfitrion, con salida WAV a 24 kHz, y que se probaron la interfaz de escritorio y movil, la grabacion y carga de voz, MP3, el cambio de velocidad y el cambio de carpeta. No se aportan cifras de latencia, throughput ni metricas subjetivas de calidad (MOS).

## Requisitos de hardware

- VRAM: minimo 7 GiB de memoria de GPU libre para cargar el modelo; se recomienda una tarjeta de 12 GB.
- GPU: NVIDIA con driver compatible con CUDA 12.4. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- GPU de consumo: el requisito de 12 GB recomendados apunta a tarjetas de gama alta de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), aunque el autor no cita modelos exactos.
- CPU, AMD y macOS: no soportados en este paquete.
- Almacenamiento: ~8,5 GB extraidos, mas al menos 12 GB libres para extraccion y salidas, adicionales al espacio del ZIP.
- Despliegue: aplicacion portable para Windows x64. Se ejecuta Start.cmd, que levanta una interfaz web local en 127.0.0.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no reclama ninguna mejora numerica de velocidad.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (parametros, contexto, benchmarks o licencias de alternativas). La unica referencia disponible es el modelo base ramin-mahmoodi/Chatterbox-Persian-Expressive, del que esta distribucion hereda los pesos sin cambios y al que anade la capa de aplicacion de escritorio.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mehdilindows/Chatterbox-Persian-Expressive-Desktop | Distribucion de escritorio (este modelo) | no disponible | no aplica (TTS) | other (mixed-component-licenses) | Hugging Face, ZIP portable Windows x64 |
| ramin-mahmoodi/Chatterbox-Persian-Expressive | Modelo base adaptado al persa | no disponible | no aplica (TTS) | no disponible | Hugging Face |
| Chatterbox (Resemble AI) | Modelo original | no disponible | no aplica (TTS) | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia mixta: la licencia es "other" con nombre mixed-component-licenses y un archivo LICENSING.md aparte. Es imprescindible revisar ese documento antes de cualquier uso comercial, ya que los componentes empaquetados pueden tener condiciones distintas.
- Solo persa: el modelo esta orientado al persa (fa); no se documenta soporte de otros idiomas de sintesis.
- Solo Windows x64 con GPU NVIDIA: no hay soporte para CPU, AMD ni macOS en este paquete.
- Requisito de VRAM elevado para ser un modelo TTS: minimo 7 GiB libres y 12 GB recomendados, lo que excluye muchas GPU de consumo de gama media.
- Calidad dependiente de la entrada: el autor advierte que la calidad del resultado depende del texto y de la grabacion de referencia; no se ofrecen garantias ni metricas objetivas.
- Riesgo de audio no deseado: aunque se aplican correcciones de runtime y validacion de tokens y salida, la model card no afirma que el problema este eliminado.
- Uso de voces de referencia: solo deben cargarse audios para los que se tenga permiso de uso; la responsabilidad recae en el usuario.
- Persistencia de configuracion en el navegador: los ajustes y el diccionario de pronunciacion se guardan en el navegador; cambiar el puerto o el origen puede hacer que se pierda el acceso a esa configuracion.
- Proyecto sin traccion publica: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No es un modelo nuevo: no debe citarse como un entrenamiento o fine-tuning original; los pesos son los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop
- Descarga del paquete portable 1.0.1 (Windows x64): https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/resolve/main/ChatterboxPersianDesktop-1.0.1-Windows-x64.zip?download=true
- Documento de licencias: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/blob/main/LICENSING.md
- Modelo base: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive
- Muestra de audio 1: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/resolve/main/sample-01.wav?download=true
- Muestra de audio 2: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/resolve/main/sample-02.wav?download=true
