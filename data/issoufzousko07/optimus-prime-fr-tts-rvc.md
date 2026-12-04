# issoufzousko07/optimus-prime-fr-tts-rvc

## Resumen

Optimus Prime FR TTS RVC es un modelo de síntesis de voz (text-to-speech) orientado al idioma francés que reproduce el timbre y el registro de la voz en francés de Optimus Prime (doblaje VF atribuido a Jacques Frantz). No es un modelo entrenado desde cero, sino una composición de dos piezas: un sistema de clonación vocal por instrucciones (ICL) basado en Qwen3-TTS 12 Hz de 1.7B parámetros, que genera habla en francés a partir de clips de referencia, y un modelo de conversión de timbre RVC v2 entrenado específicamente sobre 102 extractos aislados (~10,3 minutos) de la voz objetivo. El resultado se publica como un paquete de pesos RVC (.pth + índice FAISS) más clips de referencia y transcripciones para Qwen3-TTS.

El modelo resuelve un caso de uso muy concreto: obtener una voz grave, pausada y solemne en francés nativo sin acento inglés, algo que los TTS multilingües genéricos suelen fallar al clonar voces dobladas. La propuesta técnica es interesante porque separa la generación de habla (Qwen3-TTS) de la identidad vocal (RVC v2), lo que permite iterar el timbre sin reentrenar el motor acústico. El repositorio ocupa 0,3 GB y no registra descargas ni valoraciones en el momento de la consulta.

