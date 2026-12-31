# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-i1-GGUF` es el paquete de cuantizaciones GGUF en formato i1 (iMatrix) del modelo de reconocimiento automático del habla **CohereLabs/cohere-transcribe-2.0**, publicado por el usuario ggufvault. Se trata de una versión cuantizada del modelo base de Cohere Labs, pensada para ejecutarse localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU dedicada.

El propósito del modelo es la transcripción de audio multilingüe con marcas de tiempo por palabra y alineamiento forzado, tareas que su arquitectura `CohereAsrV2ForConditionalGeneration` (etiqueta `cohere_asr_v2`) aborda como generación condicional a partir de audio y una instrucción textual breve. La relevancia actual reside en que permite desplegar ASR de calidad en entornos locales con 0,09 GB de fichero cuantizado, frente a las alternativas en la nube que exigen conectividad y envío de audio a terceros.

Los metadatos de la ficha registran un tamaño de pesos de 151.024.640 parámetros, mientras la model card anuncia 2,15B; la discrepancia no se resuelve con la información disponible. El modelo soporta ocho idiomas declarados (árabe, alemán, griego, inglés, español, francés, italiano y japonés), y la plantilla Jinja embebida contempla algunos más (entre ellos coreano, neerlandés, polaco, portugués, vietnamita y chino).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`), transformer condicional para ASR |
| Parámetros totales | 151.024.640 (metadatos del Hub) / 2,15B (según la model card del cuantizador); discrepancia sin resolver |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); el repo hermano `ggufvault/cohere-transcribe-2.0-GGUF` ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (declarados en el Hub); la plantilla de chat lista además ko, nl, pl, pt, vi y zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), una arquitectura de generación condicional orientada específicamente a reconocimiento automático del habla: recibe audio junto con una instrucción de decodificación que especifica el idioma (o `None` para detección automática) y el modo de transcripción (`verbatim` o `clean`), y emite el texto transcripto con el token de fin `<|endoftext|>`. El prompt de decodificación se construye con los tokens especiales `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>`/`<|clean|>` y `<|unklang|>` o el código de idioma.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) ni sobre innovaciones técnicas como decodificación especulativa o atención lineal; estos datos no aparecen en la información disponible. En cuanto al proceso de cuantización de esta réplica, la model card indica que se usó llama.cpp con el esquema iMatrix sobre un corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matemático y código), con 40 chunks de 512 tokens (unos 20.480 tokens de calibración) y protección de tensores de salida y embeddings en Q8_0.

## Capacidades

- Transcripción de audio multilingüe en ocho idiomas declarados (ar, de, el, en, es, fr, it, ja) y detección automática de idioma.
- Generación de marcas de tiempo por palabra (`word-timestamps`).
- Alineamiento forzado (`forced-alignment`) sobre transcripciones existentes.
- Dos modos de transcripción seleccionables: `verbatim` (literal, incluidas vacilaciones) y `clean` (texto depurado).
- Token `<|pnc|>` para controlar la puntuación y las mayúsculas del resultado.
- Empaquetado en GGUF con plantilla Jinja embebida (`--jinja`), compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Integración con el ecosistema transformers del modelo base (`library_name: transformers`).
- Compatible con endpoints (`endpoints_compatible`) según los tags del Hub.
- No se documentan capacidades de generación de texto libre, tool calling, visión, audio de salida ni modo de razonamiento; el pipeline declarado como `text-generation` refleja la naturaleza condicional de la generación de transcripciones, no un LLM de propósito general.

## Casos de uso

- **Transcripción local de reuniones y entrevistas:** el modelo convierte audio en texto con marcas de tiempo por palabra, lo que permite posteriormente segmentar por hablante, generar actas o alinear con notas tomadas durante la reunión, todo en local con un fichero de 0,09 GB.
- **Subtitulado y alineamiento forzado:** el soporte de `forced-alignment` permite ajustar transcripciones existentes a los tiempos reales del audio, útil para generar ficheros SRT o VTT o para verificar la sincronía de subtítulos en producción audiovisual.
- **Pipelines de ASR en español y otros idiomas europeos:** el modelo cubre es, fr, it, de, el y en de forma declarada, lo que lo hace adecuado para centros de atención telefónica o archivos de audio en múltiples lenguas europeas sin depender de servicios en la nube.
- **Aplicaciones de accesibilidad offline:** generación de transcripciones en tiempo diferido para personas con discapacidad auditiva en dispositivos sin conexión, gracias al tamaño reducido de las cuantizaciones IQ4_XS e IQ3_M y a la compatibilidad con inferencia en CPU vía llama.cpp.
- **Procesamiento de archivos de audio legales o sanitarios:** al ejecutarse en local con licencia Apache 2.0, permite transcribir grabaciones sujetas a confidencialidad sin enviar el audio a servicios externos, reduciendo riesgo regulatorio (RGPD).
- **Sistemas de búsqueda y minería de audio:** el modelo puede alimentar un índice de texto a partir de grabaciones (podcasts, clases, llamadas) que luego se consulte por palabra clave, aprovechando las marcas de tiempo para navegar directamente al fragmento correspondiente del audio.
- **Generación de datos para entrenamiento de ASR o TTS:** las transcripciones con timestamps por palabra son un insumo directo para modelos de voz que requieren datos alineados, como sistemas de texto a voz que necesitan duraciones por fonema o palabra.
- **Integración en agentes y asistentes con entrada de voz:** dentro de una arquitectura de agente, el modelo actúa como subsistema de comprensión de audio, transcribiendo la entrada para que un LLM posterior decida la acción; la plantilla Jinja permite estructurar la conversación con el contexto de idioma y modo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El paquete utiliza corpus de calibración (`bartowski_v6`) y parámetros de cuantización (`--chunks 40`, `--chunk 512`), pero no aporta métricas de WER (Word Error Rate) ni comparaciones numéricas con otros modelos de ASR.

## Requisitos de hardware

- **VRAM/RAM estimada:** la model card indica ~0,7 GB de RAM/VRAM mínima para el fichero IQ4_NL de 0,09 GB; el resto de cuantizaciones IQ4_XS e IQ3_M ocupan un orden similar (el repo completo pesa 0,3 GB).
- **GPU recomendadas:** no se especifican en la información disponible; por el tamaño de los ficheros, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas GPU integradas o de gama baja.
- **Consumer GPU:** cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4060, GTX 1660, Apple Silicon M1/M2/M3); también es ejecutable en CPU pura con llama.cpp.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según los tags y la model card); el repo hermano ofrece además cuantizaciones K estándar para entornos que prefieran Q8_0/Q4_K_M.
- **Latencia y throughput:** no se han publicado cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-i1-GGUF | 151M (Hub) / 2,15B (model card) | no disponible | 8 declarados (hasta 14 en plantilla) | Apache 2.0 | GGUF i1 (IQ4_NL, IQ4_XS, IQ3_M) |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B (según cuantizador) | no disponible | 8+ | Apache 2.0 | safetensors |
| ggufvault/cohere-transcribe-2.0-GGUF (hermano) | igual que base | no disponible | 8+ | Apache 2.0 | GGUF K-quants (Q8_0 a Q4_K_M) |

No se dispone de datos suficientes en la información proporcionada para comparar este modelo con alternativas de ASR de otros fabricantes (como Whisper o Canary); las comparativas numéricas de WER y cobertura idiomática no están disponibles.

## Limitaciones y advertencias

- **Discrepancia de parámetros:** los metadatos del Hub reportan 151.024.640 parámetros, mientras la model card indica 2,15B. Conviene verificar las cifras del archivo GGUF descargado antes de dimensionar recursos.
- **Contexto no documentado:** no se indica la longitud máxima de audio procesable por llamada; los usuarios deben probar con fragmentos de duración creciente para determinar el límite práctico.
- **Alcance multilingüe parcial:** los 14 idiomas de la plantilla incluyen algunos (ko, nl, pl, pt, vi, zh) no declarados en los metadatos de `language` del Hub; puede haber degradación en idiomas fuera de la lista de ocho declarada.
- **Riesgo de alucinación en ASR:** como en todo sistema de transcripción neuronal, el modelo puede inventar texto en segmentos con ruido, música o silencio; no se han publicado métricas de WER que permitan acotar este riesgo.
- **Licencia:** Apache 2.0 permite uso comercial y modificación, pero el modelo base y sus derivados deben mantener los avisos de licencia y atribución correspondientes; verificar la licencia del modelo base original (también Apache 2.0 según esta ficha).
- **Uso de la cuantización:** el archivo IQ4_XS recomendado introduce pérdida de precisión respecto al modelo base en safetensors; para aplicaciones sensibles a la exactitud (transcripción legal, médica) se recomienda validar contra el modelo sin cuantizar o usar cuantizaciones K de mayor precisión del repo hermano.
- **Pipeline declarado como `text-generation`:** la etiqueta del Hub puede inducir a error a herramientas que esperen un LLM general; en la práctica el modelo requiere el prompt de decodificación ASR (idioma y modo de transcripción) y entrada de audio, no una instrucción libre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero IQ4_XS recomendado: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/blob/main/cohere-transcribe-2.0.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/blob/main/cohere-transcribe-2.0.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
