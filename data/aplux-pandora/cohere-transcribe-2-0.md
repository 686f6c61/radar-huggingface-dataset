# APLUX-Pandora/Cohere-Transcribe-2.0

## Resumen

Cohere-Transcribe-2.0 es un paquete de inferencia de reconocimiento automatico del habla (ASR) multilingue en 14 idiomas publicado por APLUX-Pandora, derivado mediante ajuste fino del modelo CohereLabs/cohere-transcribe-03-2026 de CohereLabs. El problema que resuelve es ejecutar transcripcion de voz en dispositivos con NPU de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275) sin necesidad de GPU dedicada ni de entornos de inferencia convencionales. La relevancia actual radica en que traslada un modelo de ASR de gran tamano a aceleracion especifica en hardware de borde mediante el formato propietario `.pnpu` y el runtime Pandora PNPU.

El repositorio ocupa 7.3 GB y contiene pesos cifrados: un decodificador cuantizado en Q8_0 y un codificador de audio (`mmproj`) tambien en Q8_0. La carga se realiza a traves del SDK `pandora_cohere_transcribe`, que expone una clase `ASRModel` con un metodo `transcribe()` que devuelve el texto y un motivo de finalizacion. El autor indica que se trata de un modelo privado, por lo que las descargas requieren autenticacion previa con `hf auth login`.

La ficha se publica con informacion limitada: la model card no documenta arquitectura interna, numero de parametros, longitud de contexto, benchmarks ni cuantizaciones alternativas. Los datos no disponibles se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR con decodificador y codificador de audio; arquitectura interna del modelo base no documentada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (decodificador y codificador de audio, formato `.pnpu` cifrado) |
| Idiomas soportados | 14 idiomas (la model card no enumera la lista) |
| Licencia | `aplux-pandora-model-adaptations` (categoria `other`); el modelo original, tokenizador y configuracion conservan Apache-2.0 |
| Formato de pesos | `.pnpu` cifrado, cargado mediante el SDK Pandora; archivo adicional `mmproj` para el codificador de audio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Indica que se trata de un ajuste fino de CohereLabs/cohere-transcribe-03-2026 orientado a inferencia acelerada en NPU de Qualcomm mediante Pandora PNPU. El paquete incluye dos componentes cuantizados en Q8_0: el decodificador (`cohere-transcribe-2.0-Q8_0.pnpu`) y el codificador de audio (`mmproj-cohere-transcribe-2.0-Q8_0.pnpu`), ambos en formato cifrado.