La relevancia es acotada: se trata de un artefacto de nicho, con licencia no declarada y sin benchmarks publicados, pensado para demos, doblaje aficionado y experimentación con pipelines TTS + RVC. No debe confundirse con un modelo fundacional: la calidad final depende del motor Qwen3-TTS subyacente y de la herramienta de inferencia RVC (Applio, RVC WebUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: clonación vocal ICL con Qwen3-TTS 12 Hz (1.7B) + conversión de timbre RVC v2 (40 kHz, RMVPE) |
| Parametros totales | Qwen3-TTS: 1.7B; RVC v2: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el TTS opera por segmentos de referencia de 14-19 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés (fr) |
| Licencia | No disponible |
| Formato de pesos | .pth (RVC v2), .index (FAISS), .wav de referencia, .json de configuración; pesos base de Qwen3-TTS vía Hugging Face |
| Frecuencia de muestreo | 40 kHz (RVC v2) |
| Entrenamiento RVC | 250 épocas, 102 extractos aislados (~10,3 min), separación Demucs htdemucs, pitch RMVPE |
| Índice FAISS | Uso recomendado con `index_rate = 0.65` |

## Arquitectura y entrenamiento

El sistema se compone de dos bloques secuenciales. El primero es Qwen3-TTS 12 Hz 1.7B Base, un modelo de síntesis de voz por clonación en contexto (ICL) que recibe un clip de referencia con su transcripción y genera habla en francés con el timbre aproximado del clip. El segundo es un modelo RVC v2 entrenado sobre la voz objetivo, que toma el audio generado por Qwen3-TTS y lo transforma al timbre de Optimus Prime VF. El entrenamiento RVC se realizó sobre 102 extractos aislados (unos 10,3 minutos) tras separación de fuentes con Demucs htdemucs, a 40 kHz, durante 250 épocas, con extracción de pitch mediante RMVPE. Se acompaña de un índice FAISS que guía la conversión y que el autor recomienda usar con `index_rate = 0.65` para evitar acento inglés residual.

Como innovación destacable, el autor incorpora un post-procesado de audio ("post-FX cinema") que realza la banda de 65-155 Hz (sub-graves) y añade una micro-resonancia metálica en 400-3500 Hz, además de un léxico fonético francés para pronunciar nombres propios de Transformers al estilo del doblaje VF (por ejemplo, "Prime" → "Praïme", "Autobots" → "Autobottes"). No se documenta el número de tokens de entrenamiento del motor Qwen3-TTS ni si hubo RLHF o DPO; esos datos corresponden al modelo base de Qwen, no a este artefacto.

## Capacidades

- Síntesis de voz en francés nativo a partir de texto, con timbre clonado de Optimus Prime VF.
- Clonación vocal guiada por clip de referencia: cinco clips documentados (ref_clip_089, 095, 097, 101, 102) con duraciones de 14,3 a 19,4 s y perfiles emocionales distintos (solemne, discurso, narrativo, emotivo, épico).
- Conversión de timbre independiente mediante RVC v2, reutilizable en Applio o RVC WebUI.
- Pronunciación adaptada de nombres propios mediante léxico fonético francés.
- Post-procesado de audio configurable (sub-graves y resonancia metálica).
- Generación de audio a 40 kHz en la etapa RVC.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Doblaje aficionado de escenas de Transformers al francés: se genera el texto con Qwen3-TTS usando el clip de referencia adecuado según la emoción (por ejemplo, ref_clip_102 para tono épico) y se aplica RVC v2 para fijar el timbre VF.
- Creación de mods y contenido para videojuegos: el paquete RVC puede importarse en Applio o RVC WebUI para convertir líneas de voz existentes al timbre de Optimus Prime sin reentrenar.
- Producción de audiolibros o podcast de ficción: el pipeline permite narrar textos largos por segmentos, alternando clips de referencia para variar el registro emocional.
- Demos y vídeos promocionales: el repositorio incluye una demo en 1080p a 60 FPS y muestras WAV listas para presentaciones.
- Experimentación en investigación sobre TTS + conversión de voz: sirve como caso de estudio de pipelines en dos etapas con separación de fuentes (Demucs) y extracción de pitch (RMVPE).
- Prototipado de asistentes de voz con personalidad: permite evaluar la percepción de una voz grave y solemne en francés antes de invertir en un modelo propietario.
- Contenido educativo o satírico: generación de mensajes con la voz del personaje para vídeos explicativos o parodias, siempre que se respeten los derechos de imagen y voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el motor Qwen3-TTS de 1.7B requiere típicamente entre 4 y 8 GB en FP16 para inferencia, y la etapa RVC v2 añade una carga adicional moderada; el repositorio en sí ocupa 0,3 GB.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del motor base, una RTX 3060 de 12 GB o superior debería ser suficiente; A100 o H100 no son necesarias para este artefacto.
- Cabe en GPU de consumo: probablemente sí, en tarjetas con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: inferencia Python con `qwen-tts`, `torch`, `soundfile` y `scipy`; para la etapa RVC, Applio o RVC WebUI (importando el .zip incluido). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Optimus Prime FR TTS RVC | TTS + RVC v2 | Qwen3-TTS 1.7B + RVC no disponible | Clips de 14-19 s | fr | No disponible | Hugging Face (0 descargas) |
| Qwen3-TTS 12 Hz 1.7B Base | TTS por clonación ICL | 1.7B | Segmentos de referencia | Multilingüe | Según Qwen | Hugging Face |
| RVC v2 genérico | Conversión de voz | No disponible | No aplica | Multilingüe | Según proyecto RVC | Repos abiertos (Applio, RVC WebUI) |
| XTTS v2 (Coqui) | TTS por clonación | ~467M | Segmentos de referencia | Multilingüe | Coqui Public Model License | Hugging Face |

La comparativa es aproximada: no existen benchmarks públicos que permitan situar este artefacto frente a alternativas. Su valor diferencial es la identidad vocal concreta y el ajuste fonético al francés, no el rendimiento acústico absoluto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor o verificar los términos de Qwen3-TTS y RVC v2 por separado.
- Riesgo legal por derechos de voz e imagen: la voz de Jacques Frantz y el personaje Optimus Prime están protegidos; el uso comercial o la suplantación pueden infringir derechos.
- Entrenamiento con solo ~10,3 minutos de audio: la cobertura prosódica y de emociones es limitada y puede producir artefactos en textos largos o registros no representados.
- Dependencia de dos etapas: errores de Qwen3-TTS (pronunciación, ritmo) se propagan a la conversión RVC y no siempre se corrigen.
- Posible acento inglés residual si no se ajusta `index_rate` (el autor recomienda 0.65) o si se usan clips de referencia inadecuados.
- Solo francés: no hay soporte documentado para otros idiomas.
- Sin benchmarks ni métricas objetivas: no hay evidencia cuantitativa de calidad, similitud de hablante ni inteligibilidad.
- Sin descargas ni validación comunitaria: el artefacto es muy reciente y no ha sido evaluado por terceros.
- El post-procesado de audio modifica el espectro de forma fija; puede no ser adecuado para todos los contextos de mezcla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/optimus-prime-fr-tts-rvc
- Modelo base Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Proyecto RVC (Retrieval-based Voice Conversion): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Applio (interfaz RVC): https://github.com/IAHispano/Applio
- Demucs (separación de fuentes): https://github.com/facebookresearch/demucs
- RMVPE (extracción de pitch): https://github.com/Dream-High/RMVPE
- Vídeo de demostración: https://huggingface.co/issoufzousko07/optimus-prime-fr-tts-rvc/resolve/main/assets/optimus_prime_tts_cote_divoire.mp4
