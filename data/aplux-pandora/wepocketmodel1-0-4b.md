# APLUX-Pandora/WePocketModel1.0-4B

## Resumen

WePocketModel1.0-4B (repositorio APLUX-Pandora) es una adaptación del modelo base tencent/WePocketModel1.0-4B, un modelo multimodal de vision-lenguaje de 4.000 millones de parámetros aproximadamente, orientado a inferencia en NPUs Qualcomm Hexagon. APLUX-Pandora empaqueta los pesos en el formato propietario AIDEM y en paquetes cifrados `.pnpu` ligados a la autorización de Aidlux LMS, de modo que el modelo solo se carga a través del SDK `pandora_wepocket_4b` y del repositorio de demostración asociado.

El problema que resuelve es llevar un modelo vision-lenguaje de ~4B a SoCs móviles y de borde (QCS8550, QCS9075, QCS8625, QCS8275) sin requerir instalación separada de QNN: basta con que `lms check` devuelva verdadero. La variante añade además un módulo nativo de decisión denominado JEV (`decision_slot.f32` y `decision_head.f32`), orientado a tareas de toma de decisión sobre la salida del modelo.

Es relevante ahora porque demuestra un flujo de despliegue multimodal cerrado (pesos cifrados, cuantizaciones Q4_0, Q4_K_M para el LLM y Q8_0/F16 para el proyector multimodal) sobre NPU de Qualcomm, un entorno históricamente difícil para modelos de este tamaño. El repositorio tiene 6,3 GB, 0 descargas y 0 likes en el momento de la consulta, y se publicó el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-lenguaje; se infiere transformer, no confirmado en la model card) |
| Parametros totales | ~4B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q4_K_M (LLM); Q8_0 y F16 (proyector multimodal `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | `other` (nombre: aplux-pandora-model-adaptations); pesos originales de tencent/WePocketModel1.0-4B bajo Apache-2.0 |
| Formato de pesos | AIDEM y `.pnpu` cifrado (en `targets/pnpu/`); ficheros auxiliares `decision_slot.f32` y `decision_head.f32` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna (tipo de transformer, número de capas, cabezas de atención, mecanismo de atención por imagen/vídeo) ni sobre el entrenamiento del modelo base tencent/WePocketModel1.0-4B en la información disponible. El pipeline declarado es `image-text-to-text`, lo que confirma que procesa imágenes y texto, y la model card menciona además vídeo.

La contribución de APLUX-Pandora es de empaquetado y adaptación: los pesos se distribuyen en formato AIDEM y en paquetes `.pnpu` cifrados y ligados a la autorización de Aidlux LMS, junto con un proyector multimodal (`mmproj`) y dos cabezas de decisión JEV (`decision_slot.f32`, `decision_head.f32`). No se documento si el ajuste fino añade datos, si hubo RLHF/DPO o qué innovaciones técnicas incorpora la adaptación.

## Capacidades

- Generacion de texto multimodal: conversacion image-text-to-text con prompts que combinan imagenes y texto (ejemplo oficial: describir una imagen).
- Soporte declarado de video, segun la descripcion del repositorio ("text, image, and video").
- Modulo nativo de decision (JEV) para tareas de clasificacion/decision, con cabezas dedicadas empaquetadas junto al modelo.
- Ejecucion en NPU Qualcomm Hexagon via Aidlux LMS, sin QNN independiente.
- API Python (`LanguageModel.from_pretrained`, `generate`) y demo web en el repositorio asociado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo de razonamiento explicito ni multilingüismo.

## Casos de uso

- Asistencia por voz y camara en dispositivo movil: el modelo se ejecuta sobre la NPU Hexagon del SoC y permite consultas sobre la escena capturada por la camara sin salida a la nube, con el SDK cargando pesos `.pnpu`.
- Describe e interpretacion de imagenes en aplicaciones de accesibilidad: el ejemplo oficial (`sample_frame.png` con prompt de descripcion) sirve como base para lectura de contexto visual a baja latencia.
- Analisis de fotogramas de video en el borde: procesar frames sueltos extraidos de un flujo de camara en lugar de cargar un modelo de vision pesado en servidor.
- Clasificacion o despliegue de decisiones guiadas por el slot/head JEV: por ejemplo, dar por aceptado o rechazado un evento o una accion sugerida por el LLM en flujos de automatizacion de dispositivo.
- Prototipado de asistentes multimodal en QCS8550/QCS9075/QCS8625/QCS8275: los cuatro SoCs comparten el paquete cifrado universal, lo que simplifica las pruebas cruzadas entre dispositivos con el mismo binario.
- Integracion en aplicaciones industriales de bolsillo con conectividad intermitente: al ejecutarse en NPU local, la inferencia no depende de cobertura de red.
- Evaluacion de flujos de cuantizacion mixta: la combinacion Q4_0/Q4_K_M para el modelo y Q8_0/F16 para `mmproj` permite medir el impacto de la cuantizacion en calidad visual sobre hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoCs objetivo: Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275, todos mediante el paquete universal `targets/pnpu/`.
- Requisito de plataforma: Aidlux LMS activo (`sudo lms check` debe devolver verdadero). No se necesita instalacion QNN aparte.
- VRAM no disponible; al estar orientado a NPU, la cifra relevante seria la memoria del dispositivo, no de una GPU de escritorio.
- No se documenta que el modelo pueda ejecutarse en GPU consumer (RTX 4090, etc.): el formato `.pnpu` cifrado esta ligado a Aidlux LMS y no se distribuyen pesos safetensors/GGUF abiertos.
- Despliegue: SDK `pandora_wepocket_4b` (repositorio `APLUX-Pandora/wepocket-1.0-4b-demo`), demo web, API Python. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en NPU Qualcomm | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/WePocketModel1.0-4B | ~4B | no disponible | other (adaptaciones) + Apache-2.0 pesos base | Si (Hexagon, Aidlux LMS) | Publicado 23-12-2026, 0 descargas |
| tencent/WePocketModel1.0-4B | ~4B | no disponible | Apache-2.0 | No documentado | Modelo base referenciado |
| Alternativas 4B vision-lenguaje genericas | ~4B | no disponible | no disponible | No disponible | No comparadas en la documentacion |

No se dispone de datos para fabricar una comparativa numerica con modelos equivalentes (por ejemplo, otros VLM de ~4B desplegables en movil): no hay benchmark ni descripcion comparativa publicada.

## Limitaciones y advertencias

- El modelo se distribuye en formato cifrado `.pnpu` atado a la autorizacion de Aidlux LMS: no es un artefacto abierto portable a otros entornos.
- La licencia `aplux-pandora-model-adaptations` ("other") restringe qué parte puede usar el usuario y en que condiciones comerciales; los pesos y configuracion originales de tencent/WePocketModel1.0-4B conservan Apache-2.0, segun el aviso de licencias del repositorio.
- La model card no documenta idiomas, contexto, arquitectura ni tamanos exactos, por lo que no se pueden confirmar prestaciones mas alla de lo declarado en el repositorio.
- No hay resultados de benchmarks publicados: no es posible certificar calidad frente a modelos equivalentes.
- Repositorio nuevo (creado el 23-12-2026, actualizado el 25-12-2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion.
- La demo de video esta reservada a una grabacion posterior a la publicacion, segun la model card.
- Riesgo de alucinacion y sesgos no evaluables con la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/APLUX-Pandora/WePocketModel1.0-4B
- Modelo base: https://huggingface.co/tencent/WePocketModel1.0-4B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo
- Instalacion: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo#1-install
- Ejecucion de la demo web: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo#3-run-the-web-demo
- API Python: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/wepocket-1.0-4b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/WePocketModel1.0-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
