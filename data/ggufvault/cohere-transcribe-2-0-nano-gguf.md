# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen
cohere-transcribe-2.0-nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs. Este repositorio, mantenido por ggufvault, ofrece versiones cuantizadas en formato GGUF del modelo original para su despliegue local con llama.cpp, Ollama y LM Studio. Resuelve el problema de la transcripcion multilingue precisa con marcas de tiempo a nivel de palabra, en un formato lo suficientemente ligero para ejecutarse en hardware de consumo.

El modelo base cuenta con aproximadamente 456 millones de parametros segun la model card (aunque los metadatos del Hub reportan 83.901.440 parametros de pesos completos, discrepancia que conviene verificar) y emplea la arquitectura `CohereAsrV2ForConditionalGeneration`. Soporta ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.

Es relevante ahora porque permite transcribir audio con alineacion forzada y marcas de tiempo en maquinas sin GPU dedicada, gracias a cuantizaciones de 0,06-0,09 GB que caben en menos de 1 GB de RAM. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (cohere_asr_v2) |
| Parametros totales | 456M segun model card; 83.901.440 segun metadatos del Hub (no disponible dato definitivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration`, una variante disenada especificamente para transcripcion de audio. Las cuantizaciones se generaron con llama.cpp mediante K-Quants estaticos. La plantilla de chat Jinja2 embebida en los archivos GGUF gestiona el prompt de decodificacion con parametros de idioma y modo de transcripcion (`verbatim` o `clean`), e incluye tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>` y `<|endoftext|>`.

El proceso de calibracion para las cuantizaciones utilizo el corpus `bartowski_v6`, una mezcla hibrida de conversacion multi-turno, llamadas a funciones, matematicas de cadena de pensamiento y codigo, con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). No se dispone de informacion sobre el volumen total de datos de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades
- Reconocimiento automatico del habla (ASR) en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Transcripcion con marcas de tiempo a nivel de palabra.
- Alineacion forzada (forced alignment) para sincronizar texto y audio.
- Deteccion automatica del idioma cuando no se especifica explicitamente.
- Dos modos de transcripcion: `verbatim` (literal) y `clean` (limpio).
- Control de puntuacion mediante el token `<|pnc|>`.
- Compatibilidad con plantillas Jinja2 (`--jinja`) para integrarse en pipelines que gestionan el prompt de decodificacion.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso
- Transcripcion de reuniones y entrevistas: el modelo genera transcripciones con marcas de tiempo por palabra, utiles para indexar y buscar fragmentos en grabaciones largas de audio de varios idiomas.
- Subtitulado automatico: las marcas de tiempo a nivel de palabra permiten generar subtitulos sincronizados en formato SRT o VTT para video en ingles, espanol, frances y otros idiomas soportados.
- Atencion al cliente en centros multilingues: con 456M de parametros y cuantizacion Q4_K_M de 0,06 GB, se puede desplegar en servidores modestos para transcribir llamadas en ocho idiomas sin dependencia de APIs externas.
- Alineacion forzada en investigacion linguistica: la capacidad de forced alignment permite asociar transcripciones existentes con audio para anotacion fonetica o analisis acustico.
- Accesibilidad: generacion de transcripciones para contenido de audio y video destinado a personas con discapacidad auditiva, ejecutable en portatiles con llama.cpp.
- Analisis de contenido en medios: extraccion de texto a partir de podcasts o programas de radio para clasificacion, resumen o analisis de tendencias, con la ventaja de funcionar de forma local y privada.
- Transcripcion de notas de voz en aplicaciones moviles o de escritorio: el bajo consumo de memoria (menos de 1 GB en Q8_0, ~0,7 GB minimo) permite integrarlo en entornos locales sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `hf-asr-leaderboard`, pero no se proporcionan cifras concretas de WER (word error rate) ni de otros metricas en la model card.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia segun la model card:
  - Q8_0 (0,09 GB de fichero): ~0,7 GB minimo.
  - Q4_K_M (0,06 GB de fichero): recomendado como equilibrio entre precision, velocidad y memoria.
- GPU recomendadas: no se especifican modelos concretos. Por el tamano (menos de 1 GB en cuantizacion), cabe en cualquier GPU de consumo actual, incluida una RTX 3060 o incluso una iGPU reciente.
- Cabe en consumer GPU y CPU: si, con menos de 1 GB de RAM o VRAM en todas las cuantizaciones.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Variante alternativa con cuantizacion por pesos (iMatrix iQuants: IQ4_NL, IQ4_XS, IQ3_M) disponible en el repositorio hermano ggufvault/cohere-transcribe-2.0-nano-i1-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF) | ~456M | No disponible | 8 | Apache 2.0 | GGUF |
| Whisper (small, OpenAI) | 244M | No aplica (30 s chunks) | ~99 | MIT | GGUF, safetensors |
| Whisper (base, OpenAI) | 74M | No aplica (30 s chunks) | ~99 | MIT | GGUF, safetensors |

No se dispone de datos de benchmarks que permitan comparar el rendimiento (WER) frente a alternativas como Whisper u otros modelos ASR. La principal diferencia de cohere-transcribe-2.0-nano es su soporte de marcas de tiempo por palabra y alineacion forzada de forma integrada, aunque con una cobertura de idiomas mas reducida (8 frente a ~99 de Whisper).

## Limitaciones y advertencias
- Cobertura limitada a ocho idiomas; no soporta otros idiomas presentes en Whisper.
- Discrepancia entre los metadatos del Hub (83.901.440 parametros) y la model card (456M): conviene verificar el tamano real del modelo base.
- No se publican resultados de benchmarks (WER) que avalen la calidad frente a alternativas.
- El repo etiqueta el pipeline como `text-generation` aunque su tarea real es ASR; puede requerir configuracion especifica en herramientas que no reconozcan `cohere_asr_v2`.
- La plantilla de chat Jinja2 exige exactamente un bloque de texto de usuario con parametros `language` y `transcript_mode`; un uso incorrecto lanza una excepcion.
- Requiere `--jinja` en llama.cpp para aplicar la plantilla correctamente.
- No se documenta el volumen ni la procedencia de los datos de entrenamiento originales, lo que dificulta evaluar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base es CohereLabs y las condiciones exactas pueden variar; conviene revisar el modelo base antes de produccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
