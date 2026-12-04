# btxev3/pocket-tts-onnx

## Resumen

Pocket TTS ONNX es una exportación no oficial a formato ONNX de los modelos Pocket TTS desarrollados por Kyutai, realizada por el usuario btxev3. El objetivo es permitir la ejecución de síntesis de voz directamente en dispositivos móviles Android mediante ONNX Runtime sobre CPU, sin necesidad de GPU ni de conexión a servidores externos. El repositorio incluye tanto los modelos oficiales de Kyutai como modelos comunitarios entrenados sobre la base de Pocket TTS para ampliar la cobertura de idiomas hasta 21 lenguas.

La arquitectura subyacente es un sistema TTS neuronal que combina un codificador de texto (text_conditioner), un transformer autorregresivo con caché KV explícita para el modelo de flujo (flow_lm_main), una cabeza de flujo con distintas variantes (LSD, drifting, pointwise) y un decodificador de audio en streaming (mimi_decoder). El repositorio ofrece variantes de distintos tamaños (Tiny, Small, Medium y Standard) con precisiones fp32 e int8, lo que permite ajustar el equilibrio entre calidad y consumo de recursos en función del dispositivo.

La relevancia de esta ficha radica en que democratiza el acceso a TTS de calidad en dispositivos de gama baja y en 21 idiomas, incluyendo español, con modelos que van desde 8,3 MB hasta 125 MB de descarga. La licencia CC-BY-4.0 permite uso comercial con atribución, lo que facilita su integración en aplicaciones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con text_conditioner, transformer autorregresivo (flow_lm_main) con caché KV explícita, cabeza de flujo (LSD/drifting/pointwise) y decodificador de audio streaming (mimi_decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica de pesos MatMul) y fp32 |
| Idiomas soportados | cs, de, el, en, es, fr, gu, hi, id, it, ja, kn, ko, mr, nl, pl, pt, ta, te, tr (21 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos: text_conditioner, flow_lm_main, flow_lm_flow, mimi_decoder, mimi_encoder_int8) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro grafos ONNX principales para la generación: `text_conditioner` procesa el texto de entrada, `flow_lm_main` ejecuta el paso del transformer con caché KV explícita, `flow_lm_flow` implementa la cabeza de flujo (con variantes LSD, drifting o pointwise según el modelo) y `mimi_decoder` genera audio en streaming. Adicionalmente, `mimi_encoder_int8.onnx` convierte audio de 24 kHz en un embedding de voz para clonación. Cada modelo incluye un tokenizador SentencePiece (`tokenizer.model`), metadatos de bundle (`bundle.json`) y un archivo `bos_before_voice.npy`.

Los modelos comunitarios fueron entrenados sobre la base de Pocket TTS de Kyutai para ampliar la cobertura lingüística. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación fue validada grafo por grafo contra el modelo PyTorch original (diferencia máxima de aproximadamente 1e-5) y de extremo a extremo contra la generación oficial (misma longitud, correlación de aproximadamente 1,0 a temperatura 0). Cada modelo incluye 23 voces predefinidas y un codificador de clonación de 20 MB en int8.

## Capacidades

- Síntesis de voz (text-to-speech) en 21 idiomas: checo, neerlandés, inglés, francés, alemán, griego, guyaratí, hindi, indonesio, italiano, japonés, kannada, coreano, marathi, polaco, portugués, español, tamil, telugu y turco.
- Clonación de voz mediante el codificador `mimi_encoder_int8.onnx`, que convierte audio de 24 kHz en un embedding de voz.
- 23 voces predefinidas incluidas en el repositorio, con licencias CC-BY-4.0 o CC0-1.0.
- Generación de audio en streaming gracias al decodificador `mimi_decoder`.
- Ejecución en dispositivo (on-device) mediante ONNX Runtime sobre CPU, sin necesidad de GPU.
- Variantes de tamaño Tiny, Small, Medium y Standard para ajustar el equilibrio calidad/recursos.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada más allá de la clonación.

## Casos de uso

