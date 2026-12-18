# captaro/faster-whisper-small

## Resumen

`captaro/faster-whisper-small` es un espejo (mirror) sin modificaciones del modelo `Systran/faster-whisper-small`, una conversión a CTranslate2 del modelo Whisper small de OpenAI. Lo mantiene el usuario Captaro para garantizar que su aplicación de escritorio pueda descargar siempre los modelos que utiliza, con ficheros byte a byte idénticos al original y hashes SHA-256 publicados.

El modelo subyacente es Whisper small, un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder transformer entrenado por OpenAI sobre datos de audio etiquetados, y posteriormente convertido por SYSTRAN al formato CTranslate2 para optimizar la inferencia en CPU y GPU. El repositorio ocupa 0,5 GB y contiene únicamente los artefactos de inferencia: `config.json`, `model.bin`, `tokenizer.json` y `vocabulary.txt`.

Su relevancia es práctica: permite desplegar transcripción de audio multilingüe con latencia reducida gracias al backend CTranslate2, sin depender de la disponibilidad del repositorio original. Al ser un espejo, no introduce cambios ni mejoras respecto a la versión de SYSTRAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a CTranslate2 |
| Parametros totales | no disponible (variante "small" de Whisper; el repositorio no declara el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, segun el diseno de Whisper) |
| Tipos de cuantizacion | no disponible (el repo contiene `model.bin` en formato CTranslate2; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card (Whisper small cubre multitud de idiomas, pero el repo no los enumera) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), mas `tokenizer.json` y `vocabulary.txt` |

## Arquitectura y entrenamiento

El modelo es la variante small de Whisper de OpenAI, una arquitectura encoder-decoder basada en transformer que procesa espectrogramas de audio y genera tokens de texto. SYSTRAN realizo la conversion a CTranslate2, un runtime de inferencia optimizado que aplica cuantizacion y kernels eficientes para CPU y GPU. Esta conversión no altera los pesos entrenados por OpenAI; solo cambia el formato y el motor de ejecución.

La model card de este espejo no aporta detalles sobre el entrenamiento: no indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco documenta innovaciones tecnicas adicionales mas alla de la propia conversion a CTranslate2. La unica informacion verificable es la lista de ficheros con sus tamanos y hashes SHA-256, que confirman que el contenido es identico al de `Systran/faster-whisper-small` en la revision `536b0662742c`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el modelo Whisper small.
- Procesamiento de segmentos de audio de hasta 30 segundos, con posibilidad de encadenar segmentos para audios mas largos mediante el pipeline de faster-whisper.
- Capacidad multilingue inherente a Whisper, aunque el repositorio no enumera los idiomas concretos soportados.
- Inferencia optimizada con CTranslate2, orientada a ejecucion en CPU y GPU con menor consumo de memoria que la implementacion original de Whisper.
- No se documentan en la model card capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte grabaciones de audio en texto para actas automaticas; su tamano reducido (0,5 GB) permite ejecutarlo en equipos de escritorio sin GPU dedicada.
- Subtitulado de video: integrado en un pipeline de faster-whisper, genera subtitulos a partir de pistas de audio, aprovechando la ventana de 30 segundos por segmento para procesar videos largos por bloques.
- Aplicaciones de escritorio offline: el propio motivo del espejo es servir a una app de escritorio que necesita descargar el modelo de forma fiable; encaja en asistentes de dictado o notas de voz sin conexion.
- Procesamiento por lotes de archivos de audio: con CTranslate2 se pueden transcribir grandes volumenes de grabaciones en servidores CPU, reduciendo coste frente a GPU.
- Indexacion y busqueda de contenido hablado: transcribir podcasts o archivos de audio para alimentar un indice de busqueda textual o un sistema RAG sobre transcripciones.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenidos formativos o institucionales, ejecutandose en local para preservar la privacidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en disco; en inferencia con CTranslate2 el consumo es del orden de 1-2 GB, aunque el dato exacto no esta disponible en la model card.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo (variante small de Whisper).
- Opciones de despliegue: faster-whisper (backend CTranslate2), que es el formato nativo del repositorio; tambien puede consumirse desde aplicaciones que integren CTranslate2. No se documentan otros formatos como GGUF o safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| captaro/faster-whisper-small (este) | no disponible (variante small) | 30 s de audio por segmento | sin benchmarks publicados en la ficha | MIT | espejo en HF, 0 descargas |
| Systran/faster-whisper-small | no disponible (variante small) | 30 s de audio por segmento | sin datos en esta ficha | MIT | repo original en HF |
| OpenAI Whisper small | no disponible (variante small) | 30 s de audio por segmento | sin datos en esta ficha | MIT | repo oficial de OpenAI |
| faster-whisper-medium / large | mayores | 30 s de audio por segmento | sin datos en esta ficha | MIT | repos de SYSTRAN en HF |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no incluye datos de rendimiento ni de otros modelos ASR alternativos.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no incorpora mejoras, correcciones ni actualizaciones respecto a `Systran/faster-whisper-small` en la revision `536b0662742c`.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; al tratarse de Whisper small, conviene validar la calidad en el idioma y dominio concretos antes de usarlo en produccion.
- No se enumeran los idiomas soportados en el repositorio, por lo que no se puede confirmar cobertura linguistica solo con esta ficha.
- La licencia MIT permite uso comercial, pero al ser un espejo conviene verificar la licencia y condiciones del modelo original de OpenAI y de la conversion de SYSTRAN.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17; su mantenimiento depende de un unico autor y podria no actualizarse.
- No se proporcionan datos de cuantizacion ni de rendimiento, lo que impide estimar latencia o throughput sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/captaro/faster-whisper-small
- Modelo original (SYSTRAN): https://huggingface.co/Systran/faster-whisper-small
- Revision concreta del original: https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120
