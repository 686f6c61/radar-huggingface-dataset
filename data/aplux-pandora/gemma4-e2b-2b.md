# APLUX-Pandora/Gemma4-E2B-2B

## Resumen

Gemma4-E2B-2B es una adaptacion del modelo multimodal google/gemma-4-E2B-it publicada por APLUX-Pandora, orientada a la inferencia local sobre NPU de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275). El repositorio no distribuye pesos en safetensors ni GGUF convencionales, sino paquetes cifrados en formato AIDEM (`.pnpu`) y compilaciones para el backend QNN, cargadas mediante el SDK `pandora_gemma4_e2b` disponible en un repositorio de demostracion en GitHub.

El modelo recibe texto, imagen, video local y audio como entrada y genera texto. Se ofrece en dos variantes de cuantizacion para el backend PNPU: un paquete de lenguaje en Q4_K_M y un proyector multimodal (vision y audio) en Q8_0. El repositorio ocupa 24,6 GB e incluye pesos para multiples SoCs en un unico paquete cruzado.

Su relevancia radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de borde sin GPU dedicada ni instalacion separada de QNN, siempre que el dispositivo cuente con Aidlux LMS. La licencia de las adaptaciones de APLUX-Pandora es propia (`aplux-pandora-model-adaptations`), distinta de la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de google/gemma-4-E2B-it, no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (la denominacion "2B" del ID sugiere ~2B, sin confirmar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | `aplux-pandora-model-adaptations` (adaptaciones APLUX); ficheros originales de modelo, tokenizer y configuracion bajo Apache-2.0 |
| Formato de pesos | AIDEM (`.pnpu`) cifrado para PNPU; compilaciones por SoC para backend QNN |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base google/gemma-4-E2B-it ni de la adaptacion: no se detalla si emplea transformer denso, MoE o una arquitectura hibrida, ni el numero de capas, dimensiones o mecanismo de atencion. La model card unicamente confirma que la adaptacion mantiene la modalidad `image-text-to-text` del modelo base y anade procesamiento de audio y video local mediante un proyector multimodal independiente cuantizado en Q8_0.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset), el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas especificas. Lo unico verificable es que APLUX-Pandora ha generado artefactos de despliegue (empaquetado AIDEM, compilaciones QNN por SoC y un paquete `.pnpu` cruzado para cuatro chips de Qualcomm) en lugar de publicar pesos en un formato de entrenamiento estandar.

## Capacidades

- Entrada multimodal: texto, imagen, video local y audio.
- Generacion de texto condicionada a las modalidades de entrada anteriores.
- Inferencia on-device sobre NPU de Qualcomm mediante dos backends intercambiables (PNPU y QNN).
- API de Python (`pandora_gemma4_e2b.LanguageModel`) con parametros de muestreo (`do_sample`, `temperature`, `top_p`, `top_k`) y acceso a `finish_reason`.
- Despliegue acompanado de una demo web incluida en el repositorio de GitHub.
- No se documentan en la informacion proporcionada capacidades de tool calling, function calling, agentes, razonamiento multi-paso, nip modo de razonamiento explicito.

## Casos de uso

