# luanweslley77/parakeet-tdt-v3-ptbr-30s-gguf

## Resumen

Parakeet TDT 0.6B v3 pt-BR (TAGARELA) es un modelo de reconocimiento automático del habla (ASR) especializado en portugués de Brasil, publicado en formato GGUF por el usuario luanweslley77. Se trata de una conversión de formato, sin reentrenamiento ni ajuste fino adicional, del checkpoint `alexandreacff/parakeet-tdt-v3-ptBR-30s`, que a su vez deriva de la arquitectura Parakeet TDT 0.6B v3 de NVIDIA. El resultado es un fichero de 705 MiB que se ejecuta íntegramente en CPU a través de `transcribe.cpp` o de la herramienta Hex.

El modelo resuelve el problema del dictado y la transcripción de voz espontánea en portugués brasileño, un escenario donde los ASR multilingües genéricos suelen degradarse. Con 627 millones de parámetros y una variante `tdt-0.6b-v3-ptbr` con tokenizador SPM de 8192 tokens, ofrece un rendimiento de aproximadamente 27 veces el tiempo real en CPU, lo que lo hace viable en equipos sin GPU dedicada.

Su relevancia actual radica en dos factores: la cuantización Q8_0 mantiene la calidad mientras reduce el peso a 705 MiB, y el ajuste fino específico para portugués mejora un 14 % la tasa de error sobre el modelo base en habla espontánea. Es, por tanto, una opción práctica para transcripción local y privada en portugués de Brasil, con la advertencia de que solo es compatible con los runtimes `transcribe.cpp` y Hex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT 0.6B v3 (variante `tdt-0.6b-v3-ptbr`), tokenizador SPM de 8192 tokens |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento) |
| Tipos de cuantizacion | Q8_0 (fichero publicado); 697 tensores: 424 F32, 48 F16, 225 Q8_0 |
| Idiomas soportados | Portugues de Brasil unicamente (`pt`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-v3-ptBR-30s-Q8_0.gguf`, 739.508.416 bytes) |
| Tamano del fichero | 705 MiB |
| SHA-256 | `7d13a4fb474b2100d783ce40932413ecaa52c699fb8f3191c40485b82618a9ec` |
| Runtimes compatibles | `transcribe.cpp`, Hex (verificado en 3.3.0) |
| Runtimes no compatibles | `parakeet.cpp`, `onnx-asr`, CoreML, sherpa-onnx, whisper.cpp |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, un transductor que predice conjuntamente tokens y duraciones, lo que permite un alineamiento más eficiente que los transductores clásicos. La variante concreta usa un tokenizador SentencePiece de 8192 tokens y está diseñada para procesar ventanas de audio de 30 segundos. Los pesos originales proceden del checkpoint `alexandreacff/parakeet-tdt-v3-ptBR-30s`, ajustado sobre el modelo base Parakeet v3 de NVIDIA.

Este repositorio no introduce entrenamiento nuevo: es una conversión de formato que reorganiza los tensores y metadatos para el ecosistema `transcribe.cpp` (prefijos `stt.*`, `tokenizer.ggml.*`, tensores `enc.blocks.*` y `pred.lstm.*`). El ajuste fino original se realizó sobre el dataset TAGARELA, orientado a habla espontánea en portugués brasileño. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en portugués de Brasil, tanto habla leída como espontánea.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana.
- Ejecución íntegra en CPU con un rendimiento de aproximadamente 27 veces el tiempo real.
- Aceleración opcional mediante Vulkan en la herramienta Hex.
- Manejo de audio con dígitos, aunque los escribe como palabras ("mil e quatrocentos" en lugar de "1.400").
- Integración con los runtimes `transcribe.cpp` y Hex mediante línea de comandos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Dictado personal y profesional: el modelo transcribe voz espontánea con una tasa de error del 17,96 % en TAGARELA, un 14 % mejor que el modelo base, lo que lo hace adecuado para notas de voz y documentos dictados en portugués brasileño.
- Transcripción de reuniones y entrevistas: con ventanas de 30 segundos y ejecución en CPU a 27× tiempo real, puede procesar grabaciones largas en un portátil sin GPU, manteniendo la privacidad al no enviar audio a servicios externos.
- Subtitulado de contenido audiovisual en portugués: la velocidad de procesamiento permite generar subtítulos en lotes sobre servidores sin GPU dedicada, con la salvedad de que los números aparecerán escritos con palabras y requerirán normalización posterior.
- Atención al cliente y análisis de llamadas: permite transcribir grabaciones de centros de contacto en portugués brasileño para su posterior análisis de sentimiento o extracción de temas, ejecutándose localmente en infraestructura modesta.
- Investigación lingüística y corpus orales: el ajuste sobre TAGARELA lo hace apropiado para transcribir habla espontánea en estudios sociolingüísticos, con la ventaja de que el modelo está especializado en el registro oral informal.
- Aplicaciones de accesibilidad: integración en herramientas de dictado para personas con movilidad reducida, funcionando en CPU y con un consumo de memoria de 705 MiB, lo que permite desplegarlo en equipos de gama baja.
- Procesamiento por lotes en pipelines de datos: la CLI de `transcribe.cpp` permite encadenar transcripciones en scripts de automatización, con un tiempo de cómputo de 0,53 s para un clip de 14,2 s en un equipo de 16 núcleos.

## Benchmarks y rendimiento

Resultados sobre habla leída (FLEURS `pt_br` dev, 50 clips, 1136 palabras de referencia) y habla espontánea (TAGARELA test, 10 clips, 245 palabras), todos en Q8_0 y con la misma compilación de `transcribe-cli`:

| Modelo | FLEURS bruto | FLEURS sin lineas con digitos | TAGARELA (espontaneo) | Mediana por clip |
|---|---|---|---|---|
| pt-BR fine-tune (este fichero) | 7,22 % | **2,39 %** | **17,96 %** | 0,66–0,73 s |
| Parakeet v3 original | 6,34 % | 3,76 % | 20,82 % | 0,67–0,76 s |
| Whisper large-v3-turbo | **4,75 %** | 3,42 % | 22,86 % | 4,8–4,9 s |

En habla espontánea, este checkpoint obtiene un 14 % menos de errores que el modelo base del que deriva y un 21 % menos que Whisper, a la velocidad del modelo base. En habla leída, la diferencia en bruto se debe a que el ajuste fino escribe los números con palabras; al eliminar las ocho frases con dígitos, pasa del último al primer puesto con un 2,39 % frente al 3,76 % del modelo base. Whisper es el único que formatea dígitos de forma nativa, lo que explica su ventaja en la columna bruta de FLEURS, pero a 6,5 veces el tiempo por clip.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q8_0 ocupa 705 MiB en disco y una cantidad similar en memoria RAM durante la inferencia.
- GPU recomendadas: no son necesarias; opcionalmente se puede usar Vulkan a través de Hex para acelerar.
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada; el requisito principal es RAM suficiente (en torno a 1 GB libre).
- Opciones de despliegue: `transcribe.cpp` (CLI `transcribe-cli`) y Hex (a partir de la versión 3.3.0, con la corrección del bug de padding incluida desde el 20 de noviembre de 2026).
- Latencia y throughput: aproximadamente 27× tiempo real en CPU; en un equipo de 16 núcleos, un clip de 14,2 s tarda 0,53 s de cómputo. La mediana por clip en los benchmarks es de 0,66–0,73 s.
- No es compatible con vLLM, llama.cpp, Ollama, TGI, `parakeet.cpp`, `onnx-asr`, CoreML, sherpa-onnx ni whisper.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER habla espontanea (TAGARELA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 pt-BR (este fichero) | 627 M | 30 s por segmento | 17,96 % | CC-BY-4.0 | GGUF para `transcribe.cpp` y Hex |
| Parakeet v3 original (NVIDIA) | 627 M | 30 s por segmento | 20,82 % | no disponible en la informacion | Multiples formatos y runtimes |
| Whisper large-v3-turbo | no disponible | 30 s por segmento | 22,86 % | no disponible en la informacion | Multiples formatos y runtimes |
| `luizhrocha/parakeet-tdt-0.6b-v3-ptBR-gguf` | 627 M | 30 s por segmento | no disponible | no disponible en la informacion | GGUF para `parakeet.cpp` (no intercambiable con este) |

## Limitaciones y advertencias

- Escribe los números como palabras ("mil e quatrocentos", "oito por cento") en lugar de con dígitos; es un comportamiento del ajuste fino, no un error de reconocimiento, y requiere normalización inversa de texto como posproceso.
- Hereda un bug de runtime corregido en compilaciones recientes: `transcribe.cpp` construía el grafo del encoder con un frame de padding mel que NeMo no cuenta (issue #252). En grabaciones cuya longitud cae en una ventana de 80 ms que empieza en un múltiplo de 640 ms (aproximadamente una de cada ocho), el transcript podía salir vacío o cortado. La corrección llegó el 11 de noviembre de 2026 (`869f03bc`) y Hex la incorporó el 20 de noviembre de 2026; Hex 3.4.0 y versiones anteriores siguen arrastrando el frame extra y necesitan una compilación parcheada localmente. Si se parchea, aplicar la corrección una sola vez, ya que dos correcciones eliminan un frame de más.
- Solo procesa portugués de Brasil. El modelo base Parakeet v3 no recibe entrada de idioma y puede emitir inglés fluido en enunciados cortos; este ajuste fino se entrenó únicamente en portugués, lo que reduce ese modo de fallo pero no lo elimina por completo.
- No es intercambiable con otros GGUF de Parakeet para portugués: el fichero de `luizhrocha` usa metadatos `parakeet.*` y tensores `encoder.layers.*`, mientras que este requiere `stt.*`, `tokenizer.ggml.*` y tensores `enc.blocks.*` / `pred.lstm.*`.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos del modelo base y del dataset TAGARELA para confirmar compatibilidad en producción.
- Riesgo de alucinación en audio de baja calidad o con ruido, inherente a los modelos ASR; no se han publicado análisis específicos de sesgos en la información disponible.
- No soporta tool calling, agentes ni razonamiento; cualquier flujo que requiera esas capacidades debe combinarse con otro modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luanweslley77/parakeet-tdt-v3-ptbr-30s-gguf
- Modelo base: https://huggingface.co/alexandreacff/parakeet-tdt-v3-ptBR-30s
- `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Hex: https://github.com/anomalyco/hex
- Issue del bug de padding: https://github.com/handy-computer/transcribe.cpp/issues/252
- Pull request de la corrección en Hex: https://github.com/anomalyco/hex/pull/2076
- GGUF alternativo para `parakeet.cpp`: https://huggingface.co/luizhrocha/parakeet-tdt-0.6b-v3-ptBR-gguf
- Dataset TAGARELA: https://huggingface.co/datasets/freds0/TAGARELA
