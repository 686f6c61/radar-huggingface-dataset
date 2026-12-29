# muser-audio/muser-singer-base-zh-15m

## Resumen
`muser-singer-base-zh-15m` es un modelo base de sintesis de voz cantada (singing voice synthesis) en mandarin, desarrollado por muser-audio y asociado a la libreria `muser-singer`. Resuelve un problema concreto: permitir que una voz nueva cante en mandarin a partir de unos minutos de lectura en voz alta, sin necesidad de grabaciones cantadas y sin reentrenar grandes modelos desde cero. El modelo aprende la pronunciacion del mandarin a partir de 218 hablantes de AISHELL-3 y expone un slot (speaker 0) afinable para adaptarlo a un hablante concreto mediante un proceso de entrenamiento corto.

Tecnicamente es un modelo pequeno de 15.029.073 parametros (unos 30 MB en semiprecision) con arquitectura de red neuronal que predice parametros del vocoder WORLD por fotograma de 5 ms (105 parametros: 100 de envolvente espectral, 4 de aperiodicidad y 1 de sonoridad), no audio directamente. La frecuencia fundamental y el ritmo se toman de la partitura, no los predice el modelo. El contexto no aplica en el sentido de LLM: trabaja sobre secuencias de notas con pinyin.

Es relevante ahora porque demuestra un flujo praktiko de adaptacion few-shot muy ligero (34.000 pasos de entrenamiento, ~22 minutos en una RTX 4090; ~17 minutos en Apple M4 Pro para la adaptacion) y porque la inferencia no necesita GPU. La model card subraya que es un punto de partida: sin adaptacion la diccion es deficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal predictora de parametros WORLD (entrada por fotograma: inicial, final, silabas vecinas, posicion en la silaba, pitch y speaker) |
| Parametros totales | 15.029.073 (30 MB en semiprecision) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en sentido LLM; trabajo por fotogramas de 5 ms y notas de partitura |
| Tipos de cuantizacion | no disponible (pesos en safetensors semiprecision) |
| Idiomas soportados | mandarin (pinyin) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `replay.safetensors`) |

## Arquitectura y entrenamiento
El modelo no sintetiza audio directamente: predice 105 parametros acusticos WORLD cada 5 ms (envolvente espectral de 100 dimensiones, aperiodicidad de 4 y una dimension de sonoridad). El vocoder WORLD convierte despues esos parametros en audio a 32 kHz. La entrada por fotograma incluye inicial, final, silabas vecinas, posicion dentro de la silaba, pitch y identidad de hablante. La frecuencia fundamental y el tiempo provienen de la partitura, no del modelo.

Se entreno sobre AISHELL-3 (218 hablantes: 42 hombres y 176 mujeres, 35,8 horas) mas copias estiradas temporalmente. El entrenamiento del modelo base fue de 34.000 pasos, unos 22 minutos en una RTX 4090. Para la adaptacion se usa `replay.safetensors`, que contiene 45 minutos de parametros acusticos calculados a partir de AISHELL-3 (sin audio) y se mezcla al 15% durante la adaptacion para evitar el olvido del mandarin. No se informa de RLHF ni DPO; el flujo es de entrenamiento supervisado sobre parametros acusticos. La adaptacion a una voz nueva usa 3.000 pasos (~17 minutos en Apple M4 Pro, menos de 5 en RTX 4090) y produce un safetensors de 31 MB autocontenido.

## Capacidades
- Sintesis de voz cantada en mandarin usando pinyin y partitura (pitch MIDI, inicio y duracion por nota).
- Prediccion de parametros acusticos WORLD compatibles con un vocoder externo para audio a 32 kHz.
- Adaptacion few-shot de hablante: aprende una voz nueva a partir de unos minutos de lectura en voz alta.
- Control de tono y tiempo desde la partitura, con transposicion (por ejemplo, -12 semitonos) y mezcla con acompanamiento.
- Inferencia sin GPU (una linea ~0,1 s; una cancion de 157 s ~8 s en Apple M4 Pro).
- Continuacion de la adaptacion con nuevas canciones (`--resume`) sin partir de cero.
- Uso directo con speaker 0 como media de los 218 hablantes (no inteligible como producto final).
- No incluye vision, audio de entrada, tool calling ni razonamiento multi-paso.

