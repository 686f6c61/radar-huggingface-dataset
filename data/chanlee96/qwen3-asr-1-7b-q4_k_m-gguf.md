# chanlee96/Qwen3-ASR-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Alibaba Qwen, publicado bajo licencia Apache-2.0. Esta ficha describe concretamente la cuantización Q4_K_M publicada por el usuario chanlee96 en Hugging Face, pensada para su uso con llama.cpp (a través de libmtmd), lo que permite ejecutar el modelo en hardware modesto sin necesidad de GPU de datacenter. El modelo base tiene 2.031.739.904 parámetros (aproximadamente 2.000 millones) y combina un codificador de audio con un decodificador de lenguaje, siguiendo el patrón de los modelos ASR multimodales de la familia Qwen.

La relevancia de esta publicación radica en que facilita el despliegue local de un sistema ASR moderno con un peso de tan solo 1,3 GB en disco, lo que lo hace apto para entornos de borde, portátiles y servidores sin aceleradores dedicados. Al estar disponible en formato GGUF, se integra con el ecosistema de llama.cpp y herramientas derivadas, lo que reduce la fricción para prototipado e integración en aplicaciones.

No obstante, la información publicada por el autor de la cuantización es muy limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento, resultados de benchmarks ni innovaciones arquitectónicas específicas. Esta ficha recoge los datos disponibles y marca explícitamente como "no disponible" todo aquello que no figura en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR multimodal (codificador de audio + decodificador de lenguaje tipo transformer); detalles exactos no disponibles |
| Parametros totales | 2.031.739.904 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicación); el modelo base también se distribuye en Q8_0 en ggml-org |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / libmtmd); el archivo incluido es `Qwen3-ASR-1.7B-Q4_K_M-requant.gguf` (1.282.435.296 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un sistema de reconocimiento automático del habla que combina un codificador de audio con un decodificador de lenguaje. La model card de esta cuantización no detalla la arquitectura interna exacta (número de capas, dimensiones ocultas, mecanismo de atención, etc.), por lo que esos datos deben consultarse en la model card del modelo original de Qwen. La cuantización Q4_K_M se ha generado con `llama-quantize --allow-requantize` a partir del archivo Q8_0 publicado por ggml-org, no directamente desde BF16, lo que implica una doble cuantización y una posible pérdida acumulada de precisión.

El proceso de cuantización se realizó sobre la revisión `3b2c29585c2180452ccb14d3b6b58127f352400d` del repositorio ggml-org/Qwen3-ASR-1.7B-GGUF. El codificador de audio no está incluido en esta publicación: para la inferencia completa es necesario descargar por separado el archivo `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf` de la misma revisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), según la pipeline declarada `automatic-speech-recognition`.
- Integración con llama.cpp mediante libmtmd, lo que permite procesar entradas de audio junto con texto en el mismo runtime.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere que puede servirse a través de infraestructuras compatibles con la API de Hugging Face.
- Capacidad conversacional declarada en los tags (tag `conversational`), aunque no se detalla el alcance exacto.
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Modo de razonamiento (thinking): no disponible.
- Capacidades de visión o audio adicionales más allá del ASR: no disponibles.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: al pesar solo 1,3 GB en Q4_K_M, el modelo puede ejecutarse en un portátil y transcribir grabaciones sin enviar audio a servicios en la nube, lo que reduce riesgos de privacidad.
- Subtitulado automático de vídeo en pipelines de edición: la integración con llama.cpp permite invocar el modelo desde scripts de postproducción para generar pistas de subtítulos en lote.
- Asistentes de voz para aplicaciones de escritorio: el bajo requisito de recursos permite empaquetar el modelo junto con una aplicación de escritorio y ofrecer dictado por voz sin conexión.
- Prototipado rápido de interfaces de voz: gracias al formato GGUF y a la compatibilidad con llama.cpp, un desarrollador puede validar una idea de producto basada en voz en cuestión de minutos.
- Transcripción en entornos de borde o dispositivos con recursos limitados: el tamaño reducido del archivo y la cuantización Q4_K_M lo hacen adecuado para Raspberry Pi de gama alta o mini-PC con CPU.
- Investigación en ASR: sirve como punto de partida para experimentos de ajuste fino o comparación de cuantizaciones, ya que existe una versión Q8_0 de referencia en ggml-org.
- Automatización de accesibilidad: generación de transcripciones para contenido audiovisual en plataformas educativas o de divulgación, ejecutándose en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo Q4_K_M ocupa 1,28 GB, por lo que se puede estimar un consumo de memoria en el rango de 2 a 4 GB incluyendo el codificador de audio y overhead del runtime, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar que funcione en GPU consumer con al menos 4-6 GB de VRAM, pero no hay datos oficiales.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del archivo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: llama.cpp (con libmtmd), y herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia, el propio ecosistema Qwen ofrece el modelo base Qwen3-ASR-1.7B (sin cuantizar) y la versión Q8_0 publicada por ggml-org, que sirven como referencia de precisión frente a esta cuantización Q4_K_M. Otras alternativas ASR de tamaño similar (por ejemplo, modelos de la familia Whisper) no se detallan en la información proporcionada, por lo que no se incluyen datos comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3-ASR-1.7B (base) | ~2,03 mil millones | no disponible | Apache-2.0 | safetensors |
| Qwen3-ASR-1.7B Q8_0 (ggml-org) | ~2,03 mil millones | no disponible | Apache-2.0 | GGUF |
| Esta publicacion (Q4_K_M) | ~2,03 mil millones | no disponible | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- La cuantización Q4_K_M se ha generado re-cuantizando desde Q8_0, no desde BF16, lo que puede acumular una pérdida de precisión mayor que una cuantización directa desde los pesos originales.
- El codificador de audio no está incluido en este repositorio; es imprescindible descargar `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf` de ggml-org para poder ejecutar la inferencia completa.
- No se especifican los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas sin pruebas empíricas.
- No hay información sobre sesgos, tasa de alucinación ni comportamiento en dominios específicos (audio con ruido, acentos, jerga técnica).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y del codificador de audio por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de esta cuantización concreta.
- No se dispone de benchmarks que permitan estimar la degradación de calidad respecto al modelo original.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/chanlee96/Qwen3-ASR-1.7B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio GGUF de referencia (ggml-org): https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
- Revisión utilizada como origen: `3b2c29585c2180452ccb14d3b6b58127f352400d` en el repositorio ggml-org anterior
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo oficial: no disponibles en la información proporcionada.
