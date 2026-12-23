# cstr/pokka-mini-GGUF

## Resumen

Pokka Mini GGUF es una conversión al formato GGUF del modelo de síntesis de voz Pokka Mini (bgub/pokka), realizada por el usuario cstr para el runtime nativo en C++/ggml de CrispASR (`--backend pokka-tts`). Se trata de un modelo text-to-speech en inglés que convierte texto en audio de 24 kHz sin necesidad de Python en tiempo de inferencia.

El modelo base es un transformer Prefix-LM de 91 millones de parámetros que predice latentes continuos Mimi de 32 dimensiones a 12,5 Hz mediante una cabeza flow LSD de un paso, decodificados a audio por el vocoder Pokka Vocos (ConvNeXt + iSTFT). Cada archivo GGUF es autocontenido: incluye backbone, cabeza flow, vocoder, 30 voces predefinidas, tokenizador BPE y frontend de texto en inglés (normalizador, léxicos IPA en-US/en-GB y etiquetador POS de heterónimos).

Su relevancia radica en que permite ejecutar TTS de forma local y ligera (207 MB en Q8_0) en entornos C++/ggml sin dependencias de Python, con paridad numérica verificada frente al modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Prefix-LM con cabeza flow LSD de un paso y vocoder Vocos (ConvNeXt + iSTFT) |
| Parametros totales | 141.134.425 (metadatos del Hub); 91 M en el backbone según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (recomendada) y F16; Q4_K evaluada y descartada por deriva |
| Idiomas soportados | Inglés (en-US, en-GB) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Pokka Mini es un transformer Prefix-LM de 91 millones de parámetros que predice latentes continuos Mimi de 32 dimensiones a una frecuencia de 12,5 Hz. La salida se genera con una cabeza flow LSD de un paso y se decodifica a audio de 24 kHz mediante el vocoder Pokka Vocos, compuesto por ConvNeXt e iSTFT. La conversión GGUF empaqueta en un único archivo el backbone, la cabeza flow, el vocoder, las 30 voces predefinidas, el tokenizador BPE y el frontend de texto en inglés (normalizador, léxicos IPA en-US/en-GB y etiquetador POS de heterónimos).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización Q8_0 mantiene las matmuls del backbone, la cabeza flow y Vocos en Q8_0, mientras que los embeddings, las proyecciones de frontera de latentes, la cabeza EOS y las voces se conservan en precisión completa. La cuantización Q4_K fue evaluada y no publicada porque el backbone deriva (coseno de hidden entre 0,95 y 0,97, error de logit EOS de hasta 3,2 frente al umbral de parada de −4) a cambio de solo 40 MB de ahorro.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida de audio a 24 kHz.
- Soporte de variantes regionales en-US y en-GB mediante léxicos IPA y normalizador de texto.
- 30 voces predefinidas incluidas en el propio archivo GGUF.
- Normalización de texto de entrada: números, horas y heterónimos mediante etiquetador POS.
- Inferencia nativa en C++/ggml a través del backend `pokka-tts` de CrispASR, sin Python.
- No implementa clonación de voz a partir de una grabación de referencia (indicado como no disponible en la etapa 1).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Generación de audiolibros y narración de contenido largo: el modelo convierte texto plano en audio de 24 kHz con voces predefinidas, adecuado para pipelines de narración por lotes donde no se requiere clonación de voz.
- Integración en aplicaciones C++/embebidas: al ejecutarse sobre ggml sin Python, puede incrustarse en binarios nativos o sistemas con recursos limitados usando el archivo Q8_0 de 207 MB.
- Sistemas de accesibilidad: lectura en voz alta de texto en pantalla con selección de variante en-US o en-GB según la localización del usuario.
- Asistentes de voz locales y privados: síntesis en el dispositivo sin envío de texto a servicios externos, gracias a la inferencia local con CrispASR.
- Generación de avisos y locuciones para automatización: producción de archivos WAV mediante la CLI (`--tts-output`) para mensajes dinámicos en flujos de trabajo.
- Evaluación y prototipado de TTS en investigación: la paridad numérica verificada frente al modelo PyTorch (52/52 etapas en F32 y F16) facilita comparar implementaciones nativas con la referencia.
- Pruebas de roundtrip TTS→ASR: útil para validar pipelines de reconocimiento de voz usando el audio sintetizado como entrada controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. La model card incluye validaciones específicas de paridad y calidad:

| Prueba | Resultado |
|---|---|
| Paridad por etapas F32 y F16 frente a PyTorch (2 frases de referencia) | 52/52 etapas correctas; audio con coseno 1,000000 y error máximo absoluto ≤ 1,6e-5 |
| Paridad Q8_0 | Backbone con coseno ≥ 0,999; audio final con coseno 0,991 |
| Roundtrip TTS → ASR (parakeet-tdt-0.6b-v2, 4 frases por archivo) | Transcripción correcta en F16 y Q8_0 (el nombre "Chen" se transcribe como "Shin", igual que en la referencia original) |
| Q4_K | Descartada: deriva en backbone (coseno 0,95–0,97) y error de logit EOS de hasta 3,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los archivos (207 MB en Q8_0, 274 MB en F16) sugiere un consumo de memoria del orden de unos cientos de MB.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución CPU vía ggml/CrispASR.
- Compatibilidad con GPU de consumo: no se documenta, pero el tamaño reducido de los pesos hace plausible su ejecución en hardware modesto.
- Opciones de despliegue: CrispASR con backend `pokka-tts` (runtime C++/ggml nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos TTS.

## Limitaciones y advertencias

- Solo cubre inglés (en-US y en-GB); no hay soporte multilingüe documentado.
- La clonación de voz a partir de una grabación de referencia no está implementada en esta etapa; solo están disponibles las 30 voces predefinidas.
- La cuantización Q4_K no se publica por deriva numérica en el backbone; debe usarse Q8_0 o F16.
- Los pesos y el código son Apache-2.0, pero las voces predefinidas derivan de grabaciones CC0-1.0 y CC-BY-4.0 con atribuciones obligatorias recogidas en `VOICES_ATTRIBUTION.md`; los activos del frontend de texto tienen licencias propias en `FRONTEND_LICENSES.md`.
- El modelo es una conversión de terceros (cstr) del modelo bgub/pokka; la calidad y el mantenimiento dependen del proyecto CrispASR.
- No se documentan sesgos específicos, pero al ser un modelo TTS en inglés entrenado con datos no descritos, pueden aparecer sesgos de pronunciación o prosodia no caracterizados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/pokka-mini-GGUF
- Modelo base: https://huggingface.co/bgub/pokka
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
