# dyeto/kanbior-fon-asr-v1-ct2

## Resumen

kanbior-fon-asr-v1-ct2 es la conversion a CTranslate2 (float16) de dyeto/kanbior-fon-asr-v1, un modelo de reconocimiento automatico del habla (ASR) para la lengua fon, hablada principalmente en Benin. El modelo original parte de openai/whisper-small y ha sido afinado especificamente para transcribir audio en fon, una lengua de la familia gbe que carece de token de idioma propio en Whisper. Esta version en CTranslate2 esta pensada para su uso con faster-whisper, lo que permite inferencia mas rapida y despliegue en CPU o GPU con cuantizacion.

La relevancia del modelo reside en su especializacion: Whisper no soporta fon de forma nativa, y este ajuste fino permite obtener transcripciones con marcas de tono, un aspecto critico en una lengua tonal. Al estar empaquetado en CTranslate2, se facilita su integracion en pipelines de produccion con requisitos de latencia ajustados, algo poco habitual en modelos ASR para lenguas de bajos recursos.

El modelo tiene un tamano de repositorio de 1.0 GB, esta licenciado bajo CC-BY-SA-4.0 (la misma licencia que los datos de entrenamiento) y fue publicado en noviembre de 2026. Su alcance es monoidioma (fon) y su uso esta orientado a transcripcion de audio, no a generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small, convertido a CTranslate2 float16) |
| Parametros totales | no disponible (heredados de whisper-small; el autor no los explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; el autor no la especifica) |
| Tipos de cuantizacion | float16 (CTranslate2); int8 mencionado en el ejemplo de uso para CPU |
| Idiomas soportados | fon (se invoca con el token de idioma frances, `language="fr"`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CTranslate2 (modelo convertido; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversion a CTranslate2 del checkpoint dyeto/kanbior-fon-asr-v1 (commit 4cf79b8), que a su vez es un ajuste fino de openai/whisper-small. Whisper emplea una arquitectura transformer encoder-decoder con atencion estandar y procesa audio en ventanas; la conversion a CTranslate2 en float16 reduce el peso y acelera la inferencia, y el autor documenta tambien el uso en int8 para CPU. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de entrenamiento proceden del dataset JML-fon-speech-v1 de J'aime Ma Langue (CC-BY-SA-4.0, DOI 10.57967/hf/11698). Una innovacion practica destacable es el uso del token de idioma frances (`language="fr"`) para invocar el modelo, ya que Whisper no dispone de token para fon; el autor indica que el modelo fue entrenado con ese token y que la salida incluye marcas de tono. No se mencionan mecanismos adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) para la lengua fon, con salida de texto que incluye marcas de tono.
- Transcripcion de audio en formato compatible con faster-whisper (por ejemplo, WAV).
- Inferencia en CPU (compute_type int8) y en GPU (compute_type float16).
- Decodificacion con beam search (el ejemplo usa `beam_size=1`) y opcion de omitir marcas de tiempo (`without_timestamps=True`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades multimodales mas alla del audio de entrada y texto de salida; no hay vision ni audio generativo.
- Cobertura multilingue limitada a fon; no se documentan otros idiomas.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en fon: el modelo convierte audio en texto con marcas de tono, adecuado para investigadores y linguistas que documentan la lengua.
- Subtitulado de contenido audiovisual en fon: integrado en un pipeline con faster-whisper, permite generar transcripciones sincronizadas (aunque el ejemplo omite timestamps, el motor los soporta).
- Atencion al cliente o servicios publicos en Benin: transcripcion de llamadas o mensajes de voz en fon para su posterior procesamiento o archivo.
- Archivado y busqueda de material oral: convertir grabaciones historicas o educativas en texto indexable, facilitando su consulta.
- Herramientas educativas: generar transcripciones de clases o materiales didacticos en fon para estudiantes y docentes.
- Investigacion en procesamiento de lenguas de bajos recursos: servir como base o referencia para experimentos de ASR en lenguas gbe, dado su empaquetado ligero en CTranslate2.
- Despliegue en entornos con recursos limitados: al poder ejecutarse en CPU con int8, es viable en servidores sin GPU o en dispositivos edge para transcripcion puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al derivar de whisper-small y estar en float16, el consumo es moderado, pero el autor no publica cifras.
- GPU recomendadas: no especificadas; el ejemplo del autor menciona `device="cuda"` con `compute_type="float16"`, sin nombrar modelos concretos.
- CPU: el ejemplo oficial usa `device="cpu"` con `compute_type="int8"`, por lo que el modelo esta pensado para funcionar sin GPU.
- Cabe en GPU de consumo: probablemente si, dado el origen whisper-small, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: faster-whisper (documentado); CTranslate2 como runtime subyacente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| dyeto/kanbior-fon-asr-v1-ct2 | no disponible (base whisper-small) | no disponible | fon | CC-BY-SA-4.0 | CTranslate2 |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue (sin fon nativo) | no disponible en la informacion | safetensors / otros |
| dyeto/kanbior-fon-asr-v1 | no disponible (base whisper-small) | no disponible | fon | CC-BY-SA-4.0 | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos ASR especificos para fon en la informacion proporcionada; la comparativa se limita a la relacion con su modelo base y el checkpoint original.

## Limitaciones y advertencias

- El modelo solo cubre fon; no es multilingue y no debe usarse para otros idiomas.
- Es imprescindible pasar `language="fr"` en la llamada: Whisper no tiene token de fon y el modelo fue entrenado con el token frances; omitirlo o usar otro puede degradar la salida.
- La licencia CC-BY-SA-4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; es necesario revisar las condiciones para uso comercial.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en el dataset.
- No hay datos publicados sobre sesgos, cobertura dialectal ni robustez ante diferentes condiciones acusticas.
- Al ser una conversion cuantizada a float16, puede haber una ligera perdida de precision frente al modelo original, aunque el autor no la cuantifica.
- El repositorio tiene pocas descargas (47) y ningun "like", lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyeto/kanbior-fon-asr-v1-ct2
- Modelo base original: https://huggingface.co/dyeto/kanbior-fon-asr-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- DOI del dataset: 10.57967/hf/11698