- Inferencia privada en dispositivos de borde: el modelo se ejecuta integramente en la NPU del SoC (QCS8550, QCS9075, QCS8625 o QCS8275) sin enviar datos a la nube, util para aplicaciones donde la imagen o el audio no pueden salir del dispositivo.
- Asistentes de accesibilidad con voz y camara: combinando la entrada de audio y de imagen, el modelo puede transcribir y responder sobre lo que la camara captura en tiempo real, con el proyector multimodal Q8_0 cubriendo ambas modalidades.
- Analisis de video local en dispositivos industriales o de campo: el soporte de video local permite procesar clips sin conectividad ni transferencia de ficheros a servidores.
- Automatizacion de tareas de vision en equipos de borde: el backend QNN y los falsos objetivos por SoC permiten desplegar la misma build en flotas con distintas variantes de chip.
- Prototipado rapido mediante la demo web: el repositorio de GitHub incluye instrucciones para ejecutar una interfaz web, util para validar el modelo antes de integrar la API de Python.
- Monitorizacion de audio continuo: el proyector multimodal Q8_0 da cabida a entrada de audio, lo que permite clasificar o resumir eventos sonoros en el propio dispositivo.
- Despliegue controlado en entornos empresariales: los paquetes `.pnpu` estan cifrados, lo que facilita distribuir pesos a dispositivos autorizados mediante `hf auth login`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU de Qualcomm. SoCs soportados explicitamente: QCS8550 (`qcs8550_qnn248`), QCS9075 (`qcs9075_qnn248`), QCS8625 (`qcs8625_qnn248`) y QCS8275 (`qcs8275_qnn248`).
- Requisito de sistema: Aidlux LMS instalado y operativo (`sudo lms check` debe devolver `true`); no se requiere instalacion separada de QNN.
- GPU: no se mencionan requisitos de GPU; el modelo esta empaquetado para ejecutarse en NPU.
- VRAM estimada: no disponible. El repositorio completo ocupa 24,6 GB, si bien cada descarga de dispositivo es un subconjunto.
- Despliegue: SDK de Python `pandora_gemma4_e2b` con backends `pnpu` y `qnn`; demo web incluida en el repo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| APLUX-Pandora/Gemma4-E2B-2B | no disponible (~2B por el ID) | no disponible | `aplux-pandora-model-adaptations` + Apache-2.0 base | Hugging Face (repo privado segun la model card) | Paquetes `.pnpu` / QNN para NPU Qualcomm, multimodal texto/imagen/video/audio |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Apache-2.0 (segun los ficheros originales) | Hugging Face | Modelo base oficial de Google; sin empaquetado NPU |
| Otras adaptaciones on-device de la familia Gemma | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no describe sesgos, idiomas soportados ni evaluaciones de alucinacion; no hay evidencia publicada de comportamiento en produccion.
- La licencia de las adaptaciones APLUX-Pandora (`aplux-pandora-model-adaptations`) no es Apache-2.0; debe revisarse el enlace a `LICENSES/Pandora-Model-SDK.en.txt` antes de un uso comercial.
- Los pesos `.pnpu` estan cifrados y requieren el SDK y la infraestructura Aidlux LMS; no son pesos utilizables directamente en frameworks estandar de entrenamiento o fine-tuning.
- El repositorio se describe como repo privado en la model card (se indica ejecutar `hf auth login`); no se garantiza acceso publico a los ficheros.
- Solo se soportan cuatro SoCs Qualcomm concretos; el uso en otros chips, GPU o CPU no esta documentado.
- El modelo base google/gemma-4-E2B-it es un modelo reciente (colgando de "gemma-4"); la estabilidad de la API del SDK y del formato AIDEM no esta garantizada.
- La ausencia de datos sobre longitud de contexto y cuantizaciones disponibles fuera de PNPU/QNN limita la planificacion de despliegues alternativos.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/APLUX-Pandora/Gemma4-E2B-2B)
- [Modelo base google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Repositorio de demo y SDK en GitHub](https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo)
- [Guia de instalacion del demo](https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo#1-install)
- [Ejecucion de la demo web](https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo#3-run-the-web-demo)
- [Documentacion de la API de Python](https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo/blob/main/sdk/PYTHON_API.md)
- [Ejemplos](https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo/blob/main/examples/README.md)
- [Licencia de adaptaciones APLUX-Pandora](https://huggingface.co/APLUX-Pandora/Gemma4-E2B-2B/blob/main/LICENSES/Pandora-Model-SDK.en.txt)
- [Licencia Apache-2.0](https://huggingface.co/APLUX-Pandora/Gemma4-E2B-2B/blob/main/LICENSES/Apache-2.0.txt)
