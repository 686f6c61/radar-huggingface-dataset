# Alkafeel-Ai/Tadween-ASR

## Resumen
Tadween-ASR es un sistema de reconocimiento automático del habla (ASR) desarrollado por Kafeel AI Center, centro dependiente de Al-Abbas Holy Shrine en Irak, orientado específicamente al árabe hablado en Irak (dialecto iraquí). El proyecto se presenta como una iniciativa sin ánimo de lucro centrada en poner la inteligencia artificial al servicio del árabe y del patrimonio local, y en el momento de la consulta figura en estado de "training in progress", con licencia propietaria (`tadween-asr-proprietary`) y cero descargas registradas en Hugging Face.

El modelo resuelve la transcripción de audio en árabe iraquí a texto, con funcionalidades añadidas como marcas de tiempo por palabra, dos estilos de transcripción (literal o depurada de muletillas y repeticiones) y troceado automático de grabaciones largas. Su relevancia actual radica en la escasez de sistemas ASR abiertos especializados en dialectos árabes regionales frente al árabe estándar, aunque su disponibilidad pública es todavía muy limitada.

La información técnica publicada es escasa: la model card no indica arquitectura, número de parámetros, longitud de contexto de audio ni formatos de pesos, por lo que esos campos se recogen como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (`ar`), con foco en el dialecto iraquí |
| Licencia | Propietaria (`tadween-asr-proprietary`, licencia `other`) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo (transformer, CTC, encoder-decoder, etc.), ni el volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas más allá de las funcionalidades de producto declaradas: marcas de tiempo por palabra, transcripción literal o depurada y segmentación automática de audio largo.

El único dato de entrenamiento explícito es el estado "Training in progress" que aparece en la propia cabecera del proyecto, lo que sugiere que el modelo publicado puede no ser la versión final.

## Capacidades
- Transcripción de voz a texto en árabe, con especialización en el dialecto iraquí.
- Marcas de tiempo a nivel de palabra, útiles para subtítulos y para búsqueda sobre audio.
- Dos estilos de transcripción: literal (verbatim) y depurada de muletillas y repeticiones.
- Segmentación automática de grabaciones largas en fragmentos procesables.
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso
- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones en árabe iraquí en texto con marcas de tiempo por palabra, lo que permite localizar intervenciones concretas en actas o informes.
- Subtitulado de vídeo: las marcas de tiempo por palabra facilitan la generación de subtítulos sincronizados para contenido en dialecto iraquí, un nicho poco cubierto por ASR genéricos.
- Archivado y búsqueda de grabaciones: al transcribir audio histórico o institucional y disponer de tiempos por palabra, se puede indexar y buscar por términos dentro de un archivo sonoro.
- Dictado por voz: el modo de transcripción depurada (sin muletillas ni repeticiones) resulta adecuado para dictado de notas o documentos en árabe iraquí.
- Procesamiento de grabaciones largas: la segmentación automática permite transcribir conferencias, sermones o clases de larga duración sin preprocesado manual.
- Documentación de patrimonio oral: el enfoque del centro en patrimonio local encaja con la transcripción de testimonios y registros orales para su conservación y estudio.

## Benchmarks y rendimiento

| Conjunto de prueba en árabe | Word error rate |
|---|---:|
| FLEURS | 4,35 % |
| Open Universal Arabic ASR Leaderboard | 22,29 % |

Los datos proceden de la model card del autor; no se han publicado resultados adicionales ni comparativas con otros sistemas en la información disponible. Menor WER es mejor.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se publica tamaño del modelo ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento o licencia con alternativas de la misma categoría (ASR para árabe dialectal). La model card solo aporta dos métricas WER sin referencias comparativas, por lo que la comparativa se considera no disponible.

## Limitaciones y advertencias
- Licencia propietaria (`tadween-asr-proprietary`): el uso comercial y la redistribución están sujetos a condiciones del titular, no a una licencia abierta; conviene revisar los términos antes de integrarlo en producción.
- Estado "Training in progress": el modelo puede cambiar o no representar la versión final.
- Cobertura lingüística limitada al árabe, con énfasis en el dialecto iraquí; el rendimiento en otras variedades del árabe no está documentado.
- WER de 22,29 % en el Open Universal Arabic ASR Leaderboard, sensiblemente peor que el 4,35 % en FLEURS, lo que indica variabilidad según el dominio y la calidad del audio.
- No se documentan sesgos, riesgos de alucinación en transcripción, ni requisitos de hardware, lo que dificulta la planificación de despliegues.
- Ausencia de formatos de pesos publicados en la información disponible: no se puede confirmar la facilidad de integración en pipelines existentes.

## Enlaces
- Hugging Face: https://huggingface.co/Alkafeel-Ai/Tadween-ASR
- Web del centro: https://ai.alkafeel.net
- Contacto: ai@alkafeel.net
