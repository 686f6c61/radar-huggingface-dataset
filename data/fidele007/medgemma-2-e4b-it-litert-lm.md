# fidele007/medgemma-2-e4b-it-litert-lm

## Resumen

MedGemma 2 E4B IT (LiteRT-LM) es una copia sin modificaciones del archivo `medgemma-2-e4b-it.litertlm` publicado originalmente por el colectivo `litert-community` en Hugging Face, redistribuido por el usuario `fidele007` para su uso en el visor Axora. El modelo subyacente es `google/medgemma-2-E4B-it`, un modelo multimodal especializado en dominio sanitario desarrollado por Google dentro de la familia Health AI Developer Foundations (HAI-DEF). El repositorio no contiene pesos en formato safetensors ni GGUF, sino un artefacto empaquetado para el runtime LiteRT-LM (antiguo TensorFlow Lite), pensado para inferencia eficiente en dispositivo.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tune, sino de una redistribución binaria de un modelo de Google. El interés técnico reside en el formato de despliegue (LiteRT-LM), que permite ejecutar un modelo médico de aproximadamente 4.000 millones de parámetros en entornos con recursos limitados, y en las restricciones legales de la licencia HAI-DEF, que limita el uso a investigación y evaluación y prohíbe explícitamente el diagnóstico clínico o la atención al paciente.

No se dispone de información publicada en este repositorio sobre arquitectura interna, número exacto de parámetros, longitud de contexto, idiomas soportados ni datos de entrenamiento; la model card se limita a declarar la procedencia del archivo, su hash SHA-256 y las condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Google MedGemma 2; artefacto empaquetado para LiteRT-LM) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4.000 millones, sin confirmacion en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto `.litertlm` incorpora un formato propio del runtime LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use; etiquetada como `other` |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del repo 4,7 GB |
| Modelo base | google/medgemma-2-E4B-it |
| Revision de origen | `077ef7b1dcf9f25bc846966d45fbe7f9264a3ddc` |
| SHA-256 del artefacto | `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793` |
| Modalidad | no disponible (el nombre `-it` indica instruccion; el prefijo MedGemma sugiere dominio medico) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible ningun detalle sobre la arquitectura del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO o similares). El repositorio es una copia byte a byte del artefacto de `litert-community`, verificado mediante hash SHA-256, por lo que no aporta informacion adicional sobre el proceso de entrenamiento de Google.

La unica innovacion tecnica constatable es el formato de empaquetado: LiteRT-LM es el runtime de Google derivado de TensorFlow Lite orientado a inferencia en dispositivo (movil, edge y entornos con aceleracion limitada). El artefacto de 4,7 GB sugiere pesos cuantizados de forma agresiva respecto a un checkpoint en precision completa, aunque el nivel exacto de cuantizacion no se especifica.

## Capacidades

- No se documentan capacidades concretas en la informacion proporcionada.
- El sufijo `-it` del modelo base indica ajuste por instrucciones, por lo que cabe esperar generacion de texto conversacional, sin confirmacion en este repositorio.
- El prefijo `MedGemma` y la licencia HAI-DEF apuntan a un modelo especializado en dominio sanitario, sin detalle de tareas soportadas.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos medicos en investigacion: el artefacto puede cargarse en el runtime LiteRT-LM para reproducir experimentos academicos sobre tareas clinicas sinteticas, respetando la restriccion de uso exclusivo para investigacion y evaluacion.
- Despliegue en dispositivo edge para prototipos: el formato `.litertlm` esta disenado para ejecucion local en hardware con recursos limitados, lo que permite probar flujos de inferencia sin infraestructura de servidor.
- Integracion en el visor Axora: el autor declara explicitamente este uso, de modo que el repositorio sirve como dependencia binaria de una aplicacion de visualizacion.
- Verificacion de integridad de artefactos: el hash SHA-256 publicado permite auditar que el binario desplegado coincide con la revision oficial de `litert-community`.
- Docencia sobre formatos de despliegue: util para ilustrar las diferencias entre artefactos LiteRT-LM y checkpoints convencionales en safetensors o GGUF.
- Desarrollo de pipelines de evaluacion offline: al ser un binario autocontenido de 4,7 GB, simplifica la distribucion de entornos de prueba reproducibles entre equipos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del artefacto es de 4,7 GB, lo que da una cota inferior orientativa del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el runtime LiteRT-LM esta orientado a aceleradores en dispositivo (CPU, GPU movil y NPU) mas que a GPU de escritorio.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM; no se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fidele007/medgemma-2-e4b-it-litert-lm | no disponible (~4B por nomenclatura) | no disponible | `.litertlm` | HAI-DEF (uso restringido) | Hugging Face |
| google/medgemma-2-E4B-it (modelo base) | no disponible | no disponible | no disponible en esta ficha | HAI-DEF | Hugging Face |
| litert-community/medgemma-2-e4b-it-litert-lm (origen) | no disponible | no disponible | `.litertlm` | HAI-DEF | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones tecnicas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Restriccion de uso explicita: la licencia HAI-DEF limita el modelo a investigacion y evaluacion; la model card declara literalmente que no es apto para diagnostico ni atencion al paciente.
- Seccion 3.2 de los terminos: el autor advierte de que contiene restricciones de uso adicionales que vinculan tambien a terceros a los que se redistribuya el modelo.
- Politica de usos prohibidos: aplica la Prohibited Use Policy de Google HAI-DEF.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; cualquier uso en contexto clinico exige supervision experta y validacion externa.
- Sesgos conocidos: no documentados en este repositorio.
- Limitaciones de contexto e idioma: no disponibles.
- Ausencia de soporte de la comunidad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin issues ni documentacion adicional.
- Trazabilidad: al ser una copia sin modificaciones, cualquier correccion o actualizacion debe obtenerse del repositorio original de `litert-community`, no de esta copia.
- Portabilidad limitada: el formato `.litertlm` no es compatible con los stacks de inferencia habituales en servidor, lo que restringe su uso a entornos LiteRT-LM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fidele007/medgemma-2-e4b-it-litert-lm
- Repositorio de origen: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
