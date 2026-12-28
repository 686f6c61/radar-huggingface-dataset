# cosmichackerx/whisper-large-v3-turbo-rtl

## Resumen

`cosmichackerx/whisper-large-v3-turbo-rtl` es un ajuste fino de tipo LoRA (PEFT) del modelo `openai/whisper-large-v3-turbo` de OpenAI, especializado exclusivamente en reconocimiento automático del habla (ASR) para seis idiomas con escritura de derecha a izquierda: arabe (`ar`), urdu (`ur`), persa/farsi (`fa`), hebreo (`he`), pashto (`ps`) y sindhi (`sd`). El modelo se distribuye en formato safetensors FP16 con los pesos LoRA ya fusionados en el modelo base, y se publica bajo licencia MIT.

La propuesta del autor es una especializacion deliberada: en lugar de un unico modelo multilingue que equilibre idiomas LTR y RTL, este checkpoint se dedica solo a audio RTL, mientras que el Whisper original se mantiene para idiomas de izquierda a derecha. Incluye un helper ligero (`rtl_router.py`) que enruta automaticamente segun el codigo de idioma o el script Unicode detectado. El modelo base emplea la arquitectura encoder-decoder de Whisper con 32 capas de encoder, 4 de decoder y 128 bins mel, con aproximadamente 808,9 millones de parametros.

Es relevante porque los idiomas RTL de bajos recursos (urdu, pashto, sindhi) suelen tener un rendimiento pobre en Whisper estandar, y este tipo de especializacion por LoRA permite mejorar esos idiomas sin degradar el rendimiento LTR ni multiplicar el coste de entrenamiento. No obstante, en el momento de la publicacion el entrenamiento estaba pendiente y no habia metricas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), 32 capas encoder / 4 capas decoder, 128 bins mel |
| Parametros totales | ~808,9 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | ar, ur, fa, he, ps, sd (solo RTL) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA PEFT fusionado en FP16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer con 32 capas de encoder y 4 de decoder, 128 bins mel y alrededor de 808,9 millones de parametros. Sobre esa base se aplico un ajuste fino con PEFT LoRA, posteriormente fusionado en un checkpoint FP16 en safetensors. El autor indica que el entrenamiento se diseno para ejecutarse en una Colab T4 de 15 GB, lo que da una idea del presupuesto computacional reducido.

Los datos de entrenamiento provienen de `google/fleurs` (splits por idioma: `ar_eg`, `ur_pk`, `fa_ir`, `he_il`, `ps_af`, `sd_in`, campo `raw_transcription`) y, como corpus suplementario opcional, `fixie-ai/common_voice_17_0` para arabe, urdu y persa. Para hebreo se menciona opcionalmente `imvladikon/hebrew_speech_kan`; para sindhi y pashto no se encontro corpus publico no restringido adicional. No se especifica el numero de tokens de audio ni hiperparametros de entrenamiento (learning rate, epochs, rango LoRA).

La innovacion principal es la politica de enrutamiento RTL-only: el modelo no pretende cubrir LTR, y se recomienda usar el Whisper original para esos idiomas. El helper `rtl_router.py` realiza la decision sin dependencias ML, mapeando codigos de idioma o scripts Unicode al modelo adecuado.

## Capacidades

