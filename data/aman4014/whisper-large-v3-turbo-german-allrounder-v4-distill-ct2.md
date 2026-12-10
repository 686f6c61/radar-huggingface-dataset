# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2

## Resumen

Whisper Large v3 Turbo German All-Rounder v4-distill es un modelo de reconocimiento automático del habla (ASR) y traducción de voz, derivado de `openai/whisper-large-v3-turbo` mediante un proceso de ajuste fino en dos fases con destilación de conocimiento. Lo publica el usuario `aman4014` y está orientado específicamente al par de idiomas alemán-inglés, ofreciendo transcripción en ambos idiomas y traducción bidireccional voz-a-texto entre ellos. La versión aquí descrita es una conversión a CTranslate2 con cuantización `int8_float16`, pensada para inferencia eficiente con `faster-whisper`.

El modelo resuelve el problema de disponer de un único checkpoint capaz de cubrir cuatro tareas (ASR de alemán, ASR de inglés, traducción alemán→inglés y traducción inglés→alemán) sin necesidad de cargar varios modelos. Para la dirección inglés→alemán introduce un token personalizado de tarea (`en_to_de`, id 51866) que amplía el vocabulario original de Whisper hasta 51.867 tokens.

Es relevante para desarrolladores que necesitan transcripción y traducción bilingüe de bajo coste en producción, ya que el formato CTranslate2 `int8_float16` reduce el peso del repositorio a unos 0,8 GB y permite desplegarlo en GPU modestas o incluso en CPU. La licencia MIT facilita su integración comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo): 32 capas de encoder / 4 capas de decoder, `d_model=1280` |
| Parametros totales | no disponible (el autor no declara el recuento; el checkpoint CTranslate2 `model.bin` ocupa 814,1 MB en `int8_float16`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (estándar de Whisper); `max_length=448` tokens de decodificación |
| Tipos de cuantizacion | `int8_float16` (CTranslate2); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), compatible con `faster-whisper` y `ctranslate2` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder y 4 de decoder y dimensión oculta de 1280. Sobre esa base, el autor aplicó un ajuste fino en dos fases descritas como "15k + 80k" (presumiblemente pasos de entrenamiento) con destilación de conocimiento, partiendo del checkpoint `checkpoint-65000`. El dataset de entrenamiento es `aman4014/translated-german-english-asr-distill`, un corpus propio de ASR alemán-inglés con traducciones, según la model card.

La innovación principal es la incorporación de un token de tarea personalizado `<|en_to_de|>` (id 51866) que habilita la traducción directa de voz en inglés a texto en alemán dentro del mismo modelo multitarea, algo que Whisper original no soporta de forma nativa. El prompt se compone con tokens estándar de Whisper más este token especial. La conversión a CTranslate2 con `int8_float16` permite cuantizar pesos a enteros de 8 bits manteniendo activaciones en float16, reduciendo memoria y acelerando la inferencia. No se detallan en la información disponible el número exacto de horas de audio, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en alemán (transcripción de voz a texto).
- Reconocimiento automático del habla en inglés.
- Traducción de voz alemán→inglés (speech translation).
- Traducción de voz inglés→alemán mediante el token personalizado `en_to_de`.
- Decodificación multitarea con un único checkpoint y selección de tarea mediante tokens de prompt.
- Inferencia eficiente con `faster-whisper` y CTranslate2, incluyendo ejecución en GPU con `int8_float16`.
- Soporte de decodificación con `beam_size` configurable (la evaluación usa `beam_size=5`).
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de voz.
- Capacidades multilingües limitadas a alemán e inglés.

## Casos de uso

- Transcripción de reuniones y actas en alemán: el modelo transcribe audio de hasta 30 segundos por segmento con un WER del 8,13 % en FLEURS, adecuado para generar actas automáticas en entornos corporativos germanoparlantes.
- Subtitulado bilingüe de vídeo: combinando ASR alemán y traducción alemán→inglés se pueden generar subtítulos en ambos idiomas con un único modelo, con BLEU de 30,99 en la dirección de→en.
- Atención al cliente en centros de llamadas: transcripción en tiempo real de conversaciones en alemán o inglés y traducción para agentes que no dominan el idioma, gracias a la baja huella de memoria de la versión `int8_float16`.
- Localización de contenido audiovisual: traducción inglés→alemán de pódcasts o entrevistas (BLEU 27,01, COMET 78,26) para doblaje o subtitulado en el mercado alemán.
- Investigación en ASR y destilación: el checkpoint y su dataset asociado sirven como base para estudiar destilación de conocimiento en modelos Whisper y para experimentos de ajuste fino bilingüe.
- Despliegue en edge o CPU: al estar en CTranslate2 `int8_float16` y pesar 814 MB, puede ejecutarse en servidores sin GPU o en dispositivos con recursos limitados para transcripción por lotes.
- Generación de datos de entrenamiento: transcripción y traducción masiva de audio para construir corpus paralelos alemán-inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `google/fleurs` test (split `de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, `without_timestamps=True`). WER/CER con `BasicTextNormalizer` + `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` (escala 0–100).

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR alemán (de→de) | 862 | 8,13 % | 4,29 % | — | — | — |
| ASR inglés (en→en) | 641 | 9,25 % | 5,81 % | — | — | — |
| Traducción de→en | 862 | — | — | 30,99 | 59,91 | 83,39 |
| Traducción en→de | 641 | — | — | 27,01 | 58,18 | 78,26 |

No se dispone de comparación con otros modelos en la información proporcionada. El autor no declara throughput numérico completo; solo menciona que se midió en 1× NVIDIA A30 con `int8_float16`.

## Requisitos de hardware

- VRAM estimada: el checkpoint `int8_float16` ocupa 814,1 MB, por lo que la inferencia requiere aproximadamente 1–2 GB de VRAM incluyendo buffers de activación.
- GPU recomendadas: NVIDIA A30 (usada por el autor para medir throughput), A100, H100; también funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU con `compute_type="int8"`.
- Opciones de despliegue: `faster-whisper` (recomendado), `ctranslate2` directamente, y potencialmente servidores compatibles con CTranslate2. No se menciona soporte nativo en vLLM, TGI o Ollama.
- Latencia y throughput: no se declaran cifras concretas de latencia o throughput en la información disponible; solo se indica que se midió en 1× NVIDIA A30 con `int8_float16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (v4-distill ct2) | no disponible (814 MB en int8_float16) | 30 s por segmento | de, en | MIT | CTranslate2 |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por segmento | multilingüe (99 idiomas) | MIT | safetensors, CTranslate2 |
| openai/whisper-large-v3 | ~1,55 B | 30 s por segmento | multilingüe (99 idiomas) | MIT | safetensors |

Frente a `whisper-large-v3-turbo` original, este modelo sacrifica cobertura multilingüe a cambio de especialización en alemán e inglés y de la capacidad de traducción inglés→alemán. No se dispone de benchmarks comparativos directos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística restringida a alemán e inglés; no debe usarse para otros idiomas.
- El token personalizado `<|en_to_de|>` requiere parchear `faster_whisper.tokenizer._TASKS` para habilitarlo; sin ese parche la traducción inglés→alemán no funciona.
- Es obligatorio usar `without_timestamps=True` y `condition_on_previous_text=False` en la decodificación, según advierte el autor.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido, silencios o música.
- El modelo tiene solo 43 descargas y 0 likes, por lo que su validación por la comunidad es muy limitada.
- No se documentan sesgos específicos ni la composición exacta del dataset de entrenamiento, lo que dificulta evaluar sesgos de género, acento o dialecto.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a FLEURS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Modelo fuente (no ct2): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de destilación: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
