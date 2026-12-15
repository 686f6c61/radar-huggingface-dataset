# JoshHughes/p0pc0rn-assistant-drafter-gemma4-e2b

## Resumen

`p0pc0rn-assistant-drafter-gemma4-e2b` es un modelo borrador (drafter) de predicción multi-token (MTP) derivado de `google/gemma-4-E2B-it-assistant`, convertido y cuantizado por el proyecto p0pc0rn (Joshua Hughes). Su función es acelerar las respuestas del asistente `JoshHughes/p0pc0rn-assistant-gemma4-e2b-q4` mediante decodificación especulativa: el drafter propone varias palabras por adelantado y el asistente las verifica en una sola pasada, de modo que la salida final sigue siendo responsabilidad del modelo principal.

El modelo está pensado para ejecución en dispositivo (on-device) con WebGPU, dentro de la aplicación p0pc0rn para móvil, que genera imágenes, vídeos cortos, canciones y vídeos musicales. Se distribuye en un formato propietario denominado `pocketflux.pack/1`, con capas cuantizadas a 8 bits (grupos de 64) y cabeza de salida a 4 bits (grupos de 32) en orden cluster-major, lo que reduce el paquete a 54 MB en un único shard.

Su relevancia es acotada pero concreta: muestra una aproximación práctica a la decodificación especulativa en el borde (edge), con pesos cuantizados agresivamente y un formato empaquetado con verificación sha256 por bloques de 16 MiB. No es un checkpoint de Transformers ni un modelo de propósito general; solo lo consume el motor WebGPU de p0pc0rn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (drafter de predicción multi-token, base `google/gemma-4-E2B-it-assistant`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits por grupos de 64 en capas; 4 bits por grupos de 32 en la cabeza de salida (orden cluster-major) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `pocketflux.pack/1` (`.pfw` shard con datos tensoriales crudos + `manifest.json` con offsets, formas, codificaciones y sha256 por chunk) |

## Arquitectura y entrenamiento

El modelo es un drafter de predicción multi-token (MTP) que acompaña a Gemma 4 E2B-it. En la decodificación especulativa, el drafter genera varios tokens candidatos y el modelo asistente los valida en una única pasada, reduciendo el número de pasos de decodificación secuencial. La proyección previa lee el estado concatenado con el embedding (`[state | embedding]`), según la model card.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión y cuantización se hicieron a partir de `google/gemma-4-E2B-it-assistant` en el commit `2d874ef7`, bajo Apache-2.0 (la model card especifica explícitamente que no se aplican los Gemma Terms of Use). El empaquetado incluye verificación de integridad sha256 por cada bloque de 16 MiB durante la descarga.

## Capacidades

- Predicción multi-token (MTP) para decodificación especulativa junto al asistente Gemma 4 E2B-it.
- Generación de borradores de tokens que el asistente verifica en una sola pasada.
- Ejecución on-device mediante WebGPU en la aplicación p0pc0rn.
- Cuantización mixta 8-bit/4-bit orientada a reducir huella de memoria y tamaño de descarga.
- Formato empaquetado con manifiesto y verificación de integridad por chunks.
- No es un modelo de chat ni de generación autónoma: no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso

- Aceleración de respuestas en la app p0pc0rn: el drafter propone tokens candidatos y el asistente `p0pc0rn-assistant-gemma4-e2b-q4` los valida en una pasada, reduciendo la latencia percibida en móvil.
- Despliegue on-device con WebGPU: el paquete de 54 MB en un único shard cabe en el presupuesto de descarga y memoria de una app móvil, con verificación sha256 por bloques de 16 MiB durante la carga.
- Integración en pipelines de generación multimodal de p0pc0rn (imágenes, vídeos cortos, canciones y vídeos musicales): el drafter acelera la parte de texto del asistente sin cambiar el modelo que decide la respuesta.
- Evaluación de decodificación especulativa en el borde: útil para investigadores que quieran medir el impacto de un drafter MTP cuantizado a 8/4 bits en latencia y throughput en WebGPU.
- Pruebas de formatos empaquetados con integridad verificable: el esquema `manifest.json` + `.pfw` sirve como referencia para distribuir pesos cuantizados con verificación por chunks.
- Prototipado de asistentes locales con presupuesto de memoria muy ajustado: la combinación de cuantización mixta y drafter permite mantener el asistente principal en un tamaño manejable en dispositivos con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ocupa 54 MB en disco (un shard), lo que sugiere una huella de inferencia muy reducida, pero no se documenta el consumo en memoria.
- GPU recomendadas: no disponible; el destino declarado es WebGPU en móvil.
- Compatibilidad con GPU de consumo: no se especifica; el motor es el de p0pc0rn vía WebGPU, no se documenta soporte en CUDA, ROCm ni Metal nativo.
- Opciones de despliegue: exclusivamente el motor WebGPU de p0pc0rn (formato `pocketflux.pack/1`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles; la model card solo afirma cualitativamente que las respuestas llegan antes gracias a la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `p0pc0rn-assistant-drafter-gemma4-e2b` | No disponible | No disponible | Apache-2.0 | `pocketflux.pack/1` | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E2B-it-assistant` | No disponible | No disponible | Apache-2.0 (segun la model card del derivado) | Checkpoint original de Google | Hugging Face |
| `JoshHughes/p0pc0rn-assistant-gemma4-e2b-q4` | No disponible | No disponible | No disponible | `pocketflux.pack/1` | Hugging Face (modelo asistente emparejado) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Solo funciona como drafter de decodificación especulativa: no es un modelo de chat ni de generación autónoma, y no debe usarse como asistente principal.
- Formato propietario `pocketflux.pack/1`: solo lo lee el motor WebGPU de p0pc0rn; no es un checkpoint de Transformers y no se puede cargar en frameworks estándar.
- No se documentan idiomas soportados, longitud de contexto ni datos de entrenamiento, lo que impide evaluar sesgos, alucinación o cobertura lingüística.
- La model card advierte de que la fuente es Apache-2.0 y no los Gemma Terms of Use; conviene verificar las obligaciones de atribución y avisos (`NOTICE.md`) antes de redistribuir.
- La cuantización a 8 bits en capas y 4 bits en la cabeza puede degradar la calidad de las propuestas del drafter; no se publican métricas de aceptación (acceptance rate) ni de aceleración real.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado información de benchmarks; el soporte y la madurez del proyecto son limitados.
- La app p0pc0rn muestra y solicita aceptación de licencias de terceros (LTX-2, FLUX Non-Commercial) antes de la primera descarga; cualquier uso comercial debe revisar esas condiciones por separado.

## Enlaces

- Hugging Face: https://huggingface.co/JoshHughes/p0pc0rn-assistant-drafter-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Asistente emparejado: https://huggingface.co/JoshHughes/p0pc0rn-assistant-gemma4-e2b-q4
- X oficial del proyecto: https://x.com/p0pc0rnapp
- X de Joshua Hughes: https://x.com/joshhughes___