- Transcripcion de voz a texto (ASR) para arabe, urdu, persa/farsi, hebreo, pashto y sindhi.
- Deteccion y uso de tokens de idioma nativos de Whisper (`<|ar|>`, `<|ur|>`, `<|fa|>`, `<|he|>`, `<|ps|>`, `<|sd|>`).
- Enrutamiento automatico RTL vs. LTR mediante `rtl_router.py` (decision por codigo de idioma o script Unicode).
- Integracion directa con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Compatibilidad con `generate_kwargs` para forzar idioma y tarea (`transcribe`).
- No soporta vision, audio generation, tool calling ni agentes; es un modelo exclusivamente ASR.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en arabe o urdu: el modelo puede procesar audio de 30 s por ventana con el pipeline de Transformers, forzando `language="ar"` o `"ur"`, y encadenar ventanas para grabaciones largas. Es adecuado porque el ajuste LoRA se centro en esos idiomas RTL.
- Subtitulado de contenido audiovisual en persa o hebreo: se usaria para generar subtitulos automaticos en plataformas de video, con la ventaja de que el modelo conserva la puntuacion natural RTL en los objetivos de entrenamiento.
- Atencion al cliente en pashto o sindhi: para centros de contacto que reciben llamadas en idiomas de bajos recursos donde Whisper estandar rinde peor; el modelo especializado puede mejorar la transcripcion previa a un sistema de analisis o traduccion.
- Archivado y busqueda de audio historico en arabe: transcripcion masiva de grabaciones para indexacion y busqueda textual, aprovechando que el modelo esta optimizado para script arabe.
- Pipeline hibrido con enrutamiento automatico: usar `rtl_router.py` para decidir si un audio va a este modelo o al Whisper original, de modo que un sistema multilingue no degrade el rendimiento en ingles o idiomas europeos.
- Evaluacion comparativa de ASR en idiomas RTL: investigadores pueden usar este checkpoint como linea base especializada frente a Whisper large-v3-turbo en los splits de test de FLEURS (`ar_eg`, `ur_pk`, `fa_ir`, `he_il`, `ps_af`, `sd_in`).
- Prototipado en entornos con recursos limitados: al haberse entrenado en una T4 de 15 GB y publicarse en FP16, es viable ejecutarlo en GPUs consumer para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluacion con todos los valores marcados como `[TBD]` y el estado "Training Pending — Placeholder Table", indicando que no hay checkpoint evaluado todavia. Se preve medir WER y CER normalizados en los splits `test` de `google/fleurs` para los seis idiomas, mas un holdout externo opcional `urdu-asr/csalt-voice` para urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,54 GB en FP16 solo para los pesos (segun la model card); con activaciones y buffers de audio, el consumo real sera algo mayor, del orden de 2-4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una Colab T4 de 15 GB, por lo que una T4, RTX 3060, RTX 4070 o superiores son suficientes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o incluso GPUs integradas con suficiente memoria compartida; tambien es viable en CPU con `torch.float32`.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, servidores de inferencia compatibles con endpoints (la model card indica `endpoints_compatible`), y en general cualquier runtime que cargue safetensors de Whisper (por ejemplo, implementaciones basadas en ONNX o CTranslate2 si se convierten los pesos).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas RTL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cosmichackerx/whisper-large-v3-turbo-rtl` | ~808,9 M | 30 s por ventana | ar, ur, fa, he, ps, sd | MIT | Hugging Face |
| `openai/whisper-large-v3-turbo` | ~808,9 M | 30 s por ventana | multilingue (incluye RTL, sin especializar) | MIT | Hugging Face |
| `openai/whisper-large-v3` | ~1,55 B | 30 s por ventana | multilingue | MIT | Hugging Face |

La comparativa principal es contra el propio modelo base: este checkpoint no cambia arquitectura ni tamano, solo anade un ajuste LoRA para RTL. Frente a `whisper-large-v3`, el turbo reduce el numero de capas de decoder (4 frente a 32) y el coste de inferencia, a cambio de algo menos de precision en algunos idiomas. No se dispone de datos de rendimiento para confirmar la mejora en RTL.

## Limitaciones y advertencias

- Entrenamiento pendiente: la model card indica que no hay checkpoint evaluado y que los resultados de WER/CER estan sin publicar (`[TBD]`); no hay evidencia empirica de mejora sobre el modelo base.
- Especializacion exclusiva RTL: no debe usarse para idiomas LTR (ingles, europeos, CJK, indicos); el autor recomienda enrutar esos audios al Whisper original.
- Cobertura incompleta: kurdosorani (`ckb`) no tiene token de idioma en Whisper y yiddish (`yi`) carece de corpus publico no restringido verificado, por lo que quedan fuera de la v1.
- Riesgo de alucinacion: como cualquier modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido; no se han publicado medidas de mitigacion especificas.
- Sesgos: los corpus FLEURS y Common Voice tienen distribuciones de hablantes y acentos limitadas; el rendimiento puede variar en dialectos no representados.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base de OpenAI tambien es MIT; conviene verificar los terminos de los datasets (FLEURS, Common Voice) si se redistribuyen datos derivados.
- Normalizacion de metricas: la evaluacion prevista aplica reglas especificas (NFC, eliminacion de marcas bidi, normalizacion de caracteres persas, eliminacion de tashkeel y niqqud), lo que puede hacer que los numeros no sean directamente comparables con otras publicaciones.
- Dependencia de `rtl_router.py`: el enrutamiento automatico es un helper incluido en el repositorio, no una capacidad del modelo en si; en produccion hay que integrarlo explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/whisper-large-v3-turbo-rtl
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
- Helper de enrutamiento: `rtl_router.py` (incluido en el repositorio del modelo)
