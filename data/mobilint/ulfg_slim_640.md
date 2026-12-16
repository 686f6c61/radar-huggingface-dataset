# mobilint/ULFG_Slim_640

## Resumen

ULFG_Slim_640 es un modelo de deteccion de rostros en imagenes publicado por mobilint en Hugging Face, derivado del proyecto original Ultra-Light-Fast-Generic-Face-Detector-1MB de linzaer. El modelo se distribuye en formato MXQv7 (formato propietario de mobilint para su hardware Aries-RB) y esta pensado para ejecutarse en plataformas de inferencia de borde de mobilint, no como un modelo de lenguaje generativo. Su tarea es la deteccion de caras en imagenes de 640 pixeles, con enfasis en un tamano muy reducido (1,69 MB) y un rendimiento medido sobre el conjunto WiderFace.

El modelo se evalua con la metrica hard_ap sobre WiderFace (3226 muestras), obteniendo un valor de 0,49927 en la release check 1.5.1. La relevancia actual radica en su uso como componente de deteccion facial en pipelines de vision por computador desplegados sobre aceleradores de mobilint, con soporte para varios modos de ejecucion (single, multi, global4, global8). No es un modelo de lenguaje ni tiene capacidades de generacion de texto, razonamiento o tool calling.

La ficha se limita a los datos disponibles en la model card y los metadatos de Hugging Face; muchos campos propios de un modelo de lenguaje no aplican o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera para deteccion de objetos (derivada de Ultra-Light-Fast-Generic-Face-Detector-1MB); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en formato MXQv7, cuantizacion propietaria de mobilint no detallada) |
| Idiomas soportados | no disponible (modelo de vision, sin idioma) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (formato propietario de mobilint); tamano del fichero 1.692.245 bytes (1,69 MB) |
| Tarea | object-detection (face-detection) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| SHA-256 | 4a0e69c2cd47bb9edcd338feb7b809292ddbc033d8ef826017c99e744b2964bc |

## Arquitectura y entrenamiento

ULFG_Slim_640 es una red de deteccion facial ligera basada en el proyecto Ultra-Light-Fast-Generic-Face-Detector-1MB. La model card no detalla la arquitectura interna (numero de capas, tipo de backbone, mecanismo de anchors o decodificacion), por lo que no es posible describirla con precision a partir de la informacion disponible. El modelo se compila para el hardware Aries-RB de mobilint y se almacena en el formato MXQv7, con un fichero de 1.692.245 bytes.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens o imagenes, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables a un detector). La unica informacion de evaluacion disponible corresponde a la release check 1.5.1, ejecutada con el toolchain 2ce0bc8a4676 sobre WiderFace (3226 muestras), con un resultado de hard_ap de 0,49927 y un porcentaje de retencion de 99,4185 % respecto a la referencia.

## Capacidades

- Deteccion de rostros en imagenes, con evaluacion sobre WiderFace (metrica hard_ap).
- Ejecucion en modos single, multi, global4 y global8, orientados a distintos esquemas de inferencia sobre el hardware Aries-RB.
- Modelo de vision por computador; no dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales distintas de la deteccion facial.

## Casos de uso

- Deteccion facial en dispositivos de borde: el modelo, con 1,69 MB en formato MXQv7, esta disenado para ejecutarse en el hardware Aries-RB de mobilint, lo que permite integrar deteccion de caras en camaras o dispositivos con recursos limitados.
- Preprocesado para reconocimiento facial: se puede usar como primera etapa de un pipeline que detecta y recorta rostros antes de pasarlos a un modelo de identificacion o verificacion facial.
- Control de acceso y presencia: en aplicaciones de entrada a recintos, el detector localiza caras en la imagen capturada para activar etapas posteriores de autenticacion.
- Analitica de aforo y conteo de personas: combinado con un contador, permite estimar el numero de personas presentes en una escena a partir de las detecciones faciales.
- Moderacion y anonimizacion de imagenes: deteccion de caras para aplicar desenfoque o pixelado en contenidos antes de su publicacion.
- Automatizacion de flujos fotograficos: localizacion de rostros para recorte automatico, centrado o etiquetado en aplicaciones de gestion de imagenes.
- Investigacion en vision por computador: como baseline ligero de deteccion facial para comparar con otros detectores en entornos de recursos reducidos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| WiderFace | hard_ap | 0,49927 | widerface/val/all-3226 (3226 muestras) | Release check 1.5.1, run 20261205T101741Z-ab187620, toolchain 2ce0bc8a4676 |
| WiderFace | retention_percent (hard_ap) | 99,4185 % | widerface/val/all-3226 | Respecto a la referencia de la release check |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo easy_ap o medium_ap de WiderFace, ni comparativas con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ocupa 1,69 MB en disco en formato MXQv7, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible; el modelo esta orientado al hardware Aries-RB de mobilint, no a GPU genericas.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario de mobilint y no se indica soporte para CUDA, ROCm ni otras plataformas.
- Opciones de despliegue: el modelo se distribuye para el runtime de mobilint (libreria `mobilint`), con modos single, multi, global4 y global8. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ULFG_Slim_640 (mobilint) | Detector facial CNN ligero | 1,69 MB (MXQv7) | no aplica | hard_ap 0,49927 en WiderFace | MIT | Hugging Face (mobilint) |
| Ultra-Light-Fast-Generic-Face-Detector-1MB (linzaer) | Detector facial CNN ligero | ~1 MB | no aplica | no disponible en la informacion | no disponible en la informacion | GitHub |
| Otras alternativas de deteccion facial | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa identificable a partir de la informacion proporcionada es el proyecto original de linzaer, del que deriva ULFG_Slim_640. No se dispone de datos comparativos de rendimiento con otros detectores faciales.

## Limitaciones y advertencias

- El modelo esta disenado para el hardware Aries-RB de mobilint y el formato propietario MXQv7; no se indica compatibilidad con plataformas estandar como CUDA o CPU generica, lo que limita su portabilidad.
- No se detalla la arquitectura interna ni los datos de entrenamiento, lo que dificulta evaluar sesgos o generalizacion fuera de WiderFace.
- El unico resultado publicado es hard_ap en WiderFace; no hay datos de easy_ap ni medium_ap, ni de otros conjuntos, por lo que el rendimiento en escenarios reales no esta caracterizado.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion adversa, oclusion o caras pequenas: no se documentan analisis de error.
- La licencia MIT permite uso comercial, pero el formato MXQv7 y el runtime de mobilint pueden imponer restricciones practicas de despliegue no detalladas en la model card.
- No es un modelo de lenguaje: no debe usarse para tareas de generacion de texto, razonamiento, codigo o agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB; la informacion de uso en produccion es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ULFG_Slim_640
- Proyecto original (linzaer): https://github.com/linzaer/ultra-light-fast-generic-face-detector-1mb
- Repositorio de modelos mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/ULFG_Slim_640
