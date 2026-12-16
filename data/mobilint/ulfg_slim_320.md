# mobilint/ULFG_Slim_320

## Resumen

ULFG_Slim_320 es un modelo de deteccion de rostros de tipo "ultra light fast generic face detector" (ULFG), publicado por mobilint en formato MXQ para su plataforma de aceleracion Aries-RB. Se trata de un detector de objetos especializado en caras, con un peso de 1.235.776 bytes (aproximadamente 1,2 MB) y un SHA-256 documentado, lo que lo convierte en un modelo extremadamente compacto orientado a despliegue en hardware de borde.

El modelo deriva del proyecto de codigo abierto ultra-light-fast-generic-face-detector-1mb de linzaer y se distribuye bajo licencia MIT. La model card reporta resultados de evaluacion sobre el conjunto WiderFace (3226 muestras), con un hard_ap de 0,38922 en la release check 1.5.1, y un porcentaje de retencion del 99,18 % en hard_ap respecto al modelo de referencia.

Su relevancia radica en su tamano minimo y su compatibilidad con los modos de inferencia de la plataforma Aries-RB (single, multi, global4 y global8), lo que permite ejecutar deteccion facial en dispositivos con recursos muy limitados sin renunciar a un pipeline de validacion reproducible y trazable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo ULFG (ultra-light fast generic face detector); detalles internos de capas no disponibles |
| Parametros totales | No disponible (peso del artefacto: 1.235.776 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | No aplica (deteccion de rostros, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | MXQ (MXQv7); el repositorio incluye tambien referencias a ONNX en los tags |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un detector de rostros ultraligero basado en el proyecto ULFG de linzaer (ultra-light-fast-generic-face-detector-1mb). El artefacto almacenado en el repositorio es un fichero MXQ generado por la release check de mobilint, con soporte para los modos de inferencia `single`, `multi`, `global4` y `global8` de la plataforma Aries-RB.

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un detector de objetos). La unica informacion de entrenamiento o evaluacion disponible es la evaluacion sobre WiderFace: 3226 muestras, protocolo `widerface/widerface-hard-ap@1`, con un hard_ap de 0,38922 y una retencion del 99,18 % respecto al modelo de referencia. El modelo se compila con `inference_scheme: all`.

## Capacidades

- Deteccion de rostros en imagenes (pipeline `object-detection`, tag `face-detection`).
- Ejecucion en los modos de inferencia `single`, `multi`, `global4` y `global8` de la plataforma Aries-RB.
- Despliegue en formato MXQv7 con hash SHA-256 verificable para trazabilidad de releases.
- Modelo de vision puro: no dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion facial.

## Casos de uso

- Control de acceso en dispositivos de borde: el modelo, con apenas 1,2 MB de peso, puede ejecutarse en hardware Aries-RB para detectar rostros en tiempo real en puertas o terminales sin depender de la nube.
- Desbloqueo de dispositivos y autenticacion facial: su tamano minimo permite integrarlo en firmware de camaras o sistemas embebidos con memoria muy limitada.
- Analisis de afluencia en comercios: deteccion de rostros en flujos de video para contar personas en una zona, ejecutando el modelo en el propio dispositivo y evitando el envio de imagenes a servidores externos.
- Pipelines de anonimizacion de video: localizar rostros para aplicar desenfoque antes de almacenar o publicar grabaciones, con inferencia local y bajo consumo de recursos.
- Fotografia y edicion automatizada: deteccion de caras para recorte, enfoque o etiquetado en aplicaciones de camara y galerias, aprovechando la baja latencia de un modelo de 1 MB.
- Investigacion en deteccion facial: como linea base reproducible (release check con run_id, toolchain_hash y SHA-256 documentados) para comparar variantes y modos de inferencia sobre WiderFace.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| WiderFace (3226 muestras) | hard_ap | 0,38922 | Release check 1.5.1, run `20261205T101742Z-3309b250`, toolchain `2ce0bc8a4676` |
| WiderFace | Retencion hard_ap | 99,18 % | Respecto al modelo de referencia |
| Protocolo de evaluacion | `widerface/widerface-hard-ap@1` | - | Conjunto `widerface/val/all-3226` |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 1.235.776 bytes (aproximadamente 1,2 MB), por lo que el consumo de memoria sera minimo.
- GPU recomendadas: no disponibles; el modelo esta orientado a la plataforma Aries-RB de mobilint, no a GPU de proposito general.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con GPU consumer.
- Opciones de despliegue: formato MXQv7 con la libreria `mobilint` y soporte de los modos `single`, `multi`, `global4` y `global8`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULFG_Slim_320 (mobilint) | ~1,2 MB (MXQv7) | No aplica | hard_ap 0,38922 en WiderFace | MIT | Hugging Face + GitHub mobilint |
| ULFG original (linzaer) | ~1 MB | No aplica | No disponible en la informacion | No disponible | GitHub linzaer |
| Otros detectores faciales | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico modelo claramente relacionado es el ULFG original de linzaer, del que este modelo deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un detector facial, cabe esperar sesgos propios del dataset de entrenamiento (WiderFace), pero no se documentan.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo se limita a falsos positivos y falsos negativos en la deteccion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin contexto textual ni soporte linguistico).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia.
- Caveats para produccion: el modelo esta empaquetado en formato MXQv7 y depende de la libreria `mobilint` y de la plataforma Aries-RB; no se documenta compatibilidad con runtimes estandar como ONNX Runtime, lo que limita su portabilidad fuera del ecosistema mobilint. El rendimiento reportado (hard_ap 0,38922) es moderado y proviene de una unica release check; no hay datos de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ULFG_Slim_320
- Repositorio del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/ULFG_Slim_320
- Proyecto original ULFG: https://github.com/linzaer/ultra-light-fast-generic-face-detector-1mb
