# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-i1-GGUF` es una colección de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del modelo `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR) orientado a transcripción, marcas de tiempo por palabra y alineamiento forzado. La publicación corre a cargo de `ggufvault`, un tercero que cuantiza modelos con llama.cpp y los empaqueta para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) con 2,15B parámetros y licencia Apache 2.0. La cuantización reduce el peso a unos 0,09 GB en la variante recomendada (`IQ4_XS`), lo que permite ejecutar transcripción multilingüe en hardware de consumo con menos de 1 GB de RAM o VRAM. Es relevante porque traslada un modelo ASR de 2,15B a entornos locales sin GPU dedicada, manteniendo plantilla de chat Jinja2, soporte de 14 idiomas declarados en la plantilla y modo de transcripción configurable (`verbatim` o `clean`).

Conviene señalar que la model card del repositorio cuantizado está parcialmente truncada y que el pipeline declarado en el Hub es `text-generation`, aunque las etiquetas y la arquitectura apuntan a ASR. El repositorio tiene 881 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) |
| Parametros totales | 2,15B (metadatos del Hub: 151.024.640 pesos en el repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (iMatrix, con protección `Q8_0` en tensores de salida/embedding); los K-Quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en el repo hermano `ggufvault/cohere-transcribe-2.0-GGUF` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (etiquetas del Hub); la plantilla Jinja2 declara además ko, nl, pl, pt, vi y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), un modelo de transcripción de 2,15B parámetros con plantilla de chat Jinja2 embebida en el GGUF (`--jinja`). La plantilla define un bloque de contexto `<|startofcontext|><|startoftranscript|><|pnc|>`, seguido de marcadores de modo (`<|verbatim|>` o `<|clean|>`) y de idioma (`<|en|>`, `<|es|>`, etc., o `<|unklang|>` para detección automática). El token EOS es `<|endoftext|>`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con llama.cpp usando calibración iMatrix sobre el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, matemáticas de `openai/gsm8k` y código de `iamtarun/python_code_instructions_18k_alpaca`), con `--chunks 40 --chunk 512` (~20.480 tokens de calibración) y perfil de protección de tensores `sota_protect`. No se documenta ninguna innovación técnica propia del modelo base en la información disponible.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 8 idiomas etiquetados en el Hub (ar, de, el, en, es, fr, it, ja) y hasta 14 en la plantilla Jinja2.
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineamiento forzado (`forced-alignment`).
- Modos de transcripción `verbatim` (literal) y `clean` (limpio).
- Detección automática de idioma mediante `<|unklang|>`.
- Puntuación y capitalización controladas por el marcador `<|pnc|>`.
- Compatible con endpoints y con el ecosistema llama.cpp / Ollama / LM Studio.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Subtitulado y transcripción de vídeo o pódcast en local: el modelo genera marcas de tiempo por palabra, lo que permite exportar SRT o VTT sin depender de servicios en la nube y con un consumo inferior a 1 GB de RAM en `IQ4_XS`.
- Actas de reuniones multilingües: la plantilla admite fijar el idioma (`<|es|>`, `<|en|>`, etc.) o dejar la detección automática con `<|unklang|>`, útil en equipos con varios idiomas.
- Alineamiento forzado de transcripciones existentes con audio: la capacidad de `forced-alignment` permite sincronizar texto ya transcrito con la pista de audio para control de calidad o corrección.
- Transcripción en dispositivos de borde: el tamaño de 0,09 GB en `IQ4_XS` permite ejecutar el modelo en Raspberry Pi, portátiles sin GPU o contenedores ligeros con Ollama.
- Pipeline de accesibilidad: generación de transcripciones limpias (`transcript_mode: clean`) para lectores de pantalla o indexación de contenido audiovisual en buscadores internos.
- Anonimización y moderación de audio: la transcripción local evita enviar grabaciones con datos personales a APIs externas, lo que facilita el cumplimiento de RGPD en entornos sanitarios o legales.
- Integración en aplicaciones de notas por voz: el formato GGUF y la compatibilidad con llama.cpp permiten incrustar el modelo en aplicaciones de escritorio o móviles mediante bindings de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `hf-asr-leaderboard`, pero no se aportan métricas (WER, CER) ni comparaciones numéricas en la model card.

## Requisitos de hardware

- VRAM/RAM mínima: ~0,7 GB para `IQ4_XS` (0,09 GB de fichero); el resto de variantes `IQ4_NL` e `IQ3_M` rondan tamaños similares según la tabla de ficheros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en GTX 1050, RTX 3050, RTX 4060 y superiores; también en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/cohere-transcribe-2.0-i1-GGUF` | 2,15B | no disponible | Apache 2.0 | GGUF (llama.cpp, Ollama) | Cuantización iMatrix de Cohere Transcribe 2.0 |
| `CohereLabs/cohere-transcribe-2.0` | 2,15B | no disponible | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar |
| `ggufvault/cohere-transcribe-2.0-GGUF` | 2,15B | no disponible | Apache 2.0 | GGUF con K-Quants estándar | Mismo modelo, cuantización estática |
| Whisper large-v3 (referencia de categoría) | ~1,55B | 30 s de audio | MIT | Múltiples formatos | Alternativa ASR ampliamente usada; no comparado numéricamente en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio cuantizado está truncada, por lo que faltan detalles sobre la variante `IQ3_M` y sobre el perfil completo de cuantización.
- El pipeline declarado en el Hub es `text-generation`, lo que puede confundir a herramientas que enrutan por `pipeline_tag`; el uso real es ASR.
- No hay métricas publicadas de WER/CER que permitan estimar la degradación introducida por la cuantización `IQ4_NL`, `IQ4_XS` o `IQ3_M` frente al modelo base.
- La lista de idiomas difiere entre las etiquetas del Hub (8) y la plantilla Jinja2 (14); conviene verificar el comportamiento real en los idiomas no etiquetados (ko, nl, pl, pt, vi, zh).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse también en su repositorio original por si hubiera términos adicionales.
- El modelo está orientado a transcripción; no debe usarse como generador de texto general pese al `pipeline_tag` de `text-generation`.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o música; no se documentan mecanismos de mitigación.
- Sesgos por idioma y acento: no se documenta la composición del dataset de entrenamiento ni su cobertura dialectal.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de K-Quants estándar: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero recomendado (IQ4_XS): https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_XS.gguf
