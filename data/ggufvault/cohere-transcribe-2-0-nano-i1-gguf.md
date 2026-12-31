# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario ggufvault. El modelo base es un sistema de transcripción y alineamiento forzado de audio a texto de aproximadamente 456 millones de parámetros (83.901.440 parámetros según los metadatos del Hub), con arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`). Este repositorio ofrece versiones cuantizadas con el método iMatrix (perfil `i1`), pensadas para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia inmediata del paquete es práctica: reduce el peso del modelo a ficheros de alrededor de 0,05 GB en la variante recomendada (IQ4_XS) dentro de un repositorio de 0,2 GB, lo que permite ejecutar transcripción multilingüe en hardware de consumo sin GPU dedicada de gama alta. El modelo soporta ocho idiomas declarados en la ficha (árabe, alemán, griego, inglés, español, francés, italiano y japonés), aunque la plantilla de chat incrustada en los GGUF contempla catorce códigos de idioma.

El paquete resulta útil para desarrolladores que quieran integrar transcripción con marcas de tiempo a nivel de palabra y alineamiento forzado en pipelines locales, con soporte de selección de idioma y de modo de transcripción (verbatim o clean) mediante la plantilla Jinja2 incrustada. La licencia Apache 2.0 del modelo base facilita el uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 456M según la model card; 83.901.440 según los metadatos del Hub (cifras discrepantes, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con iMatrix); las variantes estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla incrustada contempla además ko, nl, pl, pt, vi y zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa transformers |
| Tamano del repositorio | 0,2 GB |
| Plantilla de chat | Jinja2 incrustada en el GGUF (`--jinja`), copiada del tokenizador del modelo base |
| Tokens de parada | `<|endoftext|>` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `cohere_asr_v2` implementada en la clase `CohereAsrV2ForConditionalGeneration`, orientada a decodificación condicional sobre entradas de audio. La plantilla de chat incrustada en los ficheros GGUF revela el formato de prompt esperado: el modelo recibe un bloque de texto de usuario con los campos `language` (o `None` para detección automática) y `transcript_mode` (`verbatim` o `clean`), y genera una transcripción terminada con `<|endoftext|>`. El prompt se compone con los tokens especiales `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, el modo de transcripción y el código de idioma o `<|unklang|>`. Adicionalmente, la plantilla contiene el token `ko` en la lista de idiomas permitidos, aunque la lista de idiomas declarados en la ficha no lo incluye.

Esta cuantización concreta se genera con llama.cpp usando un perfil iMatrix (`i1`) y protección de tensores de salida y de embedding con `Q8_0` (perfil `sota_protect`). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO, ni datos de audio), ya que la model card disponible corresponde al repositorio de cuantizaciones y no al modelo original.

## Capacidades

- Reconocimiento automático del habla y transcripción en ocho idiomas declarados (ar, de, el, en, es, fr, it, ja).
- Detección automática de idioma mediante el valor `None` en el campo `language` (token `<|unklang|>`).
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpia).
- Marcas de tiempo a nivel de palabra, según las etiquetas del repositorio (`word-timestamps`).
- Alineamiento forzado entre audio y texto (`forced-alignment`).
- Generación en formato de chat mediante plantilla Jinja2 incrustada, con soporte de `--jinja` en llama.cpp.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Marcada con la etiqueta `conversational`, aunque su función principal es ASR; la generación libre de texto no es el uso previsto.
- No se ha documentado soporte de tool calling, agentes, visión ni razonamiento en cadena más allá de la etiqueta genérica del pipeline.

## Casos de uso

- Transcripción local de reuniones y entrevistas: los ficheros IQ4_XS ocupan alrededor de 0,05 GB, de modo que el modelo cabe en cualquier portátil y permite transcribir grabaciones sin enviar audio a servicios externos, con licencia Apache 2.0.
- Subtitulado con marcas de tiempo de palabra: la combinación de transcripción y alineamiento forzado permite generar subtítulos sincronizados por palabra, útil para vídeos en los ocho idiomas soportados.
- Reconocimiento de voz en aplicaciones de accesibilidad: integración en herramientas que transcriben audio en tiempo real o diferido en dispositivos de gama baja mediante llama.cpp u Ollama, gracias al tamaño reducido del modelo.
- Extracción y normalización de transcripciones en español y otras lenguas europeas: el soporte nativo de es, fr, de, it y el permite transcribir audio multilingüe eligiendo el idioma explícitamente para mejorar la precisión frente a la detección automática.
- Pipelines de datos para entrenamiento de modelos de voz: el modo `verbatim` y las marcas de tiempo de palabra facilitan la generación de corpus anotados a partir de grabaciones sin editar manualmente el texto.
- Integración en interfaces de chat o asistentes con LM Studio, Jan u Open WebUI: la plantilla Jinja2 incrustada y el formato de mensaje con campos de idioma y modo de transcripción permiten conectar el modelo como servicio local mediante API compatible con OpenAI en estas herramientas.
- Evaluación comparativa de cuantizaciones: investigadores pueden comparar IQ4_NL, IQ4_XS e IQ3_M frente a las variantes K-quant distribuidas por separado para estudiar la degradación de la precisión en ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima indicada por el autor para la variante recomendada (IQ4_XS, 0,05 GB): no se detalla la cifra exacta en la información disponible, pero el tamaño del fichero sugiere ejecución en CPU sin problemas.
- El repositorio completo ocupa 0,2 GB, muy por debajo de la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue indicadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. También se puede usar el modelo base con transformers.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo y los runtime compatibles, cualquier GPU de consumo reciente sería suficiente, pero no se han publicado datos de latencia o throughput.
- Los tamaños de fichero exactos de IQ4_NL e IQ3_M no aparecen completos en la información disponible; solo se confirma que IQ4_XS ocupa 0,05 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-nano-i1-GGUF (este) | 456M (model card); 83,9M (metadatos Hub) | no disponible | apache-2.0 | GGUF | Cuantizaciones iMatrix IQ4_NL, IQ4_XS, IQ3_M |
| ggufvault/cohere-transcribe-2.0-nano-GGUF | igual que el modelo base | no disponible | apache-2.0 | GGUF | Variantes estáticas Q8_0, Q6_K, Q5_K_M, Q4_K_M del mismo autor |
| CohereLabs/cohere-transcribe-2.0-nano | idéntico (modelo base) | no disponible | apache-2.0 | transformers | Modelo original sin cuantizar; requisitos de memoria mayores |

No se dispone de otros modelos comparables con datos en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamaño: la model card indica 456M parámetros, mientras que los metadatos del Hub registran 83.901.440 parámetros. Conviene verificar el tamaño real antes de dimensionar el despliegue.
- La lista de idiomas declarada en la etiqueta y la cabecera contiene ocho códigos (ar, de, el, en, es, fr, it, ja), pero la plantilla Jinja2 incrustada admite además ko, nl, pl, pt, vi y zh; no está documentado si esos seis idiomas adicionales funcionan igual de bien.
- La etiqueta `pipeline_tag` del repositorio es `text-generation`, lo que puede inducir a error: el modelo es de reconocimiento automático del habla, no un modelo de generación de texto general.
- El corpus de calibración de la cuantización es de texto (chat, código, matemáticas), no de audio; la degradación de precisión del modelo cuantizado en tareas de ASR no está cuantificada.
- Riesgo de alucinación en transcripciones de audio con ruido, mezcla de idiomas o acentos no documentados: no se han publicado tasas de error (WER) ni datos de evaluación.
- El modo `verbatim` puede transcribir muletillas y errores del hablante; el modo `clean` normaliza el texto, lo cual debe seleccionarse según el caso de uso.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero conviene revisar los términos del modelo base CohereLabs por si existieran condiciones adicionales no reflejadas en esta ficha.
- No se ha publicado información sobre longitud de contexto, rendimiento, latencia ni sesgos del modelo, lo que limita una evaluación completa para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio con K-quants estándar del mismo autor: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
