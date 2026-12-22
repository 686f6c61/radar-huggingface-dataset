# jshandy/cohere-transcribe-2.0-metal-q8q4-head-q8

## Resumen

Cohere Transcribe 2.0 Metal Q8Q4 Head Q8 es una exportación comunitaria cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de CohereLabs, preparada específicamente para ejecutarse en Apple Silicon mediante Metal a través del fork Hex-Cohere-Metal. El autor de la exportación es el usuario jshandy y el repositorio ocupa 2,2 GB, con un total de 2.156.318.655 bytes repartidos en tres ficheros (`weights.bin`, `index.json` y `vocab.json`).

El modelo resuelve la transcripción de voz limpia con idioma explícito en equipos Mac locales, sin depender de servicios en la nube. La cuantización aplica 8 bits al codificador y a la proyección de vocabulario, y 4 bits a las proyecciones del decodificador recurrente, lo que reduce el peso en memoria frente al modelo original. Esta exportación no incluye cabeceras de alineación por palabra, por lo que no ofrece marcas temporales a nivel de palabra.

Su relevancia radica en que permite ejecutar un modelo de transcripción de 2,15B parámetros en hardware de consumo de Apple, con licencia Apache 2.0 y sin dependencia de infraestructura externa. No obstante, se trata de una conversión independiente no avalada por Cohere, y la cuantización puede alterar los resultados de reconocimiento respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador y decodificador recurrente (formato de tensores Metal nativo); detalles internos no disponibles |
| Parametros totales | 2,15B (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8Q4: 8 bits en codificador y proyección de vocabulario, 4 bits en proyecciones del decodificador recurrente |
| Idiomas soportados | No disponibles (la model card remite al modelo original para el listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de tensores Metal nativo (`weights.bin`, `index.json`, `vocab.json`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea un codificador de 8 bits y un decodificador recurrente cuyas proyecciones se cuantizan a 4 bits en esta exportación. La proyección de vocabulario también se mantiene en 8 bits. El formato de pesos es el descrito por el `index.json` del repositorio, pensado para el runtime Metal de Hex-Cohere-Metal, y no es compatible con otros formatos estándar como safetensors o GGUF sin conversión previa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card de esta exportación no documenta innovaciones técnicas adicionales más allá de la propia cuantización y del empaquetado para Metal. La exportación se generó combinando entradas q8 y fp16 producidas por el exportador cohere-metal con el script `pack_full.py` del fork Hex-Cohere-Metal.

## Capacidades

- Transcripción automática de voz limpia con idioma explícito.
- Ejecución local en Apple Silicon mediante Metal.
- Procesamiento de audio en el propio Mac.
- No incluye cabeceras de alineación por palabra, por lo que no genera marcas temporales a nivel de palabra.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- El soporte multilingüe depende de los idiomas del modelo base, cuyo listado no está disponible en esta ficha.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir grabaciones de voz limpia en texto directamente en un Mac, sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido grabado: al transcribir audio con idioma explícito, puede alimentar pipelines de generación de subtítulos, aunque sin marcas temporales por palabra habrá que derivar los tiempos por otros medios.
- Dictado y notas de voz: integrado en el runtime Hex-Cohere-Metal, permite transcribir notas de voz en el propio equipo con una huella de memoria reducida gracias a la cuantización Q8Q4.
- Archivado y búsqueda de audio: la transcripción de grabaciones históricas permite indexar y buscar contenido hablado en repositorios locales.
- Prototipado de aplicaciones de voz en Apple Silicon: sirve para desarrollar y probar flujos de ASR en Mac antes de desplegar en infraestructura mayor, aprovechando el formato Metal nativo.
- Evaluación de cuantización: al ser una exportación Q8Q4, permite comparar la calidad de transcripción frente al modelo base fp16 en un mismo equipo, aunque la model card advierte de que la cuantización puede cambiar los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 2,2 GB (2.156.318.655 bytes), por lo que la memoria unificada necesaria para cargar los pesos es de ese orden, más el overhead del runtime.
- GPU recomendadas: Apple Silicon con soporte Metal; el modelo está pensado para Macs con chip de Apple.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para alojar los 2,2 GB de pesos y el margen del runtime.
- Opciones de despliegue: Hex-Cohere-Metal (fork de Shandyj) como runtime principal; la instalación manual requiere colocar `weights.bin`, `index.json` y `vocab.json` en `~/.cache/cohere-metal/full-q8q4-head-q8/` y verificar los ficheros con `SHA256SUMS`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Metal Q8Q4 Head Q8 (esta exportación) | 2,15B | No disponible | Apache 2.0 | Hugging Face, formato Metal nativo |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas ASR de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La cuantización Q8Q4 puede alterar los resultados de reconocimiento respecto al modelo base.
- No incluye cabeceras de alineación por palabra, por lo que no hay marcas temporales a nivel de palabra.
- Está orientado a voz limpia con idioma explícito; no se documenta robustez ante ruido, solapamiento de hablantes u otras condiciones adversas.
- Los idiomas soportados no están listados en esta exportación; hay que consultar la model card del modelo base.
- Es una conversión independiente no avalada por Cohere; la model card indica explícitamente que Cohere no ha respaldado esta exportación.
- Requiere un runtime compatible con el formato de tensores Metal descrito por el índice; no es directamente usable en vLLM, llama.cpp u otros motores estándar.
- Licencia Apache 2.0: se deben respetar `LICENSE.txt` y `NOTICE.txt` del repositorio.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de uso o validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jshandy/cohere-transcribe-2.0-metal-q8q4-head-q8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e317dfd3fbb332e2478a9d8f6672a5a73731ce6b
- Fork Hex-Cohere-Metal: https://github.com/Shandyj/hex-cohere
- Script de empaquetado: https://github.com/Shandyj/hex-cohere/blob/cohere-dev/native/cohere_metal/pack_full.py
- Exportador cohere-metal: https://github.com/BradleyFarquharson/cohere-metal/tree/e7611bee7006809b59dbf3233b163e1f16e95718/tools