No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se especifica si el ajuste fino fue unicamente de cuantizacion y empaquetado o incluyo entrenamiento adicional de parametros. Respecto al despliegue, la model card indica que el dispositivo debe tener Aidlux LMS activo (la comprobacion `sudo lms check` debe devolver verdadero) y que no hace falta instalar un runtime adicional.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (lista no publicada).
- Transcripcion de ficheros de audio mediante la API `ASRModel.transcribe()`, que devuelve el texto transcrito y un `finish_reason`.
- Ejecucion sobre NPU de Qualcomm en los SoCs QCS8550, QCS9075, QCS8625 y QCS8275 con el mismo paquete `targets/pnpu`.
- Inferencia en dispositivos de borde mediante el SDK Pandora y el runtime Aidlux LMS, sin instalacion de runtime adicional.
- No se documentan capacidades de traduccion, diarizacion de hablantes, timestamps a nivel de palabra, tool calling, modo agente ni procesamiento de vision o audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones en dispositivos de borde: integrar `ASRModel.transcribe()` en una aplicacion local sobre un SoC QCS8550 para transcribir audio sin enviar datos a la nube, aprovechando que los pesos Q8_0 caben en el paquete de 7.3 GB del repositorio y que el runtime no requiere instalacion adicional.
- Subtitulado y actas en tiempo casi real en equipos embebidos: el modelo procesa audio localmente y devuelve texto con un `finish_reason` util para gestionar truncamientos o finalizacion anticipada en un pipeline de captura continua.
- Atencion al cliente con voz en dispositivos dedicados: desplegar el modelo en terminales con NPU Qualcomm para transcribir locuciones de usuarios y pasarlas a un sistema de gestion de tickets, manteniendo el audio dentro del dispositivo.
- Asistentes de accesibilidad para personas con discapacidad auditiva: transcripcion en dispositivos portatiles con QCS8275 o QCS8625 para mostrar en pantalla lo dicho en una conversacion cercana, con ejecucion local que evita dependencia de conectividad.
- Digitalizacion de audio archivistico en flotas de dispositivos: procesar grabaciones en lotes en equipos con NPU y el SDK Pandora, reduciendo el coste frente a inferencia en GPU en la nube para volumenes medios de audio y 14 idiomas.
- Demos web y prototipos: el repositorio de GitHub incluye una demo web y ejemplos, lo que permite validar el rendimiento del modelo en hardware objetivo antes de integrarlo en una aplicacion final.
- Integracion en aplicaciones Python de terceros: mediante `pandora_cohere_transcribe.ASRModel` se puede incorporar la transcripcion en scripts de procesamiento de audio existentes, con la restriccion de que el entorno debe tener Aidlux LMS y el dispositivo soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo no se ejecuta en GPU generica segun la model card: el formato `.pnpu` esta pensado para NPU de Qualcomm, por lo que no se puede cargar con vLLM, llama.cpp, Ollama ni TGI.
- SoCs soportados: QCS8550, QCS9075, QCS8625 y QCS8275, todos con la carpeta `targets/pnpu`.
- Requisito de software: Aidlux LMS activo en el dispositivo (`sudo lms check` debe devolver verdadero); no hace falta instalar un runtime adicional.
- Peso del paquete cuantizado Q8_0: el repositorio completo ocupa 7.3 GB; la descarga recomendada incluye solo `targets/pnpu/*`, por lo que el espacio final depende de los ficheros incluidos en esa ruta, dato no disponible.
- VRAM, latencia y throughput estimados: no disponibles. No se publican medidas de rendimiento en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0 (APLUX-Pandora) | ASR en NPU Qualcomm, formato `.pnpu` cifrado | no disponible | no disponible | `aplux-pandora-model-adaptations` (modelo base Apache-2.0) | Repositorio privado con autenticacion; SDK y demo en GitHub |
| CohereLabs/cohere-transcribe-03-2026 | Modelo base de ASR | no disponible | no disponible | no disponible en la informacion proporcionada | Referenciado como modelo base del ajuste fino |
| Otras alternativas de ASR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos equivalentes; la informacion disponible solo identifica el modelo base y no incluye benchmarks ni especificaciones detalladas de terceros.

## Limitaciones y advertencias

- La model card no publica la lista de los 14 idiomas soportados, por lo que no se puede verificar la cobertura de un idioma concreto sin consultar el modelo base.
- El modelo esta distribuido en formato `.pnpu` cifrado y solo se carga con el SDK Pandora en hardware Qualcomm de la lista; no es portable a GPU ni a CPU convencionales.
- Requiere Aidlux LMS activo en el dispositivo; la comprobacion `sudo lms check` es un paso previo obligatorio.
- El repositorio esta marcado como modelo privado: la descarga exige `hf auth login` y credenciales con acceso.
- El paquete de 7.3 GB incluye pesos Q8_0; no se indican versiones con menor cuantizacion ni alternativas FP16/FP32 para posibles diferencias de calidad.
- La licencia `aplux-pandora-model-adaptations` es propietaria y aplica a las contribuciones que APLUX puede licenciar; el modelo original, tokenizador y configuracion conservan Apache-2.0. Es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` y `NOTICE` antes de uso comercial.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion, latencia ni consumo energetico; la evaluacion en produccion debe hacerse con pruebas propias sobre audio representativo.
- La model card indica que la grabacion de demo esta reservada para una grabacion posterior al lanzamiento, por lo que no hay muestra publica de calidad de transcripcion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio de demo en GitHub: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo
- API Python del SDK: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0/blob/main/LICENSES/Pandora-Model-SDK.en.txt
