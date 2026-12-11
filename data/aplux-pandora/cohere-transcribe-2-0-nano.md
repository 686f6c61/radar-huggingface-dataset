# APLUX-Pandora/Cohere-Transcribe-2.0-Nano

## Resumen

Cohere-Transcribe-2.0-Nano es un modelo de reconocimiento automatico del habla (ASR) publicado por APLUX-Pandora como adaptacion del modelo base CohereLabs/cohere-transcribe-2.0-nano. Se distribuye como un ajuste fino orientado a inferencia en dispositivo (on-device) sobre la NPU Qualcomm Hexagon, con soporte nativo de marcas de tiempo a nivel de palabra y control de estilo de transcripcion (verbatim o limpio). Cubre 14 idiomas segun la model card.

La relevancia del modelo radica en su enfoque de despliegue: los pesos no se distribuyen en safetensors ni GGUF convencionales, sino en el formato propietario AIDEM, cargado por un SDK especifico disponible en el repositorio de demostracion del autor. Esto lo aleja de los flujos habituales de Hugging Face Transformers y lo acerca a integraciones embebidas en hardware Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490).

El repositorio ocupa 3,2 GB e incluye pesos compartidos y directorios especificos por SoC con binarios QNN 2.48. La licencia es "other", con un acuerdo propio de APLUX-Pandora que se aplica solo a las contribuciones que el autor puede licenciar, mientras que los ficheros originales de Cohere mantienen Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; pesos en formato AIDEM para NPU Qualcomm Hexagon) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen binarios QNN 2.48 por SoC) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible en la informacion proporcionada) |
| Licencia | other (aplux-pandora-model-adaptations); ficheros originales bajo Apache-2.0 |
| Formato de pesos | AIDEM (cargado por SDK `pandora_cohere_transcribe`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni del ajuste. Se sabe que es un modelo de reconocimiento automatico del habla derivado de CohereLabs/cohere-transcribe-2.0-nano mediante fine-tuning, y que la distribucion de APLUX-Pandora esta empaquetada para ejecucion en la NPU Hexagon de Qualcomm mediante binarios QNN compilados para cada SoC objetivo.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona control de estilo verbatim/clean y marcas de tiempo a nivel de palabra como capacidades nativas, pero no describe el mecanismo tecnico que las implementa.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas.
- Marcas de tiempo a nivel de palabra de forma nativa.
- Control de estilo de transcripcion: modo verbatim (literal, con muletillas) o modo clean (texto normalizado).
- Inferencia en dispositivo sobre NPU Qualcomm Hexagon, sin necesidad de GPU dedicada.
- Integracion mediante SDK Python (`ASRModel.from_pretrained` y `model.transcribe`).
- Despliegue en cinco plataformas SoC Qualcomm: QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico en dispositivos embebidos: el modelo genera marcas de tiempo a nivel de palabra, lo que permite construir subtitulos sincronizados directamente en el dispositivo sin enviar audio a la nube.
- Transcripcion de reuniones en hardware de bajo consumo: al ejecutarse sobre NPU Qualcomm en placas QCS6490 o QCS8550, encaja en dispositivos tipo mini-PC o cajas de conferencia con requisitos termicos y energeticos ajustados.
- Dictado por voz en aplicaciones industriales o de campo: el despliegue on-device evita dependencias de conectividad y reduce la exposicion de datos sensibles.
- Post-procesado de audio con estilo controlado: el modo verbatim permite conservar fielmente lo dicho para actas o transcripciones legales, mientras que el modo clean sirve para generar texto legible en resumenes.
- Integracion en pipelines de analitica de llamadas: el SDK Python permite procesar ficheros WAV por lotes y extraer texto y tiempos para alimentar sistemas de mineria de conversaciones.
- Prototipado rapido en demos web: el repositorio incluye una demo web lista para ejecutar tras instalar Aidlux LMS, util para validar la calidad de transcripcion antes de integrar en produccion.
- Sistemas de accesibilidad en kioscos o terminales: la inferencia local sobre NPU permite transcripcion en tiempo real sin coste recurrente de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: NPU Qualcomm Hexagon con soporte QNN 2.48; no se documenta ejecucion en GPU convencional ni CPU generica.
- SoCs soportados: QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490, cada uno con su carpeta de target especifica (`qcs8550_qnn248`, `qcs9075_qnn248`, etc.).
- Requisito de software: Aidlux LMS instalado en el dispositivo (`sudo lms check` debe devolver true); no se requiere instalacion separada de QNN.
- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria compartida del SoC. No se dispone de cifra concreta de memoria requerida.
- GPU de consumo: no soportado, ya que la distribucion esta empaquetada exclusivamente para NPU Qualcomm.
- Opciones de despliegue: SDK Python `pandora_cohere_transcribe` y demo web del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR, y el formato de despliegue (AIDEM sobre NPU Qualcomm) no es directamente comparable con modelos ASR distribuidos en safetensors o GGUF para GPU/CPU.

## Limitaciones y advertencias

- La licencia "other" (aplux-pandora-model-adaptations) condiciona el uso comercial; es necesario revisar el acuerdo en `LICENSES/Pandora-Model-SDK.en.txt` antes de desplegar en produccion.
- Los ficheros originales de Cohere mantienen Apache-2.0, pero las adaptaciones de APLUX-Pandora quedan bajo el acuerdo propio; la delimitacion exacta de que componentes cubre cada licencia requiere lectura del NOTICE.
- El modelo solo se ejecuta en hardware Qualcomm especifico con Aidlux LMS; no es portable a GPU NVIDIA, AMD ni a CPU convencional sin un reempaquetado no documentado.
- No se detallan los 14 idiomas concretos ni la calidad por idioma, por lo que no se puede evaluar la cobertura real para casos multilingues.
- No hay informacion sobre sesgos, tasas de alucinacion o comportamiento en audio con ruido, acentos o solapamiento de hablantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la demo grabada esta "reservada para una grabacion posterior a la publicacion"; no hay evidencia publica de validacion independiente.
- El modelo base es "nano", lo que sugiere un compromiso entre latencia y precision; sin benchmarks no es posible cuantificar la perdida de calidad frente a modelos ASR mayores.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0-Nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo
- API Python del SDK: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/cohere-transcribe-2.0-nano-demo/blob/main/examples/README.md
- Acuerdo de licencia Pandora: https://huggingface.co/APLUX-Pandora/Cohere-Transcribe-2.0-Nano/blob/main/LICENSES/Pandora-Model-SDK.en.txt