- Lectura de noticias y artículos en aplicaciones Android: el modelo English Tiny (8,3 MB) o Small (11,4 MB) permite convertir texto en voz sin conexión, con un consumo de almacenamiento mínimo y latencia baja en CPU.
- Asistentes de voz para accesibilidad: las variantes Medium (28,1 MB) y Standard (125 MB) ofrecen mayor calidad para usuarios con discapacidad visual, con 23 voces predefinidas y soporte de clonación para personalizar la voz del asistente.
- Aplicaciones de aprendizaje de idiomas: los modelos por idioma (español, francés, alemán, italiano, portugués, etc.) permiten generar pronunciaciones nativas en 21 lenguas, útil para apps de idiomas que necesitan audio bajo demanda sin servidor.
- Audiolibros y contenido largo: el decodificador en streaming y la caché KV explícita permiten generar audio de forma continua, adecuado para narración de textos extensos en dispositivos móviles.
- Integración en sistemas de navegación GPS: el modelo Spanish Standard (125 MB, int8) con error de palabra del 0,0% según Whisper ofrece indicaciones de voz claras y ligeras, ejecutables en CPU de teléfonos de gama media.
- Prototipado rápido de interfaces de voz: la variante English Tiny (8,3 MB, fp32) permite iterar en el diseño de experiencias conversacionales sin infraestructura de servidor, con una correlación de aproximadamente 1,0 respecto al modelo PyTorch original.
- Generación de voz para vídeos y pódcast en local: el modelo English Standard (125 MB) con cabeza LSD ofrece calidad estándar para producción de contenido sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos disponibles en la model card son tasas de error de palabra (WER) o de carácter (CER) medidas con Whisper small (y Whisper large-v3-turbo para lenguas indias) sobre cuatro frases en el idioma principal del modelo, comparando el modelo PyTorch oficial con esta exportación ONNX usando la misma voz.

| Modelo | Idioma | Error oficial / esta exportación |
|---|---|---|
| English · Tiny (pointwise, fp32) | en | 6,6% / 6,6% |
| English · Small (drifting, int8) | en | 6,6% / 6,6% |
| English · Medium (drifting, int8) | en | 6,6% / 6,6% |
| English · Standard (lsd, int8) | en | 6,6% / 6,6% |
| French · Standard | fr | 2,5% / 2,5% |
| German · Standard | de | 0,0% / 0,0% |
| Italian · Standard | it | 0,0% / 0,0% |
| Portuguese · Standard | pt | 0,0% / 0,0% |
| Spanish · Standard | es | 0,0% / 0,0% |
| Dutch · Standard | nl | 2,5% / 0,0% |
| Czech · Standard | cs | 6,7% / 9,5% |
| Polish · Standard | pl | 3,1% / 0,0% |
| Indonesian · Standard | id | 2,8% / 8,3% |
| Hindi · Standard | hi | 9,2% / 12,9% |
| Greek · Standard | el | 14,4% / 6,3% |
| Turkish · Standard | tr | 10,0% / 20,0% |
| Korean · Standard | ko | 4,0% / 5,3% |
| Korean · Medium | ko | 4,0% / 6,6% |
| Korean · Small | ko | 2,6% / 4,0% |
| Japanese · Standard | ja | 4,8% / 2,9% |
| Gujarati · Standard | gu | 11,4% / 18,4% |
| Indic (lenguas indias) | varias | 1,5% / 3,2% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso principal, ya que está diseñado para ejecutarse en CPU mediante ONNX Runtime. El modelo más pequeño ocupa 8,3 MB de almacenamiento y el más grande 125,2 MB.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU de dispositivos Android. No obstante, ONNX Runtime puede ejecutarse en GPU si el dispositivo lo soporta.
- Cabe en GPU consumer: sí, cualquier GPU consumer moderna puede ejecutar estos modelos por su reducido tamaño, aunque el objetivo es la ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (principal), con soporte para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Ejecución on-device |
|---|---|---|---|---|---|
| Pocket TTS ONNX (esta ficha) | TTS neuronal ONNX | 21 | 8,3–125,2 MB | CC-BY-4.0 | Sí (ONNX Runtime, CPU) |
| Kyutai Pocket TTS (original) | TTS neuronal PyTorch | no disponible | no disponible | CC-BY-4.0 | No especificado |
| Piper TTS | TTS neuronal | múltiples | decenas de MB | MIT (varía) | Sí (CPU) |
| Coqui TTS | TTS neuronal | múltiples | variable | MPL-2.0 (varía) | Parcial |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Exportación no oficial: no está afiliada ni respaldada por Kyutai ni por los autores de los modelos comunitarios.
- Restricciones de uso: prohibida la suplantación o clonación de voz sin consentimiento explícito y legal; prohibida la generación de desinformación, noticias falsas, llamadas fraudulentas o contenido que se presente como grabación genuina de personas reales.
- Prohibida la generación de contenido ilegal, dañino, difamatorio, abusivo, acosador, discriminatorio, de odio o que invada la privacidad.
- Las variantes de 24 capas no están incluidas en esta exportación.
- Los modelos comunitarios mantienen sus propias licencias (todas CC-BY-4.0 según la model card), pero la calidad y el error varían significativamente entre idiomas (desde 0,0% en alemán, italiano, portugués y español hasta 20,0% en turco).
- El error se midió sobre solo cuatro frases por modelo, lo que limita la representatividad estadística de las cifras.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido de contenido inventado (aplica a TTS como pronunciación incorrecta) ni limitaciones de contexto.
- La licencia CC-BY-4.0 exige atribución a Kyutai y a los autores correspondientes; el uso comercial está permitido con atribución.
- Voces bajo licencias no comerciales o no documentadas fueron excluidas del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/btxev3/pocket-tts-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
