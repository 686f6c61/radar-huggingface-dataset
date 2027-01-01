# APLUX-Pandora/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B (APLUX-Pandora) es una adaptacion del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, empaquetada y optimizada por APLUX-Pandora para ejecucion en NPU de Qualcomm. El modelo realiza transcripcion multilingue con deteccion automatica del idioma sobre plataformas SoC QCS8550, QCS8625, QCS8275 y QCS9075, mediante los backends PNPU y QNN.

El problema que resuelve es la inferencia ASR en dispositivo (on-device) sin depender de la nube: los pesos se distribuyen en formato propietario AIDEM (`.pnpu` cifrado para PNPU y carpetas especificas por SoC para QNN) y se cargan con el SDK `pandora_qwen3_asr`, que requiere Aidlux LMS. Esto permite desplegar transcripcion multilingue en hardware embebido de Qualcomm con un par de ficheros de modelo compartido entre varios SoC.

La relevancia actual radica en que el repositorio es un ejemplo de distribucion de un modelo ASR de 1.7B parametros como artefacto listo para NPU, con licencia adicional propia de APLUX sobre las adaptaciones, manteniendo Apache-2.0 en el modelo base, tokenizer y configuracion originales. El repo ocupa 10.4 GB e incluye variantes cuantizadas Q4_K_M para el modelo de lenguaje y Q8_0 para el codificador de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR de Qwen; adaptacion para NPU Qualcomm) |
| Parametros totales | 1.7B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo LM, PNPU) y Q8_0 (codificador de audio `mmproj`, PNPU); QNN con targets especificos por SoC |
| Idiomas soportados | multilingue con deteccion automatica de idioma; la demo muestra ingles, chino, japones y frances |
| Licencia | `aplux-pandora-model-adaptations` (licencia propia de APLUX-Pandora); modelo base, tokenizer y configuracion bajo Apache-2.0 |
| Formato de pesos | AIDEM: `.pnpu` cifrado (backend PNPU) y carpetas `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248` (backend QNN) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. El empaquetado de APLUX-Pandora separa el modelo de lenguaje (`Qwen3-ASR-1.7B-Q4_K_M.pnpu`) del codificador de audio (`mmproj-Qwen3-ASR-1.7B-Q8_0.pnpu`, formato multimodality projector), lo que indica una estructura de dos componentes tipica de modelos ASR que combinan un encoder de audio con un decoder de lenguaje.

No se ha publicado informacion sobre el entrenamiento, volumen de tokens, composicion del dataset ni metodos de ajuste (RLHF/DPO). La adaptacion de APLUX-Pandora consiste en la conversion y cuantizacion de los pesos originales de Qwen/Qwen3-ASR-1.7B a los formatos AIDEM y QNN, mas la integracion con el SDK `pandora_qwen3_asr` y Aidlux LMS. El backend PNPU utiliza un unico par de ficheros cifrados compatible con QCS8550, QCS8625, QCS8275 y QCS9075, pero no con QCS6490.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue con deteccion automatica del idioma.
- Transcripcion de clips de audio en ingles, chino, japones y frances (segun la demo del autor).
- Inferencia on-device en NPU de Qualcomm mediante backend PNPU o QNN.
- API Python (`ASRModel.from_pretrained` y `model.transcribe`) que devuelve texto y `finish_reason`.
- Ejecucion en SoC QCS8550, QCS8625, QCS8275 y QCS9075 (el modelo no esta soportado en QCS6490).
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Transcripcion en dispositivo de audio en tiempo real o por lotes en equipos embebidos: el modelo corre en NPU Qualcomm sin dependencia de la nube, adecuado para dispositivos con SoC QCS8550/QCS8625/QCS8275/QCS9075.
- Aplicaciones de accesibilidad en hardware movil: subtitulado y dictado en ingles, chino, japones y frances con deteccion automatica del idioma, sin enviar audio a servidores externos.
- Asistentes de voz en vehiculos o equipos industriales: la ejecucion en NPU reduce la dependencia de conectividad y permite transcripcion local de comandos de voz.
- Transcripcion de reuniones y notas de voz en aplicaciones de borde: integracion via `ASRModel.transcribe` en scripts Python para procesar ficheros WAV.
- Pipelines de documentacion multilingue en dispositivo: convertir grabaciones en texto para busqueda y analisis local, manteniendo la privacidad del audio.
- Prototipado y validacion de despliegues NPU con el SDK `pandora_qwen3_asr` y la demo web incluida en el repositorio del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm en SoC QCS8550, QCS8625, QCS8275 y QCS9075. No soportado en QCS6490.
- Requiere Aidlux LMS instalado (`sudo lms check` debe devolver verdadero); no se necesita instalacion separada de QNN.
- Opciones de despliegue: SDK Python `pandora_qwen3_asr` con `backend="pnpu"` o `backend="qnn"`, y demo web del repositorio de GitHub del autor.
- Ficheros por backend: PNPU usa `Qwen3-ASR-1.7B-Q4_K_M.pnpu` para el modelo y `mmproj-Qwen3-ASR-1.7B-Q8_0.pnpu` para el encoder de audio; QNN usa la carpeta `targets/<soc>_qnn248/*`.
- VRAM estimada, GPU recomendadas, latencia y throughput: no disponibles. El repo ocupa 10.4 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-ASR-1.7B | 1.7B | no disponible | AIDEM (`.pnpu`, QNN por SoC) | `aplux-pandora-model-adaptations` (base Apache-2.0) | Hugging Face (repo privado segun la model card) y GitHub de demo |
| Qwen/Qwen3-ASR-1.7B | 1.7B | no disponible | no disponible | Apache-2.0 (modelo base) | Hugging Face |
| Otras alternativas ASR on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico (ASR) y empaquetado para NPU Qualcomm; no es un modelo de proposito general.
- No soportado en QCS6490.
- La licencia `aplux-pandora-model-adaptations` se aplica a las contribuciones que APLUX puede licenciar; hay que revisar `NOTICE` y `LICENSES/` para determinar que cubre exactamente, ya que los ficheros originales del modelo base, tokenizer y configuracion mantienen Apache-2.0.
- Los pesos PNPU estan cifrados (`.pnpu`), lo que limita la inspeccion, conversion o ejecucion fuera del SDK de APLUX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la model card indica que el modelo es privado y requiere `hf auth login`.
- Riesgo de alucinacion y errores de transcripcion no cuantificado: no hay benchmarks publicados.
- Idiomas soportados no especificados oficialmente; la demo solo muestra ingles, chino, japones y frances.
- Requiere Aidlux LMS y el SDK `pandora_qwen3_asr`; no es un despliegue estandar con transformers, vLLM o llama.cpp.
- Fecha de creacion 2026-12-10 y ultima actualizacion 2026-12-28; proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo
- API Python: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/blob/main/LICENSES/Apache-2.0.txt
- Video de demo: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/resolve/main/media/bb3fc867af34a481a42ee2f706653ad79d6b3efa044ae92d1b3bed274244f87c.mp4
