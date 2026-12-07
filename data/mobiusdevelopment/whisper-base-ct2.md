# MobiusDevelopment/Whisper-Base-CT2

## Resumen

Whisper Base CT2 es una conversion al formato CTranslate2 del modelo de reconocimiento automatico del habla (ASR) whisper-base de OpenAI, publicada por MobiusDevelopment. El modelo no introduce cambios en los pesos respecto al original: segun la model card, los ficheros son identicos a los de Systran/faster-whisper-base en el commit ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66. Su proposito es exclusivamente de empaquetado y distribucion: ofrecer los pesos ya convertidos a CTranslate2 para su uso directo con la libreria faster-whisper, que ejecuta inferencia optimizada sobre CPU y GPU.

Se trata de un modelo encoder-decoder de tipo transformer con 74 millones de parametros, entrenado originalmente por OpenAI para transcripcion multilingue y traduccion de voz a texto. La version base es la segunda talla mas pequena de la familia Whisper, pensada para entornos con recursos limitados donde prima la velocidad sobre la maxima precision.

Su relevancia es practica: permite poner en marcha transcripcion de audio en CPU con cuantizacion int8 sin necesidad de convertir manualmente los pesos. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 74 millones (whisper-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | int8 (mencionada en el ejemplo de uso de faster-whisper); otras segun soporte de CTranslate2 |
| Idiomas soportados | no disponible en la informacion proporcionada (whisper-base es multilingue por diseno) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper: un transformer encoder-decoder que procesa espectrogramas Mel de audio de 30 segundos y genera tokens de texto de forma autoregresiva. La variante base cuenta con 74 millones de parametros, muy por debajo de las versiones small, medium y large de la misma familia. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o fine-tuning) corresponden al modelo original openai/whisper-base y no se detallan en la informacion proporcionada.

La unica transformacion aplicada es la conversion a CTranslate2, un runtime que optimiza la inferencia mediante cuantizacion de pesos y kernels especializados. Esta conversion no modifica los pesos de forma sustancial, pero habilita ejecucion eficiente en CPU con int8 y en GPU con float16. La model card indica explicitamente que los ficheros son identicos a los de Systran/faster-whisper-base, por lo que el modelo es un espejo de esa conversion.

## Capacidades

- Transcripcion de voz a texto en audio de hasta 30 segundos por segmento, con procesamiento por ventanas para audios mas largos.
- Deteccion automatica de idioma (language detection) y transcripcion multilingue, heredadas de whisper-base.
- Traduccion de voz a texto al ingles desde otros idiomas, capacidad nativa de Whisper.
- Generacion de marcas de tiempo a nivel de segmento.
- Ejecucion en CPU con cuantizacion int8 y en GPU con float16 mediante faster-whisper.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ejecutarse en CPU con int8, permite transcribir grabaciones sin enviar audio a servicios en la nube, util para entornos con requisitos de privacidad.
- Subtitulado automatico de videos: la generacion de marcas de tiempo por segmento facilita la creacion de ficheros SRT para contenido de duracion corta o media.
- Prototipado rapido de pipelines ASR: el ejemplo de la model card con `snapshot_download` y `WhisperModel` permite tener un transcriptor funcional en pocas lineas, adecuado para pruebas de concepto.
- Preprocesado de audio para analitica: transcripcion de llamadas o entrevistas como paso previo a busqueda semantica o clasificacion de texto.
- Traduccion de voz a ingles: util para generar transcripciones en ingles a partir de audio en otros idiomas en flujos de documentacion interna.
- Despliegue en dispositivos con recursos limitados: con 74 millones de parametros y 0,1 GB de repo, cabe en contenedores pequenos o maquinas sin GPU dedicada.
- Integracion en aplicaciones de escritorio o CLI: la libreria faster-whisper y el formato CTranslate2 simplifican el empaquetado en herramientas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en GPU con float16 para los 74 millones de parametros; en CPU con int8 el consumo de memoria es de unos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada, que es el escenario de uso principal segun el ejemplo de la model card (device="cpu", compute_type="int8").
- Opciones de despliegue: faster-whisper (recomendado, segun la model card), CTranslate2 directamente, y potencialmente wrappers que consuman faster-whisper.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Base CT2 (este) | 74 M | 30 s por ventana | CTranslate2 | MIT | Hugging Face |
| openai/whisper-base | 74 M | 30 s por ventana | PyTorch (safetensors/bin) | MIT | Hugging Face |
| Systran/faster-whisper-base | 74 M | 30 s por ventana | CTranslate2 | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | PyTorch | MIT | Hugging Face |

La diferencia frente a openai/whisper-base es el formato: este repositorio esta listo para faster-whisper sin conversion. Frente a Systran/faster-whisper-base, la model card afirma que los ficheros son identicos, por lo que la unica diferencia es el repositorio de distribucion. Frente a whisper-small, este modelo es aproximadamente tres veces mas pequeno y mas rapido, a costa de menor precision en audio dificil.

## Limitaciones y advertencias

- Es un espejo de una conversion existente: no aporta mejoras sobre Systran/faster-whisper-base ni sobre openai/whisper-base.
- whisper-base tiene menor precision que las variantes small, medium y large, especialmente con acentos marcados, ruido de fondo o audio musical.
- Riesgo de alucinacion en segmentos silenciosos o ruidosos, comportamiento conocido de la familia Whisper.
- Ventana nativa de 30 segundos: audios largos requieren segmentacion y pueden perder contexto entre ventanas.
- No se detalla la lista de idiomas soportados en la informacion proporcionada; la cobertura multilingue depende del modelo original.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del modelo original de OpenAI por si aplican condiciones adicionales.
- Para produccion con requisitos de precision alta se recomienda evaluar variantes mayores de la familia Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/Whisper-Base-CT2
- Modelo base original: https://huggingface.co/openai/whisper-base
- Conversion de referencia: https://huggingface.co/Systran/faster-whisper-base
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