## Casos de uso
- Prototipado de voces cantadas para demos musicales: adaptar el modelo a la propia voz con una lectura de las letras y generar una maqueta cantada en mandarin a 32 kHz sin grabar canto.
- Creacion de contenido para karaoke o covers: usar la partitura (pinyin, pitch, duracion) para generar la pista vocal y mezclarla con acompanamiento mediante `mix.py`.
- Investigacion en sintesis de voz cantada: el modelo permite experimentar con adaptacion few-shot y con el slot speaker 0 partiendo de 34.000 pasos ya entrenados.
- Desarrollo de pipelines TTS->singing: integrar la generacion de parametros WORLD en herramientas que ya dispongan del vocoder WORLD y de un formato de partitura (`song.muser.json`).
- Educacion musical y ensenanza de pronunciacion: generar lineas de ejemplo con pitch y tiempo fijos controlados desde la partitura (aunque la diccion base no es buena hasta adaptar).
- Generacion de material en dispositivos sin GPU: la inferencia es viable en portatiles (Apple M4 Pro, CPU) para prototipos y pruebas de calidad.
- Lineas base para comparativas de modelos de voz cantada: servir como referencia reproducible de un sistema pequeno entrenado solo con voz hablada.
- Personalizacion privada: adaptar a la propia voz (o a una voz con consentimiento) para practicar canciones, con el aviso etico de la model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evaluaciones subjetivas: una voz masculina adulta (lectura de 22 lineas, 172 s) fue suficiente para cantar toda la cancion; en escucha ciega, ~40 minutos de grabacion no se prefirio frente a 4 minutos; para una cancion nueva, las versiones adaptadas con una lectura fueron preferidas frente a un modelo anterior sin adaptar en 9 de 10 preguntas. Se menciona un unico hablante y un unico oyente (la misma persona) y un informe tecnico en chino no publicado.

## Requisitos de hardware
- Inferencia sin GPU: la model card indica que no hace falta GPU; una linea tarda ~0,1 s y una cancion de 157 s unos 8 s en Apple M4 Pro.
- VRAM estimada: no disponible. El modelo pesa 30 MB en semiprecision, pero no se publica un calculo de VRAM por cuantizacion ni conversion a GGUF.
- GPU recomendadas: RTX 4090 (entrenamiento del base en 22 min y adaptacion en menos de 5 min) y Apple M4 Pro (adaptacion ~17 min).
- Cabe en consumer GPU: si, tanto la inferencia como la adaptacion; la model card cita RTX 4090 y M4 Pro.
- Opciones de despliegue: libreria `muser-singer` (repositorio GitHub), scripts `trainer.py`, `sing.py`, `mix.py` y API Python (`sing`, `load_base`, `BaseNet`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,1 s por linea y ~8 s para una cancion de 157 s en Apple M4 Pro; sin datos adicionales.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de sintesia de voz cantada ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias
- No es un cantante utilizable sin adaptacion: con el modelo base (speaker 0) la diccion es pobre y no es inteligible.
- Solo mandarin (pinyin); no hay otros idiomas.
- La fraseo viene de reglas fijas: no hay emocion ni habitos personales.
- No probado en voces femeninas, infantiles ni acentos regionales (el conjunto de entrenamiento es un 81% femenino, con 42 hombres y 176 mujeres).
- Leer cerca de la altura a la que se va a cantar; pitches lejanos a las grabaciones suenan sinteticos.
- La evaluacion se hizo con un solo hablante y un solo oyente (la misma persona), por lo que los resultados son limitados.
- Riesgo de alucinacion/artefacto: no se reporta, pero al predecir parametros WORLD y usar un vocoder externo, los errores pueden producir artefactos audibles; no hay datos cuantitativos de WER ni MOS.
- Licencia Apache-2.0: permite uso comercial, pero la model card pide adaptarla solo a la propia voz o a una voz con consentimiento y no usarla para suplantar a nadie.
- Hay que declarar cuando se publique canto sintetico.
- El informe tecnico esta en chino y no publicado; los detalles de "lo que no funciono" no estan accesibles en esta informacion.
- El recuento de parametros no es verificado segun la ficha de Hugging Face; no se inferira VRAM a partir del tamano de pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muser-audio/muser-singer-base-zh-15m
- Repositorio muser-singer: https://github.com/muser-audio/muser-singer
- Repositorio muser: https://github.com/muser-audio/muser
- Informe tecnico (chino, no publicado): https://github.com/muser-audio/muser-singer/blob/main/docs/read-once-sing.md
- AISHELL-3: https://www.openslr.org/93/
- Paper AISHELL-3 (arXiv:2010.11567): https://arxiv.org/abs/2010.11567
