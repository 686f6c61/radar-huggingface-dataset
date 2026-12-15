# JoshHughes/p0pc0rn-assistant-drafter-gemma4-e4b

## Resumen

`p0pc0rn-assistant-drafter-gemma4-e4b` es un modelo borrador (drafter) de prediccion multi-token (MTP) derivado de `google/gemma-4-E4B-it-assistant`, convertido y cuantizado por el proyecto p0pc0rn (Joshua Hughes). Su funcion es acelerar la decodificacion especulativa: propone varios tokens por adelantado y un modelo verificador de mayor capacidad los valida en una sola pasada, de modo que la respuesta final la decide siempre el modelo verificador.

El artefacto ocupa 55 MB en un unico shard y emplea cuantizacion mixta: capas en 8 bits con grupos de 64 y cabeza de salida en 4 bits con grupos de 32 en orden cluster-major. La pre-proyeccion lee `[state | embedding]`. Se distribuye en el formato propietario `pocketflux.pack/1` (manifiesto JSON con sha256 por bloque de 16 MiB y shard `.pfw` de datos crudos de tensor), pensado exclusivamente para el motor WebGPU de la app p0pc0rn en dispositivos moviles.

Su relevancia radica en el despliegue on-device: permite reducir la latencia de generacion en el movil sin cambiar la distribucion de salida del modelo verificador, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con prediccion multi-token (MTP), cabezal borrador de decodificacion especulativa |
| Parametros totales | No disponible (repo de 55 MB cuantizado; el modelo base es E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Capas 8-bit (grupos de 64); cabeza de salida 4-bit (grupos de 32, orden cluster-major) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `pocketflux.pack/1`: `manifest.json` + shard `.pfw` (datos crudos de tensor); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo es un drafter de prediccion multi-token que se empareja con un modelo verificador. En el flujo de p0pc0rn, el borrador propone varios tokens y el modelo verificador (`JoshHughes/p0pc0rn-assistant-nemotron-bolt-e4b-q4`, post-entrenado a partir de Gemma 4 E4B) los comprueba en una sola pasada mediante decodificacion especulativa. Cada palabra de la respuesta final sigue siendo eleccion del modelo verificador; el borrador solo reduce el numero de pasos de decodificacion.

La conversion parte de `google/gemma-4-E4B-it-assistant` (commit `8d0031ea`) y aplica cuantizacion por grupos: 8 bits en las capas (grupos de 64) y 4 bits en la cabeza de salida (grupos de 32). La pre-proyeccion consume la concatenacion `[state | embedding]`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Prediccion multi-token como borrador en decodificacion especulativa.
- Aceleracion de la generacion autoregresiva en el motor WebGPU de p0pc0rn.
- Ejecucion on-device en dispositivos moviles mediante WebGPU.
- Integridad verificable por bloques de 16 MiB mediante sha256 en `manifest.json`.
- No es un modelo de proposito general: no se documenta generacion de texto autonoma, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues propias.
- No se documenta soporte de function calling ni de modo de razonamiento.

## Casos de uso

- Aceleracion de inferencia en el movil: el borrador propone tokens que el verificador Nemotron 3.5 Bolt E4B valida en una pasada, reduciendo la latencia percibida en la generacion de respuestas dentro de la app p0pc0rn.
- Autocompletado de texto en tiempo real en interfaces de chat on-device: al predecir varios tokens por paso, la UI puede mostrar texto provisional mientras el verificador confirma.
- Reduccion de consumo energetico en dispositivos moviles: menos pasos de decodificacion implican menos ejecuciones del modelo verificador, lo que es adecuado para sesiones largas con bateria limitada.
- Despliegue en navegador via WebGPU: el formato `pocketflux.pack/1` y la cuantizacion mixta permiten cargar 55 MB en un unico shard, adecuado para entornos con memoria y ancho de banda restringidos.
- Verificacion de integridad en la distribucion de pesos: el manifiesto con sha256 por bloque de 16 MiB permite validar cada descarga, util en actualizaciones OTA de la app.
- Prototipado de decodificacion especulativa con modelos pequenos: sirve como referencia para medir la tasa de aceptacion de tokens entre un drafter MTP y un verificador post-entrenado del mismo linaje (Gemma 4 E4B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto pesa 55 MB en disco, por lo que la huella en memoria es del orden de decenas de MB, pero no se documenta el pico de inferencia.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion via WebGPU en dispositivos moviles; no se documentan GPUs de servidor (A100, H100) ni de consumo (RTX 4090).
- Cabe en GPU consumer: no disponible como dato documentado; el diseno apunta a moviles con WebGPU.
- Opciones de despliegue: exclusivamente el motor WebGPU de p0pc0rn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `pocketflux.pack/1` no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles; el autor afirma que la decodificacion especulativa reduce el tiempo de respuesta, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `p0pc0rn-assistant-drafter-gemma4-e4b` | No disponible (E4B en base) | No disponible | `pocketflux.pack/1` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E4B-it-assistant` | No disponible | No disponible | Checkpoint original | Apache-2.0 (segun la model card) | Hugging Face |
| `JoshHughes/p0pc0rn-assistant-nemotron-bolt-e4b-q4` | No disponible | No disponible | `pocketflux.pack/1` | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Formato propietario: solo lo lee el motor WebGPU de p0pc0rn; no se puede cargar con Transformers, vLLM, llama.cpp u otras herramientas estandar.
- No es un modelo autonomo: sin el verificador correspondiente no produce respuestas completas; su salida siempre debe ser validada.
- Sin datos de benchmarks, contexto, idiomas ni parametros exactos; la evaluacion de calidad no es posible con la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador, pero una tasa de aceptacion baja degradaria el rendimiento en lugar de mejorarlo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.
- Licencia Apache-2.0 heredada del modelo base segun la model card; conviene revisar `LICENSE` y `NOTICE.md` del repositorio antes de uso comercial.
- Dependencia de la app p0pc0rn y de su politica de licencias de terceros (el autor menciona LTX-2 y FLUX Non-Commercial para otros componentes del pack).
- No se documentan sesgos conocidos ni limitaciones de idioma por falta de informacion.

## Enlaces

- Hugging Face: https://huggingface.co/JoshHughes/p0pc0rn-assistant-drafter-gemma4-e4b
- Modelo verificador: https://huggingface.co/JoshHughes/p0pc0rn-assistant-nemotron-bolt-e4b-q4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-assistant
- X oficial del proyecto: https://x.com/p0pc0rnapp
- X del autor: https://x.com/joshhughes___
