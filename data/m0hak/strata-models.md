# m0hak/strata-models

## Resumen

Strata Models es un repositorio de cuatro modelos convertidos a ONNX y ONNX Runtime por m0hak para su uso en Strata, una aplicacion web de reproduccion y separacion de pistas musicales ("stem deck") que se ejecuta en el navegador. El paquete agrupa las piezas necesarias para separar una cancion en cuatro capas (bateria, bajo, voz y otros), detectar tiempos de negra y secciones estructurales, reconocer acordes y emparejar canciones mediante embeddings. Todos los modelos son conversiones de trabajos previos de terceros: HTDemucs de Meta, All-In-One, BTC y CLAP de LAION.

El proposito del repositorio no es publicar una arquitectura nueva, sino empaquetar los pesos en formatos compatibles con ONNX Runtime Web para que la inferencia de audio ocurra localmente en el navegador sin servidor. El repo ocupa 0,2 GB e incluye cuatro archivos: un HTDemucs en fp16, dos modelos ORT (All-In-One y BTC) y un CLAP cuantizado a 8 bits.

Es relevante en este momento porque ilustra el patron de despliegue de modelos de audio en el cliente: conversiones a ONNX, cuantizacion agresiva de modulos auxiliares y una licencia mixta que combina codigo MIT, pesos Apache 2.0 y pesos de HTDemucs restringidos a uso personal y de investigacion. El proyecto se creo el 27 de diciembre de 2026 y aun no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | conjunto heterogeneo de modelos de separacion de fuentes (HTDemucs), seguimiento de tiempos y estructura (All-In-One), reconocimiento de acordes (BTC) y embeddings de audio-texto (CLAP), todos convertidos a ONNX/ORT |
| Parametros totales | no disponible (no se publica el conteo por archivo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; modelo de audio, no pone disponible una ventana de tokens (no disponible) |
| Tipos de cuantizacion | fp16 (`htdemucs_fp16.onnx`) y 8 bits (`clap_q8.ort`); los dos `.ort` restantes no detallan cuantizacion |
| Idiomas soportados | no disponibles (modelos de audio/musica, no de texto) |
| Licencia | mixed-see-below (compuesta: codigo MIT, pesos de HTDemucs solo personales y de investigacion, All-In-One MIT, BTC MIT, CLAP Apache 2.0) |
| Formato de pesos | ONNX (`htdemucs_fp16.onnx`) y ONNX Runtime (`structure1.ort`, `chords.ort`, `clap_q8.ort`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos. Cada archivo es una conversion a ONNX o al formato de ONNX Runtime de un modelo existente, realizada con scripts publicados en el directorio `engine` de la rama `stem-deck` del repositorio `17mohak/strata`.

- `htdemucs_fp16.onnx`: HTDemucs (Meta), separacion en cuatro stems, convertido a precision fp16.
- `structure1.ort`: All-In-One, utilizado para detectar tiempos de negra y segmentar secciones estructurales.
- `chords.ort`: BTC (ISMIR 2019), reconocimiento de acordes.
- `clap_q8.ort`: CLAP (LAION, `clap-htsat-unfused`), cuantizado a 8 bits, para comparar canciones a partir de embeddings.

No se publican datos sobre volumen de entrenamiento, composicion de datasets ni si los modelos originales emplearon RLHF, DPO o tecnicas equivalentes; esa informacion reside en los repositorios originales de cada modelo.

## Capacidades

- Separacion de fuentes musicales en cuatro stems (HTDemucs: bateria, bajo, voz y otros), habilitando silenciar o procesar pistas individuales.
- Estimacion de tempo (beats) y segmentacion estructural de la cancion (All-In-One).
- Reconocimiento de acordes a partir del audio.
- Generacion de embeddings audio-texto para buscar o emparejar canciones (CLAP).
- Ejecucion en navegador mediante ONNX Runtime Web: inferencia local sin entorno de servidor.
- Composicion de las cuatro capacidades en un flujo tipo "stem deck", con mezcla y navegacion por secciones.
- No hay soporte declarado de tool calling, agentes, capacidades multilingues de texto, vision ni audio-texto generativo.

## Casos de uso

- Separacion de pistas en el navegador: un DAW ligero o aplicacion web carga `htdemucs_fp16.onnx` con ONNX Runtime Web para aislar voz y bateria de una cancion recien subida por el usuario, sin enviar audio a un servidor.
- Karaoke o pratique de instrumentos: usar el stem de voz o el de bateria silenciado como base para estudiar un instrumento, y resincronizar con los tiempos de negra que predice `structure1.ort`.
- Navegacion por estructura de la cancion: con la segmentacion de All-In-One, la interfaz puede marcar estribillos, puentes y secciones para saltos rapidos y miniaturas de la forma musical.
- Transcripcion de acordes para guitarra: pasar el audio por `chords.ort` para mostrar una cuadricula de acordes sincronizada con la reproduccion.
- Recomendacion y busqueda similar: indexar los embeddings de `clap_q8.ort` en IndexedDB y consultar por similitud vectorial en cliente para "suena como esto" a partir del audio o de una descripcion textual.
- Prototipo de mezcla con stems: combinar los cuatro stems separados con ganancias independientes para preproduccion o edicion rapida de una remezcla sin abrir una estacion de trabajo completa.
- Demo educativa de separacion de fuentes: proyecto de investigacion o docencia que reproduce el pipeline completo en una sola maquina, con el navegador como capa de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete total ocupa 0,2 GB en disco, por lo que los pesos por modelo son pequenos y cabe en tarjetas consumer con holgura.
- Cabe en GPU de consumo: previsiblemente en cualquier GPU con soporte WebGPU o en CPU via WASM, dado el tamano del paquete; no se detalla requisito minimo.
- GPU recomendadas: no disponible; el proyecto esta orientado a ejecucion cliente lada en navegador (WebGPU/WebAssembly) en lugar de servidor.
- Opciones de despliegue: ONNX Runtime Web (navegador); los formatos `.onnx` y `.ort` tambien son compatibles con ONNX Runtime nativo en escritorio/servidor.
- Latencia y throughput: no disponibles; el proyecto indica que HTDemucs esta conversionado a fp16 para reducir coste, pero no publica tiempos medidos.
- Observacion: el cuantizado a 8 bits de CLAP reduce memoria a costa de pequena perdida de fidelidad de embeddings; no se cuantifica dicha perdida.

## Comparativa con modelos similares

| Aspecto | Strata Models (paquete) | Demucs (original, Meta) | Spleeter (Deezer) |
|---|---|---|---|
| Proposito | inferencia cliente de 4 tareas (stems, estructura, acordes, embeddings) | separacion de fuentes | separacion de fuentes |
| Formato | ONNX / ORT, fp16 y 8 bits | PyTorch | TensorFlow |
| Despliegue | navegador (ONNX Runtime Web) | servidor/escritorio PyTorch | servidor/escritorio TensorFlow |
| Licencia | mixta, pesos HTDemucs no comerciales | pesos para uso personal y de investigacion, codigo MIT | MIT |
| Contexto | audio, sin ventana de tokens | audio | audio |
| Rendimiento | sin benchmarks publicados en la ficha | ver papers de Demucs | ver papers de Spleeter |

No se disponen de otros proyectos del mismo perfil (pipeline de inferencia de audio en navegador) para comparar con datos concretos.

## Limitaciones y advertencias

- Licencia mixta con restriccion comercial: los pesos de HTDemucs solo se permiten para uso personal y de investigacion; no se pueden usar en producto vendido. Otros archivos son MIT o Apache 2.0, pero el paquete en conjunto hereda la restriccion del primero.
- Modelos de terceros convertidos: errores o limitaciones de la version original se trasladan; no se garantiza equivalencia numerica con el modelo en PyTorch.
- Cuantizacion a 8 bits de CLAP puede degradar la calidad de los embeddings y, con ello, la calidad del emparejamiento de canciones.
- No soporta idiomas de texto ni tareas linguisticas; los campos de idiomas figuran como no disponibles.
- Sin benchmarks publicados: no es posible inferir calidad (SDR de separacion, exactitud de acordes, etc.) a partir de esta informacion.
- Repositorio recien creado (diciembre de 2026) y sin descargas ni likes; estado de mantenimiento no confirmable.
- Inferencia en navegador dependiente de WebGPU/WebAssembly y del dispositivo del usuario; latencia no reportada.
- Sin informacion sobre sesgos: los modelos originales no publican analisis de sesgo en esta ficha.
- Riesgo de alucinacion no aplica en el sentido de texto, pero los acordes y secciones detectados pueden ser incorrectos sin una senal de confianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m0hak/strata-models
- Aplicacion Strata: https://strata.mohak.codes
- Scripts de conversion: https://github.com/17mohak/strata/tree/stem-deck/engine
- Demucs (Meta): https://github.com/facebookresearch/demucs
- All-In-One: https://github.com/mir-aidj/all-in-one
- BTC (ISMIR 2019): https://github.com/jayg996/BTC-ISMIR19
- CLAP (LAION): https://huggingface.co/laion/clap-htsat-unfused
