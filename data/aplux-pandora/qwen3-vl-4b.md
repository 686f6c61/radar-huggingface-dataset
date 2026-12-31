# APLUX-Pandora/Qwen3-VL-4B

## Resumen

Qwen3-VL-4B de APLUX-Pandora es una adaptacion del modelo multimodal Qwen/Qwen3-VL-4B-Instruct de Alibaba, empaquetada en el formato cifrado `.pnpu` para su ejecucion sobre aceleradores NPU Hexagon de Qualcomm mediante el runtime Pandora PNPU. El modelo procesa entradas de texto, imagen y video y genera respuestas textuales, con un enfoque claro en el despliegue en dispositivos de borde (edge) con SoCs QCS8550, QCS8625, QCS8275 y QCS9075.

La propuesta no es un modelo nuevo entrenado desde cero, sino una distribucion cuantizada y cifrada de un modelo base de 4.000 millones de parametros aproximadamente, con pesos en Q4_K_M (o Q4_0) para el modelo de lenguaje y Q8_0 para el proyector de vision. El objetivo es habilitar inferencia multimodal local en hardware Qualcomm sin necesidad de instalar un runtime NPU independiente, ya que se apoya en Aidlux LMS.

Su relevancia radica en que ejemplifica una tendencia creciente: adaptar modelos VLM open source de tamano medio a NPUs de bajo consumo para escenarios offline, con requisitos de privacidad estrictos o sin conectividad, donde no es viable ejecutar el modelo en GPU en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3-VL-4B-Instruct (detalles internos no disponibles) |
| Parametros totales | ~4.000 millones (heredados del modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens en el ejemplo de la API Python; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (recomendada, ~2,34 GiB), Q4_0 (~2,21 GiB) para el LM; Q8_0 (~433 MiB) para el proyector de vision (`mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | `aplux-pandora-model-adaptations` para las contribuciones de APLUX; Apache-2.0 para modelo base, tokenizer y configuracion originales |
| Formato de pesos | `.pnpu` (formato cifrado propietario para NPU Hexagon de Qualcomm) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del VLM Qwen3-VL-4B-Instruct, que combina un backbone de lenguaje tipo transformer con un proyector de vision que inyecta representaciones visuales en el espacio del modelo de lenguaje. APLUX-Pandora redistribuye este modelo en dos componentes: un language model cuantizado a Q4_K_M o Q4_0 y un vision projector (`mmproj`) cuantizado a Q8_0. Ambos se empaquetan en el formato `.pnpu` cifrado, disenado para ejecutarse sobre el runtime Pandora PNPU en NPUs Hexagon integrados en SoCs Qualcomm (QCS8550, QCS8625, QCS8275, QCS9075).

No se dispone de informacion sobre el proceso de entrenamiento o fine-tuning especifico de esta adaptacion, ni sobre datasets, numero de tokens, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas anadidas por APLUX-Pandora. El modelo hereda las capacidades del base Qwen3-VL-4B-Instruct, y la aportacion del autor se centra en el empaquetado cifrado, la cuantizacion optimizada para NPU y la integracion con el SDK Pandora y Aidlux LMS.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre entradas multimodales (texto, imagen y video) mediante pipeline `image-text-to-text`.
- Comprension visual: descripcion de imagenes y frames de video (el ejemplo de la model card muestra una peticion de descripcion concisa de una imagen).
- Conversacion multi-turno: la API Python acepta listas de mensajes con roles y contenido multimodal estructurado.
- Soporte multilingue: no disponible segun la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modos especiales (thinking, audio, etc.): no disponibles mas alla del soporte imagen/video-texto.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo permite describir y responder preguntas sobre imagenes o frames de video directamente en un dispositivo con SoC Qualcomm, sin conexion a la nube y con los datos permaneciendo en local.
- Inspeccion de calidad industrial en planta: integrado en camaras o equipos con NPU Hexagon, el modelo puede describir anomalias visibles en frames de video capturados en tiempo real, aprovechando el empaquetado Q4_K_M de ~2,34 GiB que cabe en el presupuesto de memoria de estos SoCs.
- Asistencia a personas con discapacidad visual: el modelo puede narrar el contenido de imagenes capturadas por una camara del dispositivo, con inferencia local para eliminar dependencia de conectividad y preservar privacidad.
- Analisis de documentos y capturas: extraccion de informacion estructurada a partir de fotos de documentos, etiquetas o graficos en aplicaciones moviles o embebidas con NPU Qualcomm.
- Escenarios sin conectividad: aplicaciones en campo (agro, obra, logistica) donde el dispositivo debe procesar imagenes en local y no existe cobertura de red, usando el runtime Pandora y Aidlux LMS como unica dependencia.
- Prototipado de VLM en SDK Pandora: el modelo actua como referencia para desarrolladores que quieran integrar un VLM en la API Python (`pandora_qwen3_vl.LanguageModel`) y probar demos web antes de desplegar variantes propias adaptadas a sus SoCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos consumen aproximadamente 2,34 GiB (Q4_K_M) o 2,21 GiB (Q4_0) para el LM mas ~433 MiB para el proyector de vision Q8_0; el total ronda los 2,7-2,8 GiB en disco y debe caber en la memoria accesible del NPU y del sistema.
- GPU o acelerador recomendado: NPU Hexagon integrado en SoCs Qualcomm QCS8550, QCS8625, QCS8275 y QCS9075; no se mencionan GPU de consumo (RTX 4090, etc.) porque los pesos `.pnpu` estan cifrados y pensados para el runtime Pandora PNPU.
- Compatibilidad con GPU de consumo: no soportada segun la informacion disponible (los archivos `.pnpu` no son pesos GGUF ni safetensors estandar).
- Opciones de despliegue: demo web y SDK Python del repositorio GitHub de APLUX-Pandora; requiere Aidlux LMS (comprobacion con `sudo lms check`), sin instalacion separada del runtime NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio en Hugging Face: 60,3 GB, aunque los artefactos `.pnpu` descritos ocupan solo unos pocos GiB; el repositorio incluye otros ficheros y variantes no detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-4B | ~4B | 8192 tokens en API (maximo no disponible) | `.pnpu` cifrado | `aplux-pandora-model-adaptations` + Apache-2.0 para el base | Hugging Face (repo APLUX-Pandora) |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | no disponible en esta ficha | safetensors (estandar HF) | Apache-2.0 (segun NOTICE del modelo adaptado) | Hugging Face (modelo oficial Qwen) |
| Otros VLM de ~4B para edge (p. ej. adaptaciones para NPU de otros fabricantes) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con benchmarks y con alternativas de terceros no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos usan el formato cifrado `.pnpu` y solo se cargan con el SDK Pandora y el runtime PNPU; no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI.
- No se ha publicado informacion sobre sesgos, tasas de alucinacion o evaluacion de calidad de la adaptacion; se heredan los riesgos del modelo base Qwen3-VL-4B-Instruct.
- La licencia `aplux-pandora-model-adaptations` aplica a las contribuciones de APLUX; el modelo base, tokenizer y configuracion conservan Apache-2.0. Es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` y `NOTICE` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes a fecha de la informacion proporcionada, y la grabacion de demo esta reservada para una version posterior; la madurez de produccion no esta demostrada.
- Requiere hardware Qualcomm con NPU Hexagon de las gamas listadas (QCS8550/8625/8275/9075) y Aidlux LMS; no es portable a otras plataformas.
- No se han detallado los idiomas soportados ni las tareas de razonamiento o tool calling verificadas en la adaptacion.
- La fecha de creacion del repositorio es muy reciente (diciembre de 2026) y el tamano del repo (60,3 GB) es significativamente mayor que los artefactos `.pnpu` descritos, por lo que conviene inspeccionar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/examples/README.md
- Licencia Pandora Model SDK: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
